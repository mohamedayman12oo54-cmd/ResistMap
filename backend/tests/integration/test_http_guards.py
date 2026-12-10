from hashlib import sha256
from time import monotonic, sleep
from uuid import uuid4

from fastapi.testclient import TestClient
from psycopg import sql
import pytest

from app.cli.cluster import Cluster
from app.main import create_app

pytestmark = pytest.mark.integration


def test_login_origin_and_proxy_headers_have_no_authority(auth_lab):
    lab = auth_lab
    name, account = lab.create()
    with lab.client() as client:
        for rejected in (
            [], [("Origin", "null")], [("Origin", "not-an-origin")],
            [("Origin", lab.origin + "/")], [("Origin", lab.origin + ".invalid")],
            [("Origin", lab.origin), ("Origin", lab.origin)],
            [("X-Forwarded-Origin", lab.origin), ("X-Forwarded-Host", "127.0.0.1")],
        ):
            response = lab.login(client, name, headers=rejected)
            assert response.status_code == 403 and response.json()["code"] == "FORBIDDEN"
            assert "set-cookie" not in response.headers
        with lab.connect("backup") as conn:
            assert conn.execute("SELECT count(*) FROM public.sessions WHERE user_id=%s", (account,)).fetchone() == (0,)
        assert lab.login(client, name).status_code == 200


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
        with lab.connect("backup") as conn:
            assert conn.execute("SELECT count(*) FROM public.sessions WHERE user_id=%s AND revoked_at IS NULL", (account,)).fetchone() == (1,)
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
        request_ids = [response.headers["X-Request-ID"] for response in (denied, accepted, denied_csrf)]
    marker(finish)
    with lab.connect("backup") as conn:
        rows = conn.execute("SELECT action,outcome,metadata FROM public.audit_events WHERE request_id=ANY(%s)", (request_ids,)).fetchall()
        assert sorted(rows) == [("login", "denied", {}), ("login", "success", {}), ("logout", "denied", {})]
        password_hash = conn.execute("SELECT password_hash FROM public.users WHERE id=%s", (account,)).fetchone()[0]
    for value in name, lab.secret, wrong_password, cookie, csrf, password_hash, sha256(cookie.encode()).hexdigest():
        if value in caplog.text + denied.text + denied_csrf.text + str(rows):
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
    if any(value.encode() in data[begin:end] for value in (
        name, lab.secret, wrong_password, cookie, csrf, password_hash, sha256(cookie.encode()).hexdigest(),
    )):
        pytest.fail("Sensitive value appeared in the guarded server-log interval", pytrace=False)
