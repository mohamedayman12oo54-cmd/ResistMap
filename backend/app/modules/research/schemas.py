from datetime import UTC
from typing import Annotated, Literal
from uuid import UUID

from pydantic import AfterValidator, AwareDatetime, BaseModel, ConfigDict, Field, model_validator

from app.core.transport import UUIDInput, valid_text


Timestamp = Annotated[AwareDatetime, AfterValidator(lambda stamp: stamp.astimezone(UTC))]
Title = Annotated[str, Field(min_length=1, max_length=200), AfterValidator(valid_text)]
Question = Annotated[str, Field(min_length=1, max_length=4000), AfterValidator(valid_text)]


class ResearchDTO(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, hide_input_in_errors=True)


class CaseCreate(ResearchDTO):
    title: Title
    question: Question
    purpose: Literal["engineering_demo"]


def _omitted():
    # Defaults are internal and excluded from the update. Supplied values still
    # validate against their non-null field type.
    return None


class CasePatch(ResearchDTO):
    model_config = ConfigDict(json_schema_extra={"minProperties": 1, "required": []})

    title: Title = Field(default_factory=_omitted)
    question: Question = Field(default_factory=_omitted)
    status: Literal["archived"] = Field(default_factory=_omitted)

    @model_validator(mode="after")
    def require_change(self):
        if not self.model_fields_set:
            raise ValueError("Expected at least one case field")
        return self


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


class Eligibility(ResearchDTO):
    status: Literal["eligible_for_demo", "blocked", "unknown"]
    reason_codes: list[Annotated[str, Field(max_length=100)]]
    case_version: Annotated[int, Field(ge=1)]
    scientific_approval: Literal["not_established"]


class MemberInput(ResearchDTO):
    access_level: Literal["viewer", "contributor"]


class Member(MemberInput):
    user_id: UUID
    added_at: Timestamp
    revoked_at: Timestamp | None


class MemberPage(Page):
    items: list[Member]
