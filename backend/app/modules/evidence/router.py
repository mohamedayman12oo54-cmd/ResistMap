"""The five authenticated, synthetic-only evidence browsing operations."""
import re
from typing import Annotated
from urllib.parse import unquote_to_bytes
from uuid import UUID

from fastapi import APIRouter, Depends, Query, Request
from pydantic import BeforeValidator

from app.core.contract import operation_metadata
from app.core.errors import ApiProblem, ErrorCode
from app.modules.access.router import CurrentPrincipal
from app.modules.access.service import require_role
from app.modules.evidence import service
from app.modules.evidence.queries import authorized_snapshot
from app.modules.evidence.schemas import (
    ASTPage, BrowseKind, Purpose, RawText, RecordDetail, RecordPage, ReleasePage, SourcePage,
)

router = APIRouter(tags=["evidence"])
PAGE_KEYS = {"limit", "offset"}
DECIMAL_INTEGER = re.compile(r"[0-9]+")
UUID_TEXT = re.compile(r"[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}")
BAD_ESCAPE = re.compile(rb"%(?![0-9a-fA-F]{2})")


def _integer(value):
    if not isinstance(value, str) or DECIMAL_INTEGER.fullmatch(value) is None:
        raise ValueError("Expected an unsigned decimal integer")
    return int(value)


def _uuid(value):
    if not isinstance(value, str) or UUID_TEXT.fullmatch(value) is None:
        raise ValueError("Expected a hyphenated UUID")
    return UUID(value)


UUIDInput = Annotated[UUID, BeforeValidator(_uuid)]
Limit = Annotated[int, Query(ge=1, le=100), BeforeValidator(_integer)]
Offset = Annotated[int, Query(ge=0, le=1000000), BeforeValidator(_integer)]


def query_guard(path, *keys):
    allowed = {"purpose", *keys}

    def validate(request: Request, principal: CurrentPrincipal):
        request.state.route_template = "/api/v1" + path
        require_role(principal, "admin", "researcher")
        raw = request.scope["query_string"]
        try:
            decoded = unquote_to_bytes(raw).decode("utf-8")
            if not raw.isascii() or BAD_ESCAPE.search(raw) or "\x00" in decoded:
                raise ValueError("Invalid encoding")
        except ValueError:
            raise ApiProblem(400, ErrorCode.INVALID_REQUEST, "Malformed query") from None
        for key in request.query_params:
            if key not in allowed or len(request.query_params.getlist(key)) != 1:
                raise ApiProblem(422, ErrorCode.VALIDATION_FAILED, "Invalid request fields")

    return Depends(validate)


@router.get("/sources", operation_id="sources", dependencies=[query_guard("/sources", *PAGE_KEYS)],
            **operation_metadata("/sources", model=SourcePage))
def sources(request: Request, purpose: Purpose, limit: Limit = 50, offset: Offset = 0):
    with authorized_snapshot(request.app.state.database, purpose) as (tx, permitted):
        return service.sources(tx, permitted, limit, offset)


@router.get("/releases", operation_id="releases", dependencies=[query_guard("/releases", *PAGE_KEYS)],
            **operation_metadata("/releases", model=ReleasePage))
def releases(request: Request, purpose: Purpose, limit: Limit = 50, offset: Offset = 0):
    with authorized_snapshot(request.app.state.database, purpose) as (tx, permitted):
        return service.releases(tx, permitted, limit, offset)


@router.get("/records", operation_id="records",
            dependencies=[query_guard("/records", *PAGE_KEYS, "release_id", "record_kind")],
            **operation_metadata("/records", model=RecordPage))
def records(request: Request, release_id: UUIDInput, purpose: Purpose, record_kind: BrowseKind = None,
            limit: Limit = 50, offset: Offset = 0):
    with authorized_snapshot(request.app.state.database, purpose) as (tx, permitted):
        return service.records(tx, permitted, release_id, record_kind, limit, offset)


@router.get("/records/{record_id}", operation_id="recordDetail", dependencies=[query_guard("/records/{record_id}")],
            **operation_metadata("/records/{record_id}", model=RecordDetail))
def record_detail(request: Request, record_id: UUIDInput, purpose: Purpose):
    with authorized_snapshot(request.app.state.database, purpose) as (tx, permitted):
        return service.record_detail(tx, permitted, record_id)


@router.get("/ast-observations", operation_id="astObservations",
            dependencies=[query_guard("/ast-observations", *PAGE_KEYS, "release_id", "antibiotic_raw", "phenotype_raw")],
            **operation_metadata("/ast-observations", model=ASTPage))
def ast_observations(request: Request, release_id: UUIDInput, purpose: Purpose, antibiotic_raw: RawText = None,
                     phenotype_raw: RawText = None, limit: Limit = 50, offset: Offset = 0):
    with authorized_snapshot(request.app.state.database, purpose) as (tx, permitted):
        return service.ast_observations(tx, permitted, release_id, antibiotic_raw, phenotype_raw, limit, offset)
