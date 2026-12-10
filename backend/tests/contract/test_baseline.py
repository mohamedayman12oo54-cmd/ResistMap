import json
from pathlib import Path
import subprocess

from openapi_spec_validator import validate
import pytest

from app.main import create_app

pytestmark = pytest.mark.contract

BACKEND = Path(__file__).resolve().parents[2]
REFERENCE = "docs/resistmap/04_backend_architecture/BE-06_OpenAPI_Baseline.json"


def test_canonical_blob_semantically_valid():
    payload = (BACKEND / "contracts/BE-06_OpenAPI_Baseline.json").read_bytes()
    source = subprocess.check_output(["git", "cat-file", "blob", f"HEAD:{REFERENCE}"], cwd=BACKEND)
    assert payload == source
    baseline = json.loads(payload)
    validate(baseline)
    assert baseline["openapi"] == "3.1.0"
    assert baseline["info"]["version"] == "0.5.0"
    assert baseline["servers"][0]["url"] == "/api/v1"


def normalize(schema, components):
    if isinstance(schema, list):
        return [normalize(value, components) for value in schema]
    if not isinstance(schema, dict):
        return schema
    if "$ref" in schema:
        return normalize(components[schema["$ref"].split("/")[-1]], components)
    return {
        key: normalize(value, components)
        for key, value in schema.items()
        if key not in {"title"}
    }


def test_generated_contract_matches_two_implemented_operations(local_settings):
    expected = json.loads((BACKEND / "contracts/BE-06_OpenAPI_Baseline.json").read_bytes())
    actual = create_app(local_settings).openapi()
    validate(actual)
    assert actual["info"]["version"] == "0.5.0"
    prefix = expected["servers"][0]["url"]
    assert set(actual["paths"]) == {f"{prefix}/health/live", f"{prefix}/health/ready"}
    for path in ("live", "ready"):
        documented = expected["paths"][f"/health/{path}"]["get"]
        assert set(actual["paths"][f"{prefix}/health/{path}"]) == {"get"}
        emitted = actual["paths"][f"{prefix}/health/{path}"]["get"]
        for key in ("operationId", "tags", "security", "parameters", "x-access", "x-release-gate"):
            assert emitted[key] == documented[key]
        assert set(emitted["responses"]) == set(documented["responses"])
        for code, response in emitted["responses"].items():
            target = documented["responses"][code]
            assert response["headers"] == target["headers"]
            assert response["description"] == target["description"]
            assert normalize(response["content"], actual["components"]["schemas"]) == normalize(
                target["content"], expected["components"]["schemas"]
            )
