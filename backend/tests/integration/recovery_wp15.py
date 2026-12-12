"""Explicit, single-operator WP-15 rehearsal. Requires exclusive use of the dedicated cluster."""
from contextlib import contextmanager
from datetime import UTC, datetime
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
from tempfile import mkdtemp
from time import perf_counter
from uuid import uuid4

from alembic import command
from alembic.config import Config
from psycopg import sql
from pydantic import SecretStr
import pytest
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.pool import NullPool

from app.cli.cluster import ADMIN, Cluster, ROLES, reject_reparse
from app.core.config import HOST, DB_PORT, load_settings
from app.core.database import REVISION, verify_target
from app.modules.operations.service import CORE_COLUMNS
from app.modules.output.codec import digest
from app.modules.output.schemas import Snapshot
from conftest import AuthLab, EvidenceLab
import test_research_journey as journey
import test_evidence_schema as schema
from test_evidence_reads import ok
from test_research_cases import CaseLab
from workload_wp15 import measure

IDENTITY = "7717734856410800736"
OWNER = "rm_test_migration"
ROLES_TEST = sql.SQL(", ").join(sql.Identifier("rm_test_" + r) for r in ROLES)
MANIFEST = Path("tests/fixtures/synthetic/manifest.json")


def check(db, database, user):
    verify_target(db, database=database, role=user, system_identifier=IDENTITY)


def admin_connection(cluster):
    db = cluster.connect("postgres", ADMIN, autocommit=True)
    check(db, "postgres", ADMIN)
    return db


class Scratch:
    """No caller-selected database names. Drop only a successfully created database with its original OID."""

    def __init__(self, cluster):
        self.cluster = cluster
        self.name = "resistmap_test_wp15_" + uuid4().hex
        self.ident = sql.Identifier(self.name)

    def current_oid(self, admin):
        return admin.execute(
            "SELECT oid FROM pg_database WHERE datname=%s AND pg_get_userbyid(datdba)=%s",
            (self.name, OWNER),
        ).fetchone()

    @contextmanager
    def isolated(self, *, restoring=False):
        with admin_connection(self.cluster) as admin:
            admin.execute(sql.SQL("CREATE DATABASE {} OWNER rm_test_migration TEMPLATE template0").format(self.ident))
            self.oid = self.current_oid(admin)
            assert self.oid
        try:
            with admin_connection(self.cluster) as admin:
                admin.execute(sql.SQL("REVOKE ALL ON DATABASE {} FROM PUBLIC").format(self.ident))
                grantees = sql.SQL("rm_test_migration, rm_test_backup") if restoring else ROLES_TEST
                admin.execute(sql.SQL("GRANT CONNECT ON DATABASE {} TO {}").format(self.ident, grantees))
            with self.cluster.connect(self.name, ADMIN) as db:
                check(db, self.name, ADMIN)
                db.execute("REVOKE ALL ON SCHEMA public FROM PUBLIC")
                db.execute(sql.SQL("GRANT USAGE ON SCHEMA public TO {}").format(ROLES_TEST))
                db.execute("REVOKE ALL ON FUNCTION pg_catalog.pg_control_system() FROM PUBLIC")
                db.execute(sql.SQL("GRANT EXECUTE ON FUNCTION pg_catalog.pg_control_system() TO {}").format(ROLES_TEST))
            with self.connect("migration") as db:
                assert not db.execute("SELECT 1 FROM pg_tables WHERE schemaname='public'").fetchall()
            yield self
        finally:
            if self.cluster.verify_live() != IDENTITY:
                raise RuntimeError("Unexpected cluster")
            with admin_connection(self.cluster) as admin:
                if not self.oid or self.current_oid(admin) != self.oid:
                    raise RuntimeError("Database identity changed")
                admin.execute(sql.SQL("DROP DATABASE {}").format(self.ident))

    def connect(self, role):
        user = "rm_test_" + role
        db = self.cluster.connect(self.name, user)
        try:
            check(db, self.name, user)
            db.rollback()
            return db
        except BaseException:
            db.close()
            raise

    def engine(self, role):
        return create_engine("postgresql+psycopg://", creator=lambda: self.connect(role),
                             poolclass=NullPool, hide_parameters=True)

    def lab(self):
        # Only this test harness can bind the validated test profile to its own new database.
        cfg = load_settings(self.cluster.runtime / "runtime-test.env")
        url = make_url(cfg.database_url.get_secret_value())
        if (url.database, url.username, cfg.db_system_identifier) != ("resistmap_test", "rm_test_runtime", IDENTITY):
            raise RuntimeError("Unexpected test profile")
        with admin_connection(self.cluster) as admin:
            if not self.oid or self.current_oid(admin) != self.oid:
                raise RuntimeError("Unexpected scratch identity")
        with self.connect("runtime"):
            pass
        scoped = cfg.model_copy(update={
            "database_url": SecretStr(url.set(database=self.name).render_as_string(hide_password=False)),
            "csrf_hmac_key": SecretStr(secrets.token_hex(32)),
        })
        return AuthLab(scoped, self.connect)

    def utility(self, folder, name, role, *args):
        with self.connect(role):
            pass
        user = "rm_test_" + role
        binary = self.cluster.bin / (name + ".exe")
        reject_reparse(binary)
        passfile = folder / "pgpass"
        password = json.loads(self.cluster.keys.read_text("ascii"))["passwords"][user]
        if not re.fullmatch("[a-f0-9]{64}", password):
            raise ValueError("Unexpected credential format")
        env = {k: os.environ[k] for k in ("SystemRoot", "WINDIR") if k in os.environ}
        env.update(PGPASSFILE=str(passfile), PGCONNECT_TIMEOUT="3", PGSSLMODE="disable",
                   PGOPTIONS="-c statement_timeout=60000 -c lock_timeout=2000")
        argv = [name, "--host", HOST, "--port", str(DB_PORT), "--username", user,
                "--dbname", self.name, "--no-password", *args]
        with passfile.open("x", encoding="ascii") as stream:
            stream.write(f"{HOST}:{DB_PORT}:{self.name}:{user}:{password}\n")
        try:
            start = perf_counter()
            result = subprocess.run([binary, *argv[1:]], cwd=folder, env=env, capture_output=True, timeout=75)
            elapsed = perf_counter() - start
        finally:
            passfile.unlink()
        if result.returncode:
            raise RuntimeError(f"{name} failed with exit {result.returncode}")
        return dict(command=" ".join(argv), seconds=round(elapsed, 4), exit=result.returncode)


def fingerprint(value):
    return sha256(json.dumps(value, sort_keys=True, default=str).encode()).hexdigest()


def tables(db):
    data = {}
    for table in sorted(CORE_COLUMNS):
        rows = db.execute(sql.SQL(
            'SELECT to_jsonb(t)::text AS v FROM public.{} t ORDER BY 1'
        ).format(sql.Identifier(table))).fetchall()
        data[table] = dict(rows=len(rows), sha256=fingerprint(rows))
    return data


def working(cluster):
    result = {}
    for profile in ("dev", "test"):
        database, user = "resistmap_" + profile, "rm_" + profile + "_migration"
        with cluster.connect(database, user) as db:
            db.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY")
            check(db, database, user)
            result[profile] = fingerprint([tables(db), db.execute("SELECT * FROM public.alembic_version").fetchall()])
    return result


def snapshot(target):
    schema.test_cumulative_schema_dictionary_and_exact_collation((None, target.connect))
    with target.connect("migration") as db:
        db.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY")
        data = tables(db)
        assert all(row["rows"] for row in data.values())
        definitions = {}
        for key, query in {
            # Re-parsing a dump can flatten nested AND expressions. Compare PostgreSQL's
            # formatted predicates, retaining names, table scope and validation status.
            "constraints": "SELECT conrelid::regclass::text,conname,pg_get_constraintdef(oid,true),convalidated "
                           "FROM pg_constraint WHERE connamespace='public'::regnamespace",
            "indexes": "SELECT indexdef FROM pg_indexes WHERE schemaname='public'",
            "table_grants": "SELECT table_name,grantee,privilege_type FROM information_schema.table_privileges "
                            "WHERE table_schema='public'",
            "grants": "SELECT table_name,column_name,grantee,privilege_type FROM information_schema.column_privileges "
                      "WHERE table_schema='public'",
            "functions": "SELECT pg_get_functiondef(oid),proacl::text FROM pg_proc WHERE pronamespace='public'::regnamespace",
            "triggers": "SELECT pg_get_triggerdef(oid) FROM pg_trigger WHERE NOT tgisinternal AND "
                        "tgrelid IN (SELECT oid FROM pg_class WHERE relnamespace='public'::regnamespace)",
        }.items():
            rows = sorted(db.execute(query).fetchall())
            assert rows
            definitions[key] = dict(count=len(rows), sha256=fingerprint(rows))
        duplicates = db.execute("SELECT count(*)-count(DISTINCT (release_id,row_sha256)) FROM public.source_records").fetchone()[0]
        assert duplicates > 0
        assert db.execute("SELECT count(DISTINCT raw_value) FROM public.identifier_claims "
                          "WHERE raw_value IN ('562.5690','562.56900')").fetchone() == (2,)
        assert db.execute("SELECT bool_or(removed_at IS NULL),bool_or(removed_at IS NOT NULL) "
                          "FROM public.case_evidence").fetchone() == (True, True)
        (case, report, payload, expected), = db.execute(
            "SELECT case_id,id,snapshot,snapshot_sha256 FROM public.research_reports"
        ).fetchall()
        assert digest(Snapshot.model_validate_json(json.dumps(payload))) == expected
        return dict(tables=data, definitions=definitions, duplicates=duplicates, case=str(case),
                    report=str(report), report_hash=expected, revision=REVISION)


def ready(client):
    assert client.get("/api/v1/health/ready").status_code == 200


def seed(source):
    migration = source.engine("migration")
    importer = source.engine("import")
    try:
        with migration.begin() as conn:
            config = Config("alembic.ini")
            config.attributes.update(connection=conn, profile="test")
            command.upgrade(config, "head")
        auth = source.lab()
        actor, _ = auth.create("evidence", role="admin")
        lab = CaseLab(auth, EvidenceLab(source.connect, actor, migration, importer))
        journey.test_critical_research_journey(lab)
        owner = auth.prefix + "-journey-owner"
        with lab.signed_in(owner) as (client, _):
            ready(client)
            ok(lab.request(client, "GET", "/auth/me"))
            return auth, owner, actor, client.cookies["rm_session"]
    finally:
        migration.dispose()
        importer.dispose()


def storage_failure(lab, owner):
    # Simulate the PostgreSQL disk_full SQLSTATE without filling any disk.
    with lab.signed_in(owner) as (client, headers):
        with lab.auth.connect("migration") as db:
            count = db.execute("SELECT count(*) FROM public.research_cases").fetchone()
            db.execute("""CREATE FUNCTION public.wp15_disk() RETURNS trigger LANGUAGE plpgsql AS $$
                          BEGIN RAISE SQLSTATE '53100' USING MESSAGE='Synthetic disk pressure'; END $$""")
            db.execute("CREATE TRIGGER wp15_disk BEFORE INSERT ON public.research_cases "
                       "FOR EACH ROW EXECUTE FUNCTION public.wp15_disk()")
        try:
            result = lab.create(client, headers)
            assert result.status_code == 500 and result.json()["code"] == "INTERNAL_ERROR"
        finally:
            with lab.auth.connect("migration") as db:
                db.execute("DROP TRIGGER wp15_disk ON public.research_cases")
                db.execute("DROP FUNCTION public.wp15_disk()")
        with lab.auth.connect("backup") as db:
            assert db.execute("SELECT count(*) FROM public.research_cases").fetchone() == count
        assert lab.create(client, headers).status_code == 201


def rehearse(cluster, folder, receipt, monkeypatch):
    with Scratch(cluster).isolated() as source:
        receipt["source"] = source.name
        auth, owner, actor, old = seed(source)
        expected = snapshot(source)
        with admin_connection(cluster) as db:
            if db.execute("SELECT 1 FROM pg_stat_activity WHERE backend_type='client backend' "
                          "AND pid<>pg_backend_pid()").fetchone():
                raise RuntimeError("Exclusive rehearsal required")
        cluster.stop()
        cluster.start()
        assert snapshot(source) == expected
        with auth.client() as client:
            ready(client)
            ok(auth.request(client, "GET", "/auth/me", headers={"Cookie": "rm_session=" + old}))
        assert snapshot(source) == expected
        archive = folder / "history.dump"
        receipt["backup"] = source.utility(folder, "pg_dump", "backup", "--format", "custom", "--file", archive.name)
        checksum = sha256(archive.read_bytes()).hexdigest()
        listing = cluster.native("pg_restore", "--list", archive)
        assert listing.count(" TABLE DATA public ") == 25
        (folder / "inventory.txt").write_text(listing, encoding="utf-8")
        receipt.update(sha256=checksum, size=archive.stat().st_size, inventory_lines=len(listing.splitlines()),
                       table_data=25, snapshot=expected)
        with Scratch(cluster).isolated(restoring=True) as destination:
            receipt["destination"] = destination.name
            assert sha256(archive.read_bytes()).hexdigest() == checksum
            receipt["restore"] = destination.utility(folder, "pg_restore", "migration",
                                                      "--single-transaction", "--no-owner", archive.name)
            actual = snapshot(destination)
            for key in expected:
                assert actual[key] == expected[key], key
            with destination.connect("migration") as db:
                revoked = db.execute("UPDATE public.sessions SET revoked_at=now() WHERE revoked_at IS NULL").rowcount
                assert revoked and not db.execute("SELECT 1 FROM public.sessions WHERE revoked_at IS NULL").fetchone()
            receipt["revoked"] = revoked
            with admin_connection(cluster) as db:
                db.execute(sql.SQL("GRANT CONNECT ON DATABASE {} TO {}").format(destination.ident, ROLES_TEST))
            recovered = destination.lab()
            recovered.secret = auth.secret
            lab = CaseLab(recovered, None)
            case = actual["case"]
            with recovered.client() as client:
                ready(client)
                assert recovered.request(client, "GET", "/auth/me",
                                         headers={"Cookie": "rm_session=" + old}).status_code == 401
                lab.login(client, owner)
                assert ok(lab.request(client, "GET", f"/cases/{case}"))["status"] == "archived"
                assert len(ok(journey.notes(lab, client, case))["items"]) == 3
                assert len(ok(journey.list_disputes(lab, client, case))["items"]) == 1
                report = ok(journey.report(lab, client, case, actual["report"]))
                assert report["snapshot_sha256"] == expected["report_hash"] and report["stale"]
                assert digest(Snapshot.model_validate_json(json.dumps(report["snapshot"]))) == expected["report_hash"]
            storage_failure(lab, owner)
            receipt["performance"] = measure(lab, owner, actor, actual, monkeypatch)
            assert snapshot(source) == expected


@pytest.mark.integration
def test_isolated_recovery(monkeypatch):
    cluster = Cluster()
    if not __debug__ or cluster.verify_live() != IDENTITY:
        raise RuntimeError("Dedicated cluster and assertions required")
    parent = cluster.root / "backups"
    reject_reparse(parent)
    parent.mkdir(exist_ok=True)
    folder = Path(mkdtemp(prefix="wp15-", dir=parent))
    if subprocess.check_output(["git", "status", "--porcelain", "--", ".", ":!README.md"]):
        raise RuntimeError("Commit backend implementation before rehearsal")
    receipt = dict(postgres=cluster.native("pg_dump", "--version").strip(),
                   candidate=subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
                   created=datetime.now(UTC).isoformat(), cluster=IDENTITY, folder=folder.name,
                   manifest_sha256=sha256(MANIFEST.read_bytes()).hexdigest(), working=working(cluster))
    rehearse(cluster, folder, receipt, monkeypatch)
    assert working(cluster) == receipt["working"]
    (folder / "receipt.json").write_text(json.dumps(receipt, indent=2), encoding="ascii")
    print("Verified WP15 receipt", folder.name)
