"""Authorize note dependency graphs before reading protected note text."""
from collections import defaultdict

from sqlalchemy import or_, select
from sqlalchemy.orm import aliased

from app.modules.evidence.models import SourceRecord
from app.modules.research.models import CaseEvidence
from app.modules.research.policies import unavailable
from app.modules.research.queries import active_attachments, attachment_sources, publication_scope
from app.modules.review.models import DisputeNote, DisputeRecord, ReviewEvidence, ReviewNote
from app.modules.review.schemas import Note, Dispute

SOURCE_SCOPE = (SourceRecord.release_id, SourceRecord.import_run_id, SourceRecord.record_kind)


def _review_attachments(case_id, *columns):
    return attachment_sources(case_id, *columns).join(ReviewEvidence, CaseEvidence.id == ReviewEvidence.case_evidence_id)


def active_scope(tx, case_id, ids):
    rows = tx.execute(
        active_attachments(case_id, CaseEvidence.id, CaseEvidence.source_record_id, *SOURCE_SCOPE)
        .where(CaseEvidence.id.in_(ids))
    ).all() if ids else []
    if len(rows) != len(ids):
        raise unavailable()
    return {row.id: row for row in rows}


def revision_dependencies(tx, case_id, predecessor):
    if predecessor is None:
        return []
    return note_dependencies(tx, case_id, (predecessor,))


def note_dependencies(tx, case_id, note_ids):
    """Resolve all selected notes and their ancestor publication metadata without reading note text."""
    selected = select(ReviewNote.id).where(ReviewNote.case_id == case_id, ReviewNote.id.in_(note_ids))
    if len(tx.scalars(selected).all()) != len(note_ids):
        raise unavailable()
    anchor = selected.add_columns(ReviewNote.supersedes_id).cte("ancestors", recursive=True)
    ancestor = aliased(ReviewNote)
    chain = anchor.union(
        select(ancestor.id, ancestor.supersedes_id).join(anchor, ancestor.id == anchor.c.supersedes_id)
        .where(ancestor.case_id == case_id)
    )
    rows = tx.execute(
        _review_attachments(case_id, *SOURCE_SCOPE)
        .where(ReviewEvidence.note_id.in_(select(chain.c.id))).distinct()
    )
    return rows.all()


def _hidden_notes(case_id, permitted, selected):
    disallowed = ~publication_scope(permitted)
    if selected is not None:
        disallowed = or_(disallowed, CaseEvidence.id.not_in(selected))
    hidden = _review_attachments(case_id, ReviewEvidence.note_id.label("id")).where(
        disallowed,
    ).cte("hidden_review_notes", recursive=True)
    dependent = aliased(ReviewNote)
    return hidden.union(
        select(dependent.id).join(hidden, dependent.supersedes_id == hidden.c.id)
        .where(dependent.case_id == case_id)
    )


def visible_notes(tx, case_id, permitted, limit, offset=0, *, selected=None):
    statement = authorized_note_metadata(case_id, permitted, selected=selected).with_only_columns(
        *ReviewNote.__table__.columns
    )
    if selected is not None:
        statement = statement.where(select(ReviewEvidence.note_id).where(
            ReviewEvidence.case_id == case_id, ReviewEvidence.note_id == ReviewNote.id,
        ).exists())
    rows = tx.execute(
        statement.order_by(ReviewNote.created_at, ReviewNote.id).offset(offset).limit(limit + 1)
    ).mappings().all()
    rows_for_dto = rows[:limit]
    references = defaultdict(list)
    if rows_for_dto:
        rows_of_refs = tx.execute(
            select(ReviewEvidence.note_id, ReviewEvidence.case_evidence_id).where(
                ReviewEvidence.case_id == case_id, ReviewEvidence.note_id.in_([row["id"] for row in rows_for_dto]),
            ).order_by(ReviewEvidence.note_id, ReviewEvidence.case_evidence_id)
        )
        for note_id, evidence_id in rows_of_refs:
            references[note_id].append(evidence_id)
    return [Note(**row, case_evidence_ids=references[row["id"]]) for row in rows_for_dto], len(rows) > limit


def authorized_note_metadata(case_id, permitted, *, selected=None):
    hidden = _hidden_notes(case_id, permitted, selected)
    return select(ReviewNote.id, ReviewNote.supersedes_id).where(
        ReviewNote.case_id == case_id,
        ~select(hidden.c.id).where(hidden.c.id == ReviewNote.id).exists(),
    )


def note_reference_metadata(case_id, note_ids):
    return select(ReviewEvidence.note_id, ReviewEvidence.case_evidence_id).where(
        ReviewEvidence.case_id == case_id, ReviewEvidence.note_id.in_(note_ids),
    )


def dispute_reference_metadata(case_id, dispute_ids):
    return select(DisputeNote.dispute_id, DisputeNote.note_id).where(
        DisputeNote.case_id == case_id, DisputeNote.dispute_id.in_(dispute_ids),
    )


def authorized_disputes(case_id, permitted):
    """Build the open-dispute scope in an already authorized case snapshot."""
    hidden = _hidden_notes(case_id, permitted, None)
    blocked = select(DisputeNote.note_id).join(hidden, hidden.c.id == DisputeNote.note_id).where(
        DisputeNote.case_id == case_id, DisputeNote.dispute_id == DisputeRecord.id,
    )
    return select(*DisputeRecord.__table__.columns).where(
        DisputeRecord.case_id == case_id, DisputeRecord.status == "open", ~blocked.exists(),
    )


def visible_disputes(tx, case_id, permitted, limit, offset):
    rows = tx.execute(
        authorized_disputes(case_id, permitted)
        .order_by(DisputeRecord.opened_at, DisputeRecord.id).offset(offset).limit(limit + 1)
    ).mappings().all()
    page = rows[:limit]
    references = defaultdict(list)
    if page:
        links = tx.execute(
            select(DisputeNote.dispute_id, DisputeNote.note_id).where(
                DisputeNote.case_id == case_id, DisputeNote.dispute_id.in_([row["id"] for row in page]),
            ).order_by(DisputeNote.dispute_id, DisputeNote.note_id)
        )
        for dispute_id, note_id in links:
            references[dispute_id].append(note_id)
    return [Dispute(**row, note_ids=references[row["id"]]) for row in page], len(rows) > limit
