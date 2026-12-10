from contextlib import contextmanager
import secrets
from uuid import uuid4

import pytest
from sqlalchemy.engine import make_url

from app.cli.cluster import Cluster
from app.core.config import Settings, load_settings
from app.core.database import verify_target


@pytest.fixture
def local_settings():
    return Settings(
        database_url=f"postgresql+psycopg://rm_test_runtime:{secrets.token_hex(32)}@127.0.0.1:5434/resistmap_test",
        db_system_identifier="1234567890123456789", csrf_hmac_key=secrets.token_hex(32),
        allowed_origins=["http://127.0.0.1:8000"],
    )


@pytest.fixture(scope="session")
def dedicated_test():
    cluster = Cluster()
    identifier = cluster.verify_live()
    settings = load_settings(cluster.runtime / "runtime-test.env")
    url = make_url(settings.database_url.get_secret_value())
    if (
        url.database != "resistmap_test" or url.username != "rm_test_runtime"
        or settings.db_system_identifier != identifier
    ):
        pytest.fail("Disposable test target did not verify")

    @contextmanager
    def connect(role):
        user = f"rm_test_{role}"
        with cluster.connect("resistmap_test", user) as connection:
            verify_target(connection, database="resistmap_test", role=user, system_identifier=identifier)
            yield connection

    return settings, connect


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
