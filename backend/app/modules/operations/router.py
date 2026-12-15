from fastapi import APIRouter, Request

from app.core.contract import operation_metadata
from app.core.database import read_snapshot
from app.core.errors import ErrorCode, failure
from app.core.transport import Limit, Offset, validate_query
from app.modules.access.router import CurrentPrincipal
from app.modules.access.service import require_role
from app.modules.operations.schemas import AuditPage, Capabilities, Health
from app.modules.operations.service import audit_page, capability_state, core_ready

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
def capabilities(request: Request, _principal: CurrentPrincipal):
    return capability_state(request.app.state.ml.capability())


@router.get("/audit-events", operation_id="audit", **operation_metadata("/audit-events", model=AuditPage))
def audit(request: Request, principal: CurrentPrincipal, limit: Limit = 50, offset: Offset = 0):
    validate_query(request, "/audit-events", {"limit", "offset"})
    state = request.app.state
    with read_snapshot(state.database) as (tx, _):
        _, current = state.access.revalidate_principal(tx, principal)
        require_role(current, "admin")
        return audit_page(tx, limit, offset)
