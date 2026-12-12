"""Authenticated, read-only dashboard and distributions."""
from fastapi import APIRouter, Depends, Request

from app.core.contract import operation_metadata
from app.core.transport import UUIDInput, validate_query
from app.modules.access.router import CurrentPrincipal
from app.modules.analytics import service
from app.modules.analytics.schemas import ASTGroup, Analytics, Overview
from app.modules.evidence.schemas import Purpose, RawText

router = APIRouter(tags=["analytics"])
OVERVIEW = "/analytics/overview"


def overview_query(request: Request):
    validate_query(request, OVERVIEW, {"release_id", "purpose"})


@router.get(OVERVIEW, operation_id="analyticsOverview", dependencies=[Depends(overview_query)],
            **operation_metadata(OVERVIEW, model=Overview))
def overview(request: Request, release_id: UUIDInput, purpose: Purpose, principal: CurrentPrincipal):
    state = request.app.state
    return service.overview(state.database, state.access, principal, release_id, purpose)


AST_PATH = "/analytics/ast-distribution"
QUALITY_PATH = "/analytics/quality-distribution"


def ast_query(request: Request):
    validate_query(request, AST_PATH, {"release_id", "purpose", "group_by", "antibiotic_raw"})


def quality_query(request: Request):
    validate_query(request, QUALITY_PATH, {"release_id", "purpose"})


@router.get(AST_PATH, operation_id="astDistribution", dependencies=[Depends(ast_query)],
            **operation_metadata(AST_PATH, model=Analytics))
def ast_distribution(request: Request, release_id: UUIDInput, purpose: Purpose, group_by: ASTGroup,
                     principal: CurrentPrincipal, antibiotic_raw: RawText = None):
    state = request.app.state
    return service.distribution(state.database, state.access, principal, release_id, purpose, group_by, antibiotic_raw)


@router.get(QUALITY_PATH, operation_id="qualityDistribution", dependencies=[Depends(quality_query)],
            **operation_metadata(QUALITY_PATH, model=Analytics))
def quality_distribution(request: Request, release_id: UUIDInput, purpose: Purpose, principal: CurrentPrincipal):
    state = request.app.state
    return service.distribution(state.database, state.access, principal, release_id, purpose, "rule_code")
