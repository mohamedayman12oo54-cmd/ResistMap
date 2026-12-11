"""Current source rights are checked inside the caller's transaction."""
from datetime import UTC, datetime
from uuid import uuid4

from sqlalchemy import select, text

from app.core.security import USERNAME, normalized_username
from app.modules.access.service import lock_accounts
from app.modules.evidence.fixtures import AUDIENCE, OPERATIONS, PURPOSE, EvidenceError, Fixture
from app.modules.evidence.models import DataSource, DatasetRelease, UsageDecision

ACTOR_LOOKUP = text("SELECT public.rm_evidence_operator(:name)")
RELEASE_LOCK = text("SELECT public.rm_lock_evidence_release(:release)")


def lookup_operator(session, name):
    canonical = normalized_username(name)
    actor = session.scalar(ACTOR_LOOKUP, {"name": canonical}) if USERNAME.fullmatch(canonical) else None
    if actor is None:
        raise EvidenceError("OPERATOR_DENIED")
    return actor


def operator(session, name):
    actor = lookup_operator(session, name)
    lock_accounts(session, actor)
    if lookup_operator(session, name) != actor:
        raise EvidenceError("OPERATOR_DENIED")
    return actor


def registered_release(session, fixture: Fixture):
    release = session.scalar(
        select(DatasetRelease).join(DataSource).where(
            DataSource.namespace == fixture.namespace, DataSource.provider_name == fixture.provider,
            DataSource.provider_uri.is_(None), DatasetRelease.snapshot_key == fixture.snapshot,
        )
    )
    if release is None or release.source_kind != "synthetic" or release.source_uri is not None:
        raise EvidenceError("RIGHTS_DENIED")
    return release


def lock_releases(session, *ids):
    for release in sorted(set(ids)):
        if session.scalar(RELEASE_LOCK, {"release": release}) is not True:
            raise EvidenceError("RIGHTS_DENIED")


def _scope(session, release_id, purpose, operation, audience):
    return session.scalars(select(UsageDecision).where(
        UsageDecision.release_id == release_id, UsageDecision.purpose == purpose,
        UsageDecision.operation == operation, UsageDecision.audience == audience,
    )).all()


def _current(decisions):
    if not decisions:
        return None
    by_id = {row.id: row for row in decisions}
    superseded = {row.supersedes_id for row in decisions if row.supersedes_id is not None}
    heads = [row for row in decisions if row.id not in superseded]
    if len(heads) != 1 or not superseded <= by_id.keys():
        raise EvidenceError("RIGHTS_DENIED")
    head = heads[0]
    seen = set()
    row = head
    while row is not None:
        if row.id in seen:
            raise EvidenceError("RIGHTS_DENIED")
        seen.add(row.id)
        row = by_id.get(row.supersedes_id)
    if len(seen) != len(decisions):
        raise EvidenceError("RIGHTS_DENIED")
    return head


def require_rights(
    session, fixture: Fixture, release, operation, *, purpose=PURPOSE, audience=AUDIENCE,
    decisions=None, as_of=None,
):
    """Check under the release lock or with rows and time from one read snapshot."""
    if (
        purpose != PURPOSE or audience != AUDIENCE or operation not in OPERATIONS
        or release.source_kind != "synthetic" or release.snapshot_key != fixture.snapshot
        or release.file_name != fixture.basename or release.artifact_locator is not None
    ):
        raise EvidenceError("RIGHTS_DENIED")
    current = _current(_scope(session, release.id, purpose, operation, audience) if decisions is None else decisions)
    if as_of is None:
        as_of = datetime.now(UTC)
    if (
        current is None or current.status != "allowed"
        or (current.authority_label, current.basis_ref) != (fixture.authority, fixture.basis)
        or (current.expires_at is not None and current.expires_at <= as_of)
    ):
        raise EvidenceError("RIGHTS_DENIED")
    if release.file_sha256 != fixture.digest:
        raise EvidenceError("SNAPSHOT_CONFLICT")
    return current.id


def append_decision(session, fixture, release_id, actor, operation, status):
    if operation not in OPERATIONS or status not in {"allowed", "denied"}:
        raise EvidenceError("RIGHTS_DENIED")
    lock_releases(session, release_id)
    previous = _current(_scope(session, release_id, PURPOSE, operation, AUDIENCE))
    session.add(UsageDecision(
        id=uuid4(), release_id=release_id, purpose=PURPOSE, operation=operation, audience=AUDIENCE,
        status=status, basis_ref=fixture.basis, authority_label=fixture.authority,
        recorded_by=actor, supersedes_id=previous.id if previous is not None else None,
    ))
