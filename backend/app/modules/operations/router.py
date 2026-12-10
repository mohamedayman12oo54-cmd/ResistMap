from fastapi import APIRouter, Request

from app.core.contract import operation_metadata
from app.core.errors import ErrorCode, failure
from app.modules.access.router import CurrentPrincipal
from app.modules.operations.schemas import Capabilities, Health
from app.modules.operations.service import core_ready

router = APIRouter(tags=["operations"])


@router.get("/health/live", operation_id="live", **operation_metadata("/health/live", model=Health))
def live():
    return Health(status="ok")


@router.get("/health/ready", operation_id="ready", **operation_metadata("/health/ready", model=Health))
def ready(request: Request):
    if not core_ready(request.app.state.database):
        return failure(503, ErrorCode.DEPENDENCY_UNAVAILABLE, "Core dependency unavailable", request.state.request_id)
    return Health(status="ok")


@router.get("/capabilities", operation_id="capabilities", **operation_metadata("/capabilities", model=Capabilities))
def capabilities(_principal: CurrentPrincipal):
    return Capabilities(
        data_mode="synthetic_only", genomic="unavailable", surveillance="out_of_scope",
        ml="disabled", external_disclosure="disabled", contract_version="0.5.0",
    )
