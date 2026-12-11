"""Persistent diagnostic snapshots and append-only candidate assessments."""
from datetime import datetime
from uuid import UUID

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, Text, Uuid, func, text
from sqlalchemy.dialects.postgresql import ARRAY, JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.core.models import Base


class IdentityInvestigation(Base):
    __tablename__ = "identity_investigations"
    __table_args__ = (
        CheckConstraint("cardinality(scope_snapshot_ids) BETWEEN 1 AND 50", name="ck_identity_scope_size"),
        CheckConstraint("char_length(method) BETWEEN 1 AND 100 AND char_length(method_version) BETWEEN 1 AND 100",
                        name="ck_identity_method"),
        CheckConstraint("outcome IN ('not_checked','no_match_in_scope','candidates_found','ambiguous','unavailable')",
                        name="ck_identity_outcome"),
        CheckConstraint("char_length(reason) <= 2000", name="ck_identity_reason"),
        Index("ix_identity_anchor_created", "anchor_record_id", text("created_at DESC")),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    anchor_record_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.source_records.id"))
    method: Mapped[str] = mapped_column(Text)
    method_version: Mapped[str] = mapped_column(Text)
    scope_snapshot_ids: Mapped[list[UUID]] = mapped_column(ARRAY(Uuid))
    outcome: Mapped[str] = mapped_column(Text)
    reason: Mapped[str | None] = mapped_column(Text)
    created_by: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.users.id"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class IdentityLink(Base):
    __tablename__ = "identity_links"
    __table_args__ = (
        CheckConstraint("left_claim_id <> right_claim_id", name="ck_identity_distinct_claims"),
        CheckConstraint("supersedes_id IS DISTINCT FROM id", name="ck_identity_distinct_predecessor"),
        CheckConstraint("status IN ('suggested','disputed','verified','rejected')", name="ck_identity_link_vocabulary"),
        CheckConstraint("status IN ('suggested','disputed') AND authority_ref IS NULL", name="ck_identity_authority_gate"),
        Index("ix_identity_link_investigation", "investigation_id", "created_at", "id"),
        Index("ix_identity_link_left", "left_claim_id"),
        Index("ix_identity_link_right", "right_claim_id"),
        Index("uq_identity_link_supersedes", "supersedes_id", unique=True,
              postgresql_where=text("supersedes_id IS NOT NULL")),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    investigation_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.identity_investigations.id"))
    left_claim_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.identifier_claims.id"))
    right_claim_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.identifier_claims.id"))
    status: Mapped[str] = mapped_column(Text, server_default=text("'suggested'"))
    basis: Mapped[dict] = mapped_column(JSONB)
    assessor_id: Mapped[UUID | None] = mapped_column(Uuid, ForeignKey("public.users.id"))
    authority_ref: Mapped[str | None] = mapped_column(Text)
    supersedes_id: Mapped[UUID | None] = mapped_column(Uuid, ForeignKey("public.identity_links.id"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


IDENTITY_TABLES = (IdentityInvestigation, IdentityLink)
