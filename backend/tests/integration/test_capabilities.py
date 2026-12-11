from uuid import uuid4

import pytest
from sqlalchemy import event

from app.modules.ml.schemas import FEATURE_NAMES

pytestmark = pytest.mark.integration


def test_disabled_capabilities_and_optional_routes_never_query_optional_storage(auth_lab):
    lab = auth_lab
    name, _ = lab.create(role="admin")
    case_path = f"/cases/{uuid4()}/predictions"
    feature = sorted(FEATURE_NAMES)[0]
    body = {"model_version_id": str(uuid4()), "input_origin": "user_asserted", "features": {feature: "S"}}
    with lab.client() as client:
        for path in ("/capabilities", "/models", case_path):
            assert lab.request(client, "GET", path).status_code == 401
        assert lab.request(client, "POST", case_path, json=body, headers={"Origin": lab.origin}).status_code == 401
        response = lab.login(client, name)
        assert response.json()["user"]["role"] == "admin"
        csrf = response.json()["csrf_token"]
        queries = []

        @event.listens_for(client.app.state.database.engine, "before_cursor_execute")
        def collect(_conn, _cursor, statement, _parameters, _ctx, _many):
            queries.append(statement.lower())

        assert lab.request(client, "GET", "/capabilities").json() == {
            "data_mode": "synthetic_only", "genomic": "unavailable", "surveillance": "out_of_scope",
            "ml": "disabled", "external_disclosure": "disabled", "contract_version": "0.5.0",
        }
        models = lab.request(client, "GET", "/models?limit=2&offset=1000000")
        assert models.json() == {"items": [], "limit": 2, "offset": 1000000, "has_more": False}
        for param in ("limit=0", "limit=101", "limit=1.5", "offset=-1", "offset=1000001"):
            assert lab.request(client, "GET", "/models?" + param).status_code == 422
            assert lab.request(client, "GET", case_path + "?" + param).status_code == 422
        assert lab.request(client, "GET", "/cases/not-a-uuid/predictions").status_code == 422
        for path in (case_path, f"/cases/{uuid4()}/predictions"):
            result = lab.request(client, "GET", path)
            assert result.status_code == 503 and result.json()["code"] == "FEATURE_DISABLED"

        headers = {"Origin": lab.origin, "X-CSRF-Token": csrf, "If-Match": '"1"'}
        for guard in ("Origin", "X-CSRF-Token", "If-Match"):
            broken = dict(headers)
            del broken[guard]
            expected = 428 if guard == "If-Match" else 403
            assert lab.request(client, "POST", case_path, json=body, headers=broken).status_code == expected
        assert lab.request(client, "POST", case_path, json=body, headers={**headers, "If-Match": "1"}).status_code == 422
        for invalid in (
            {**body, "features": {feature: 1}}, {**body, "features": {feature: "s"}},
            {**body, "features": {"unknown": "R"}}, {**body, "features": {feature: None}},
            {**body, "features": {}}, {**body, "input_origin": "source_referenced"},
            {**body, "model_version_id": 5}, {**body, "extra_field": True},
        ):
            assert lab.request(client, "POST", case_path, json=invalid, headers=headers).status_code == 422
        disabled = lab.request(client, "POST", case_path, json=body, headers=headers)
        assert disabled.status_code == 503 and disabled.json()["code"] == "FEATURE_DISABLED"
        assert lab.request(client, "GET", "/health/ready").json() == {"status": "ok"}
        assert lab.request(client, "GET", "/health/live").json() == {"status": "ok"}
        for path in ("/imports", "/genomic", "/alerts", "/reports/export"):
            assert lab.request(client, "GET", path).status_code == 404
        assert not any(table in query for query in queries for table in (
            "public.predictions", "public.model_versions", "public.cases",
        ))
    with lab.connect("backup") as backup:
        assert backup.execute(
            "SELECT to_regclass('public.model_versions'),to_regclass('public.predictions'),to_regclass('public.cases')"
        ).fetchone() == (None, None, None)
        assert backup.execute(
            "SELECT request_id, action, resource_type, outcome, actor_id, resource_id, metadata "
            "FROM public.audit_events WHERE request_id=%s", (disabled.headers["X-Request-ID"],),
        ).fetchall() == [(disabled.headers["X-Request-ID"], "infer_disabled", "capability", "failed", None, None, {})]
