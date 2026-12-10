from contextlib import nullcontext
import json
import secrets
from time import monotonic
from uuid import UUID, uuid4

from fastapi.testclient import TestClient
import pytest
from sqlalchemy import event, text

from app.main import create_app
from app.modules.operations.service import write_audit

pytestmark = pytest.mark.integration
BASE = "http://127.0.0.1:8000"
PROBE_ROUTE = "/_test/wp01-database-failure"


@pytest.mark.parametrize(("case", "status", "sqlstate"), [
    ("pool", 503, None),
    ("lock", 503, "55P03"),
    ("statement", 503, "57014"),
    ("disconnect", 503, "57P01"),
    ("audit_integrity", 500, "23503"),
    ("invalid_sql", 500, "42601"),
])
def test_database_failure_through_shared_http_mapping(
    case, status, sqlstate, dedicated_test, user_and_session, caplog,
):
    settings, connect = dedicated_test
    user, session_id = user_and_session
    settings = settings.model_copy(update={"db_pool_size": 1, "db_pool_timeout_seconds": 1})
    app = create_app(settings)
    canary = "synthetic_request_value_" + secrets.token_hex(16)
    observed = []

    @app.get(PROBE_ROUTE, include_in_schema=False)
    def probe():
        with app.state.database.transaction() as session:
            if case == "pool":
                session.execute(text("SELECT 1"))
            elif case == "invalid_sql":
                session.execute(text("SELECT :payload, FROM public.sessions"), {"payload": canary})
            else:
                session.execute(text("SET LOCAL lock_timeout = 200"))
                session.execute(
                    text("UPDATE public.sessions SET revoked_at=now() "
                         "WHERE id=:id AND CAST(:payload AS text) IS NOT NULL"),
                    {"id": session_id, "payload": canary},
                )
                if case == "statement":
                    session.execute(text("SET LOCAL statement_timeout = 200"))
                    session.execute(text("SELECT pg_sleep(1)"))
                elif case == "audit_integrity":
                    write_audit(session, action="foundation_verify", outcome="success", actor_id=uuid4())
                elif case == "disconnect":
                    pid = session.execute(text("SELECT pg_backend_pid()")).scalar_one()
                    # Signal only the backend obtained from this test transaction.
                    # Both connections use the same guarded disposable runtime role.
                    with connect("runtime") as signal:
                        assert signal.execute(
                            "SELECT pg_terminate_backend(pid, 2000) FROM pg_stat_activity "
                            "WHERE pid=%s AND datname=current_database() AND usename=current_user "
                            "AND pid<>pg_backend_pid()", (pid,),
                        ).fetchone() == (True,)
                    session.execute(text("SELECT 1"))

    with caplog.at_level("INFO", logger="resistmap"):
        with TestClient(app, base_url=BASE) as client:
            engine = app.state.database.engine

            @event.listens_for(engine, "handle_error")
            def capture(context):
                observed.append((context.original_exception.sqlstate, context.is_disconnect))

            resource = engine.connect() if case == "pool" else (
                connect("migration") if case == "lock" else nullcontext()
            )
            with resource as blocker:
                if case == "lock":
                    blocker.execute("SELECT id FROM public.sessions WHERE id=%s FOR UPDATE", (session_id,))
                started = monotonic()
                response = client.get(PROBE_ROUTE, params={"synthetic": canary})
                elapsed = monotonic() - started

    assert response.status_code == status
    request_id = response.headers["X-Request-ID"]
    assert UUID(request_id).version == 4
    assert response.headers["Cache-Control"] == "no-store"
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.json() == {
        "code": "DEPENDENCY_UNAVAILABLE" if status == 503 else "INTERNAL_ERROR",
        "message": "Core dependency unavailable" if status == 503 else "Unexpected application failure",
        "request_id": request_id,
        "details": [],
    }
    request_events = [
        json.loads(record.message) for record in caplog.records if record.name == "resistmap"
    ]
    assert any(
        item["request_id"] == request_id and item["error_code"] == response.json()["code"]
        for item in request_events if item.get("event") == "http_request"
    )
    assert all(value not in caplog.text + response.text for value in (
        canary, "public.sessions", "postgresql+psycopg://", "Traceback",
    ))
    if case == "disconnect":
        assert any(disconnected and state in {sqlstate, None} for state, disconnected in observed)
    elif case == "pool":
        assert not observed
        assert 0.8 <= elapsed < 4
    else:
        assert (sqlstate, False) in observed
    with connect("backup") as backup:
        assert backup.execute(
            "SELECT revoked_at FROM public.sessions WHERE id=%s", (session_id,)
        ).fetchone() == (None,)
        assert backup.execute(
            "SELECT count(*) FROM public.audit_events WHERE actor_id=%s", (user,)
        ).fetchone() == (0,)
    print(f"Shared database HTTP mapping: {case} -> {status}; elapsed {elapsed:.2f}s")
