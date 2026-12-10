from contextlib import contextmanager
from dataclasses import dataclass, field
import secrets
from uuid import UUID, uuid4

from fastapi.testclient import TestClient
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.cli.accounts import change_account
from app.main import create_app
from app.modules.access.passwords import Passwords


@dataclass
class AuthLab:
    settings: object
    connect: object
    prefix: str = field(default_factory=lambda: "wp02-" + uuid4().hex)
    secret: str = field(default_factory=lambda: "test passphrase " + secrets.token_hex(16), repr=False)
    tracked_requests: set = field(default_factory=set)
    origin = "http://127.0.0.1:8000"

    def operation(self, action, name, **values):
        request_id = str(uuid4())
        self.tracked_requests.add(request_id)
        with self.connect("migration") as raw:
            engine = create_engine(
                "postgresql+psycopg://", creator=lambda: raw, poolclass=StaticPool, hide_parameters=True,
            )
            try:
                with Session(engine) as session, session.begin():
                    return change_account(session, action, name, request_id=request_id, **values)
            finally:
                engine.dispose(close=False)

    def create(self, suffix="one", role="researcher"):
        name = f"{self.prefix}-{suffix}"
        return name, self.operation(
            "provision", name, role=role, password_hash=Passwords(dummy=False).hash(self.secret),
        )

    @contextmanager
    def client(self, **overrides):
        app = create_app(self.settings.model_copy(update=overrides))
        with TestClient(app, base_url=self.origin, client=("127.0.0.1", 45001)) as client:
            yield client

    def request(self, client, method, path, **kwargs):
        response = client.request(method, "/api/v1" + path, **kwargs)
        self.tracked_requests.add(str(UUID(response.headers["X-Request-ID"])))
        return response

    def login(self, client, name, password=None, **kwargs):
        return self.request(
            client, "POST", "/auth/login", json={"username": name, "password": password or self.secret},
            headers=kwargs.pop("headers", {"Origin": self.origin}), **kwargs,
        )

    def cleanup(self):
        with self.connect("migration") as conn:
            ids = [row[0] for row in conn.execute(
                "SELECT id FROM public.users WHERE username LIKE %s", (self.prefix + "-%",),
            )]
            if self.tracked_requests:
                conn.execute("DELETE FROM public.audit_events WHERE request_id = ANY(%s)", (list(self.tracked_requests),))
            if ids:
                conn.execute(
                    "DELETE FROM public.audit_events WHERE actor_id = ANY(%s) OR resource_id = ANY(%s)",
                    (ids, [str(item) for item in ids]),
                )
                conn.execute("DELETE FROM public.sessions WHERE user_id = ANY(%s)", (ids,))
                conn.execute("DELETE FROM public.users WHERE id = ANY(%s)", (ids,))


@pytest.fixture
def auth_lab(dedicated_test):
    lab = AuthLab(*dedicated_test)
    try:
        yield lab
    finally:
        lab.cleanup()
