from fastapi import APIRouter, Depends, Request

from app.core.contract import operation_metadata
from app.core.transport import UUIDInput, validate_query
from app.modules.access.router import CurrentPrincipal, write_guard
from app.modules.evidence.schemas import Purpose
from app.modules.identity import service
from app.modules.identity.schemas import Investigation, InvestigationCreate

router = APIRouter(tags=["identity"])
CREATE = "/identity-investigations"
DETAIL = "/identity-investigations/{investigation_id}"


def strict_query(path):
    def check(request: Request):
        validate_query(request, path, {"purpose"})
    return Depends(check)


@router.post(CREATE, operation_id="investigate", status_code=201, dependencies=[strict_query(CREATE)],
             **operation_metadata(CREATE, "post", model=Investigation))
def investigate(payload: InvestigationCreate, request: Request, purpose: Purpose):
    state = request.app.state
    with write_guard(request, "identity_investigate") as principal:
        return service.create_investigation(state.database, state.access, principal, purpose, payload, request.state.request_id)


@router.get(DETAIL, operation_id="investigation", dependencies=[strict_query(DETAIL)],
            **operation_metadata(DETAIL, model=Investigation))
def investigation(investigation_id: UUIDInput, request: Request, purpose: Purpose, principal: CurrentPrincipal):
    state = request.app.state
    return service.investigation(state.database, state.access, principal, investigation_id, purpose)
