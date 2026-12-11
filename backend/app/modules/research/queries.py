"""Case evidence queries share the same active and published-reference boundaries."""
from sqlalchemy import select, tuple_

from app.modules.evidence.models import SourceRecord
from app.modules.research.models import CaseEvidence


def active_attachments(case_id, *columns):
    return (
        select(*columns).select_from(CaseEvidence)
        .join(SourceRecord, SourceRecord.id == CaseEvidence.source_record_id)
        .where(CaseEvidence.case_id == case_id, CaseEvidence.removed_at.is_(None))
    )


def permitted_attachments(case_id, permitted, *columns):
    references = [(release, run, kind) for release, (run, kind) in permitted.items()]
    return active_attachments(case_id, *columns).where(
        tuple_(SourceRecord.release_id, SourceRecord.import_run_id, SourceRecord.record_kind).in_(references)
    )
