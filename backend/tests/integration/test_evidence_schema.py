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
        assert len(CORE_COLUMNS) == 24 and len(actual) == 190 and actual == expected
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
                    release, run, source, attachment, investigation, audit = (uuid4() for _ in range(6))
                    note_id, competing_note, dispute = (uuid4() for _ in range(3))
                    for revision, count in (
                        ("0001_foundation", 4), ("0002_evidence", 14), ("0003_research", 17),
                        ("0004_identity", 19), ("0005_case_lifecycle", 19), ("0006_reviews", 21),
                        ("0007_disputes", 23), ("0008_output", 25), ("0009_case_actions", 25), (REVISION, 25),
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
                            if revision in {
                                "0004_identity", "0005_case_lifecycle", "0006_reviews", "0007_disputes",
                                "0008_output", "0009_case_actions", REVISION,
                            }:
                                writable = connection.exec_driver_sql(
                                    "SELECT attname FROM pg_attribute WHERE attrelid='public.research_cases'::regclass "
                                    "AND attnum>0 AND NOT attisdropped AND "
                                    "has_column_privilege('rm_test_runtime',attrelid,attnum,'UPDATE')"
                                ).scalars().all()
                                expected = {"version", "updated_at"}
                                if revision != "0004_identity":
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
                            if revision == "0005_case_lifecycle":
                                connection.exec_driver_sql(
                                    "INSERT INTO public.dataset_releases "
                                    "(id,source_id,snapshot_key,file_name,file_sha256,source_kind) "
                                    "VALUES (%s,%s,'marker','marker.csv',repeat('0',64),'synthetic')", (release, marker),
                                )
                                connection.exec_driver_sql(
                                    "INSERT INTO public.import_runs (id,release_id,actor_id,parser_version,status) "
                                    "VALUES (%s,%s,%s,'marker','started')", (run, release, owner_marker),
                                )
                                connection.exec_driver_sql(
                                    "INSERT INTO public.source_records "
                                    "(id,release_id,import_run_id,row_ordinal,record_kind,raw_fields,row_sha256) "
                                    "VALUES (%s,%s,%s,1,'crosswalk','{}',repeat('0',64))", (source, release, run),
                                )
                                connection.exec_driver_sql(
                                    "UPDATE public.import_runs SET status='succeeded',finished_at=now(),row_count=1 "
                                    "WHERE id=%s", (run,),
                                )
                                connection.exec_driver_sql(
                                    "INSERT INTO public.case_evidence (id,case_id,source_record_id,added_by) "
                                    "VALUES (%s,%s,%s,%s)", (attachment, case_marker, source, owner_marker),
                                )
                                connection.exec_driver_sql(
                                    "INSERT INTO public.identity_investigations "
                                    "(id,anchor_record_id,method,method_version,scope_snapshot_ids,outcome,created_by) "
                                    "VALUES (%s,%s,'marker','1',%s,'not_checked',%s)",
                                    (investigation, source, [release], owner_marker),
                                )
                                connection.exec_driver_sql(
                                    "INSERT INTO public.audit_events "
                                    "(id,actor_id,action,resource_type,resource_id,outcome,metadata) "
                                    "VALUES (%s,%s,'case_attach','attachment',%s,'success','{}')",
                                    (audit, owner_marker, str(attachment)),
                                )
                            if revision == "0006_reviews":
                                connection.exec_driver_sql(
                                    "INSERT INTO public.review_notes (id,case_id,author_id,note_type,body) "
                                    "VALUES (%s,%s,%s,'interpretation','Synthetic predecessor marker')",
                                    (note_id, case_marker, owner_marker),
                                )
                                connection.exec_driver_sql(
                                    "INSERT INTO public.review_evidence (case_id,note_id,case_evidence_id) "
                                    "VALUES (%s,%s,%s)", (case_marker, note_id, attachment),
                                )
                            if revision == "0007_disputes":
                                connection.exec_driver_sql(
                                    "INSERT INTO public.review_notes (id,case_id,author_id,note_type,body) "
                                    "VALUES (%s,%s,%s,'comment','Synthetic opposing marker')",
                                    (competing_note, case_marker, owner_marker),
                                )
                                connection.exec_driver_sql(
                                    "SELECT public.rm_append_dispute(%s,%s,%s,'Synthetic disagreement',%s::uuid[])",
                                    (dispute, case_marker, owner_marker, [note_id, competing_note]),
                                )
                            if revision == REVISION:
                                assert connection.exec_driver_sql(
                                    "SELECT id,action,request_id FROM public.rm_audit_page(1,0)"
                                ).all() == [(audit, "case_attach", None)]
                            if revision in {"0008_output", "0009_case_actions", REVISION}:
                                assert connection.exec_driver_sql(
                                    "SELECT namespace FROM public.data_sources WHERE id=%s", (marker,),
                                ).scalar_one() == "synthetic-upgrade-marker"
                                assert connection.exec_driver_sql(
                                    "SELECT owner_id,version FROM public.research_cases WHERE id=%s", (case_marker,),
                                ).one() == (owner_marker, 1)
                                assert connection.exec_driver_sql(
                                    "SELECT s.id,a.id,i.id,e.id FROM public.source_records s "
                                    "JOIN public.case_evidence a ON a.source_record_id=s.id "
                                    "JOIN public.identity_investigations i ON i.anchor_record_id=s.id "
                                    "JOIN public.audit_events e ON e.resource_id=a.id::text WHERE s.id=%s", (source,),
                                ).one() == (source, attachment, investigation, audit)
                                assert connection.exec_driver_sql(
                                    "SELECT n.author_id,r.case_evidence_id FROM public.review_notes n "
                                    "JOIN public.review_evidence r ON r.note_id=n.id WHERE n.id=%s", (note_id,),
                                ).one() == (owner_marker, attachment)
                                assert set(connection.exec_driver_sql(
                                    "SELECT note_id FROM public.dispute_notes WHERE case_id=%s AND dispute_id=%s",
                                    (case_marker, dispute),
                                ).scalars()) == {note_id, competing_note}
                finally:
                    engine.dispose(close=False)
            print(f"Isolated forward rehearsal through {REVISION}; grants verified and markers preserved")
        finally:
            # Drop only the random, newly created and independently verified target.
            with cluster.connect(target, ADMIN) as cleanup:
                verify_target(cleanup, database=target, role=ADMIN, system_identifier=identity)
            admin.execute(sql.SQL("DROP DATABASE {}").format(database))
