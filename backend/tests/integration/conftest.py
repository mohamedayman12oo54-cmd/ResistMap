from contextlib import contextmanager
from dataclasses import dataclass, field
import secrets
from uuid import UUID, uuid4

from fastapi.testclient import TestClient
from psycopg import sql
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.cli.accounts import change_account
from app.cli._evidence_db import engine_for
from app.main import create_app
from app.modules.access.passwords import Passwords
from app.modules.evidence.fixtures import approved_fixture
from app.modules.evidence.importer import import_fixture
from app.modules.evidence.registration import register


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


@dataclass
class EvidenceLab:
    connect: object
    actor: str
    migration: object
    importer: object

    def register(self, fixture):
        with Session(self.migration) as session, session.begin():
            return register(session, fixture, self.actor, uuid4())[0]

    def run(self, fixture):
        request_id = self.request_id()
        return import_fixture(self.importer, fixture, self.actor, request_id)

    def request_id(self):
        request_id = uuid4()
        self.requests.add(str(request_id))
        return request_id

    requests: set = field(default_factory=set)


@pytest.fixture
def evidence_lab(auth_lab):
    actor, actor_id = auth_lab.create("evidence", role="admin")
    namespace = approved_fixture("genome").namespace
    with auth_lab.connect("migration") as connection:
        if connection.execute("SELECT 1 FROM public.data_sources WHERE namespace=%s", (namespace,)).fetchone():
            pytest.fail("Synthetic namespace already exists; refusing to touch existing test evidence")
    lab = None
    try:
        with engine_for("test", "migration") as migration, engine_for("test", "import") as importer:
            lab = EvidenceLab(auth_lab.connect, actor, migration, importer)
            yield lab
    finally:
        with auth_lab.connect("migration") as connection:
            rows = connection.execute(
                "SELECT r.id FROM public.dataset_releases r JOIN public.data_sources s ON s.id=r.source_id "
                "WHERE s.namespace=%s", (namespace,),
            )
            releases = [row[0] for row in rows]
            if releases:
                records = [row[0] for row in connection.execute(
                    "SELECT id FROM public.source_records WHERE release_id=ANY(%s)", (releases,),
                )]
                connection.execute(
                    "DELETE FROM public.source_corrections WHERE old_record_id=ANY(%s) OR new_record_id=ANY(%s)",
                    (records, records),
                )
                for table in ("data_quality_flags", "identifier_claims", "ast_observations", "genome_metadata"):
                    connection.execute(sql.SQL(
                        "DELETE FROM public.{} WHERE source_record_id=ANY(%s)"
                    ).format(sql.Identifier(table)), (records,))
                connection.execute("DELETE FROM public.source_records WHERE release_id=ANY(%s)", (releases,))
                connection.execute("DELETE FROM public.import_runs WHERE release_id=ANY(%s)", (releases,))
                connection.execute("DELETE FROM public.usage_decisions WHERE release_id=ANY(%s)", (releases,))
                connection.execute("DELETE FROM public.dataset_releases WHERE id=ANY(%s)", (releases,))
            connection.execute("DELETE FROM public.data_sources WHERE namespace=%s", (namespace,))
            connection.execute(
                "DELETE FROM public.audit_events WHERE actor_id=%s AND action LIKE 'evidence_%%'", (actor_id,),
            )
            if lab is not None and lab.requests:
                connection.execute(
                    "DELETE FROM public.audit_events WHERE request_id=ANY(%s)", (list(lab.requests),),
                )
