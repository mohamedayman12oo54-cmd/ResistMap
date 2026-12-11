from hashlib import sha256
import json
from time import monotonic, sleep
from uuid import uuid4

from fastapi.testclient import TestClient
from psycopg import sql
import pytest
from sqlalchemy import event

from app.cli.cluster import Cluster
from app.main import create_app
from app.modules.ml.schemas import FEATURE_NAMES
from app.modules.operations.rejection_audit import AUDIT_ATTEMPTS_PER_ACTION

pytestmark = pytest.mark.integration


def test_login_origin_and_proxy_headers_have_no_authority(auth_lab, caplog):
    lab = auth_lab
    name, account = lab.create()
    request_ids = set()
    with caplog.at_level("INFO", logger="resistmap"), lab.client() as client:
        for rejected in (
            [], [("Origin", "null")], [("Origin", "not-an-origin")],
            [("Origin", lab.origin + "/")], [("Origin", lab.origin + ".invalid")],
            [("Origin", lab.origin), ("Origin", lab.origin)],
            [("X-Forwarded-Origin", lab.origin), ("X-Forwarded-Host", "127.0.0.1")],
        ):
            response = lab.login(client, name, headers=rejected)
            request_id = response.headers["X-Request-ID"]
            assert response.status_code == 403 and response.json() == {
                "code": "FORBIDDEN", "message": "Origin not allowed", "request_id": request_id, "details": [],
            }
            assert "set-cookie" not in response.headers
            request_ids.add(request_id)
        with lab.connect("backup") as conn:
            assert conn.execute("SELECT count(*) FROM public.sessions WHERE user_id=%s", (account,)).fetchone() == (0,)
            rows = conn.execute(
                "SELECT request_id, action, resource_type, outcome, actor_id, resource_id, metadata "
                "FROM public.audit_events WHERE request_id = ANY(%s)", (list(request_ids),),
            ).fetchall()
            assert len(rows) == len(request_ids)
            assert {row[0] for row in rows} == request_ids
            assert all(row[1:] == ("login", "session", "denied", None, None, {}) for row in rows)
        assert lab.login(client, name).status_code == 200
    diagnostics = [json.loads(record.message) for record in caplog.records if record.name == "resistmap"]
    assert request_ids <= {
        row["request_id"] for row in diagnostics
        if row.get("status") == 403 and row.get("error_code") == "FORBIDDEN"
    }


def test_cookie_sets_secure_on_https(auth_lab):
    lab = auth_lab
    name, _ = lab.create()
    origin = "https://127.0.0.1:8000"
    settings = lab.settings.model_copy(update={"allowed_origins": (origin,)})
    with TestClient(create_app(settings), base_url=origin) as client:
        result = lab.login(client, name, headers={"Origin": origin})
        assert result.status_code == 200
        assert "secure" in [item.lower() for item in result.headers["set-cookie"].split("; ")]
        csrf = result.json()["csrf_token"]
        logout = lab.request(client, "POST", "/auth/logout", headers={"Origin": origin, "X-CSRF-Token": csrf})
        assert logout.status_code == 204
        assert "secure" in [item.lower() for item in logout.headers["set-cookie"].split("; ")]


def test_logout_cross_session_csrf_wrong_origin_and_replay(auth_lab):
    lab = auth_lab
    name, account = lab.create()
    denials = set()
    with lab.client() as client:
        first = lab.login(client, name).json()["csrf_token"]
        first_cookie = client.cookies["rm_session"]
        second = lab.login(client, name).json()["csrf_token"]
        for bad, denied_code in (
            ([("Origin", lab.origin)], "CSRF_INVALID"),
            ([("Origin", lab.origin), ("X-CSRF-Token", "a" * 43)], "CSRF_INVALID"),
            ([("Origin", lab.origin), ("X-CSRF-Token", "x" * 201)], "CSRF_INVALID"),
            ([("Origin", lab.origin), ("X-CSRF-Token", second), ("X-CSRF-Token", second)], "CSRF_INVALID"),
            ([("Origin", lab.origin), ("X-CSRF-Token", first)], "CSRF_INVALID"),
            ([("Origin", "http://localhost:8001"), ("X-CSRF-Token", second)], "FORBIDDEN"),
        ):
            response = lab.request(client, "POST", "/auth/logout", headers=bad)
            assert response.status_code == 403 and response.json()["code"] == denied_code
            assert "set-cookie" not in response.headers
            denials.add(response.headers["X-Request-ID"])
        with lab.connect("backup") as conn:
            assert conn.execute("SELECT count(*) FROM public.sessions WHERE user_id=%s AND revoked_at IS NULL", (account,)).fetchone() == (1,)
            records = conn.execute(
                "SELECT request_id, action, outcome, actor_id, resource_id, metadata "
                "FROM public.audit_events WHERE request_id = ANY(%s)", (list(denials),),
            ).fetchall()
            assert len(records) == len(denials)
            assert {row[0] for row in records} == denials
            assert all(row[1:] == ("logout", "denied", None, None, {}) for row in records)
        assert lab.request(client, "GET", "/auth/me").status_code == 200
        replay = lab.request(client, "POST", "/auth/logout", headers={
            "Origin": lab.origin, "Cookie": "rm_session=" + first_cookie, "X-CSRF-Token": first,
        })
        assert replay.status_code == 401
        ambiguous = "rm_session={0}; rm_session={0}".format(client.cookies["rm_session"])
        assert lab.request(client, "GET", "/auth/me", headers={"Cookie": ambiguous}).status_code == 401
        assert lab.request(client, "POST", "/auth/logout", headers={
            "Origin": lab.origin, "X-CSRF-Token": second,
        }).status_code == 204


def test_login_rate_aliases_and_peer_spoofing_and_per_user_limit(auth_lab):
    lab = auth_lab
    name, _ = lab.create()
    with lab.client(login_attempts_per_username_per_60s=2, login_attempts_per_ip_per_60s=4,
                    auth_requests_per_user_per_60s=2) as client:
        assert lab.login(client, name).status_code == 200
        assert lab.login(client, name.upper(), "wrong").status_code == 401
        alias = lab.login(client, f" {name.upper()} ")
        assert alias.status_code == 429 and int(alias.headers["Retry-After"]) > 0
        for peer in (2, 3):
            response = lab.login(
                client, f"{lab.prefix}-absent-{peer}", headers={
                    "Origin": lab.origin, "X-Forwarded-For": f"192.0.2.{peer}",
                },
            )
            assert response.status_code == 401
        peer_limited = lab.login(
            client, f"{lab.prefix}-different", headers={"Origin": lab.origin, "X-Forwarded-For": "192.0.2.9"},
        )
        assert peer_limited.status_code == 429
        assert lab.request(client, "GET", "/auth/me").status_code == 200
        assert lab.request(client, "GET", "/capabilities").status_code == 200
        me = lab.request(client, "GET", "/auth/me")
        assert me.status_code == 429 and int(me.headers["Retry-After"]) > 0
        assert lab.request(client, "GET", "/health/live").status_code == 200
        ids = [response.headers["X-Request-ID"] for response in (alias, peer_limited, me)]
    with lab.connect("backup") as conn:
        assert conn.execute(
            "SELECT count(*) FROM public.audit_events WHERE request_id = ANY(%s)", (ids,),
        ).fetchone() == (0,)


def test_origin_audit_budget_preserves_403_without_spending_login_quota(auth_lab, caplog):
    lab = auth_lab
    name, _ = lab.create()
    with caplog.at_level("INFO", logger="resistmap"), lab.client(
        login_attempts_per_username_per_60s=1, login_attempts_per_ip_per_60s=1,
    ) as client:
        rejected = [
            lab.login(client, name, headers=[]) for _ in range(AUDIT_ATTEMPTS_PER_ACTION + 2)
        ]
        malformed = lab.request(
            client, "POST", "/auth/login", content=b"{", headers={"Content-Type": "application/json"},
        )
        assert malformed.status_code == 400
        assert all(item.status_code == 403 and item.json()["code"] == "FORBIDDEN" for item in rejected)
        assert lab.login(client, name).status_code == 200
    ids = [item.headers["X-Request-ID"] for item in rejected]
    with lab.connect("backup") as conn:
        records = conn.execute(
            "SELECT request_id FROM public.audit_events WHERE request_id = ANY(%s)",
            (ids + [malformed.headers["X-Request-ID"]],),
        ).fetchall()
    assert len(records) == AUDIT_ATTEMPTS_PER_ACTION
    assert {row[0] for row in records} == set(ids[:AUDIT_ATTEMPTS_PER_ACTION])
    for request_id in ids[-2:]:
        assert request_id in caplog.text


@pytest.mark.parametrize(
    ("route", "status", "code"), [("logout", 403, "FORBIDDEN"), ("infer", 503, "FEATURE_DISABLED")],
)
def test_actual_audit_lock_failure_preserves_write_rejection(auth_lab, caplog, route, status, code):
    lab = auth_lab
    name, account = lab.create()
    with lab.client(db_lock_timeout_ms=200) as client, caplog.at_level("INFO", logger="resistmap"):
        signed_in = lab.login(client, name)
        assert signed_in.status_code == 200
        sqlstates = []

        @event.listens_for(client.app.state.database.engine, "handle_error")
        def observe(context):
            sqlstates.append(context.original_exception.sqlstate)

        with lab.connect("migration") as blocker:
            blocker.execute("LOCK TABLE public.audit_events IN ACCESS EXCLUSIVE MODE")
            if route == "logout":
                response = lab.request(client, "POST", "/auth/logout", headers={"Origin": "null"})
            else:
                response = lab.request(
                    client, "POST", f"/cases/{uuid4()}/predictions",
                    headers={
                        "Origin": lab.origin, "If-Match": '"1"',
                        "X-CSRF-Token": signed_in.json()["csrf_token"],
                    },
                    json={
                        "model_version_id": str(uuid4()), "input_origin": "user_asserted",
                        "features": {min(FEATURE_NAMES): "S"},
                    },
                )
        assert sqlstates == ["55P03"]
        request_id = response.headers["X-Request-ID"]
        assert response.status_code == status and response.json() == {
            "code": code,
            "message": "Origin not allowed" if route == "logout" else "Prediction capability is disabled",
            "request_id": request_id, "details": [],
        }
        assert "set-cookie" not in response.headers
        assert lab.request(client, "GET", "/auth/me").status_code == 200
        assert all(value not in caplog.text + response.text for value in (
            lab.secret, signed_in.json()["csrf_token"], client.cookies["rm_session"], "55P03", "INSERT INTO",
        ))
    records = [json.loads(record.message) for record in caplog.records if record.name == "resistmap"]
    correlated = [record for record in records if record.get("request_id") == request_id]
    assert len(correlated) == 2
    assert {"event": "denial_audit_unavailable", "request_id": request_id} in correlated
    assert any(record.get("status") == status and record.get("error_code") == code for record in correlated)
    with lab.connect("backup") as conn:
        assert conn.execute(
            "SELECT count(*) FROM public.audit_events WHERE request_id=%s", (request_id,),
        ).fetchone() == (0,)
        assert conn.execute(
            "SELECT count(*) FROM public.sessions WHERE user_id=%s AND revoked_at IS NULL", (account,),
        ).fetchone() == (1,)


def test_access_canaries_are_absent_from_application_audit_and_server_log(auth_lab, caplog):
    lab = auth_lab
    name, account = lab.create()
    wrong_password = f"synthetic-wrong-{uuid4().hex}"
    path = Cluster().root / "logs/postgres.log"
    offset = path.stat().st_size
    nonce = uuid4().hex
    start, finish = f"wp02_access_probe_start_{nonce}", f"wp02_access_probe_finish_{nonce}"

    def marker(value):
        with lab.connect("migration") as conn:
            conn.execute(sql.SQL("DO {}").format(sql.Literal(f"BEGIN RAISE LOG '{value}'; END")))

    marker(start)
    with caplog.at_level("INFO", logger="resistmap"), lab.client() as client:
        denied = lab.login(client, name, wrong_password)
        accepted = lab.login(client, name)
        cookie = client.cookies["rm_session"]
        csrf = accepted.json()["csrf_token"]
        assert denied.status_code == 401 and accepted.status_code == 200
        denied_csrf = lab.request(client, "POST", "/auth/logout", headers={
            "Origin": lab.origin, "X-CSRF-Token": wrong_password,
        })
        assert denied_csrf.status_code == 403
        case_id, model_id = str(uuid4()), str(uuid4())
        feature = min(FEATURE_NAMES)
        payload_canary = f"synthetic-envelope-{uuid4().hex}"
        path_suffix = f"/cases/{case_id}/predictions"
        headers = {"Origin": lab.origin, "X-CSRF-Token": csrf, "If-Match": '"1"'}
        envelope = {"model_version_id": model_id, "input_origin": "user_asserted", "features": {feature: "S"}}
        disabled = lab.request(client, "POST", path_suffix, headers=headers, json=envelope)
        invalid = lab.request(client, "POST", path_suffix, headers=headers, json={**envelope, "probe": payload_canary})
        assert disabled.status_code == 503 and invalid.status_code == 422
        request_ids = [
            response.headers["X-Request-ID"] for response in (denied, accepted, denied_csrf, disabled, invalid)
        ]
    marker(finish)
    with lab.connect("backup") as conn:
        rows = conn.execute("SELECT action,outcome,metadata FROM public.audit_events WHERE request_id=ANY(%s)", (request_ids,)).fetchall()
        assert sorted(rows) == [
            ("infer_disabled", "failed", {}), ("login", "denied", {}),
            ("login", "success", {}), ("logout", "denied", {}),
        ]
        password_hash = conn.execute("SELECT password_hash FROM public.users WHERE id=%s", (account,)).fetchone()[0]
    canaries = (
        name, lab.secret, wrong_password, cookie, csrf, password_hash,
        sha256(cookie.encode()).hexdigest(), case_id, model_id, feature, payload_canary,
    )
    for value in canaries:
        if value in caplog.text + denied.text + denied_csrf.text + disabled.text + invalid.text + str(rows):
            pytest.fail("Sensitive value appeared in request or audit diagnostics", pytrace=False)
    if any(value in accepted.text for value in (lab.secret, wrong_password, cookie, password_hash)):
        pytest.fail("Unexpected credential value appeared in the successful login payload", pytrace=False)
    deadline = monotonic() + 5
    while True:
        with path.open("rb") as stream:
            stream.seek(offset)
            data = stream.read(128 * 1024 + 1)
        if len(data) > 128 * 1024:
            pytest.fail("Server log interval exceeded bounded read size", pytrace=False)
        begin, end = data.find(start.encode()), data.find(finish.encode())
        if 0 <= begin < end:
            break
        if monotonic() >= deadline:
            pytest.fail("Missing server-log probe markers", pytrace=False)
        sleep(0.05)
    if any(value.encode() in data[begin:end] for value in canaries):
        pytest.fail("Sensitive value appeared in the guarded server-log interval", pytrace=False)
