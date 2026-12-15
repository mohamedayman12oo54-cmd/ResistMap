import re
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Query, Request, Response

from app.core.contract import operation_metadata
from app.core.errors import ApiProblem, ErrorCode
from app.core.transport import expected_version
from app.modules.access.router import CurrentPrincipal, write_guard
from app.modules.ml import predictions
from app.modules.ml.schemas import ModelPage, PredictionInput

router = APIRouter(tags=["ml"])
PREDICTIONS = "/cases/{case_id}/predictions"
Limit = Annotated[int, Query(ge=1, le=100)]
Offset = Annotated[int, Query(ge=0, le=1000000)]


def unavailable():
    return ApiProblem(503, ErrorCode.FEATURE_DISABLED, "Prediction capability is disabled")


@router.get("/models", operation_id="models", **operation_metadata("/models", model=ModelPage))
def models(request: Request, _principal: CurrentPrincipal, limit: Limit = 50, offset: Offset = 0):
    return predictions.list_models(request.app.state.ml, limit, offset)


@router.get(PREDICTIONS, operation_id="predictions", **operation_metadata(PREDICTIONS))
def list_predictions(case_id: UUID, request: Request, principal: CurrentPrincipal, limit: Limit = 50, offset: Offset = 0):
    state = request.app.state
    if state.ml.capability() == "disabled":
        raise unavailable()
    return predictions.list_predictions(state.database, state.access, principal, case_id, limit, offset)


@router.post(PREDICTIONS, operation_id="infer", status_code=201, **operation_metadata(PREDICTIONS, "post"))
def infer(case_id: UUID, payload: PredictionInput, request: Request, response: Response):
    state = request.app.state
    if state.ml.capability() == "disabled":
        # Disabled profile: keep the original guarded behaviour and audit.
        with write_guard(request, "infer_disabled"):
            versions = request.headers.getlist("if-match")
            if not versions:
                raise ApiProblem(428, ErrorCode.PRECONDITION_REQUIRED, "If-Match required")
            if len(versions) != 1 or not re.fullmatch(r'"[1-9][0-9]*"', versions[0]):
                raise ApiProblem(422, ErrorCode.VALIDATION_FAILED, "Invalid If-Match")
            raise unavailable()
    with write_guard(request, "prediction_create") as principal:
        prediction, version = predictions.infer(
            state.database, state.access, principal, state.ml, case_id, payload,
            expected_version(request), request.state.request_id,
        )
    response.headers["ETag"] = f'"{version}"'
    return prediction
