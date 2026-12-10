import json
from uuid import UUID

from fastapi.testclient import TestClient

from app.main import create_app

BASE = "http://127.0.0.1:8000"


def assert_headers(response):
    identifier = response.headers["X-Request-ID"]
    assert UUID(identifier).version == 4
    assert response.headers["Cache-Control"] == "no-store"
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    return identifier


def test_public_liveness_independent_of_database(local_settings):
    with TestClient(create_app(local_settings), base_url=BASE) as client:
        response = client.get("/api/v1/health/live")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}
        assert_headers(response)
        assert client.get("/openapi.json").status_code == 404


def test_ingress_receives_body_chunks_and_bounds_queries(local_settings):
    def stream():
        yield b"x" * 33000
        yield b"x" * 33000

    with TestClient(create_app(local_settings), base_url=BASE) as client:
        payload = client.request("GET", "/api/v1/health/live", content=stream())
        assert payload.status_code == 413
        assert payload.json()["code"] == "PAYLOAD_TOO_LARGE"
        assert_headers(payload)
        query = client.get("/api/v1/health/live?x=" + "x" * 4096)
        assert query.status_code == 400
        assert query.json()["code"] == "INVALID_REQUEST"
        assert_headers(query)
        assert client.get("/api/v1/health/live", headers={"Host": "unapproved.invalid"}).status_code == 400


def test_failure_is_correlated_and_sanitized(local_settings, monkeypatch, caplog):
    import importlib
    route_module = importlib.import_module("app.modules.operations.router")
    canary = "private-canary\nraw-AST-canary"

    def fail(_database):
        raise RuntimeError(canary)

    monkeypatch.setattr(route_module, "core_ready", fail)
    with caplog.at_level("INFO", logger="resistmap"):
        with TestClient(create_app(local_settings), base_url=BASE) as client:
            response = client.get(
                "/api/v1/health/ready", params={"token": canary},
                headers={"X-Request-ID": "request-id-canary"},
            )
    assert response.status_code == 500
    identifier = assert_headers(response)
    assert response.json() == {
        "code": "INTERNAL_ERROR", "message": "Unexpected application failure",
        "request_id": identifier, "details": [],
    }
    assert all(item not in caplog.text + response.text for item in (
        "private-canary", "raw-AST-canary", "request-id-canary", "Traceback",
    ))
    assert any(json.loads(record.message)["request_id"] == identifier for record in caplog.records)
