from functools import lru_cache
import json
from pathlib import Path

from fastapi import APIRouter, Request

from app.core.errors import Error, ErrorCode, failure
from app.modules.operations.schemas import Health
from app.modules.operations.service import core_ready

router = APIRouter(tags=["operations"])
BASELINE = Path(__file__).resolve().parents[3] / "contracts/BE-06_OpenAPI_Baseline.json"


@lru_cache
def operation(path):
    # Reuse the baseline response catalog for these two routes. FastAPI owns route and
    # model generation, and contract tests compare the resulting subset independently.
    return json.loads(BASELINE.read_bytes())["paths"][f"/health/{path}"]["get"]


def metadata(path):
    entry = operation(path)
    responses = {}
    for code, response in entry["responses"].items():
        responses[int(code)] = {
            "description": response["description"], "headers": response["headers"],
        }
        if code != "200":
            responses[int(code)]["model"] = Error
    return {
        "summary": entry["summary"], "description": entry["description"],
        "response_model": Health, "responses": responses,
        "openapi_extra": {"security": [], "x-access": "public", "x-release-gate": "P0", "parameters": []},
    }


@router.get("/health/live", operation_id="live", **metadata("live"))
def live():
    return Health(status="ok")


@router.get("/health/ready", operation_id="ready", **metadata("ready"))
def ready(request: Request):
    if not core_ready(request.app.state.database):
        return failure(503, ErrorCode.DEPENDENCY_UNAVAILABLE, "Core dependency unavailable", request.state.request_id)
    return Health(status="ok")
