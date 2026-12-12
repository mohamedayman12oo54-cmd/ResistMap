from typing import Annotated, Literal
from uuid import UUID

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field


class Health(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: Literal["ok", "unavailable"]


class Capabilities(BaseModel):
    model_config = ConfigDict(extra="forbid")

    data_mode: Literal["synthetic_only"]
    genomic: Literal["unavailable"]
    surveillance: Literal["out_of_scope"]
    ml: Literal["disabled", "unavailable", "available"]
    external_disclosure: Literal["disabled"]
    contract_version: Annotated[str, Field(max_length=30)]


AuditText = Annotated[str, Field(max_length=100)]


class Audit(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, hide_input_in_errors=True)

    id: UUID
    actor_id: UUID | None
    action: AuditText
    resource_type: AuditText
    resource_id: AuditText | None
    outcome: Literal["success", "denied", "failed"]
    request_id: AuditText | None
    created_at: AwareDatetime


class AuditPage(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    items: list[Audit]
    limit: Annotated[int, Field(ge=1, le=100)]
    offset: Annotated[int, Field(ge=0)]
    has_more: bool
