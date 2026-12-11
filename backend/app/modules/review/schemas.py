"""Canonical review and comparison wire types."""
from typing import Annotated, Literal
from uuid import UUID

from pydantic import AfterValidator, Field, model_validator

from app.core.transport import UUIDInput, unique_items, valid_text
from app.modules.evidence.schemas import AST
from app.modules.ml.schemas import Limitation, Prediction
from app.modules.research.schemas import Page, ResearchDTO, Timestamp

COMPARISON_LIMIT = 100
EVIDENCE_REQUIRED = frozenset({"comparability", "interpretation", "discordance"})
NoteType = Literal["comment", "comparability", "interpretation", "discordance", "non_conclusion"]
Claim = Literal["not_determined", "comparable_claim", "not_comparable_claim"]


class ReviewText(ResearchDTO):
    note_type: NoteType
    body: Annotated[str, Field(min_length=1, max_length=8000), AfterValidator(valid_text)]
    claimed_capacity: Annotated[str, Field(max_length=200), AfterValidator(valid_text)] | None
    comparability: Claim | None
    uncertainty: Annotated[str, Field(max_length=4000), AfterValidator(valid_text)] | None


class NoteCreate(ReviewText):
    supersedes_id: UUIDInput | None
    case_evidence_ids: Annotated[
        list[UUIDInput], Field(max_length=100, json_schema_extra={"uniqueItems": True}), AfterValidator(unique_items),
    ]

    @model_validator(mode="after")
    def require_evidence(self):
        if self.note_type in EVIDENCE_REQUIRED and not self.case_evidence_ids:
            raise ValueError("Evidence required")
        return self


class Note(ReviewText):
    id: UUID
    case_id: UUID
    author_id: UUID
    supersedes_id: UUID | None
    case_evidence_ids: Annotated[list[UUID], Field(max_length=100, json_schema_extra={"uniqueItems": True})]
    created_at: Timestamp


class NotePage(Page):
    items: list[Note]


DisputeReason = Annotated[str, Field(min_length=1, max_length=4000), AfterValidator(valid_text)]


class DisputeCreate(ResearchDTO):
    reason: DisputeReason
    note_ids: Annotated[
        list[UUIDInput], Field(min_length=2, max_length=100, json_schema_extra={"uniqueItems": True}),
        AfterValidator(unique_items),
    ]


class Dispute(ResearchDTO):
    id: UUID
    case_id: UUID
    opened_by: UUID
    status: Literal["open"]
    reason: DisputeReason
    note_ids: Annotated[list[UUID], Field(min_length=2, max_length=100, json_schema_extra={"uniqueItems": True})]
    opened_at: Timestamp


class DisputePage(Page):
    items: list[Dispute]


class Comparison(ResearchDTO):
    case_id: UUID
    case_version: Annotated[int, Field(ge=1)]
    ast: list[AST]
    genomic_status: Literal["unavailable"]
    prediction_status: Literal["disabled", "unavailable", "available"]
    predictions: list[Prediction]
    review_notes: list[Note]
    comparability: Literal["not_determined"] = Field(
        description="Always not_determined in this engineering baseline; human notes may record claims, never automatic scientific comparison.",
    )
    limitations: list[Limitation]
    notes_truncated: bool
    predictions_truncated: bool
