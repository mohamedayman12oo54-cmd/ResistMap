import re
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Query, Request

from app.core.contract import operation_metadata
from app.core.errors import ApiProblem, ErrorCode
from app.modules.access.router import CurrentPrincipal, WritePrincipal
from app.modules.ml.schemas import ModelPage, PredictionInput
from app.modules.operations.rejection_audit import audit_rejected_write

router = APIRouter(tags=["ml"])
PREDICTIONS = "/cases/{case_id}/predictions"
Limit = Annotated[int, Query(ge=1, le=100)]
Offset = Annotated[int, Query(ge=0, le=1000000)]


def unavailable():
    return ApiProblem(503, ErrorCode.FEATURE_DISABLED, "Prediction capability is disabled")


@router.get("/models", operation_id="models", **operation_metadata("/models", model=ModelPage))
def models(_principal: CurrentPrincipal, limit: Limit = 50, offset: Offset = 0):
    return ModelPage(items=[], limit=limit, offset=offset, has_more=False)


@router.get(PREDICTIONS, operation_id="predictions", **operation_metadata(PREDICTIONS))
def predictions(case_id: UUID, _principal: CurrentPrincipal, limit: Limit = 50, offset: Offset = 0):
    raise unavailable()


@router.post(PREDICTIONS, operation_id="infer", status_code=201, **operation_metadata(PREDICTIONS, "post"))
def infer(case_id: UUID, payload: PredictionInput, request: Request, _principal: WritePrincipal):
    versions = request.headers.getlist("if-match")
    if not versions:
        raise ApiProblem(428, ErrorCode.PRECONDITION_REQUIRED, "If-Match required")
    if len(versions) != 1 or not re.fullmatch(r'"[1-9][0-9]*"', versions[0]):
        raise ApiProblem(422, ErrorCode.VALIDATION_FAILED, "Invalid If-Match")
    audit_rejected_write(request, action="infer_disabled", outcome="failed")
    raise unavailable()
