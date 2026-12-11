"""Append-only internal report snapshots and separate disclosure assessments."""
from datetime import datetime
from uuid import UUID

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, Integer, Text, UniqueConstraint, Uuid, func, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.core.models import Base
from app.modules.output.schemas import REFERENCE_KEYS

_KEYS = "ARRAY[" + ",".join(f"'{name}'" for name in (*REFERENCE_KEYS, "limitations")) + "]"
_ARRAYS = " AND ".join(
    f"""jsonb_typeof(snapshot->'{name}') = 'array'
        AND NOT jsonb_path_exists(snapshot->'{name}', '$[*] ? (@.type() != "string")')"""
    for name in (*REFERENCE_KEYS, "limitations")
)


class ResearchReport(Base):
    __tablename__ = "research_reports"
    __table_args__ = (
        CheckConstraint("case_version > 0", name="ck_report_version"),
        CheckConstraint(f"jsonb_typeof(snapshot) = 'object' AND snapshot ?& {_KEYS} "
                        f"AND snapshot - {_KEYS} = '{{}}'::jsonb AND octet_length(snapshot::text) <= 24576 "
                        f"AND {_ARRAYS}", name="ck_report_snapshot"),
        CheckConstraint("snapshot_sha256 ~ '^[0-9a-f]{64}$'", name="ck_report_digest"),
        CheckConstraint("char_length(schema_version) BETWEEN 1 AND 100", name="ck_report_schema"),
        UniqueConstraint("case_id", "id", name="uq_report_case_identity"),
        Index("ix_reports_case_created", "case_id", text("created_at DESC"), "id"),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    case_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.research_cases.id"))
    created_by: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.users.id"))
    case_version: Mapped[int] = mapped_column(Integer)
    snapshot: Mapped[dict] = mapped_column(JSONB)
    snapshot_sha256: Mapped[str] = mapped_column(Text)
    schema_version: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class DisclosureDecision(Base):
    __tablename__ = "disclosure_decisions"
    __table_args__ = (
        CheckConstraint("char_length(purpose) <= 100", name="ck_disclosure_purpose"),
        CheckConstraint("char_length(audience) <= 100", name="ck_disclosure_audience"),
        CheckConstraint("status IN ('allowed','denied','unknown')", name="ck_disclosure_status"),
        CheckConstraint("""
            CASE WHEN jsonb_typeof(reason_codes) = 'array' THEN
                jsonb_array_length(reason_codes) BETWEEN 1 AND 10 AND NOT jsonb_path_exists(
                    reason_codes, '$[*] ? (@.type() != "string" || !(@ like_regex "^.{1,100}$" flag "s"))'
                ) ELSE false END
        """, name="ck_disclosure_reasons"),
        CheckConstraint("""
            CASE WHEN jsonb_typeof(basis_refs) = 'object'
                AND basis_refs ?& ARRAY['usage_decision_ids','authority_refs']
                AND basis_refs - ARRAY['usage_decision_ids','authority_refs'] = '{}'::jsonb
                AND jsonb_typeof(basis_refs->'usage_decision_ids') = 'array'
                AND jsonb_typeof(basis_refs->'authority_refs') = 'array' THEN
                jsonb_array_length(basis_refs->'usage_decision_ids') <= 256
                AND jsonb_array_length(basis_refs->'authority_refs') <= 128
                AND NOT jsonb_path_exists(basis_refs,
                    '$.usage_decision_ids[*] ? (@.type() != "string" || !(@ like_regex "^[0-9a-f-]{36}$"))'
                )
                AND NOT jsonb_path_exists(basis_refs,
                    '$.authority_refs[*] ? (@.type() != "string" || !(@ like_regex "^.{1,200}$" flag "s"))'
                )
            ELSE false END
        """, name="ck_disclosure_basis"),
        CheckConstraint("char_length(policy_version) BETWEEN 1 AND 100", name="ck_disclosure_policy"),
        Index("ix_disclosures_report_created", "report_id", text("created_at DESC"), "id"),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    report_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.research_reports.id"))
    requested_by: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.users.id"))
    purpose: Mapped[str] = mapped_column(Text)
    audience: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(Text)
    reason_codes: Mapped[list] = mapped_column(JSONB)
    basis_refs: Mapped[dict] = mapped_column(JSONB)
    policy_version: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


OUTPUT_TABLES = (ResearchReport, DisclosureDecision)
