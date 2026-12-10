import csv
from pathlib import Path
import secrets
from time import monotonic
from uuid import uuid4

from fastapi.testclient import TestClient
import psycopg
import pytest
from sqlalchemy import text
from sqlalchemy.exc import DBAPIError, TimeoutError

from app.core.database import Database, DatabaseTargetError, REVISION
from app.main import create_app
from app.modules.operations.service import audit_denial, write_audit

pytestmark = pytest.mark.integration
BASE = "http://127.0.0.1:8000"


@pytest.fixture
def database(dedicated_test):
    settings, _ = dedicated_test
    db = Database(settings)
    try:
        yield db
    finally:
        db.engine.dispose()


@pytest.fixture
def user_and_session(dedicated_test):
    _, connect = dedicated_test
    user, session = uuid4(), uuid4()
    with connect("migration") as connection:
        connection.execute(
            "INSERT INTO public.users (id, username, password_hash, role) VALUES (%s, %s, %s, 'researcher')",
            (user, f"synthetic-{user.hex}", "synthetic-inactive-login-canary"),
        )
        connection.execute(
            "INSERT INTO public.sessions (id, user_id, token_hash, expires_at) "
            "VALUES (%s, %s, %s, now() + interval '1 hour')",
            (session, user, secrets.token_hex(32)),
        )
    try:
        yield user, session
    finally:
        with connect("migration") as connection:
            connection.execute("DELETE FROM public.audit_events WHERE actor_id = %s", (user,))
            connection.execute("DELETE FROM public.sessions WHERE id = %s", (session,))
            connection.execute("DELETE FROM public.users WHERE id = %s", (user,))


def test_physical_schema_and_grant_layout(dedicated_test):
    _, connect = dedicated_test
    reference = Path(__file__).resolve().parents[3] / (
        "docs/resistmap/04_backend_architecture/BE-03_Physical_Schema_Dictionary.csv"
    )
    tables = {"users", "sessions", "audit_events"}
    with reference.open(encoding="utf-8-sig", newline="") as src:
        expected = {
            (r["table"], r["column"], {"timestamptz": "timestamp with time zone"}.get(r["postgres_type"], r["postgres_type"]), r["nullable"].upper())
            for r in csv.DictReader(src) if r["table"] in tables
        }
    with connect("migration") as connection:
        actual = connection.execute(
            "SELECT table_name, column_name, data_type, is_nullable FROM information_schema.columns "
            "WHERE table_schema='public'"
        ).fetchall()
        assert {row[0] for row in actual} == tables | {"alembic_version"}
        assert {row for row in actual if row[0] in tables} == expected
        assert len(expected) == 21
        indexes = {
            row[0] for row in connection.execute("SELECT indexname FROM pg_indexes WHERE schemaname='public'")
        }
        assert {
            "users_username_key", "sessions_token_hash_key", "ix_sessions_user_expiry",
            "ix_audit_resource_time", "ix_audit_time_id",
        } <= indexes
        assert connection.execute("SELECT version_num FROM public.alembic_version").fetchall() == [(REVISION,)]
        constraints = connection.execute(
            "SELECT conname FROM pg_constraint WHERE connamespace='public'::regnamespace"
        ).fetchall()
        assert {"ck_users_role", "ck_sessions_expiry", "ck_audit_outcome",
                "sessions_user_id_fkey", "audit_events_actor_id_fkey"} <= {row[0] for row in constraints}


@pytest.mark.parametrize("statement", [
    "CREATE TABLE public.synthetic_denied (id int)",
    "ALTER TABLE public.users ADD COLUMN synthetic_denied int",
    "DROP TABLE public.sessions",
    "UPDATE public.audit_events SET outcome='denied'",
    "DELETE FROM public.audit_events",
    "TRUNCATE public.audit_events",
    "SET ROLE rm_test_migration",
])
def test_runtime_grants_reject(statement, dedicated_test):
    _, connect = dedicated_test
    with connect("runtime") as connection:
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            connection.execute(statement)
        connection.rollback()


@pytest.mark.parametrize(("role", "statement"), [
    ("import", "SELECT 1 FROM public.users"), ("backup", "DELETE FROM public.sessions"),
])
def test_other_identities_have_disjoint_permissions(role, statement, dedicated_test):
    _, connect = dedicated_test
    with connect(role) as connection:
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            connection.execute(statement)
        connection.rollback()


def test_runtime_timeouts_and_cluster_identity(dedicated_test, database):
    with database.transaction() as session:
        for setting, value in (
            ("statement_timeout", "10s"), ("lock_timeout", "2s"),
            ("idle_in_transaction_session_timeout", "15s"),
        ):
            assert session.execute(
                text("SELECT current_setting(:setting)"), {"setting": setting}
            ).scalar_one() == value
        assert not session.execute(text(
            "SELECT has_database_privilege(current_user, 'resistmap_dev', 'CONNECT')"
        )).scalar_one()
    settings, _ = dedicated_test
    wrong = Database(settings.model_copy(update={"db_system_identifier": "1000000000000000"}))
    try:
        with pytest.raises(DatabaseTargetError), wrong.engine.connect():
            pytest.fail("An unexpected cluster must be rejected")
    finally:
        wrong.engine.dispose()


def test_health_schema_revision_and_core_independence(dedicated_test):
    settings, connect = dedicated_test
    with TestClient(create_app(settings), base_url=BASE) as client:
        assert client.get("/api/v1/health/live").json() == {"status": "ok"}
        assert client.get("/api/v1/health/ready").json() == {"status": "ok"}
        with connect("migration") as connection:
            connection.execute("UPDATE public.alembic_version SET version_num = 'synthetic_mismatch'")
        try:
            response = client.get("/api/v1/health/ready")
            assert response.status_code == 503
            assert response.json() == {
                "code": "DEPENDENCY_UNAVAILABLE", "message": "Core dependency unavailable",
                "request_id": response.headers["X-Request-ID"], "details": [],
            }
            assert client.get("/api/v1/health/live").status_code == 200
        finally:
            with connect("migration") as connection:
                connection.execute("UPDATE public.alembic_version SET version_num = %s WHERE version_num='synthetic_mismatch'", (REVISION,))


def test_success_and_failure_share_transaction(database, dedicated_test, user_and_session):
    _, connect = dedicated_test
    user, session_id = user_and_session
    update = text("UPDATE public.sessions SET revoked_at=now() WHERE id=:id")
    read = "SELECT revoked_at IS NOT NULL FROM public.sessions WHERE id=%s"
    with pytest.raises(DBAPIError) as failure, database.transaction() as session:
        session.execute(update, {"id": session_id})
        write_audit(session, action="foundation_verify", outcome="success", actor_id=uuid4())
    assert failure.value.orig.sqlstate == "23503"
    with connect("backup") as reader:
        assert reader.execute(read, (session_id,)).fetchone() == (False,)
    with database.transaction() as session:
        session.execute(update, {"id": session_id})
        write_audit(session, action="foundation_verify", outcome="success", actor_id=user, resource_id=session_id)
    with connect("backup") as reader:
        assert reader.execute(read, (session_id,)).fetchone() == (True,)
        assert reader.execute(
            "SELECT action, outcome, metadata, resource_id FROM public.audit_events WHERE actor_id=%s",
            (user,),
        ).fetchall() == [("foundation_verify", "success", {}, str(session_id))]


def test_database_lock_and_statement_limits(database, dedicated_test, user_and_session):
    _, connect = dedicated_test
    _, session_id = user_and_session
    with connect("migration") as blocker:
        blocker.execute("SELECT id FROM public.sessions WHERE id=%s FOR UPDATE", (session_id,))
        started = monotonic()
        with pytest.raises(DBAPIError) as failure, database.transaction() as session:
            session.execute(text("UPDATE public.sessions SET revoked_at=now() WHERE id=:id"), {"id": session_id})
        assert failure.value.orig.sqlstate == "55P03"
        lock_elapsed = monotonic() - started
        assert 1.5 <= lock_elapsed < 6
        print(f"Configured lock limit: {lock_elapsed:.2f}s")
    with pytest.raises(DBAPIError) as failure, database.transaction() as session:
        session.execute(text("SET LOCAL statement_timeout = 200"))
        started = monotonic()
        session.execute(text("SELECT pg_sleep(1)"))
    assert failure.value.orig.sqlstate == "57014"
    elapsed = monotonic() - started
    assert 0.15 <= elapsed < 2
    print(f"Bounded statement simulation: {elapsed:.2f}s")


def test_synthetic_disk_full_rolls_back(database, dedicated_test, user_and_session):
    _, connect = dedicated_test
    _, session_id = user_and_session
    with pytest.raises(DBAPIError) as failure, database.transaction() as session:
        session.execute(text("UPDATE public.sessions SET revoked_at=now() WHERE id=:id"), {"id": session_id})
        # Raise the real PostgreSQL error class on the disposable database without
        # allocating disk, changing host settings, or exhausting shared resources.
        session.execute(text("DO $$ BEGIN RAISE SQLSTATE '53100'; END $$"))
    assert failure.value.orig.sqlstate == "53100"
    with connect("backup") as reader:
        assert reader.execute(
            "SELECT revoked_at FROM public.sessions WHERE id=%s", (session_id,)
        ).fetchone() == (None,)


def test_pool_exhaustion_preserves_denial(dedicated_test, caplog):
    settings, _ = dedicated_test
    db = Database(settings.model_copy(update={"db_pool_size": 1, "db_pool_timeout_seconds": 1}))
    try:
        with db.engine.connect():
            started = monotonic()
            with pytest.raises(TimeoutError):
                with db.engine.connect():
                    pytest.fail("Pool should be exhausted")
            elapsed = monotonic() - started
            assert 0.8 <= elapsed < 3
            print(f"Pool bound: {elapsed:.2f}s")
            with pytest.raises(PermissionError):
                try:
                    raise PermissionError("private-canary")
                except PermissionError:
                    audit_denial(db, action="foundation_verify")
                    raise
        assert "denial_audit_unavailable" in caplog.text
        assert "private-canary" not in caplog.text
    finally:
        db.engine.dispose()
