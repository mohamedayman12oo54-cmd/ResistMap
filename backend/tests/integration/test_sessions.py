from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from hashlib import sha256
from http.cookies import SimpleCookie
from threading import Event
from uuid import uuid4

from argon2 import Type, extract_parameters
from psycopg import sql
import pytest
from sqlalchemy.exc import IntegrityError
from sqlalchemy import create_engine
from sqlalchemy.orm import Session as DatabaseSession
from sqlalchemy.pool import StaticPool

from app.cli import accounts
from app.modules.access.passwords import Passwords
from app.modules.access.service import lock_accounts

pytestmark = pytest.mark.integration


def test_operator_cli_lifecycle_and_password_storage(auth_lab, monkeypatch):
    lab = auth_lab
    name = f"{lab.prefix}-cli"
    monkeypatch.setattr(accounts, "getpass", lambda _: lab.secret)
    accounts.main(["--profile", "test", "provision", "  " + name.upper() + " ", "--role", "researcher"])
    with lab.connect("backup") as conn:
        account, password_hash = conn.execute(
            "SELECT id,password_hash FROM public.users WHERE username=%s", (name,)
        ).fetchone()
        assert password_hash != lab.secret
        params = extract_parameters(password_hash)
        assert (params.type, params.memory_cost, params.time_cost, params.parallelism) == (Type.ID, 19456, 2, 1)
    with pytest.raises(IntegrityError):
        lab.operation("provision", name.upper(), role="admin", password_hash=password_hash)
    with lab.client() as client:
        assert lab.login(client, name.upper()).status_code == 200
        accounts.main(["--profile", "test", "reset", name])
        assert lab.request(client, "GET", "/auth/me").status_code == 401
        assert lab.login(client, name).status_code == 200
        accounts.main(["--profile", "test", "role", name, "--role", "admin"])
        assert lab.request(client, "GET", "/auth/me").status_code == 401
        assert lab.login(client, name).json()["user"]["role"] == "admin"
        accounts.main(["--profile", "test", "deactivate", name])
        assert lab.request(client, "GET", "/auth/me").status_code == 401
        assert lab.login(client, name).json()["code"] == "INVALID_CREDENTIALS"
    with lab.connect("backup") as conn:
        assert conn.execute("SELECT is_active FROM public.users WHERE id=%s", (account,)).fetchone() == (False,)
        assert conn.execute("SELECT count(*) FROM public.sessions WHERE user_id=%s AND revoked_at IS NULL", (account,)).fetchone() == (0,)


def test_generic_login_failures_and_dummy_path(auth_lab, monkeypatch):
    name, account = auth_lab.create()
    seen = []
    verify = Passwords.verify

    def spy(self, stored, password):
        seen.append(stored is None)
        return verify(self, stored, password)

    monkeypatch.setattr(Passwords, "verify", spy)
    with auth_lab.client() as client:
        unknown = auth_lab.login(client, auth_lab.prefix + "-absent")
        wrong = auth_lab.login(client, name, "wrong synthetic credential")
        with auth_lab.connect("migration") as conn:
            conn.execute("UPDATE public.users SET password_hash='malformed' WHERE id=%s", (account,))
        malformed = auth_lab.login(client, name)
    assert seen == [True, False, False]
    for response in unknown, wrong, malformed:
        assert response.status_code == 401
        assert response.json()["code"] == "INVALID_CREDENTIALS"
        assert response.json()["message"] == "Invalid credentials"
        assert "set-cookie" not in response.headers


def test_session_cookie_digest_rotation_expiry_and_logout(auth_lab):
    lab = auth_lab
    name, account = lab.create()
    with lab.client() as client:
        first = lab.login(client, name)
        raw = client.cookies["rm_session"]
        cookie = SimpleCookie(first.headers["set-cookie"])["rm_session"]
        assert cookie["path"] == "/api/v1" and cookie["httponly"] and cookie["samesite"] == "lax"
        assert cookie["max-age"] == "28800" and not cookie["domain"] and not cookie["secure"]
        assert raw not in first.text and len(raw) == 43
        assert lab.request(client, "GET", "/auth/me").json() == first.json()
        with lab.connect("backup") as conn:
            stored, duration = conn.execute(
                "SELECT token_hash,expires_at-created_at FROM public.sessions WHERE user_id=%s", (account,)
            ).fetchone()
            assert stored == sha256(raw.encode()).hexdigest() and duration == timedelta(hours=8)
        second = lab.login(client, name)
        rotated = client.cookies["rm_session"]
        assert rotated != raw and second.json()["csrf_token"] != first.json()["csrf_token"]
        old = lab.request(client, "GET", "/auth/me", headers={"Cookie": "rm_session=" + raw})
        assert old.status_code == 401 and old.json()["code"] == "AUTH_REQUIRED"
        expired_hash = sha256(rotated.encode()).hexdigest()
        with lab.connect("migration") as conn:
            conn.execute(
                "UPDATE public.sessions SET created_at=now()-interval '9h',expires_at=now()-interval '1h' WHERE token_hash=%s",
                (expired_hash,),
            )
        assert lab.request(client, "GET", "/auth/me").status_code == 401
        final = lab.login(client, name)
        final_raw = client.cookies["rm_session"]
        logout = lab.request(client, "POST", "/auth/logout", headers={
            "Origin": lab.origin, "X-CSRF-Token": final.json()["csrf_token"],
        })
        assert logout.status_code == 204 and logout.content == b""
        clear = SimpleCookie(logout.headers["set-cookie"])["rm_session"]
        assert clear["path"] == cookie["path"] and clear["samesite"] == cookie["samesite"]
        assert bool(clear["httponly"]) and not clear["domain"] and clear["max-age"] == "0"
        assert lab.request(client, "GET", "/auth/me", headers={"Cookie": "rm_session=" + final_raw}).status_code == 401
    with lab.connect("backup") as conn:
        assert conn.execute("SELECT count(*) FROM public.sessions WHERE user_id=%s AND revoked_at IS NULL AND expires_at>now()", (account,)).fetchone() == (0,)


@pytest.mark.parametrize("action", ["reset", "deactivate"])
def test_concurrent_account_change_invalidates_in_flight_password_verification(auth_lab, monkeypatch, action):
    lab = auth_lab
    name, account = lab.create()
    signal, release = Event(), Event()
    original = Passwords.verify

    def verify(self, stored, password):
        result = original(self, stored, password)
        signal.set()
        if not release.wait(8):
            raise RuntimeError("Test did not release verifier")
        return result

    monkeypatch.setattr(Passwords, "verify", verify)
    with lab.client() as client, ThreadPoolExecutor(1) as executor:
        future = executor.submit(lab.login, client, name)
        try:
            assert signal.wait(8)
            assert client.app.state.database.engine.pool.checkedout() == 0
            params = {"password_hash": Passwords(dummy=False).hash(lab.secret + " rotated")} if action == "reset" else {}
            lab.operation(action, name, **params)
        finally:
            release.set()
        response = future.result(timeout=10)
        assert response.status_code == 401 and "set-cookie" not in response.headers
    with lab.connect("backup") as conn:
        assert conn.execute("SELECT count(*) FROM public.sessions WHERE user_id=%s", (account,)).fetchone() == (0,)


def test_cross_account_rotation_uses_consistent_lock_order(auth_lab):
    lab = auth_lab
    one, _ = lab.create("one")
    two, _ = lab.create("two")
    with lab.client() as client, ThreadPoolExecutor(2) as executor:
        assert lab.login(client, one).status_code == 200
        token_one = client.cookies["rm_session"]
        client.cookies.clear()
        assert lab.login(client, two).status_code == 200
        token_two = client.cookies["rm_session"]
        client.cookies.clear()
        def rotate(name, prior):
            return lab.login(client, name, headers={"Origin": lab.origin, "Cookie": "rm_session=" + prior})
        cross = [executor.submit(rotate, one, token_two), executor.submit(rotate, two, token_one)]
        assert [future.result(timeout=10).status_code for future in cross] == [200, 200]
        for prior in (token_one, token_two):
            assert lab.request(client, "GET", "/auth/me", headers={"Cookie": "rm_session=" + prior}).status_code == 401


def test_real_login_lock_timeout_uses_shared_503(auth_lab):
    lab = auth_lab
    name, account = lab.create()
    with lab.connect("migration") as raw, lab.client(db_lock_timeout_ms=200) as client:
        engine = create_engine("postgresql+psycopg://", creator=lambda: raw, poolclass=StaticPool)
        try:
            with DatabaseSession(engine) as blocker:
                lock_accounts(blocker, account)
                denied = lab.login(client, name)
        finally:
            engine.dispose(close=False)
        assert denied.status_code == 503
        assert denied.json()["code"] == "DEPENDENCY_UNAVAILABLE"
        assert "set-cookie" not in denied.headers
    with lab.connect("backup") as backup:
        assert backup.execute("SELECT count(*) FROM public.sessions WHERE user_id=%s", (account,)).fetchone() == (0,)
        assert backup.execute(
            "SELECT outcome FROM public.audit_events WHERE action='login' AND request_id=%s",
            (denied.headers["X-Request-ID"],),
        ).fetchall() == [("failed",)]


@pytest.mark.parametrize("action", ["login", "logout"])
def test_real_audit_insert_failure_rolls_back_session_mutation(auth_lab, action):
    lab = auth_lab
    name, account = lab.create()
    trigger = sql.Identifier("wp02_" + uuid4().hex)
    function = sql.Identifier("public", "wp02_" + uuid4().hex)
    with lab.client() as client:
        first = lab.login(client, name)
        assert first.status_code == 200
        with lab.connect("migration") as conn:
            conn.execute(sql.SQL(
                "CREATE FUNCTION {}() RETURNS trigger LANGUAGE plpgsql AS "
                "$$ BEGIN RAISE check_violation; END $$"
            ).format(function))
            conn.execute(sql.SQL(
                "CREATE TRIGGER {} BEFORE INSERT ON public.audit_events FOR EACH ROW WHEN "
                "(NEW.action = {} AND NEW.outcome = 'success' AND NEW.actor_id = {}::uuid) EXECUTE FUNCTION {}()"
            ).format(trigger, sql.Literal(action), sql.Literal(str(account)), function))
        try:
            if action == "login":
                response = lab.login(client, name)
            else:
                response = lab.request(client, "POST", "/auth/logout", headers={
                    "Origin": lab.origin, "X-CSRF-Token": first.json()["csrf_token"],
                })
            assert response.status_code == 500 and response.json()["code"] == "INTERNAL_ERROR"
            assert "set-cookie" not in response.headers
            assert lab.request(client, "GET", "/auth/me").status_code == 200
            with lab.connect("backup") as conn:
                assert conn.execute("SELECT count(*) FROM public.sessions WHERE user_id=%s", (account,)).fetchone() == (1,)
                assert conn.execute(
                    "SELECT outcome FROM public.audit_events WHERE action=%s AND request_id=%s",
                    (action, response.headers["X-Request-ID"]),
                ).fetchall() == [("failed",)]
        finally:
            with lab.connect("migration") as conn:
                conn.execute(sql.SQL("DROP TRIGGER {} ON public.audit_events").format(trigger))
                conn.execute(sql.SQL("DROP FUNCTION {}()").format(function))
