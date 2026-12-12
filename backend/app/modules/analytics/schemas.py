"""Canonical source-occurrence overview DTO."""
from typing import Annotated, Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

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
