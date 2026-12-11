"""Bounded comparison and case-scoped review endpoints."""
from typing import Annotated

from fastapi import APIRouter, Depends, Query, Request, Response
from pydantic import AfterValidator

from app.core.contract import operation_metadata
from app.core.transport import Limit, Offset, UUIDInput, expected_version, unique_items, validate_query
from app.modules.access.router import CurrentPrincipal, write_guard
from app.modules.research.router import PAGE_KEYS, strict_query
from app.modules.review import service
from app.modules.review.schemas import Comparison, Dispute, DisputeCreate, DisputePage, Note, NoteCreate, NotePage

router = APIRouter(tags=["review"])
COMPARISON = "/cases/{case_id}/comparison"
NOTES = "/cases/{case_id}/notes"
DISPUTES = "/cases/{case_id}/disputes"
SELECTION_KEY = {"attachment_id"}
Selection = Annotated[
    list[UUIDInput], Query(min_length=1, max_length=20, json_schema_extra={"uniqueItems": True}),
    AfterValidator(unique_items),
]


def comparison_query(request: Request):
    validate_query(request, COMPARISON, SELECTION_KEY, repeatable=SELECTION_KEY)


@router.get(COMPARISON, operation_id="comparison", dependencies=[Depends(comparison_query)],
            **operation_metadata(COMPARISON, model=Comparison))
def comparison(case_id: UUIDInput, attachment_id: Selection, request: Request, principal: CurrentPrincipal):
    state = request.app.state
    return service.comparison(
        state.database, state.access, principal, case_id, attachment_id, state.read_comparison_predictions,
    )


@router.get(NOTES, operation_id="notes", dependencies=[strict_query(NOTES, PAGE_KEYS)],
            **operation_metadata(NOTES, model=NotePage))
def notes(case_id: UUIDInput, request: Request, principal: CurrentPrincipal,
          limit: Limit = 50, offset: Offset = 0):
    state = request.app.state
    return service.list_notes(state.database, state.access, principal, case_id, limit, offset)


@router.post(NOTES, operation_id="createNote", status_code=201, dependencies=[strict_query(NOTES)],
             **operation_metadata(NOTES, "post", model=Note))
def create_note(case_id: UUIDInput, payload: NoteCreate, request: Request, response: Response):
    state = request.app.state
    with write_guard(request, "review_note_create") as principal:
        note, version = service.create_note(
            state.database, state.access, principal, case_id, payload, expected_version(request),
            request.state.request_id,
        )
    response.headers["ETag"] = f'"{version}"'
    return note


@router.get(DISPUTES, operation_id="disputes", dependencies=[strict_query(DISPUTES, PAGE_KEYS)],
            **operation_metadata(DISPUTES, model=DisputePage))
def disputes(case_id: UUIDInput, request: Request, principal: CurrentPrincipal,
             limit: Limit = 50, offset: Offset = 0):
    state = request.app.state
    return service.list_disputes(state.database, state.access, principal, case_id, limit, offset)


@router.post(DISPUTES, operation_id="createDispute", status_code=201, dependencies=[strict_query(DISPUTES)],
             **operation_metadata(DISPUTES, "post", model=Dispute))
def create_dispute(case_id: UUIDInput, payload: DisputeCreate, request: Request, response: Response):
    state = request.app.state
    with write_guard(request, "dispute_create") as principal:
        dispute, version = service.create_dispute(
            state.database, state.access, principal, case_id, payload, expected_version(request),
            request.state.request_id,
        )
    response.headers["ETag"] = f'"{version}"'
    return dispute
