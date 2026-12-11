from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import secrets
from threading import Event
from time import monotonic, sleep

from psycopg import sql
import pytest
from sqlalchemy import event, text
from sqlalchemy.exc import DBAPIError
from sqlalchemy.orm import Session

from app.cli.cluster import Cluster, LOG_POLICY
from app.modules.evidence.registration import change_rights
from test_case_concurrency import locking_case, pause_sql, releasing
from test_evidence_reads import HIDDEN, occurrences, ok, problem, revoke
from test_research_cases import cases, reject_insert
from test_reviews import body, comparison, created, history, note, notes, reviewed_case, reviews

pytestmark = pytest.mark.integration


def inserting_note(statement):
    return "SELECT public.rm_append_review_note(" in statement


def lock_account(statement):
    return "pg_advisory_xact_lock" in statement


@pytest.mark.parametrize("revision", [False, True])
def test_real_review_races_preserve_version_and_tip(reviews, reviewed_case, revision):
    lab = reviews
    owner, owner_id, _, case, version, ast, genome = reviewed_case
    member, member_id = lab.auth.create("parallel-writer")
    lab.member(case, member_id, owner_id, "contributor")
    payload = body(note_type="interpretation", case_evidence_ids=[genome, ast])
    with lab.signed_in(owner) as (first, first_headers), lab.signed_in(
        owner if revision else member,
    ) as (second, second_headers):
        if revision:
            original, version = created(note(lab, first, first_headers, case, version, payload))
            payload = {**payload, "supersedes_id": original["id"]}
        reached, second_attempt, proceed = Event(), Event(), Event()
        with pause_sql(first, "after_cursor_execute", locking_case, reached, proceed), pause_sql(
            second, "before_cursor_execute", lock_account if revision else releasing, second_attempt,
        ), ThreadPoolExecutor(max_workers=2) as workers:
            primary = workers.submit(note, lab, first, first_headers, case, version, payload)
            try:
                assert reached.wait(5)
                contender = workers.submit(note, lab, second, second_headers, case, version, payload)
                assert second_attempt.wait(5)
            finally:
                proceed.set()
            accepted, current = created(primary.result(timeout=8))
            problem(contender.result(timeout=8), 412, "VERSION_CONFLICT")
        if revision:
            problem(note(lab, second, second_headers, case, current, payload), 409, "STATE_CONFLICT")
            assert ok(notes(lab, second, case))["items"] == [original, accepted]
        saved = history(lab, case)
        assert saved[0][0] == int(version.strip('"')) + 1
        assert len(saved[1]) == len(saved[3]) == (2 if revision else 1)


@pytest.mark.parametrize("change", ["archive", "membership", "session", "dependencies"])
def test_protected_review_write_rechecks_state(reviews, reviewed_case, change):
    lab = reviews
    owner, owner_id, releases, case, version, ast, _ = reviewed_case
    member, member_id = lab.auth.create("changing-writer")
    lab.member(case, member_id, owner_id, "contributor")
    reached, proceed = Event(), Event()
    match = {"archive": releasing, "membership": locking_case, "session": lock_account, "dependencies": locking_case}[change]
    observed = []

    def observe(conn, cursor, statement, params, context, many):
        if lock_account(statement):
            observed.append("account")
        elif releasing(statement):
            observed.append(str(params["release"]))
        elif locking_case(statement):
            observed.append("case")

    with lab.signed_in(member) as (writer, headers), lab.signed_in(owner) as (archiver, owner_headers):
        engine = writer.app.state.database.engine
        event.listen(engine, "before_cursor_execute", observe)
        payload = body(note_type="interpretation", case_evidence_ids=[ast])
        try:
            with pause_sql(writer, "before_cursor_execute", match, reached, proceed), ThreadPoolExecutor() as workers:
                pending = workers.submit(note, lab, writer, headers, case, version, payload)
                try:
                    assert reached.wait(5)
                    if change == "archive":
                        response = lab.request(archiver, "PATCH", f"/cases/{case}",
                                               headers={**owner_headers, "If-Match": version}, json={"status": "archived"})
                        assert ok(response)["status"] == "archived"
                    elif change == "session":
                        lab.auth.operation("deactivate", member)
                    else:
                        with lab.auth.connect("migration") as db:
                            db.execute("SELECT id FROM public.research_cases WHERE id=%s FOR UPDATE", (case,))
                            if change == "membership":
                                db.execute("UPDATE public.case_members SET revoked_at=now() WHERE user_id=%s", (member_id,))
                            else:
                                replacement = occurrences(lab.evidence, releases["genome"])[1][0]
                                db.execute("UPDATE public.case_evidence SET source_record_id=%s WHERE id=%s",
                                           (replacement, ast))
                finally:
                    proceed.set()
                result = pending.result(timeout=8)
        finally:
            event.remove(engine, "before_cursor_execute", observe)
        status, code = {
            "archive": (409, "STATE_CONFLICT"), "membership": (404, "NOT_FOUND"),
            "session": (401, "AUTH_REQUIRED"), "dependencies": (409, "STATE_CONFLICT"),
        }[change]
        problem(result, status, code)
        if change in {"membership", "dependencies"}:
            assert observed == ["account", str(releases["ast"]), "case"]
        assert history(lab, case)[1:] == ([], [], [])


@pytest.mark.parametrize("first", ["review", "rights"])
def test_review_release_lock_serialization(reviews, reviewed_case, first):
    lab = reviews
    owner, _, releases, case, version, ast, genome = reviewed_case
    initial = history(lab, case)
    reached, proceed = Event(), Event()
    operator, _ = lab.auth.create("separate-rights", role="admin")
    with lab.signed_in(owner) as (client, headers):
        match = inserting_note if first == "review" else releasing
        locks = []

        def observe(conn, cursor, statement, params, context, many):
            if lock_account(statement):
                locks.append("account")
            elif releasing(statement):
                locks.append(str(params["release"]))
            elif locking_case(statement):
                locks.append("case")

        engine = client.app.state.database.engine
        event.listen(engine, "before_cursor_execute", observe)
        try:
            with pause_sql(client, "before_cursor_execute", match, reached, proceed), ThreadPoolExecutor() as workers:
                pending = workers.submit(note, lab, client, headers, case, version,
                                         body(note_type="interpretation", case_evidence_ids=[genome, ast]))
                try:
                    assert reached.wait(5)
                    if first == "rights":
                        revoke(lab.evidence, "genome", "analyze")
                    else:
                        with pytest.raises(DBAPIError) as failure, Session(lab.evidence.migration) as tx, tx.begin():
                            tx.execute(text("SET LOCAL lock_timeout='150ms'"))
                            change_rights(tx, "genome", operator, "analyze", "denied", lab.evidence.request_id())
                        assert failure.value.orig.sqlstate == "55P03"
                finally:
                    proceed.set()
                response = pending.result(timeout=8)
        finally:
            event.remove(engine, "before_cursor_execute", observe)
        assert locks == ["account", *sorted(map(str, releases.values())), "case"]
        if first == "rights":
            problem(response, 404, *HIDDEN)
            assert history(lab, case) == initial
        else:
            _, advanced = created(response)
            assert int(advanced.strip('"')) == initial[0][0] + 1


@pytest.mark.parametrize("read_comparison", [False, True])
def test_review_reads_use_one_authorization_snapshot(reviews, reviewed_case, read_comparison):
    lab = reviews
    owner, _, _, case, version, ast, _ = reviewed_case
    reached, proceed = Event(), Event()
    with lab.signed_in(owner) as (client, headers):
        saved, latest = created(note(lab, client, headers, case, version,
                                     body(note_type="interpretation", case_evidence_ids=[ast])))
        read = comparison if read_comparison else notes
        args = (lab, client, case, ast) if read_comparison else (lab, client, case)
        with pause_sql(client, "after_cursor_execute", lambda sql: "pg_current_snapshot()" in sql, reached, proceed), \
                ThreadPoolExecutor() as workers:
            pending = workers.submit(read, *args)
            try:
                assert reached.wait(5)
                revoke(lab.evidence, "ast", "analyze")
            finally:
                proceed.set()
            result = ok(pending.result(timeout=8))
        if read_comparison:
            assert result["review_notes"] == [saved] and result["case_version"] == int(latest.strip('"'))
            problem(read(*args), 404, *HIDDEN)
        else:
            assert result["items"] == [saved]
            assert ok(read(*args))["items"] == []


@contextmanager
def reject_version_update(lab, case):
    name = sql.Identifier("wp08_fail_version_" + secrets.token_hex(8))
    with lab.auth.connect("migration") as db:
        db.execute(sql.SQL(
            "CREATE FUNCTION public.{}() RETURNS trigger LANGUAGE plpgsql SET search_path=pg_catalog AS $$ "
            "BEGIN RAISE check_violation USING MESSAGE='Synthetic guarded test failure'; END $$"
        ).format(name))
        db.execute(sql.SQL(
            "CREATE TRIGGER {} BEFORE UPDATE OF version ON public.research_cases "
            "FOR EACH ROW WHEN (OLD.id={}) EXECUTE FUNCTION public.{}()"
        ).format(name, sql.Literal(case), name))
    try:
        yield
    finally:
        with lab.auth.connect("migration") as db:
            db.execute(sql.SQL("DROP TRIGGER {} ON public.research_cases").format(name))
            db.execute(sql.SQL("DROP FUNCTION public.{}()").format(name))


def server_marker(lab, marker):
    with lab.auth.connect("migration") as db:
        assert dict(db.execute(
            "SELECT name,current_setting(name) FROM unnest(%s::text[]) name", (list(LOG_POLICY),),
        )) == LOG_POLICY
        db.execute(sql.SQL("DO {}").format(sql.Literal(f"BEGIN RAISE LOG '{marker}'; END")))


def test_review_real_failures_roll_back_and_protect_canaries(reviews, reviewed_case, caplog):
    lab = reviews
    owner, _, _, case, version, ast, _ = reviewed_case
    caplog.set_level("INFO", logger="resistmap")
    canary = "wp08_review_canary_" + secrets.token_hex(16)
    start, finish = "wp08_start_" + secrets.token_hex(16), "wp08_finish_" + secrets.token_hex(16)
    logfile = Cluster().root / "logs/postgres.log"
    offset = logfile.stat().st_size
    with lab.signed_in(owner) as (client, headers):
        payload = body(note_type="interpretation", case_evidence_ids=[ast])
        original, version = created(note(lab, client, headers, case, version, payload))
        revision = {**payload, "supersedes_id": original["id"], "body": canary, "uncertainty": canary}
        baseline = history(lab, case)
        server_marker(lab, start)
        for fail in (
            reject_insert(lab, "review_notes", sql.SQL("NEW.case_id={}").format(sql.Literal(case))),
            reject_insert(lab, "review_evidence", sql.SQL("NEW.case_id={}").format(sql.Literal(case))),
            reject_version_update(lab, case),
            reject_insert(lab, "audit_events", sql.SQL("NEW.action='review_note_create' AND NEW.outcome='success'")),
        ):
            with fail:
                response = note(lab, client, headers, case, version, revision)
                problem(response, 500, "INTERNAL_ERROR")
                assert canary not in response.text and "ETag" not in response.headers
                assert history(lab, case) == baseline
        with reject_insert(lab, "audit_events", sql.SQL("NEW.action='review_note_create' AND NEW.outcome='denied'")):
            denied = note(lab, client, headers, case, version, {**revision, "case_evidence_ids": [str(secrets.token_hex(16))]})
            problem(denied, 422, "VALIDATION_FAILED")
            denied = note(lab, client, {**headers, "X-CSRF-Token": "incorrect"}, case, version, revision)
            problem(denied, 403, "CSRF_INVALID")
        assert "denial_audit_unavailable" in caplog.text
        with lab.auth.connect("migration") as blocker:
            blocker.execute("SELECT id FROM public.research_cases WHERE id=%s FOR UPDATE", (case,))
            then = monotonic()
            timed_out = note(lab, client, headers, case, version, revision)
            problem(timed_out, 503, "DEPENDENCY_UNAVAILABLE")
            assert 1.5 <= monotonic() - then < 5
        server_marker(lab, finish)
        assert history(lab, case) == baseline
        assert canary not in caplog.text
        deadline = monotonic() + 5
        while True:
            with logfile.open("rb") as stream:
                stream.seek(offset)
                window = stream.read(128 * 1024 + 1)
            assert len(window) <= 128 * 1024
            begin, end = window.find(start.encode()), window.find(finish.encode())
            if 0 <= begin < end:
                break
            assert monotonic() < deadline
            sleep(0.05)
        assert canary.encode() not in window[begin:end], "Review canary appeared in the protected PostgreSQL log"
        amended, current = created(note(lab, client, headers, case, version, revision))
        assert amended["supersedes_id"] == original["id"] and amended["body"] == canary
        assert int(current.strip('"')) == int(version.strip('"')) + 1
        assert ok(notes(lab, client, case))["items"] == [original, amended]
    print("Review rollback: four DB faults, real lock timeout, denial preserved, zero log canary matches")
