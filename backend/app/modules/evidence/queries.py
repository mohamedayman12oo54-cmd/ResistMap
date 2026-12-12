"""Build permitted publication scope before selecting protected evidence."""
from collections import defaultdict
from contextlib import contextmanager

from sqlalchemy import select, text, tuple_

from app.modules.evidence.fixtures import AUDIENCE, EvidenceError, catalog
from app.modules.evidence.models import (
    DataSource, DatasetRelease, IdentifierClaim, ImportRun, SourceRecord, UsageDecision,
)
from app.modules.evidence.rights import require_rights


def approved_catalog():
    # The pinned catalog is bounded and verified before checking out a connection.
    return {(f.namespace, f.provider, f.snapshot): f for f in catalog()}


@contextmanager
def read_snapshot(database):
    with database.transaction() as tx:
        tx.execute(text("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY"))
        # This first MVCC statement establishes the authorization snapshot and
        # its expiry reference time, including for all correction counterparts.
        _, as_of = tx.execute(text("SELECT pg_current_snapshot(), clock_timestamp()")).one()
        yield tx, as_of


@contextmanager
def authorized_snapshot(database, purpose):
    approved = approved_catalog()
    with read_snapshot(database) as (tx, as_of):
        yield tx, permitted_publications(tx, approved, purpose, as_of)


def permitted_publications(tx, approved, purpose, as_of, *, require_analyze=False, release_ids=None, decision_ids=None):
    operations = ("view", "analyze") if require_analyze else ("view",)
    query = (
        select(DatasetRelease, DataSource.namespace, DataSource.provider_name,
               ImportRun.id, ImportRun.parser_version, ImportRun.row_count)
        .join(DataSource, DataSource.id == DatasetRelease.source_id)
        .join(ImportRun, ImportRun.release_id == DatasetRelease.id)
        .where(
            tuple_(DataSource.namespace, DataSource.provider_name, DatasetRelease.snapshot_key).in_(approved),
            DataSource.provider_uri.is_(None), DatasetRelease.source_uri.is_(None),
            DatasetRelease.source_kind == "synthetic", ImportRun.status == "succeeded",
        )
        .execution_options(populate_existing=True)
    )
    if release_ids is not None:
        query = query.where(DatasetRelease.id.in_(release_ids))
    candidates = tx.execute(query).all()
    if not candidates:
        return {}

    decisions = defaultdict(list)
    for row in tx.scalars(select(UsageDecision).where(
        UsageDecision.release_id.in_([row[0].id for row in candidates]),
        UsageDecision.operation.in_(operations), UsageDecision.purpose == purpose,
        UsageDecision.audience == AUDIENCE,
    )):
        decisions[row.release_id, row.operation].append(row)

    permitted = {}
    for release, namespace, provider, run_id, parser, row_count in candidates:
        fixture = approved[namespace, provider, release.snapshot_key]
        if (parser, row_count) != (fixture.parser, fixture.expected["source"]):
            continue
        try:
            basis = [
                require_rights(
                    tx, fixture, release, operation, purpose=purpose, audience=AUDIENCE,
                    decisions=decisions[release.id, operation], as_of=as_of,
                )
                for operation in operations
            ]
        except EvidenceError as error:
            if error.code not in {"RIGHTS_DENIED", "SNAPSHOT_CONFLICT"}:
                raise
            continue
        permitted[release.id] = (run_id, fixture.kind)
        if decision_ids is not None:
            decision_ids[release.id] = tuple(basis)
    return permitted


def exact_claims(release_id, run_id, namespace, raw_value, *columns):
    return (
        select(*columns).select_from(IdentifierClaim)
        .join(SourceRecord, SourceRecord.id == IdentifierClaim.source_record_id)
        .where(SourceRecord.release_id == release_id, SourceRecord.import_run_id == run_id,
               IdentifierClaim.namespace == namespace,
               IdentifierClaim.raw_value == raw_value)
        .order_by(SourceRecord.row_ordinal, SourceRecord.id, IdentifierClaim.field_name.collate("C"),
                  IdentifierClaim.ordinal, IdentifierClaim.id)
    )
