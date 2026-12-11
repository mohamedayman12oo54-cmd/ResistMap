"""Physical evidence and immutable provenance records owned by evidence."""
from datetime import datetime
from decimal import Decimal
from uuid import UUID

from sqlalchemy import (
    BigInteger, CheckConstraint, DateTime, ForeignKey, ForeignKeyConstraint,
    Index, Integer, Numeric, Text, UniqueConstraint, Uuid, func, text,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.core.models import Base

SCHEMA = {"schema": "public"}


class DataSource(Base):
    __tablename__ = "data_sources"
    __table_args__ = SCHEMA

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    namespace: Mapped[str] = mapped_column(Text, unique=True)
    provider_name: Mapped[str] = mapped_column(Text)
    provider_uri: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class DatasetRelease(Base):
    __tablename__ = "dataset_releases"
    __table_args__ = (
        UniqueConstraint("source_id", "snapshot_key", name="uq_release_snapshot"),
        CheckConstraint("file_sha256 ~ '^[a-f0-9]{64}$'", name="ck_release_digest"),
        CheckConstraint("source_kind IN ('synthetic', 'real')", name="ck_release_kind"),
        Index("ix_release_source_digest", "source_id", "file_sha256"),
        SCHEMA,
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    source_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.data_sources.id"))
    snapshot_key: Mapped[str] = mapped_column(Text)
    provider_release: Mapped[str | None] = mapped_column(Text)
    source_uri: Mapped[str | None] = mapped_column(Text)
    file_name: Mapped[str] = mapped_column(Text)
    file_sha256: Mapped[str] = mapped_column(Text)
    source_kind: Mapped[str] = mapped_column(Text)
    retrieved_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    registered_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    artifact_locator: Mapped[str | None] = mapped_column(Text)


class UsageDecision(Base):
    __tablename__ = "usage_decisions"
    __table_args__ = (
        CheckConstraint("operation IN ('import','view','analyze','infer','retain','export')", name="ck_usage_operation"),
        CheckConstraint("status IN ('allowed','denied','unknown')", name="ck_usage_status"),
        CheckConstraint(
            "status <> 'allowed' OR (nullif(btrim(basis_ref), '') IS NOT NULL "
            "AND nullif(btrim(authority_label), '') IS NOT NULL)", name="ck_usage_authority",
        ),
        Index("ix_usage_scope_time", "release_id", "purpose", "operation", "audience", text("recorded_at DESC")),
        Index("uq_usage_supersedes", "supersedes_id", unique=True, postgresql_where=text("supersedes_id IS NOT NULL")),
        SCHEMA,
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    release_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.dataset_releases.id"))
    purpose: Mapped[str] = mapped_column(Text)
    operation: Mapped[str] = mapped_column(Text)
    audience: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(Text)
    basis_ref: Mapped[str | None] = mapped_column(Text)
    authority_label: Mapped[str | None] = mapped_column(Text)
    recorded_by: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.users.id"))
    recorded_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    supersedes_id: Mapped[UUID | None] = mapped_column(Uuid, ForeignKey("public.usage_decisions.id"))


class ImportRun(Base):
    __tablename__ = "import_runs"
    __table_args__ = (
        UniqueConstraint("id", "release_id", name="uq_import_id_release"),
        CheckConstraint(
            "(status='started' AND finished_at IS NULL AND row_count IS NULL AND error_code IS NULL) OR "
            "(status='succeeded' AND finished_at IS NOT NULL AND finished_at >= started_at AND "
            "row_count IS NOT NULL AND row_count >= 0 AND error_code IS NULL) OR "
            "(status='failed' AND finished_at IS NOT NULL AND finished_at >= started_at AND row_count IS NULL "
            "AND error_code IS NOT NULL AND error_code IN ('ABANDONED','ARTIFACT_INVALID','SNAPSHOT_CONFLICT',"
            "'RIGHTS_DENIED','PUBLICATION_FAILED'))", name="ck_import_state",
        ),
        Index("uq_import_success", "release_id", unique=True, postgresql_where=text("status = 'succeeded'")),
        Index("ix_import_release_started", "release_id", text("started_at DESC")),
        SCHEMA,
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    release_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.dataset_releases.id"))
    actor_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.users.id"))
    parser_version: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(Text)
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    row_count: Mapped[int | None] = mapped_column(BigInteger)
    error_code: Mapped[str | None] = mapped_column(Text)


class SourceRecord(Base):
    __tablename__ = "source_records"
    __table_args__ = (
        ForeignKeyConstraint(
            ["import_run_id", "release_id"], ["public.import_runs.id", "public.import_runs.release_id"],
            name="fk_record_import_release",
        ),
        UniqueConstraint("release_id", "row_ordinal", name="uq_record_release_ordinal"),
        CheckConstraint("row_ordinal > 0", name="ck_record_ordinal"),
        CheckConstraint("record_kind IN ('genome_metadata','ast','crosswalk')", name="ck_record_kind"),
        CheckConstraint("row_sha256 ~ '^[a-f0-9]{64}$'", name="ck_record_digest"),
        CheckConstraint(
            """jsonb_typeof(raw_fields) = 'object' AND NOT
            jsonb_path_exists(raw_fields, '$.* ? (@.type() != "string" && @.type() != "null")')""",
            name="ck_record_raw_text",
        ),
        Index("ix_record_release_kind_ordinal", "release_id", "record_kind", "row_ordinal"),
        Index("ix_record_release_digest", "release_id", "row_sha256"),
        SCHEMA,
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    release_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.dataset_releases.id"))
    import_run_id: Mapped[UUID] = mapped_column(Uuid)
    row_ordinal: Mapped[int] = mapped_column(BigInteger)
    record_kind: Mapped[str] = mapped_column(Text)
    raw_fields: Mapped[dict[str, str | None]] = mapped_column(JSONB)
    row_sha256: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class IdentifierClaim(Base):
    __tablename__ = "identifier_claims"
    __table_args__ = (
        UniqueConstraint("source_record_id", "field_name", "ordinal", name="uq_claim_occurrence"),
        CheckConstraint("ordinal > 0 AND raw_value <> ''", name="ck_claim_occurrence"),
        Index("ix_claim_namespace_exact", "namespace", "raw_value", "source_record_id"),
        Index("ix_claim_record", "source_record_id"),
        SCHEMA,
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    source_record_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.source_records.id"))
    field_name: Mapped[str] = mapped_column(Text)
    namespace: Mapped[str] = mapped_column(Text)
    raw_value: Mapped[str] = mapped_column(Text(collation="C"))
    ordinal: Mapped[int] = mapped_column(Integer, server_default=text("1"))


class GenomeMetadata(Base):
    __tablename__ = "genome_metadata"
    __table_args__ = (
        Index("ix_genome_organism", "organism_raw", "source_record_id"),
        Index("ix_genome_country", "country_raw", "source_record_id"),
        SCHEMA,
    )

    source_record_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.source_records.id"), primary_key=True)
    organism_raw: Mapped[str | None] = mapped_column(Text)
    strain_raw: Mapped[str | None] = mapped_column(Text)
    country_raw: Mapped[str | None] = mapped_column(Text)
    collection_date_raw: Mapped[str | None] = mapped_column(Text)
    submission_date_raw: Mapped[str | None] = mapped_column(Text)
    assembly_raw: Mapped[str | None] = mapped_column(Text)
    projection_version: Mapped[str] = mapped_column(Text)


class ASTObservation(Base):
    __tablename__ = "ast_observations"
    __table_args__ = (
        CheckConstraint(
            "((parse_status='scalar' AND parsed_comparator='=') OR "
            "(parse_status='censored' AND parsed_comparator IN ('<','<=','>','>='))) "
            "AND parsed_comparator IS NOT NULL AND parsed_value IS NOT NULL AND parsed_value >= 0 "
            "AND parsed_value < 'Infinity'::numeric OR "
            "(parse_status IN ('missing','compound','ambiguous','unparsed') AND "
            "parsed_comparator IS NULL AND parsed_value IS NULL)", name="ck_ast_parse",
        ),
        Index("ix_ast_antibiotic", "antibiotic_raw", "source_record_id"),
        Index("ix_ast_antibiotic_phenotype", "antibiotic_raw", "phenotype_raw", "source_record_id"),
        SCHEMA,
    )

    source_record_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.source_records.id"), primary_key=True)
    antibiotic_raw: Mapped[str | None] = mapped_column(Text)
    phenotype_raw: Mapped[str | None] = mapped_column(Text)
    measurement_raw: Mapped[str | None] = mapped_column(Text)
    sign_raw: Mapped[str | None] = mapped_column(Text)
    unit_raw: Mapped[str | None] = mapped_column(Text)
    method_raw: Mapped[str | None] = mapped_column(Text)
    standard_raw: Mapped[str | None] = mapped_column(Text)
    standard_year_raw: Mapped[str | None] = mapped_column(Text)
    test_date_raw: Mapped[str | None] = mapped_column(Text)
    parse_status: Mapped[str] = mapped_column(Text)
    parsed_comparator: Mapped[str | None] = mapped_column(Text)
    parsed_value: Mapped[Decimal | None] = mapped_column(Numeric)
    projection_version: Mapped[str] = mapped_column(Text)


class DataQualityFlag(Base):
    __tablename__ = "data_quality_flags"
    __table_args__ = (
        UniqueConstraint("source_record_id", "rule_code", "rule_version", name="uq_flag_rule"),
        CheckConstraint("jsonb_typeof(details) = 'object' AND pg_column_size(details) <= 1024", name="ck_flag_details"),
        Index("ix_flag_rule_record", "rule_code", "source_record_id"),
        SCHEMA,
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    source_record_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.source_records.id"))
    rule_code: Mapped[str] = mapped_column(Text)
    rule_version: Mapped[str] = mapped_column(Text)
    severity: Mapped[str] = mapped_column(Text)
    details: Mapped[dict] = mapped_column(JSONB)
    detected_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class SourceCorrection(Base):
    __tablename__ = "source_corrections"
    __table_args__ = (
        UniqueConstraint("old_record_id", "new_record_id", name="uq_correction_pair"),
        CheckConstraint("old_record_id <> new_record_id", name="ck_correction_distinct"),
        CheckConstraint("status = 'candidate' AND authority_ref IS NULL", name="ck_correction_candidate"),
        Index("ix_correction_old", "old_record_id"),
        Index("ix_correction_new", "new_record_id"),
        SCHEMA,
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    old_record_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.source_records.id"))
    new_record_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.source_records.id"))
    status: Mapped[str] = mapped_column(Text)
    authority_ref: Mapped[str | None] = mapped_column(Text)
    reason: Mapped[str] = mapped_column(Text)
    recorded_by: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.users.id"))
    recorded_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


EVIDENCE_TABLES = (
    DataSource, DatasetRelease, UsageDecision, ImportRun, SourceRecord, IdentifierClaim,
    GenomeMetadata, ASTObservation, DataQualityFlag, SourceCorrection,
)
