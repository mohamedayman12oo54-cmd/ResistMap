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
    normalized = {
        key: normalize(value, components)
        for key, value in schema.items()
        if key not in {"title", "description"} and not (key == "format" and value == "password")
    }
    if "const" in normalized:
        normalized["enum"] = [normalized.pop("const")]
    if isinstance(normalized.get("required"), list):
        normalized["required"].sort()
    return normalized


def test_generated_contract_matches_p0_and_disabled_subset(local_settings):
    verify_generated_contract(create_app(local_settings).openapi())


def verify_generated_contract(actual):
    expected = json.loads((BACKEND / "contracts/BE-06_OpenAPI_Baseline.json").read_bytes())
    validate(actual)
    assert actual["info"]["version"] == "0.5.0"
    prefix = expected["servers"][0]["url"]
    implemented = {
        "/health/live": {"get"}, "/health/ready": {"get"},
        "/auth/login": {"post"}, "/auth/me": {"get"}, "/auth/logout": {"post"},
        "/capabilities": {"get"}, "/audit-events": {"get"},
        "/sources": {"get"}, "/releases": {"get"}, "/records": {"get"},
        "/records/{record_id}": {"get"}, "/ast-observations": {"get"},
        "/cases": {"get", "post"}, "/cases/{case_id}": {"get", "patch"},
        "/cases/{case_id}/members": {"get"},
        "/cases/{case_id}/members/{user_id}": {"put", "delete"},
        "/cases/{case_id}/evidence/{attachment_id}": {"delete"},
        "/cases/{case_id}/eligibility": {"get"},
        "/cases/{case_id}/evidence": {"get", "post"},
        "/cases/{case_id}/comparison": {"get"}, "/cases/{case_id}/notes": {"get", "post"},
        "/cases/{case_id}/disputes": {"get", "post"},
        "/cases/{case_id}/reports": {"get", "post"},
        "/cases/{case_id}/reports/{report_id}": {"get"},
        "/cases/{case_id}/reports/{report_id}/disclosure-assessments": {"post"},
        "/identifiers": {"get"},
        "/analytics/ast-distribution": {"get"}, "/analytics/quality-distribution": {"get"},
        "/analytics/overview": {"get"},
        "/genomes": {"get"}, "/identity-investigations": {"post"},
        "/identity-investigations/{investigation_id}": {"get"},
    }
    disabled = {
        "/models": {"get"},
        "/cases/{case_id}/predictions": {"get", "post"},
    }
    assert sum(map(len, implemented.values())) == 39
    assert sum(map(len, disabled.values())) == 3
    operations = implemented | disabled
    assert actual["components"]["securitySchemes"] == expected["components"]["securitySchemes"]
    assert {path.removeprefix(prefix): set(methods) for path, methods in actual["paths"].items()} == operations
    for path, method in ((path, method) for path, methods in operations.items() for method in methods):
        documented = expected["paths"][path][method]
        emitted = actual["paths"][prefix + path][method]
        for key in ("operationId", "tags", "security", "parameters", "x-access", "x-release-gate"):
            assert normalize(emitted[key], actual["components"]["schemas"]) == normalize(
                documented[key], expected["components"]["schemas"]
            ), (path, method, key)
        assert normalize(emitted.get("requestBody"), actual["components"]["schemas"]) == normalize(
            documented.get("requestBody"), expected["components"]["schemas"]
        )
        assert set(emitted["responses"]) == set(documented["responses"])
        for code, response in emitted["responses"].items():
            target = documented["responses"][code]
            assert response["headers"] == target["headers"]
            assert response["description"] == target["description"]
            assert normalize(response.get("content"), actual["components"]["schemas"]) == normalize(
                target.get("content"), expected["components"]["schemas"]
            ), (path, method, code)
