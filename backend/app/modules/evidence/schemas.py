"""Canonical explorer DTOs. Raw strings and optional values are preserved."""
from datetime import UTC, datetime
from typing import Annotated, Literal
from uuid import UUID

from pydantic import AfterValidator, BaseModel, ConfigDict, Field

Purpose = Literal["engineering_demo"]
BrowseKind = Literal["genome", "ast", "crosswalk"]
SourceKind = Literal["synthetic", "real"]
ShortText = Annotated[str, Field(max_length=100)]
RawText = Annotated[str, Field(max_length=2000)]
Ordinal = Annotated[int, Field(ge=1)]
PageLimit = Annotated[int, Field(ge=1, le=100)]
DecimalString = Annotated[str, Field(pattern=r"^-?[0-9]+(\.[0-9]+)?$")]


def _utc(value: datetime) -> datetime:
    if value.utcoffset() is None:
        raise ValueError("Expected a system timestamp with timezone")
    return value.astimezone(UTC)


SystemTimestamp = Annotated[datetime, AfterValidator(_utc)]


class EvidenceDTO(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, hide_input_in_errors=True)


class Source(EvidenceDTO):
    id: UUID
    namespace: ShortText
    provider_name: Annotated[str, Field(max_length=300)]


class Release(EvidenceDTO):
    id: UUID
    source_id: UUID
    snapshot_key: Annotated[str, Field(max_length=200)]
    provider_release: Annotated[str, Field(max_length=1000)] | None
    source_uri: Annotated[str, Field(max_length=2048)] | None
    source_kind: SourceKind
    file_sha256: Annotated[str, Field(pattern="^[0-9a-f]{64}$")]
    retrieved_at: SystemTimestamp | None


class Record(EvidenceDTO):
    id: UUID
    release_id: UUID
    row_ordinal: Ordinal
    record_kind: Literal["genome", "ast", "crosswalk", "genomic"]
    row_sha256: Annotated[str, Field(max_length=64)]
    source_kind: SourceKind


class Claim(EvidenceDTO):
    id: UUID
    source_record_id: UUID
    field_name: Annotated[str, Field(max_length=200)]
    namespace: ShortText
    raw_value: RawText
    ordinal: Ordinal


class Flag(EvidenceDTO):
    id: UUID
    rule_code: ShortText
    rule_version: ShortText
    severity: Annotated[str, Field(max_length=50)]
    detected_at: SystemTimestamp
    summary: RawText


class Genome(EvidenceDTO):
    record: Record
    organism_raw: RawText | None
    strain_raw: RawText | None
    country_raw: RawText | None
    collection_date_raw: RawText | None
    submission_date_raw: RawText | None
    assembly_raw: RawText | None
    projection_version: ShortText


class AST(EvidenceDTO):
    record: Record
    antibiotic_raw: RawText | None
    phenotype_raw: RawText | None
    measurement_raw: RawText | None
    sign_raw: RawText | None
    unit_raw: RawText | None
    method_raw: RawText | None
    standard_raw: RawText | None
    standard_year_raw: RawText | None
    test_date_raw: RawText | None
    parse_status: Literal["scalar", "censored", "compound", "ambiguous", "missing", "unparsed"]
    parsed_comparator: Literal["=", "<", "<=", ">", ">="] | None
    parsed_value: DecimalString | None
    projection_version: ShortText


class Correction(EvidenceDTO):
    id: UUID
    old_record_id: UUID
    new_record_id: UUID
    status: Literal["candidate", "provider_attested"]
    reason: Annotated[str, Field(max_length=4000)]
    recorded_at: SystemTimestamp


class RecordDetail(EvidenceDTO):
    record: Record
    release: Release
    identifiers: list[Claim]
    quality_flags: list[Flag]
    genome: Genome | None
    ast: AST | None
    corrections: list[Correction]


class Page(EvidenceDTO):
    limit: PageLimit
    offset: Annotated[int, Field(ge=0)]
    has_more: bool


class SourcePage(Page):
    items: list[Source]


class ReleasePage(Page):
    items: list[Release]


class RecordPage(Page):
    items: list[Record]


class ASTPage(Page):
    items: list[AST]


class GenomePage(Page):
    items: list[Genome]


class ClaimPage(Page):
    items: list[Claim]
