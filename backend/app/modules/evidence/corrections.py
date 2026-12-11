"""Candidate-only correction history; no evidence replacement."""
from uuid import uuid4

from sqlalchemy import select

from app.modules.evidence.fixtures import EvidenceError, catalog
from app.modules.evidence.importer import audit
from app.modules.evidence.models import DataSource, DatasetRelease, ImportRun, SourceCorrection, SourceRecord
from app.modules.evidence.rights import lock_releases, operator, require_rights

CANDIDATE_REASON = "Project-authored synthetic correction candidate"


def register_correction(session, actor_name, old_id, new_id, request_id):
    actor = operator(session, actor_name)
    if old_id == new_id:
        raise EvidenceError("CORRECTION_DENIED")
    rows = session.execute(
        select(SourceRecord.id, SourceRecord.record_kind, DatasetRelease, DataSource.namespace, DataSource.provider_name)
        .join(DatasetRelease, SourceRecord.release_id == DatasetRelease.id)
        .join(DataSource).join(ImportRun, SourceRecord.import_run_id == ImportRun.id)
        .where(SourceRecord.id.in_((old_id, new_id)), ImportRun.status == "succeeded", DataSource.provider_uri.is_(None))
    ).all()
    if len(rows) != 2 or rows[0].record_kind != rows[1].record_kind:
        raise EvidenceError("CORRECTION_DENIED")
    lock_releases(session, *(entry[2].id for entry in rows))
    for _, _, release, namespace, provider in rows:
        fixture = next(
            (item for item in catalog()
             if (item.namespace, item.snapshot, item.provider) == (namespace, release.snapshot_key, provider)), None,
        )
        if fixture is None or release.source_uri is not None:
            raise EvidenceError("CORRECTION_DENIED")
        require_rights(session, fixture, release, "view")
    correction_id = uuid4()
    session.add(SourceCorrection(
        id=correction_id, old_record_id=old_id, new_record_id=new_id, status="candidate",
        reason=CANDIDATE_REASON, recorded_by=actor,
    ))
    session.flush()
    audit(session, action="evidence_correction", outcome="success", actor=actor, release=None, request=request_id)
    return correction_id
