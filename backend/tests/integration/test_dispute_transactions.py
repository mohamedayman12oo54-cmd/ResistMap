"""Prove dispute serialization, authorization, and rollback at the database boundary."""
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

from app.cli.cluster import Cluster
from app.modules.evidence.registration import change_rights
from test_case_concurrency import locking_case, pause_sql, releasing
from test_disputes import dispute, dispute_state, disputes, list_disputes, trail
from test_evidence_reads import HIDDEN, occurrences, ok, problem, publish, revoke
from test_research_cases import cases, reject_insert
from test_review_transactions import lock_account, reject_version_update, server_marker
from test_reviews import body, created, history, note, notes, observe_sql, reviewed_case, reviews

pytestmark = pytest.mark.integration


def appending_dispute(statement):
    return "SELECT public.rm_append_dispute(" in statement


@pytest.mark.parametrize("contest", ["dispute", "note_revision", "archive"])
def test_dispute_first_serializes_case_mutations(disputes, trail, contest):
    lab, t = disputes, trail
    case = t.case
    first_user, other_user = ((t.contributor, t.owner) if contest == "archive" else (t.owner, t.contributor))
    with lab.signed_in(first_user) as (first, first_headers), lab.signed_in(other_user) as (other, other_headers):
        data = body(note_type="comparability", supersedes_id=t.dissent["id"], case_evidence_ids=[t.ast])

        def competing_request():
            if contest == "archive":
                return lab.request(other, "PATCH", f"/cases/{case}", json={"status": "archived"},
                                   headers={**other_headers, "If-Match": t.version})
            if contest == "note_revision":
                return note(lab, other, other_headers, case, t.version, data)
            return dispute(lab, other, other_headers, case, t.version, t.note_ids[::-1])

        reached, competing, proceed = Event(), Event(), Event()
        with pause_sql(first, "after_cursor_execute", locking_case, reached, proceed), pause_sql(
            other, "before_cursor_execute", releasing, competing,
        ), ThreadPoolExecutor(max_workers=2) as workers:
            pending = workers.submit(dispute, lab, first, first_headers, case, t.version, t.note_ids)
            try:
                assert reached.wait(5)
                competitor = workers.submit(competing_request)
                assert competing.wait(5)
            finally:
                proceed.set()
            saved, new_etag = created(pending.result(timeout=10))
            problem(competitor.result(timeout=10), 412, "VERSION_CONFLICT")
        after = dispute_state(lab, case)
        assert after[0][0] == int(t.version.strip('"')) + 1
        assert len(after[1]) == len(after[3]) == 1 and len(after[2]) == 2
        assert saved["note_ids"] == sorted(t.note_ids)
        if contest == "note_revision":
            revision, advanced = created(note(lab, other, other_headers, case, new_etag, data))
            assert revision["supersedes_id"] == t.dissent["id"]
            assert ok(list_disputes(lab, other, case))["items"] == [saved]
            assert t.dissent in ok(notes(lab, other, case))["items"]
            later, _ = created(dispute(lab, first, first_headers, case, advanced, t.note_ids))
            assert later["note_ids"] == saved["note_ids"]
        elif contest == "archive":
            response = lab.request(other, "PATCH", f"/cases/{case}", json={"status": "archived"},
                                   headers={**other_headers, "If-Match": new_etag})
            assert ok(response)["status"] == "archived"
            assert ok(list_disputes(lab, first, case))["items"] == [saved]
            problem(dispute(lab, first, first_headers, case, response.headers["ETag"], t.note_ids),
                    409, "STATE_CONFLICT")


def test_archive_first_blocks_dispute(disputes, trail):
    lab, t = disputes, trail
    reached, competing, proceed = Event(), Event(), Event()
    with lab.signed_in(t.owner) as (owner, owner_headers), lab.signed_in(t.contributor) as (writer, writer_headers):
        with pause_sql(owner, "after_cursor_execute", locking_case, reached, proceed), pause_sql(
            writer, "before_cursor_execute", releasing, competing,
        ), ThreadPoolExecutor(max_workers=2) as workers:
            archive = workers.submit(lab.request, owner, "PATCH", f"/cases/{t.case}",
                                     headers={**owner_headers, "If-Match": t.version}, json={"status": "archived"})
            try:
                assert reached.wait(5)
                pending = workers.submit(dispute, lab, writer, writer_headers, t.case, t.version, t.note_ids)
                assert competing.wait(5)
            finally:
                proceed.set()
            assert ok(archive.result(timeout=10))["status"] == "archived"
            problem(pending.result(timeout=10), 409, "STATE_CONFLICT")
        assert dispute_state(lab, t.case)[1:] == ([], [], [])
        assert ok(list_disputes(lab, writer, t.case))["items"] == []


@pytest.mark.parametrize("first", ["revocation", "dispute"])
def test_dispute_release_order_and_concurrent_revocation(disputes, trail, first):
    lab, t = disputes, trail
    reached, proceed = Event(), Event()
    other, _ = lab.auth.create("dispute-rights-operator", role="admin")
    before = dispute_state(lab, t.case)
    with lab.signed_in(t.owner) as (client, headers):
        match = releasing if first == "revocation" else appending_dispute
        with observe_sql(client) as statements, pause_sql(client, "before_cursor_execute", match, reached, proceed), \
                ThreadPoolExecutor() as workers:
            pending = workers.submit(dispute, lab, client, headers, t.case, t.version, t.note_ids)
            try:
                assert reached.wait(5)
                if first == "revocation":
                    revoke(lab.evidence, "genome", "analyze")
                else:
                    with pytest.raises(DBAPIError) as blocked, Session(lab.evidence.migration) as tx, tx.begin():
                        tx.execute(text("SET LOCAL lock_timeout='150ms'"))
                        change_rights(tx, "genome", other, "analyze", "denied", lab.evidence.request_id())
                    assert blocked.value.orig.sqlstate == "55P03"
            finally:
                proceed.set()
            response = pending.result(timeout=10)
        lock_kinds = [
            "account" if lock_account(sql) else "case" if locking_case(sql) else "release"
            for sql in statements if lock_account(sql) or locking_case(sql) or releasing(sql)
        ]
        assert lock_kinds == ["account", "release", "release", "case"]
        if first == "revocation":
            problem(response, 404, *HIDDEN)
            assert dispute_state(lab, t.case) == before
        else:
            saved, _ = created(response)
            persisted = dispute_state(lab, t.case)
            revoke(lab.evidence, "genome", "analyze")
            assert ok(list_disputes(lab, client, t.case))["items"] == []
            assert dispute_state(lab, t.case) == persisted
            assert saved["note_ids"] == sorted(t.note_ids)


@pytest.mark.parametrize("change", ["membership", "session", "release_set"])
def test_dispute_revalidates_after_preliminary_authorization(disputes, trail, change):
    lab, t = disputes, trail
    reached, proceed = Event(), Event()
    match = lock_account if change == "session" else locking_case
    before = dispute_state(lab, t.case)
    replacement = None
    if change == "release_set":
        release = publish(lab.evidence, "crosswalk")["crosswalk"]
        replacement = occurrences(lab.evidence, release)[0][0]
    with lab.signed_in(t.contributor) as (client, headers):
        with observe_sql(client) as statements, pause_sql(client, "before_cursor_execute", match, reached, proceed), \
                ThreadPoolExecutor() as workers:
            pending = workers.submit(dispute, lab, client, headers, t.case, t.version, t.note_ids)
            try:
                assert reached.wait(5)
                if change == "session":
                    lab.auth.operation("deactivate", t.contributor)
                else:
                    with lab.auth.connect("migration") as db:
                        db.execute("SELECT id FROM public.research_cases WHERE id=%s FOR UPDATE", (t.case,))
                        if change == "membership":
                            db.execute("UPDATE public.case_members SET revoked_at=now() WHERE case_id=%s AND user_id=%s",
                                       (t.case, t.contributor_id))
                        else:
                            db.execute("UPDATE public.case_evidence SET source_record_id=%s WHERE id=%s",
                                       (replacement, t.genome))
            finally:
                proceed.set()
            response = pending.result(timeout=10)
    status, error = {
        "membership": (404, "NOT_FOUND"), "session": (401, "AUTH_REQUIRED"), "release_set": (409, "STATE_CONFLICT"),
    }[change]
    problem(response, status, error)
    if change == "release_set":
        assert len([item for item in statements if releasing(item)]) == 2
        case_lock = next(index for index, item in enumerate(statements) if locking_case(item))
        assert not any(releasing(item) for item in statements[case_lock:])
    assert dispute_state(lab, t.case) == before


def test_order_independent_dispute_release_locks(disputes, trail):
    lab, t = disputes, trail
    with lab.signed_in(t.owner) as (client, headers):
        captured = []
        version = t.version

        def capture(conn, cursor, statement, params, context, many):
            if releasing(statement):
                captured.append(str(params["release"]))
            elif locking_case(statement):
                captured.append("case")

        engine = client.app.state.database.engine
        event.listen(engine, "before_cursor_execute", capture)
        try:
            for ordering in (t.note_ids, t.note_ids[::-1]):
                _, version = created(dispute(lab, client, headers, t.case, version, ordering))
        finally:
            event.remove(engine, "before_cursor_execute", capture)
        expected = [*sorted(map(str, t.releases.values())), "case"]
        assert captured == expected * 2


def test_dispute_snapshot_consistency(disputes, trail):
    lab, t = disputes, trail
    reached, proceed = Event(), Event()
    with lab.signed_in(t.owner) as (client, headers):
        saved, _ = created(dispute(lab, client, headers, t.case, t.version, t.note_ids))
        baseline = dispute_state(lab, t.case)
        with pause_sql(client, "after_cursor_execute", lambda sql: "pg_current_snapshot()" in sql, reached, proceed), \
                ThreadPoolExecutor() as workers:
            pending = workers.submit(list_disputes, lab, client, t.case)
            try:
                assert reached.wait(5)
                revoke(lab.evidence, "genome", "analyze")
            finally:
                proceed.set()
            assert ok(pending.result(timeout=10))["items"] == [saved]
        assert ok(list_disputes(lab, client, t.case))["items"] == []
        assert dispute_state(lab, t.case) == baseline


@contextmanager
def lose_one_link(lab, chosen):
    name = sql.Identifier("wp09_lose_link_" + secrets.token_hex(8))
    with lab.auth.connect("migration") as db:
        db.execute(sql.SQL(
            "CREATE FUNCTION public.{}() RETURNS trigger LANGUAGE plpgsql SET search_path=pg_catalog AS $$ "
            "BEGIN DELETE FROM public.dispute_notes WHERE dispute_id=NEW.dispute_id AND note_id=NEW.note_id; "
            "RETURN NULL; END $$"
        ).format(name))
        db.execute(sql.SQL(
            "CREATE TRIGGER {} AFTER INSERT ON public.dispute_notes FOR EACH ROW WHEN (NEW.note_id={}) "
            "EXECUTE FUNCTION public.{}()"
        ).format(name, sql.Literal(chosen), name))
    try:
        yield
    finally:
        with lab.auth.connect("migration") as db:
            db.execute(sql.SQL("DROP TRIGGER {} ON public.dispute_notes").format(name))
            db.execute(sql.SQL("DROP FUNCTION public.{}()").format(name))


def test_dispute_atomic_write_failures_and_canary_protection(disputes, trail, caplog):
    lab, t = disputes, trail
    caplog.set_level("INFO", logger="resistmap")
    canary = "wp09_dispute_canary_" + secrets.token_hex(16)
    start, finish = "wp09_start_" + secrets.token_hex(16), "wp09_finish_" + secrets.token_hex(16)
    logfile = Cluster().root / "logs/postgres.log"
    offset = logfile.stat().st_size
    with lab.signed_in(t.owner) as (client, headers):
        baseline = dispute_state(lab, t.case)
        review_state = history(lab, t.case)
        source = {key: occurrences(lab.evidence, release) for key, release in t.releases.items()}
        server_marker(lab, start)
        for name, failed in (
            ("parent", reject_insert(lab, "disputes", sql.SQL("NEW.case_id={}").format(sql.Literal(t.case)))),
            ("link", reject_insert(lab, "dispute_notes", sql.SQL("NEW.case_id={}").format(sql.Literal(t.case)))),
            ("deferred", lose_one_link(lab, t.note_ids[0])),
            ("version", reject_version_update(lab, t.case)),
            ("audit", reject_insert(lab, "audit_events", sql.SQL("NEW.action='dispute_create' AND NEW.outcome='success'"))),
        ):
            with failed, observe_sql(client) as statements:
                response = dispute(lab, client, headers, t.case, t.version, t.note_ids, canary)
                problem(response, 500, "INTERNAL_ERROR")
                assert canary not in response.text and "ETag" not in response.headers
                if name == "deferred":
                    assert any("INSERT INTO public.audit_events" in statement for statement in statements)
                assert dispute_state(lab, t.case) == baseline
                assert history(lab, t.case) == review_state
        with reject_insert(lab, "audit_events", sql.SQL("NEW.action='dispute_create' AND NEW.outcome='denied'")):
            denied = dispute(lab, client, {**headers, "X-CSRF-Token": "wrong"}, t.case, t.version, t.note_ids, canary)
            problem(denied, 403, "CSRF_INVALID")
            request_id = denied.headers["X-Request-ID"]
        assert any("denial_audit_unavailable" in row.message and request_id in row.message for row in caplog.records)
        with lab.auth.connect("migration") as blocker:
            blocker.execute("SELECT id FROM public.research_cases WHERE id=%s FOR UPDATE", (t.case,))
            then = monotonic()
            response = dispute(lab, client, headers, t.case, t.version, t.note_ids, canary)
            problem(response, 503, "DEPENDENCY_UNAVAILABLE")
            assert 1.5 <= monotonic() - then < 5
        server_marker(lab, finish)
        assert dispute_state(lab, t.case) == baseline
        assert history(lab, t.case) == review_state
        assert {key: occurrences(lab.evidence, release) for key, release in t.releases.items()} == source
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
        assert canary.encode() not in window[begin:end], "Dispute reason appeared in the protected PostgreSQL log"
        saved, _ = created(dispute(lab, client, headers, t.case, t.version, t.note_ids, canary))
        assert ok(list_disputes(lab, client, t.case))["items"] == [saved]
        assert dispute_state(lab, t.case)[3][0][4] == {}
    print("Dispute rollback: five DB faults including deferred commit, real lock timeout, correlated denial and zero log canaries")
