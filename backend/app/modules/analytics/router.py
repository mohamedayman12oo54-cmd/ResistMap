"""Authenticated, read-only dashboard overview."""
from fastapi import APIRouter, Depends, Request

from app.core.contract import operation_metadata
from app.core.transport import UUIDInput, validate_query
from app.modules.access.router import CurrentPrincipal
from app.modules.analytics import service
from app.modules.analytics.schemas import Overview
from app.modules.evidence.schemas import Purpose

router = APIRouter(tags=["analytics"])
OVERVIEW = "/analytics/overview"


def overview_query(request: Request):
    validate_query(request, OVERVIEW, {"release_id", "purpose"})


@router.get(OVERVIEW, operation_id="analyticsOverview", dependencies=[Depends(overview_query)],
            **operation_metadata(OVERVIEW, model=Overview))
def overview(request: Request, release_id: UUIDInput, purpose: Purpose, principal: CurrentPrincipal):
    state = request.app.state
    return service.overview(state.database, state.access, principal, release_id, purpose)
