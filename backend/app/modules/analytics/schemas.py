"""Canonical source-occurrence analytics DTOs."""
from typing import Annotated, Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.modules.evidence.schemas import RawText, ShortText, SourceKind

Count = Annotated[int, Field(ge=0)]


class Overview(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    release_id: UUID
    source_kind: Literal["synthetic", "real"]
    source_row_count: Count
    genome_metadata_row_count: Count
    ast_row_count: Count
    crosswalk_row_count: Count
    flagged_source_row_count: Count
    limitations: list[str]


ASTGroup = Literal["phenotype_raw", "antibiotic_raw", "method_raw"]


class CountGroup(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    raw_value: RawText | None
    count: Count


class Analytics(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    release_ids: list[UUID]
    source_kind: SourceKind
    denominator: Count
    count_unit: Literal["source_rows"]
    group_by: ShortText
    groups: list[CountGroup]
    limitations: list[RawText]
