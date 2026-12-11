"""Build permitted publication scope before selecting protected evidence."""
from collections import defaultdict
from contextlib import contextmanager

from sqlalchemy import select, text, tuple_

from app.modules.evidence.fixtures import AUDIENCE, EvidenceError, catalog
from app.modules.evidence.models import DataSource, DatasetRelease, ImportRun, UsageDecision
from app.modules.evidence.rights import require_rights


@contextmanager
def authorized_snapshot(database, purpose):
    # The pinned catalog is bounded and verified before checking out a connection.
    approved = {(f.namespace, f.provider, f.snapshot): f for f in catalog()}
    with database.transaction() as tx:
        tx.execute(text("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY"))
        # This first MVCC statement establishes the authorization snapshot and
        # its expiry reference time, including for all correction counterparts.
        _, as_of = tx.execute(text("SELECT pg_current_snapshot(), clock_timestamp()")).one()
        yield tx, permitted_publications(tx, approved, purpose, as_of)


def permitted_publications(tx, approved, purpose, as_of):
    candidates = tx.execute(
        select(DatasetRelease, DataSource.namespace, DataSource.provider_name,
               ImportRun.id, ImportRun.parser_version, ImportRun.row_count)
        .join(DataSource, DataSource.id == DatasetRelease.source_id)
        .join(ImportRun, ImportRun.release_id == DatasetRelease.id)
        .where(
            tuple_(DataSource.namespace, DataSource.provider_name, DatasetRelease.snapshot_key).in_(approved),
            DataSource.provider_uri.is_(None), DatasetRelease.source_uri.is_(None),
            DatasetRelease.source_kind == "synthetic", ImportRun.status == "succeeded",
        )
    ).all()
    if not candidates:
        return {}

    # These endpoints browse original evidence. They do not compute analysis.
    decisions = defaultdict(list)
    for row in tx.scalars(select(UsageDecision).where(
        UsageDecision.release_id.in_([row[0].id for row in candidates]),
        UsageDecision.operation == "view", UsageDecision.purpose == purpose,
        UsageDecision.audience == AUDIENCE,
    )):
        decisions[row.release_id].append(row)

    permitted = {}
    for release, namespace, provider, run_id, parser, row_count in candidates:
        fixture = approved[namespace, provider, release.snapshot_key]
        if (parser, row_count) != (fixture.parser, fixture.expected["source"]):
            continue
        try:
            require_rights(
                tx, fixture, release, "view", purpose=purpose, audience=AUDIENCE,
                decisions=decisions[release.id], as_of=as_of,
            )
        except EvidenceError as error:
            if error.code not in {"RIGHTS_DENIED", "SNAPSHOT_CONFLICT"}:
                raise
            continue
        permitted[release.id] = (run_id, fixture.kind)
    return permitted
