"""Case evidence queries share the same active and published-reference boundaries."""
from sqlalchemy import select, tuple_

from app.modules.evidence.models import SourceRecord
from app.modules.research.models import CaseEvidence, CaseMember


def attachment_sources(case_id, *columns):
    return (
        select(*columns).select_from(CaseEvidence)
        .join(SourceRecord, SourceRecord.id == CaseEvidence.source_record_id)
        .where(CaseEvidence.case_id == case_id)
    )


def active_attachments(case_id, *columns):
    return attachment_sources(case_id, *columns).where(CaseEvidence.removed_at.is_(None))


def publication_scope(permitted):
    references = [(release, run, kind) for release, (run, kind) in permitted.items()]
    return tuple_(SourceRecord.release_id, SourceRecord.import_run_id, SourceRecord.record_kind).in_(references)


def permitted_attachments(case_id, permitted, *columns):
    return active_attachments(case_id, *columns).where(publication_scope(permitted))


def report_attachments(case_id, permitted, *, active=False):
    select_attachments = active_attachments if active else attachment_sources
    return select_attachments(case_id, CaseEvidence.id, CaseEvidence.source_record_id, SourceRecord.release_id).where(
        publication_scope(permitted)
    )


def memberships(case_id):
    return select(
        CaseMember.user_id, CaseMember.access_level, CaseMember.added_at, CaseMember.revoked_at,
    ).where(CaseMember.case_id == case_id)


def active_occurrence(case_id, attachment_id):
    return active_attachments(case_id, SourceRecord.release_id).where(CaseEvidence.id == attachment_id)
