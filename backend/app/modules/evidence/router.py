"""The authenticated, synthetic-only evidence browsing operations."""
from fastapi import APIRouter, Depends, Request

from app.core.contract import operation_metadata
from app.core.transport import Limit, Offset, UUIDInput, validate_query
from app.modules.access.router import CurrentPrincipal
from app.modules.access.service import require_role
from app.modules.evidence import service
from app.modules.evidence.queries import authorized_snapshot
from app.modules.evidence.schemas import (
    ASTPage, BrowseKind, ClaimPage, GenomePage, Purpose, RawText, RecordDetail, RecordPage, ReleasePage,
    ShortText, SourcePage,
)

router = APIRouter(tags=["evidence"])
PAGE_KEYS = {"limit", "offset"}


def query_guard(path, *keys):
    allowed = {"purpose", *keys}

    def validate(request: Request, principal: CurrentPrincipal):
        require_role(principal, "admin", "researcher")
        validate_query(request, path, allowed)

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


@router.get("/genomes", operation_id="genomes",
            dependencies=[query_guard("/genomes", *PAGE_KEYS, "release_id", "organism_raw", "country_raw")],
            **operation_metadata("/genomes", model=GenomePage))
def genomes(request: Request, release_id: UUIDInput, purpose: Purpose, organism_raw: RawText = None,
            country_raw: RawText = None, limit: Limit = 50, offset: Offset = 0):
    with authorized_snapshot(request.app.state.database, purpose) as (tx, permitted):
        return service.genomes(tx, permitted, release_id, organism_raw, country_raw, limit, offset)


@router.get("/identifiers", operation_id="identifierSearch",
            dependencies=[query_guard("/identifiers", *PAGE_KEYS, "release_id", "namespace", "raw_value")],
            **operation_metadata("/identifiers", model=ClaimPage))
def identifier_search(request: Request, release_id: UUIDInput, purpose: Purpose, namespace: ShortText,
                      raw_value: RawText, limit: Limit = 50, offset: Offset = 0):
    with authorized_snapshot(request.app.state.database, purpose) as (tx, permitted):
        return service.identifier_search(tx, permitted, release_id, namespace, raw_value, limit, offset)
