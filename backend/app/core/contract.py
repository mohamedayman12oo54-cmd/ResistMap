from functools import lru_cache
import json
from pathlib import Path

from app.core.errors import Error

BASELINE = Path(__file__).resolve().parents[2] / "contracts/BE-06_OpenAPI_Baseline.json"


@lru_cache
def baseline():
    return json.loads(BASELINE.read_bytes())


def operation_metadata(path, method="get", *, model=None):
    entry = baseline()["paths"][path][method]
    responses = {}
    for code, response in entry["responses"].items():
        options = {"description": response["description"], "headers": response["headers"]}
        if not code.startswith("2"):
            options["model"] = Error
        elif model is None and "content" in response:
            # The disabled routes retain the approved success contract for
            # documentation. Their runtime paths always produce a safe error.
            options["content"] = response["content"]
        responses[int(code)] = options
    return {
        "summary": entry["summary"], "description": entry["description"],
        "response_model": model, "responses": responses,
        "openapi_extra": {
            "security": entry["security"],
            "x-access": entry["x-access"], "x-release-gate": entry["x-release-gate"],
            "parameters": [param for param in entry["parameters"] if param["in"] == "header"],
        },
    }


def add_security_and_disabled_schemas(document):
    """Supply reusable components referenced by the generated route subset."""
    source = baseline()["components"]
    components = document["components"]
    components["securitySchemes"] = source["securitySchemes"]
    for name in ("Prediction", "PredictionPage"):
        components["schemas"][name] = source["schemas"][name]

    # FastAPI leaves the default query style implicit. The approved array
    # parameter documents the repeated-key encoding explicitly.
    comparison = document["paths"]["/api/v1/cases/{case_id}/comparison"]["get"]
    attachment = next(param for param in comparison["parameters"] if param["name"] == "attachment_id")
    attachment.update(style="form", explode=True)
