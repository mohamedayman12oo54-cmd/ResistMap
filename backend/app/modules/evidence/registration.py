"""Restricted offline registration of the project-owned synthetic catalog."""
from uuid import uuid4

from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert

from app.modules.evidence.fixtures import OPERATIONS, EvidenceError, approved_fixture
from app.modules.evidence.models import DataSource, DatasetRelease
from app.modules.evidence.rights import append_decision, lock_releases, operator, registered_release
from app.modules.operations.service import write_audit


def _match_release(fixture, release):
    if release.source_kind != "synthetic" or release.artifact_locator is not None or release.source_uri is not None:
        raise EvidenceError("RIGHTS_DENIED")
    if release.file_sha256 != fixture.digest or release.file_name != fixture.basename:
        raise EvidenceError("SNAPSHOT_CONFLICT")


def register(session, fixture_key, actor_name, request_id):
    fixture = approved_fixture(fixture_key)
    actor = operator(session, actor_name)
    session.execute(insert(DataSource).values(
        id=uuid4(), namespace=fixture.namespace, provider_name=fixture.provider,
    ).on_conflict_do_nothing(index_elements=["namespace"]))
    source = session.scalar(select(DataSource).where(DataSource.namespace == fixture.namespace))
    if source.provider_name != fixture.provider or source.provider_uri is not None:
        raise EvidenceError("RIGHTS_DENIED")
    result = session.execute(insert(DatasetRelease).values(
        id=uuid4(), source_id=source.id, snapshot_key=fixture.snapshot, file_name=fixture.basename,
        file_sha256=fixture.digest, source_kind="synthetic",
    ).on_conflict_do_nothing(index_elements=["source_id", "snapshot_key"]).returning(DatasetRelease.id))
    new_id = result.scalar_one_or_none()
    release = registered_release(session, fixture)
    lock_releases(session, release.id)
    _match_release(fixture, release)
    if new_id is not None:
        for operation in sorted(OPERATIONS):
            append_decision(session, fixture, release.id, actor, operation, "allowed")
        write_audit(
            session, action="evidence_register", outcome="success", actor_id=actor,
            resource_id=release.id, request_id=request_id,
        )
    return release.id, new_id is not None


def change_rights(session, fixture_key, actor_name, operation, status, request_id):
    fixture = approved_fixture(fixture_key)
    actor = operator(session, actor_name)
    release = registered_release(session, fixture)
    lock_releases(session, release.id)
    _match_release(fixture, release)
    append_decision(session, fixture, release.id, actor, operation, status)
    write_audit(
        session, action="evidence_rights", outcome="success", actor_id=actor,
        resource_id=release.id, request_id=request_id,
    )
