"""Canonical internal output types and strict reference manifests."""
from typing import Annotated, Literal
from uuid import UUID

from pydantic import AfterValidator, Field, model_validator

from app.core.transport import unique_items, valid_text
from app.modules.research.schemas import Page, ResearchDTO, Timestamp

REFERENCE_KEYS = (
    "attachment_ids", "source_record_ids", "release_ids", "note_ids", "dispute_ids", "identity_link_ids", "correction_ids",
)
REFERENCE_LIMIT = 128
REPORT_SCAN_LIMIT = 128
SNAPSHOT_BYTES = 16384
SCHEMA_VERSION = "1.0.0"
POLICY_VERSION = "1.0.0"

Text100 = Annotated[str, Field(max_length=100), AfterValidator(valid_text)]
ReferenceIDs = Annotated[list[UUID], AfterValidator(lambda values: sorted(unique_items(values)))]
Limitation = Annotated[str, Field(max_length=2000), AfterValidator(valid_text)]


class References(ResearchDTO):
    attachment_ids: ReferenceIDs
    source_record_ids: ReferenceIDs
    release_ids: ReferenceIDs
    note_ids: ReferenceIDs
    dispute_ids: ReferenceIDs
    identity_link_ids: ReferenceIDs
    correction_ids: ReferenceIDs

    @model_validator(mode="after")
    def bounded(self):
        if sum(len(getattr(self, key)) for key in REFERENCE_KEYS) > REFERENCE_LIMIT:
            raise ValueError("Manifest reference budget exceeded")
        return self


class Snapshot(References):
    limitations: Annotated[list[Limitation], AfterValidator(sorted)]


class Report(ResearchDTO):
    id: UUID
    case_id: UUID
    case_version: Annotated[int, Field(ge=1)]
    snapshot_sha256: Annotated[str, Field(max_length=64)]
    schema_version: Text100
    created_at: Timestamp
    snapshot: Snapshot
    stale: bool
    disclosure_status: Literal["not_authorized"]


class ReportPage(Page):
    items: list[Report]


class DisclosureInput(ResearchDTO):
    purpose: Text100
    audience: Text100


class Disclosure(DisclosureInput):
    id: UUID
    report_id: UUID
    status: Literal["allowed", "denied", "unknown"]
    reason_codes: list[Text100]
    policy_version: Text100
    created_at: Timestamp
