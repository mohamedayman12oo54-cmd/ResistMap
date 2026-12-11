"""Guarded offline import with a durable attempt and atomic publication."""
from dataclasses import dataclass
from datetime import UTC, datetime
from hashlib import sha256
import json
from time import monotonic, sleep
from uuid import UUID, uuid4

from sqlalchemy import insert, select, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.database import DatabaseTargetError
from app.core.logging import logger
from app.modules.evidence.fixtures import EvidenceError, approved_fixture, read_artifact
from app.modules.evidence.models import (
    ASTObservation, DataQualityFlag, GenomeMetadata, IdentifierClaim, ImportRun, SourceRecord,
)
from app.modules.evidence.parsers import parse_artifact
from app.modules.evidence.rights import lock_releases, lookup_operator, operator, registered_release, require_rights

LEASE = text("SELECT pg_try_advisory_lock(CAST(:key AS bigint))")
RELEASE_LEASE = text("SELECT pg_advisory_unlock(CAST(:key AS bigint))")
AUDIT = text(
    "SELECT public.rm_evidence_import_audit(CAST(:action AS text), CAST(:outcome AS text), "
    "CAST(:actor AS uuid), CAST(:release AS uuid), CAST(:request AS uuid))"
)
ATTEMPT_FAILURES = frozenset({"ARTIFACT_INVALID", "SNAPSHOT_CONFLICT", "RIGHTS_DENIED", "PUBLICATION_FAILED"})


@dataclass(frozen=True)
class Receipt:
    run_id: UUID
    row_count: int
    sha256: str
    parser_version: str
    replay: bool


def audit(session, *, action, outcome, actor, release, request):
    session.execute(AUDIT, {
        "action": action, "outcome": outcome, "actor": actor, "release": release, "request": request,
    })


def _fallback(event, request):
    logger.warning("%s", json.dumps({"event": event, "request_id": str(request)}, separators=(",", ":")))


def best_effort_audit(connection, *, actor, release, request, outcome):
    try:
        with Session(connection) as session, session.begin():
            audit(session, action="evidence_import", outcome=outcome, actor=actor, release=release, request=request)
    except (SQLAlchemyError, DatabaseTargetError):
        _fallback("evidence_audit_unavailable", request)


def _lease_key(release):
    return int.from_bytes(sha256(b"resistmap:evidence-import:v1\x00" + release.bytes).digest()[:8], "big", signed=True)


def _take_lease(connection, key):
    deadline = monotonic() + 3
    while True:
        with connection.begin():
            if connection.scalar(LEASE, {"key": key}):
                return
        if monotonic() >= deadline:
            raise EvidenceError("IMPORT_ACTIVE")
        sleep(0.05)


def _check(session, fixture, actor_name, operation="import", *, expected_release=None):
    actor = operator(session, actor_name)
    release = registered_release(session, fixture)
    if expected_release is not None and release.id != expected_release:
        raise EvidenceError("RIGHTS_DENIED")
    lock_releases(session, release.id)
    require_rights(session, fixture, release, operation)
    return actor, release.id


def _finish(run, status, *, count=None, error=None):
    run.status = status
    run.finished_at = datetime.now(UTC)
    run.row_count = count
    run.error_code = error


def _reconcile(session, release):
    abandoned = session.scalars(select(ImportRun).where(
        ImportRun.release_id == release, ImportRun.status == "started",
    )).all()
    for run in abandoned:
        # The database transition also rejects failure if any associated rows
        # exist, so an ambiguous publication is preserved for operator review.
        _finish(run, "failed", error="ABANDONED")
    return bool(abandoned)


def publish_rows(session, fixture, run_id, release_id, records):
    ids = [uuid4() for _ in records]
    session.execute(insert(SourceRecord), [
        {
            "id": key, "release_id": release_id, "import_run_id": run_id, "row_ordinal": ordinal,
            "record_kind": fixture.kind, "raw_fields": row.raw, "row_sha256": row.digest,
        }
        for ordinal, (key, row) in enumerate(zip(ids, records, strict=True), 1)
    ])
    claims = [
        {"id": uuid4(), "source_record_id": key, "field_name": field, "namespace": namespace, "raw_value": raw}
        for key, row in zip(ids, records, strict=True) for field, namespace, raw in row.claims
    ]
    if claims:
        session.execute(insert(IdentifierClaim), claims)
    for kind, target in (("genome_metadata", GenomeMetadata), ("ast", ASTObservation)):
        if fixture.kind == kind:
            session.execute(insert(target), [
                {"source_record_id": key, "projection_version": fixture.parser, **row.projection}
                for key, row in zip(ids, records, strict=True)
            ])
    flags = [
        {"id": uuid4(), "source_record_id": key, "rule_code": code, "rule_version": fixture.rule,
         "severity": "warning", "details": {}}
        for key, row in zip(ids, records, strict=True) for code in row.flags
    ]
    if flags:
        session.execute(insert(DataQualityFlag), flags)


def _check_counts(fixture, records):
    actual = {
        "source": len(records),
        "ast": len(records) if fixture.kind == "ast" else 0,
        "genome": len(records) if fixture.kind == "genome_metadata" else 0,
        "claims": sum(len(row.claims) for row in records),
        "flags": sum(len(row.flags) for row in records),
    }
    if any(value != fixture.expected[key] for key, value in actual.items()):
        raise EvidenceError("ARTIFACT_INVALID")


def _fail_run(connection, run_id, release, code, request_id):
    try:
        with Session(connection) as session, session.begin():
            lock_releases(session, release)
            run = session.get(ImportRun, run_id)
            if run is not None and run.status == "started":
                _finish(run, "failed", error=code if code in ATTEMPT_FAILURES else "PUBLICATION_FAILED")
    except (SQLAlchemyError, DatabaseTargetError, EvidenceError):
        _fallback("evidence_attempt_finalization_unavailable", request_id)


def import_fixture(engine, fixture_key, actor_name, request_id) -> Receipt:
    fixture = approved_fixture(fixture_key)
    actor = release_id = run_id = held_lease = None
    with engine.connect() as connection:
        try:
            with Session(connection) as session, session.begin():
                # Screening reads no artifact or receipt. Resolve the lease
                # before asking for account and release transaction locks.
                actor = lookup_operator(session, actor_name)
                release = registered_release(session, fixture)
                require_rights(session, fixture, release, "import")
                release_id = release.id
            key = _lease_key(release_id)
            _take_lease(connection, key)
            held_lease = key

            with Session(connection) as session, session.begin():
                actor, _ = _check(session, fixture, actor_name, expected_release=release_id)
                reconciled = _reconcile(session, release_id)
            if reconciled:
                best_effort_audit(
                    connection, actor=actor, release=release_id, request=request_id, outcome="failed",
                )

            with Session(connection) as session, session.begin():
                actor, _ = _check(session, fixture, actor_name, expected_release=release_id)
                prior = session.scalar(select(ImportRun).where(
                    ImportRun.release_id == release_id, ImportRun.status == "succeeded",
                ))
                if prior is not None and prior.parser_version != fixture.parser:
                    raise EvidenceError("PARSER_CONFLICT")
                # Verify current bytes even on replay. The release lock protects
                # authorization continuously from the check through parsing.
                payload = read_artifact(fixture)
                if prior is not None:
                    return Receipt(prior.id, prior.row_count, fixture.digest, fixture.parser, True)
                records = parse_artifact(payload, fixture)
                _check_counts(fixture, records)
                candidate = uuid4()
                session.add(ImportRun(
                    id=candidate, release_id=release_id, actor_id=actor,
                    parser_version=fixture.parser, status="started",
                ))
            run_id = candidate

            with Session(connection) as session, session.begin():
                current_actor, _ = _check(session, fixture, actor_name, expected_release=release_id)
                if actor != current_actor:
                    raise EvidenceError("OPERATOR_DENIED")
                publish_rows(session, fixture, run_id, release_id, records)
                _finish(session.get(ImportRun, run_id), "succeeded", count=len(records))
                session.flush()
                audit(session, action="evidence_import", outcome="success", actor=actor,
                      release=release_id, request=request_id)
            return Receipt(run_id, len(records), fixture.digest, fixture.parser, False)
        except Exception as error:
            code = error.code if isinstance(error, EvidenceError) else "PUBLICATION_FAILED"
            if run_id is not None:
                _fail_run(connection, run_id, release_id, code, request_id)
            denied = code in {"RIGHTS_DENIED", "OPERATOR_DENIED"}
            if code != "IMPORT_ACTIVE":
                best_effort_audit(
                    connection, actor=actor, release=None if denied else release_id,
                    request=request_id, outcome="denied" if denied else "failed",
                )
            raise EvidenceError(code) from None
        finally:
            if held_lease is not None and not connection.invalidated:
                try:
                    with connection.begin():
                        connection.execute(RELEASE_LEASE, {"key": held_lease})
                except SQLAlchemyError:
                    # Physical connection close is the fallback lease release.
                    connection.invalidate()
                    _fallback("evidence_lease_close", request_id)
