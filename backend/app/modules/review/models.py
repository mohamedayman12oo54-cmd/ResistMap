"""Physical review history and its immutable reference sets."""
from datetime import datetime
from uuid import UUID

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, ForeignKeyConstraint, Index, Text, UniqueConstraint, Uuid, func, text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.models import Base


class ReviewNote(Base):
    __tablename__ = "review_notes"
    __table_args__ = (
        CheckConstraint("note_type IN ('comment','comparability','interpretation','discordance','non_conclusion')",
                        name="ck_review_note_type"),
        CheckConstraint("char_length(body) BETWEEN 1 AND 8000", name="ck_review_body"),
        CheckConstraint("char_length(claimed_capacity) <= 200", name="ck_review_capacity"),
        CheckConstraint("comparability IN ('not_determined','comparable_claim','not_comparable_claim')",
                        name="ck_review_comparability"),
        CheckConstraint("char_length(uncertainty) <= 4000", name="ck_review_uncertainty"),
        UniqueConstraint("case_id", "id", name="uq_review_note_identity"),
        ForeignKeyConstraint(("case_id", "supersedes_id"), ("public.review_notes.case_id", "public.review_notes.id"),
                             name="fk_review_note_predecessor"),
        CheckConstraint("id <> supersedes_id", name="ck_review_no_self"),
        Index("uq_review_note_successor", "supersedes_id", unique=True,
              postgresql_where=text("supersedes_id IS NOT NULL")),
        Index("ix_review_notes_order", "case_id", "created_at", "id"),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    case_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.research_cases.id"))
    author_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.users.id"))
    note_type: Mapped[str] = mapped_column(Text)
    body: Mapped[str] = mapped_column(Text)
    claimed_capacity: Mapped[str | None] = mapped_column(Text)
    comparability: Mapped[str | None] = mapped_column(Text)
    uncertainty: Mapped[str | None] = mapped_column(Text)
    supersedes_id: Mapped[UUID | None] = mapped_column(Uuid)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class ReviewEvidence(Base):
    __tablename__ = "review_evidence"
    __table_args__ = (
        ForeignKeyConstraint(("case_id", "note_id"), ("public.review_notes.case_id", "public.review_notes.id"),
                             name="fk_review_evidence_note"),
        ForeignKeyConstraint(("case_id", "case_evidence_id"), ("public.case_evidence.case_id", "public.case_evidence.id"),
                             name="fk_review_evidence_attachment"),
        Index("ix_review_evidence_attachment", "case_evidence_id", "note_id"),
        {"schema": "public"},
    )

    case_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.research_cases.id"))
    note_id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    case_evidence_id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)


class DisputeRecord(Base):
    __tablename__ = "disputes"
    __table_args__ = (
        CheckConstraint("char_length(reason) BETWEEN 1 AND 4000", name="ck_dispute_reason"),
        CheckConstraint("status = 'open'", name="ck_dispute_open"),
        UniqueConstraint("case_id", "id", name="uq_dispute_identity"),
        Index("ix_disputes_order", "case_id", "opened_at", "id"),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    case_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.research_cases.id"))
    opened_by: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.users.id"))
    reason: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(Text, server_default=text("'open'"))
    opened_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class DisputeNote(Base):
    __tablename__ = "dispute_notes"
    __table_args__ = (
        ForeignKeyConstraint(("case_id", "dispute_id"), ("public.disputes.case_id", "public.disputes.id"),
                             name="fk_dispute_notes_dispute"),
        ForeignKeyConstraint(("case_id", "note_id"), ("public.review_notes.case_id", "public.review_notes.id"),
                             name="fk_dispute_notes_note"),
        Index("ix_dispute_notes_note", "note_id", "dispute_id"),
        {"schema": "public"},
    )

    case_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.research_cases.id"))
    dispute_id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    note_id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)


REVIEW_TABLES = (ReviewNote, ReviewEvidence, DisputeRecord, DisputeNote)
