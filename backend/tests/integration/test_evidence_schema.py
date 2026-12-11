import csv
from pathlib import Path
from uuid import uuid4

from alembic import command
from alembic.config import Config
import psycopg
from psycopg import sql
import pytest
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool

from app.cli.cluster import ADMIN, Cluster
from app.core.database import REVISION, verify_target
from app.modules.operations.service import CORE_COLUMNS

pytestmark = pytest.mark.integration
BACKEND = Path(__file__).resolve().parents[2]


def test_cumulative_schema_dictionary_and_exact_collation(dedicated_test):
    _, connect = dedicated_test
    with (BACKEND.parent / "docs/resistmap/04_backend_architecture/BE-03_Physical_Schema_Dictionary.csv").open(
        encoding="utf-8-sig", newline="",
    ) as stream:
        expected = {
            (entry["table"], entry["column"], entry["postgres_type"], entry["nullable"].upper())
            for entry in csv.DictReader(stream) if entry["table"] in CORE_COLUMNS
        }
    with connect("migration") as connection:
        assert connection.execute("SELECT version_num FROM public.alembic_version").fetchall() == [(REVISION,)]
        columns = connection.execute(
            "SELECT table_name,column_name,data_type,is_nullable,collation_name,udt_name FROM information_schema.columns "
            "WHERE table_schema='public' AND table_name<>'alembic_version'"
        ).fetchall()
        actual = {
            (table, column, "text COLLATE \"C\"" if collation == "C" else
             "uuid[]" if (kind, udt) == ("ARRAY", "_uuid") else
             {"timestamp with time zone": "timestamptz"}.get(kind, kind), nullable)
            for table, column, kind, nullable, collation, udt in columns
        }
        assert len(CORE_COLUMNS) == 18 and len(actual) == 150 and actual == expected
        check = connection.execute(
            "SELECT pg_get_indexdef(indexrelid) FROM pg_index WHERE indexrelid='public.uq_import_success'::regclass"
        ).fetchone()[0]
        assert "'succeeded'" in check and "WHERE" in check
        assert not connection.execute(
            "SELECT indisunique FROM pg_index WHERE indexrelid='public.ix_record_release_digest'::regclass"
        ).fetchone()[0]
        names = set(connection.execute(
            "SELECT tgname FROM pg_trigger WHERE NOT tgisinternal AND tgrelid IN "
            "(SELECT oid FROM pg_class WHERE relnamespace='public'::regnamespace)"
        ).fetchall())
        assert {("usage_parent",), ("import_transition",), ("record_import",), ("genome_kind",),
                ("ast_kind",), ("correction_cycle",)} <= names
    with connect("backup") as connection:
        assert connection.execute("SELECT count(*) >= 0 FROM public.source_records").fetchone() == (True,)


@pytest.mark.parametrize(("role", "statement"), [
    ("runtime", "UPDATE public.source_records SET row_ordinal=1"),
    ("runtime", "DELETE FROM public.source_records"),
    ("runtime", "INSERT INTO public.source_records DEFAULT VALUES"),
    ("runtime", "DELETE FROM public.usage_decisions"),
    ("runtime", "UPDATE public.usage_decisions SET status='allowed'"),
    ("runtime", "INSERT INTO public.usage_decisions DEFAULT VALUES"),
    ("runtime", "UPDATE public.dataset_releases SET snapshot_key='invalid'"),
    ("runtime", "INSERT INTO public.source_corrections DEFAULT VALUES"),
    ("runtime", "DELETE FROM public.audit_events"),
    ("runtime", "UPDATE public.audit_events SET outcome='success'"),
    ("runtime", "CREATE TABLE public.wp04_forbidden_ddl (id integer)"),
    ("runtime", "SELECT public.rm_evidence_import_audit('evidence_import','denied',NULL,NULL,NULL)"),
    ("runtime", "SELECT public.rm_evidence_operator('synthetic')"),
    ("import", "SELECT password_hash FROM public.users"),
    ("import", "SELECT token_hash FROM public.sessions"),
    ("import", "UPDATE public.dataset_releases SET file_sha256='changed'"),
    ("import", "INSERT INTO public.usage_decisions DEFAULT VALUES"),
    ("import", "UPDATE public.import_runs SET parser_version='changed'"),
    ("import", "INSERT INTO public.audit_events DEFAULT VALUES"),
    ("import", "DELETE FROM public.audit_events"),
    ("backup", "DELETE FROM public.source_records"),
])
def test_restricted_grants_are_enforced(role, statement, dedicated_test):
    _, connect = dedicated_test
    with connect(role) as connection:
        with pytest.raises(psycopg.errors.InsufficientPrivilege) as denial:
            connection.execute(statement)
        assert denial.value.sqlstate == "42501"
        connection.rollback()


def test_empty_dedicated_rehearsal_and_forward_upgrade():
    cluster = Cluster()
    identity = cluster.verify_live()
    target = "resistmap_test_wp03_" + uuid4().hex[:16]
    database = sql.Identifier(target)
    role = "rm_test_migration"
    with cluster.connect("postgres", ADMIN, autocommit=True) as admin:
        verify_target(admin, database="postgres", role=ADMIN, system_identifier=identity)
        admin.execute(sql.SQL("CREATE DATABASE {} OWNER {} TEMPLATE template0").format(database, sql.Identifier(role)))
        try:
            admin.execute(sql.SQL("REVOKE ALL ON DATABASE {} FROM PUBLIC").format(database))
            with cluster.connect(target, ADMIN) as setup:
                verify_target(setup, database=target, role=ADMIN, system_identifier=identity)
                setup.execute("REVOKE ALL ON SCHEMA public FROM PUBLIC")
            with cluster.connect(target, role) as raw:
                verify_target(raw, database=target, role=role, system_identifier=identity)
                raw.rollback()
                engine = create_engine("postgresql+psycopg://", creator=lambda: raw, poolclass=StaticPool)
                try:
                    marker = uuid4()
                    case_marker = uuid4()
                    owner_marker = uuid4()
                    for revision, count in (
                        ("0001_foundation", 4), ("0002_evidence", 14), ("0003_research", 17),
                        ("0004_identity", 19), (REVISION, 19),
                    ):
                        with engine.begin() as connection:
                            config = Config(str(BACKEND / "alembic.ini"))
                            config.attributes.update(connection=connection, profile="test")
                            command.upgrade(config, revision)
                            assert connection.exec_driver_sql(
                                "SELECT count(*) FROM information_schema.tables WHERE table_schema='public'"
                            ).scalar_one() == count
                            assert connection.exec_driver_sql(
                                "SELECT version_num FROM public.alembic_version"
                            ).scalar_one() == revision
                            if revision in {"0004_identity", REVISION}:
                                writable = connection.exec_driver_sql(
                                    "SELECT attname FROM pg_attribute WHERE attrelid='public.research_cases'::regclass "
                                    "AND attnum>0 AND NOT attisdropped AND "
                                    "has_column_privilege('rm_test_runtime',attrelid,attnum,'UPDATE')"
                                ).scalars().all()
                                expected = {"version", "updated_at"}
                                if revision == REVISION:
                                    expected.update(("title","question","status"))
                                assert set(writable) == expected
                            if revision == "0002_evidence":
                                connection.exec_driver_sql(
                                    "INSERT INTO public.data_sources (id,namespace,provider_name) VALUES (%s,%s,%s)",
                                    (marker, "synthetic-upgrade-marker", "Synthetic"),
                                )
                            if revision == "0003_research":
                                connection.exec_driver_sql(
                                    "INSERT INTO public.users (id,username,password_hash,role,is_active) "
                                    "VALUES (%s,'synthetic-upgrade-user','disabled-marker','researcher',false)",
                                    (owner_marker,),
                                )
                                connection.exec_driver_sql(
                                    "INSERT INTO public.research_cases (id,owner_id,title,question,purpose) "
                                    "VALUES (%s,%s,'Synthetic marker','Fixture question','engineering_demo')",
                                    (case_marker, owner_marker),
                                )
                            if revision == REVISION:
                                assert connection.exec_driver_sql(
                                    "SELECT namespace FROM public.data_sources WHERE id=%s", (marker,),
                                ).scalar_one() == "synthetic-upgrade-marker"
                                assert connection.exec_driver_sql(
                                    "SELECT owner_id,version FROM public.research_cases WHERE id=%s", (case_marker,),
                                ).one() == (owner_marker, 1)
                finally:
                    engine.dispose(close=False)
            print("Isolated forward rehearsal through 0005_case_lifecycle; grants verified and markers preserved")
        finally:
            # Drop only the random, newly created and independently verified target.
            with cluster.connect(target, ADMIN) as cleanup:
                verify_target(cleanup, database=target, role=ADMIN, system_identifier=identity)
            admin.execute(sql.SQL("DROP DATABASE {}").format(database))
