import csv
from datetime import UTC, datetime, timedelta
from pathlib import Path
import secrets
from uuid import uuid4

from alembic.autogenerate import compare_metadata
from alembic.migration import MigrationContext
import pytest
from sqlalchemy import create_engine, inspect, select
from sqlalchemy.dialects import postgresql
from sqlalchemy.pool import StaticPool

from app.core.database import Database
from app.core.models import Base
from app.modules.access.models import Session, User
from app.modules.evidence.models import EVIDENCE_TABLES
from app.modules.identity.models import IDENTITY_TABLES
from app.modules.operations.models import AuditEvent
from app.modules.output.models import OUTPUT_TABLES
from app.modules.research.models import RESEARCH_TABLES
from app.modules.review.models import REVIEW_TABLES

pytestmark = pytest.mark.integration
TABLES = {"users", "sessions", "audit_events"}


def test_metadata_matches_dictionary_and_catalog(dedicated_test):
    assert set(Base.metadata.tables) == {f"public.{name}" for name in TABLES} | {
        entity.__table__.fullname
        for entity in (*EVIDENCE_TABLES, *RESEARCH_TABLES, *IDENTITY_TABLES, *REVIEW_TABLES, *OUTPUT_TABLES)
    }
    path = Path(__file__).resolve().parents[3] / (
        "docs/resistmap/04_backend_architecture/BE-03_Physical_Schema_Dictionary.csv"
    )
    with path.open(encoding="utf-8-sig", newline="") as src:
        expected = {
            (row["table"], row["column"], row["postgres_type"], row["nullable"] == "yes")
            for row in csv.DictReader(src) if row["table"] in TABLES
        }
    dialect = postgresql.dialect()
    columns = set()
    for table in Base.metadata.tables.values():
        if table.name not in TABLES:
            continue
        for column in table.columns:
            sql_type = column.type.compile(dialect=dialect).lower()
            if sql_type == "timestamp with time zone":
                sql_type = "timestamptz"
            columns.add((table.name, column.name, sql_type, column.nullable))
    assert columns == expected
    assert len(columns) == 21
    assert AuditEvent.audit_metadata.property.columns[0].name == "metadata"

    _, connect = dedicated_test
    with connect("migration") as raw:
        engine = create_engine(
            "postgresql+psycopg://", creator=lambda: raw, poolclass=StaticPool,
            hide_parameters=True,
        )
        try:
            with engine.connect() as connection:
                context = MigrationContext.configure(connection, opts={
                    "include_schemas": True, "version_table_schema": "public",
                    "compare_type": True, "compare_server_default": True,
                    "include_name": lambda name, kind, _: kind != "schema" or name == "public",
                })
                assert compare_metadata(context, Base.metadata) == []
                checks = inspect(connection)
                for table in Base.metadata.tables.values():
                    if table.name not in TABLES:
                        continue
                    assert checks.get_pk_constraint(table.name, schema="public")["constrained_columns"] == [
                        column.name for column in table.primary_key.columns
                    ]
                    for constraint in checks.get_check_constraints(table.name, schema="public"):
                        declared = next(item for item in table.constraints if item.name == constraint["name"])
                        for token in {
                            "ck_users_role": ("role", "'admin'", "'researcher'"),
                            "ck_sessions_expiry": ("expires_at > created_at",),
                            "ck_audit_outcome": ("outcome", "'success'", "'denied'", "'failed'"),
                        }[declared.name]:
                            assert token in constraint["sqltext"] and token in str(declared.sqltext)
                assert {
                    check["name"] for table in TABLES
                    for check in checks.get_check_constraints(table, schema="public")
                } == {"ck_users_role", "ck_sessions_expiry", "ck_audit_outcome"}
        finally:
            # The verified fixture owns the underlying connection.
            engine.dispose(close=False)


def test_runtime_orm_session_and_append_only_audit(dedicated_test):
    configuration, connect = dedicated_test
    user_id, session_id, audit_id = uuid4(), uuid4(), uuid4()
    with connect("migration") as migration:
        migration.execute(
            "INSERT INTO public.users (id, username, password_hash, role, is_active) "
            "VALUES (%s,%s,'synthetic-disabled','researcher',false)",
            (user_id, f"synthetic-orm-{user_id.hex}"),
        )
    database = Database(configuration)
    try:
        with database.transaction() as runtime:
            assert runtime.get(User, user_id).is_active is False
            record = Session(
                id=session_id, user_id=user_id, token_hash=secrets.token_hex(32),
                expires_at=datetime.now(UTC) + timedelta(hours=1),
            )
            runtime.add(record)
            runtime.add(AuditEvent(
                id=audit_id, actor_id=user_id, action="foundation_verify",
                resource_type="foundation", outcome="success", audit_metadata={},
            ))
            runtime.flush()
            assert record.created_at is not None
        with database.transaction() as runtime:
            current = runtime.scalar(select(Session).where(Session.id == session_id))
            current.revoked_at = datetime.now(UTC)
        with connect("backup") as backup:
            assert backup.execute(
                "SELECT metadata, created_at IS NOT NULL FROM public.audit_events WHERE id=%s", (audit_id,)
            ).fetchone() == ({}, True)
            assert backup.execute(
                "SELECT revoked_at IS NOT NULL FROM public.sessions WHERE id=%s", (session_id,)
            ).fetchone() == (True,)
    finally:
        database.engine.dispose()
        with connect("migration") as migration:
            migration.execute("DELETE FROM public.audit_events WHERE id=%s", (audit_id,))
            migration.execute("DELETE FROM public.sessions WHERE id=%s", (session_id,))
            migration.execute("DELETE FROM public.users WHERE id=%s", (user_id,))
