import concurrent.futures
from dataclasses import replace
from decimal import Decimal
import json
import subprocess
import sys
import threading
from time import monotonic, sleep
from uuid import uuid4

import psycopg
from psycopg import sql
import pytest
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.modules.evidence import fixtures, importer
from app.cli.cluster import Cluster
from app.modules.evidence.corrections import register_correction
from app.modules.evidence.registration import change_rights

pytestmark = pytest.mark.integration


def counts(connection, release):
    result = {}
    for key, table in (
        ("source", "source_records"), ("ast", "ast_observations"), ("genome", "genome_metadata"),
        ("claims", "identifier_claims"), ("flags", "data_quality_flags"),
    ):
        statement = "SELECT count(*) FROM public.source_records WHERE release_id=%s" if key == "source" else sql.SQL(
            "SELECT count(*) FROM public.{} p JOIN public.source_records r ON r.id=p.source_record_id "
            "WHERE r.release_id=%s"
        ).format(sql.Identifier(table))
        result[key] = connection.execute(statement, (release,)).fetchone()[0]
    return result


def test_fixture_counts_exact_replay_and_provenance(evidence_lab):
    lab = evidence_lab
    releases = {}
    for key in ("genome", "ast", "crosswalk"):
        release = releases[key] = lab.register(key)
        manifest = fixtures.approved_fixture(key)
        expected = {name: value for name, value in manifest.expected.items() if name != "corrections"}
        first = lab.run(key)
        with lab.connect("backup") as db:
            snapshot = db.execute(
                "SELECT id, row_sha256, raw_fields FROM public.source_records WHERE release_id=%s ORDER BY row_ordinal",
                (release,),
            ).fetchall()
            observed = counts(db, release)
            projection_ids = db.execute(
                "SELECT i.id, f.id FROM public.source_records r LEFT JOIN public.identifier_claims i "
                "ON i.source_record_id=r.id LEFT JOIN public.data_quality_flags f ON f.source_record_id=r.id "
                "WHERE r.release_id=%s ORDER BY 1,2", (release,),
            ).fetchall()
            assert observed == expected
            assert db.execute(
                "SELECT status, row_count, parser_version FROM public.import_runs WHERE id=%s", (first.run_id,),
            ).fetchone() == ("succeeded", expected["source"], manifest.parser)
            assert db.execute(
                "SELECT s.namespace,r.snapshot_key,r.file_sha256,r.artifact_locator,r.source_uri "
                "FROM public.dataset_releases r JOIN public.data_sources s ON s.id=r.source_id WHERE r.id=%s",
                (release,),
            ).fetchone() == (manifest.namespace, manifest.snapshot, manifest.digest, None, None)
        replay = lab.run(key)
        assert replay == replace(first, replay=True)
        assert not first.replay and first.sha256 == manifest.digest
        with lab.connect("backup") as db:
            assert snapshot == db.execute(
                "SELECT id,row_sha256,raw_fields FROM public.source_records WHERE release_id=%s ORDER BY row_ordinal",
                (release,),
            ).fetchall()
            assert projection_ids == db.execute(
                "SELECT i.id, f.id FROM public.source_records r LEFT JOIN public.identifier_claims i "
                "ON i.source_record_id=r.id LEFT JOIN public.data_quality_flags f ON f.source_record_id=r.id "
                "WHERE r.release_id=%s ORDER BY 1,2", (release,),
            ).fetchall()
            assert db.execute("SELECT count(*) FROM public.import_runs WHERE release_id=%s", (release,)).fetchone() == (1,)
        print(f"Verified {manifest.snapshot}: {observed}; replay preserved IDs and hashes")
    with lab.connect("backup") as db:
        rows = db.execute(
            "SELECT id,row_sha256,raw_fields FROM public.source_records WHERE release_id=%s ORDER BY row_ordinal",
            (releases["genome"],),
        ).fetchall()
        assert rows[0][0] != rows[1][0] and rows[0][1:] == rows[1][1:]
        assert rows[0][2]["assembly"] is None and rows[2][2]["strain"] == ""
        assert "\n" in rows[0][2]["strain"] and rows[0][2]["country"] == "  "
        raw_ids = db.execute(
            "SELECT raw_value FROM public.identifier_claims i JOIN public.source_records r ON r.id=i.source_record_id "
            "WHERE r.release_id=%s AND i.field_name='reported_genome_id' ORDER BY r.row_ordinal",
            (releases["crosswalk"],),
        ).fetchall()
        assert raw_ids == [("562.5690",), ("562.56900",), (" 562.5690 ",)]
        assert db.execute(
            "SELECT collection_date_raw,submission_date_raw FROM public.genome_metadata WHERE source_record_id=%s",
            (rows[2][0],),
        ).fetchone() == ("2026", "NA")
        ast = db.execute(
            "SELECT a.parse_status,a.parsed_comparator,a.parsed_value,a.phenotype_raw,a.sign_raw,a.measurement_raw "
            "FROM public.ast_observations a JOIN public.source_records r ON r.id=a.source_record_id "
            "WHERE r.release_id=%s ORDER BY r.row_ordinal", (releases["ast"],),
        ).fetchall()
        assert ast[0][:4] == ("scalar", "=", Decimal(4), "")
        assert ast[2][:4] == ("censored", ">", Decimal(16), "R")
        assert ast[3][:4] == ("censored", "<", Decimal("0.25"), None)
        assert ast[4][:3] == ("compound", None, None)
        assert ast[6][:3] == ("ambiguous", None, None)
        assert ast[8][:3] == ("missing", None, None)
        assert ast[9][:3] == ("unparsed", None, None)
        assert ast[10] == ("ambiguous", None, None, "R", "<", ">8")
        assert db.execute(
            "SELECT DISTINCT rule_version FROM public.data_quality_flags f JOIN public.source_records r "
            "ON r.id=f.source_record_id WHERE r.release_id=%s", (releases["ast"],),
        ).fetchall() == [("synthetic-rules-v1",)]
    with Session(lab.importer) as session, session.begin():
        correction = register_correction(session, lab.actor, rows[0][0], rows[3][0], uuid4())
    with lab.connect("backup") as db:
        assert db.execute(
            "SELECT old_record_id,new_record_id,status,authority_ref FROM public.source_corrections WHERE id=%s",
            (correction,),
        ).fetchone() == (rows[0][0], rows[3][0], "candidate", None)
        assert rows == db.execute(
            "SELECT id,row_sha256,raw_fields FROM public.source_records WHERE release_id=%s ORDER BY row_ordinal",
            (releases["genome"],),
        ).fetchall()


def test_serialized_concurrent_replay_and_digest_parser_conflicts(evidence_lab, monkeypatch):
    lab = evidence_lab
    release = lab.register("crosswalk")
    with concurrent.futures.ThreadPoolExecutor(2) as executor:
        simultaneous = [executor.submit(lab.run, "crosswalk") for _ in range(2)]
        first, second = [future.result(timeout=12) for future in simultaneous]
    assert first.run_id == second.run_id and sorted([first.replay, second.replay]) == [False, True]
    read = fixtures.bounded_bytes
    state = threading.local()

    def bytes_for_attempt(name, limit):
        data = read(name, limit)
        return data + b"\n" if getattr(state, "corrupt", False) and name.endswith(".csv") else data

    monkeypatch.setattr(fixtures, "bounded_bytes", bytes_for_attempt)

    def conflict():
        state.corrupt = True
        with pytest.raises(fixtures.EvidenceError, match="^SNAPSHOT_CONFLICT$"):
            lab.run("crosswalk")

    with concurrent.futures.ThreadPoolExecutor(2) as executor:
        allowed = executor.submit(lab.run, "crosswalk")
        denied = executor.submit(conflict)
        assert allowed.result(timeout=12).run_id == first.run_id
        denied.result(timeout=12)
    fixture_lookup = importer.approved_fixture
    monkeypatch.setattr(importer, "approved_fixture", lambda key: replace(fixture_lookup(key), parser="unapproved-v2"))
    with pytest.raises(fixtures.EvidenceError, match="^PARSER_CONFLICT$"):
        lab.run("crosswalk")
    with lab.connect("backup") as db:
        assert counts(db, release)["source"] == 4
        assert db.execute("SELECT count(*) FROM public.import_runs WHERE release_id=%s", (release,)).fetchone() == (1,)


def test_publication_failure_is_invisible_and_rolls_back(evidence_lab, monkeypatch):
    lab = evidence_lab
    release = lab.register("ast")
    publish = importer.publish_rows

    def fail_staged(*args):
        publish(*args)
        with lab.connect("backup") as db:
            assert counts(db, release) == {"source": 0, "ast": 0, "genome": 0, "claims": 0, "flags": 0}
            assert db.execute("SELECT status FROM public.import_runs WHERE release_id=%s", (release,)).fetchall() == [("started",)]
        raise fixtures.EvidenceError("PUBLICATION_FAILED")

    with monkeypatch.context() as fault:
        fault.setattr(importer, "publish_rows", fail_staged)
        with pytest.raises(fixtures.EvidenceError, match="^PUBLICATION_FAILED$"):
            lab.run("ast")
    with lab.connect("backup") as db:
        assert counts(db, release)["source"] == 0
        assert db.execute("SELECT status,error_code FROM public.import_runs WHERE release_id=%s", (release,)).fetchall() == [
            ("failed", "PUBLICATION_FAILED"),
        ]
    assert lab.run("ast").row_count == 12


def test_success_audit_failure_rolls_back_publication(evidence_lab):
    lab = evidence_lab
    release = lab.register("genome")
    request = uuid4()
    name = sql.Identifier("wp03_" + uuid4().hex)
    function = sql.Identifier("public", "wp03_" + uuid4().hex)
    with lab.connect("migration") as db:
        db.execute(sql.SQL(
            "CREATE FUNCTION {}() RETURNS trigger LANGUAGE plpgsql AS $$ BEGIN RAISE check_violation; END $$"
        ).format(function))
        db.execute(sql.SQL(
            "CREATE TRIGGER {} BEFORE INSERT ON public.audit_events FOR EACH ROW WHEN "
            "(NEW.action='evidence_import' AND NEW.outcome='success' AND NEW.request_id={}) EXECUTE FUNCTION {}()"
        ).format(name, sql.Literal(str(request)), function))
    try:
        with pytest.raises(fixtures.EvidenceError, match="^PUBLICATION_FAILED$"):
            importer.import_fixture(lab.importer, "genome", lab.actor, request)
        with lab.connect("backup") as db:
            assert counts(db, release)["source"] == 0
            assert db.execute("SELECT status FROM public.import_runs WHERE release_id=%s", (release,)).fetchall() == [("failed",)]
            assert db.execute(
                "SELECT action,outcome,metadata FROM public.audit_events WHERE request_id=%s", (str(request),),
            ).fetchall() == [("evidence_import", "failed", {})]
    finally:
        with lab.connect("migration") as db:
            db.execute(sql.SQL("DROP TRIGGER {} ON public.audit_events").format(name))
            db.execute(sql.SQL("DROP FUNCTION {}()").format(function))


def test_revocation_after_durable_start_blocks_publication(evidence_lab, monkeypatch):
    lab = evidence_lab
    release = lab.register("crosswalk")
    paused, resume = threading.Event(), threading.Event()
    original = importer._check
    checks = 0

    def checkpoint(*args, **kwargs):
        nonlocal checks
        checks += 1
        if checks == 3:
            paused.set()
            assert resume.wait(8)
        return original(*args, **kwargs)

    monkeypatch.setattr(importer, "_check", checkpoint)
    with concurrent.futures.ThreadPoolExecutor(1) as executor:
        worker = executor.submit(lab.run, "crosswalk")
        try:
            assert paused.wait(8)
            with Session(lab.migration) as session, session.begin():
                change_rights(session, "crosswalk", lab.actor, "import", "denied", uuid4())
        finally:
            resume.set()
        with pytest.raises(fixtures.EvidenceError, match="^RIGHTS_DENIED$"):
            worker.result(timeout=10)
    with lab.connect("backup") as db:
        assert counts(db, release)["source"] == 0
        assert db.execute("SELECT status,error_code FROM public.import_runs WHERE release_id=%s", (release,)).fetchall() == [
            ("failed", "RIGHTS_DENIED"),
        ]


def test_actual_import_process_termination_and_safe_reconciliation(evidence_lab):
    lab = evidence_lab
    release = lab.register("crosswalk")
    process = subprocess.Popen(
        [sys.executable, "-B", "-c",
         "import runpy; runpy.run_path('tests/support/import_crash_probe.py',run_name='__main__')",
         lab.actor, str(uuid4())],
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True,
    )
    try:
        with concurrent.futures.ThreadPoolExecutor(1) as executor:
            read = executor.submit(lambda: any(line.strip() == "STAGED_BEFORE_COMMIT" for line in process.stdout))
            try:
                assert read.result(timeout=12)
                with lab.connect("backup") as db:
                    assert counts(db, release)["source"] == 0
                    before = db.execute("SELECT id,status FROM public.import_runs WHERE release_id=%s", (release,)).fetchone()
                    assert before[1] == "started"
                with pytest.raises(fixtures.EvidenceError, match="^IMPORT_ACTIVE$"):
                    lab.run("crosswalk")
                with lab.connect("backup") as db:
                    assert db.execute("SELECT status FROM public.import_runs WHERE id=%s", (before[0],)).fetchone() == ("started",)
            finally:
                if process.poll() is None:
                    process.terminate()
                process.wait(timeout=8)
    finally:
        process.stdout.close()
    assert process.returncode != 0
    resumed = lab.run("crosswalk")
    assert resumed.run_id != before[0] and resumed.row_count == 4
    with lab.connect("backup") as db:
        assert db.execute("SELECT status,error_code FROM public.import_runs WHERE id=%s", (before[0],)).fetchone() == (
            "failed", "ABANDONED",
        )
        assert counts(db, release)["source"] == 4
    print("Dedicated importer terminated before commit; active attempt preserved and abandoned attempt reconciled")


def test_concurrent_correction_cycle_fails_closed(evidence_lab, auth_lab):
    lab = evidence_lab
    release = lab.register("genome")
    lab.run("genome")
    actor_two, _ = auth_lab.create("second-evidence", role="admin")
    with lab.connect("backup") as db:
        old, new = [
            row[0] for row in db.execute(
                "SELECT id FROM public.source_records WHERE release_id=%s AND row_ordinal IN (1,4) ORDER BY row_ordinal",
                (release,),
            )
        ]

    def append(actor, first, second):
        try:
            with Session(lab.importer) as session, session.begin():
                register_correction(session, actor, first, second, uuid4())
            return True
        except IntegrityError as error:
            assert error.orig.sqlstate == "23514"
            return False

    with concurrent.futures.ThreadPoolExecutor(2) as executor:
        results = [executor.submit(append, lab.actor, old, new), executor.submit(append, actor_two, new, old)]
        assert sorted(future.result(timeout=10) for future in results) == [False, True]
    with lab.connect("backup") as db:
        assert db.execute(
            "SELECT status,authority_ref FROM public.source_corrections WHERE old_record_id IN (%s,%s)", (old, new),
        ).fetchall() == [("candidate", None)]
        assert db.execute("SELECT count(*) FROM public.source_records WHERE id IN (%s,%s)", (old, new)).fetchone() == (2,)


def test_referential_constraints_and_rule_history(evidence_lab):
    lab = evidence_lab
    genome, crosswalk = lab.register("genome"), lab.register("crosswalk")
    run = lab.run("genome")
    with lab.connect("backup") as db:
        first = db.execute(
            "SELECT id FROM public.source_records WHERE release_id=%s AND row_ordinal=1", (genome,),
        ).fetchone()[0]
        assert db.execute(
            "SELECT count(*) FROM pg_constraint WHERE conname='fk_record_import_release' AND contype='f'"
        ).fetchone() == (1,)
    with lab.connect("import") as db:
        actor_id = db.execute("SELECT public.rm_evidence_operator(%s)", (lab.actor,)).fetchone()[0]
        fresh_attempt = uuid4()
        db.execute(
            "INSERT INTO public.import_runs (id,release_id,actor_id,parser_version,status)"
            "VALUES (%s,%s,%s,'test','started')", (fresh_attempt, crosswalk, actor_id),
        )
        for statement, values in (
            ("INSERT INTO public.ast_observations(source_record_id,parse_status,projection_version)"
             "VALUES (%s,'missing','test')", (first,)),
            ("INSERT INTO public.source_records(id,release_id,import_run_id,row_ordinal,record_kind,raw_fields,row_sha256)"
             "VALUES (%s,%s,%s,1,'crosswalk','{}',%s)", (uuid4(), crosswalk, run.run_id, "a" * 64)),
            ("INSERT INTO public.source_records(id,release_id,import_run_id,row_ordinal,record_kind,raw_fields,row_sha256)"
             """VALUES (%s,%s,%s,1,'crosswalk','{"reported":123}',%s)""",
             (uuid4(), crosswalk, fresh_attempt, "b" * 64)),
        ):
            with pytest.raises(psycopg.errors.CheckViolation) as failure, db.transaction():
                db.execute(statement, values)
            assert failure.value.sqlstate == "23514"
        db.execute(
            "INSERT INTO public.data_quality_flags(id,source_record_id,rule_code,rule_version,severity,details) "
            "VALUES (%s,%s,'duplicate_occurrence','synthetic-test-next','warning','{}')", (uuid4(), first),
        )
    with lab.connect("backup") as db:
        assert db.execute(
            "SELECT rule_version FROM public.data_quality_flags "
            "WHERE source_record_id=%s AND rule_code='duplicate_occurrence' ORDER BY rule_version", (first,),
        ).fetchall() == [("synthetic-rules-v1",), ("synthetic-test-next",)]


def test_offline_cli_receipt_and_bounded_log_canaries(evidence_lab, auth_lab):
    lab = evidence_lab
    cluster = Cluster()
    log = cluster.root / "logs/postgres.log"
    offset = log.stat().st_size
    canary = "synthetic-rejected-" + uuid4().hex
    begin, finish = "wp03_probe_start_" + uuid4().hex, "wp03_probe_finish_" + uuid4().hex

    def marker(message):
        with lab.connect("migration") as connection:
            connection.execute(sql.SQL("DO {}").format(sql.Literal(f"BEGIN RAISE LOG '{message}'; END")))

    def cli(module, *args):
        return subprocess.run(
            [sys.executable, "-B", "-m", module, "--profile", "test", "--actor", lab.actor, *args],
            capture_output=True, text=True, timeout=20,
        )

    marker(begin)
    registered = cli("app.cli.fixtures", "register", "crosswalk")
    assert registered.returncode == 0
    registration = json.loads(registered.stdout)
    assert registration["created"] is True
    imported = cli("app.cli.import_data", "import", "crosswalk")
    replay = cli("app.cli.import_data", "import", "crosswalk")
    denied = cli("app.cli.import_data", "import", canary)
    assert imported.returncode == replay.returncode == 0 and denied.returncode == 1
    first, repeated = json.loads(imported.stdout), json.loads(replay.stdout)
    assert first["row_count"] == 4 and repeated["run_id"] == first["run_id"] and repeated["replay"]
    assert denied.stderr.startswith("MANIFEST_DENIED request_id=")
    assert "row_count" not in denied.stderr and canary not in denied.stderr + denied.stdout
    with lab.connect("migration") as connection:
        with pytest.raises(psycopg.errors.InvalidTextRepresentation), connection.transaction():
            connection.execute("SELECT CAST(CAST(%s AS text) AS uuid)", (canary,))
    marker(finish)

    deadline = monotonic() + 5
    while True:
        with log.open("rb") as handle:
            handle.seek(offset)
            data = handle.read(128 * 1024 + 1)
        if len(data) > 128 * 1024:
            pytest.fail("Dedicated log probe exceeded its bounded interval", pytrace=False)
        left, right = data.find(begin.encode()), data.find(finish.encode())
        if 0 <= left < right:
            break
        if monotonic() >= deadline:
            pytest.fail("Dedicated log delimiters unavailable", pytrace=False)
        sleep(0.05)
    if canary.encode() in data[left:right] or auth_lab.secret.encode() in data[left:right]:
        pytest.fail("Synthetic canary exposed in PostgreSQL diagnostics", pytrace=False)
    with lab.connect("backup") as connection:
        assert connection.execute(
            "SELECT metadata FROM public.audit_events WHERE request_id=%s", (first["request_id"],),
        ).fetchall() == [({},)]
