from typing import Annotated, Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.core.transport import UUIDInput
from app.modules.evidence.schemas import SystemTimestamp

Outcome = Literal["not_checked", "no_match_in_scope", "candidates_found", "ambiguous", "unavailable"]
LinkStatus = Literal["suggested", "disputed", "verified", "rejected"]
Reason = Annotated[str, Field(max_length=2000)]
Method = Annotated[str, Field(max_length=100)]


class IdentityDTO(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, hide_input_in_errors=True)


class InvestigationCreate(IdentityDTO):
    anchor_record_id: UUIDInput
    scope_snapshot_ids: list[UUIDInput] = Field(min_length=1, max_length=50, json_schema_extra={"uniqueItems": True})

    @field_validator("scope_snapshot_ids")
    @classmethod
    def unique_scope(cls, values):
        if len(values) != len(set(values)):
            raise ValueError("Duplicate inspected release")
        return values


class LinkBasis(IdentityDTO):
    reason: Reason
    supporting_record_ids: list[UUID]
    contradicting_record_ids: list[UUID]


class Link(IdentityDTO):
    id: UUID
    left_claim_id: UUID
    right_claim_id: UUID
    status: LinkStatus
    supersedes_id: UUID | None
    basis: LinkBasis
    created_at: SystemTimestamp


class Investigation(IdentityDTO):
    id: UUID
    anchor_record_id: UUID
    scope_snapshot_ids: list[UUID]
    method: Method
    method_version: Method
    outcome: Outcome
    reason: Reason | None
    created_at: SystemTimestamp
    links: list[Link]
