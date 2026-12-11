from datetime import UTC, datetime
from typing import Annotated, Literal
from uuid import UUID

from pydantic import AfterValidator, AwareDatetime, BaseModel, ConfigDict, Field

from app.core.transport import UUIDInput


def _valid_text(value):
    if "\x00" in value:
        raise ValueError("Invalid text")
    # JSON permits lone surrogate escapes that PostgreSQL cannot store.
    value.encode("utf-8", errors="strict")
    return value


Timestamp = Annotated[AwareDatetime, AfterValidator(lambda stamp: stamp.astimezone(UTC))]


class ResearchDTO(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, hide_input_in_errors=True)


class CaseCreate(ResearchDTO):
    title: Annotated[str, Field(min_length=1, max_length=200), AfterValidator(_valid_text)]
    question: Annotated[str, Field(min_length=1, max_length=4000), AfterValidator(_valid_text)]
    purpose: Literal["engineering_demo"]


class Case(ResearchDTO):
    id: UUID
    owner_id: UUID
    title: Annotated[str, Field(max_length=200)]
    question: Annotated[str, Field(max_length=4000)]
    purpose: Annotated[str, Field(max_length=100)]
    status: Literal["draft", "archived"]
    version: Annotated[int, Field(ge=1)]
    created_at: Timestamp
    updated_at: Timestamp


class Attach(ResearchDTO):
    source_record_id: UUIDInput


class Attachment(ResearchDTO):
    id: UUID
    case_id: UUID
    source_record_id: UUID
    added_at: Timestamp
    removed_at: Timestamp | None


class Page(ResearchDTO):
    limit: Annotated[int, Field(ge=1, le=100)]
    offset: Annotated[int, Field(ge=0)]
    has_more: bool


class CasePage(Page):
    items: list[Case]


class AttachmentPage(Page):
    items: list[Attachment]
