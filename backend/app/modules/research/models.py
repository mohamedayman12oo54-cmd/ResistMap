"""Physical research cases, membership state, and historical evidence references."""
from datetime import datetime
from uuid import UUID

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, Integer, Text, UniqueConstraint, Uuid, func, text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.models import Base


class ResearchCase(Base):
    __tablename__ = "research_cases"
    __table_args__ = (
        CheckConstraint("char_length(title) BETWEEN 1 AND 200", name="ck_case_title"),
        CheckConstraint("char_length(question) BETWEEN 1 AND 4000", name="ck_case_question"),
        CheckConstraint("purpose = 'engineering_demo'", name="ck_case_purpose"),
        CheckConstraint("status IN ('draft','archived')", name="ck_case_status"),
        CheckConstraint("version > 0", name="ck_case_version"),
        Index("ix_case_owner_updated", "owner_id", text("updated_at DESC"), "id"),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    owner_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.users.id"))
    title: Mapped[str] = mapped_column(Text)
    question: Mapped[str] = mapped_column(Text)
    purpose: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(Text, server_default=text("'draft'"))
    version: Mapped[int] = mapped_column(Integer, server_default=text("1"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class CaseMember(Base):
    __tablename__ = "case_members"
    __table_args__ = (
        CheckConstraint("access_level IN ('viewer','contributor')", name="ck_case_member_access"),
        Index("ix_case_member_user_case", "user_id", "case_id"),
        {"schema": "public"},
    )

    case_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.research_cases.id"), primary_key=True)
    user_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.users.id"), primary_key=True)
    access_level: Mapped[str] = mapped_column(Text)
    added_by: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.users.id"))
    added_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    revoked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class CaseEvidence(Base):
    __tablename__ = "case_evidence"
    __table_args__ = (
        UniqueConstraint("case_id", "id", name="uq_case_evidence_identity"),
        CheckConstraint("(removed_at IS NULL) = (removed_by IS NULL)", name="ck_case_evidence_removal"),
        Index("uq_case_evidence_active", "case_id", "source_record_id",
              unique=True, postgresql_where=text("removed_at IS NULL")),
        Index("ix_case_evidence_source", "source_record_id"),
        Index("ix_case_evidence_order", "case_id", "added_at", "id"),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    case_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.research_cases.id"))
    source_record_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.source_records.id"))
    added_by: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.users.id"))
    added_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    removed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    removed_by: Mapped[UUID | None] = mapped_column(Uuid, ForeignKey("public.users.id"))


RESEARCH_TABLES = (ResearchCase, CaseMember, CaseEvidence)
