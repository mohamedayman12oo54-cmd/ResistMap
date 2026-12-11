from concurrent.futures import ThreadPoolExecutor
from threading import Event

import pytest
from sqlalchemy import event, text
from sqlalchemy.exc import DBAPIError
from sqlalchemy.orm import Session

from app.modules.evidence.registration import change_rights
from test_case_concurrency import inserting_attachment, locking_case, pause_sql, releasing
from test_case_evidence import scenario
from test_case_lifecycle import current, eligibility, patch, result, updated
from test_evidence_reads import HIDDEN, occurrences, ok, problem, publish
from test_research_cases import cases

pytestmark = pytest.mark.integration


def account_lock(statement):
    return "pg_advisory_xact_lock" in statement


def updating_case(statement):
    return statement.startswith("UPDATE public.research_cases")


@pytest.mark.parametrize(("first_archive", "second_archive"), [(False, False), (False, True), (True, False)])
def test_same_owner_overlapping_edits_and_archive(cases, first_archive, second_archive):
    name, owner = cases.auth.create("concurrent-owner")
    with cases.signed_in(name) as (first, first_headers), cases.signed_in(name) as (second, second_headers):
        case = cases.create(first, first_headers).json()["id"]
        first_payload = {"status": "archived"} if first_archive else {"title": "First concurrent edit"}
        second_payload = {"status": "archived"} if second_archive else {"title": "Second concurrent edit"}
        running, waiting, resume = Event(), Event(), Event()
        with pause_sql(first, "after_cursor_execute", account_lock, running, resume), pause_sql(
            second, "before_cursor_execute", account_lock, waiting,
        ), ThreadPoolExecutor(max_workers=2) as work:
            one = work.submit(patch, cases, first, first_headers, case, first_payload)
            try:
                assert running.wait(5)
                two = work.submit(patch, cases, second, second_headers, case, second_payload)
                assert waiting.wait(5)
            finally:
                resume.set()
            winner = updated(one.result(timeout=8), 2)
            problem(two.result(timeout=8), 409 if first_archive else 412,
                    "STATE_CONFLICT" if first_archive else "VERSION_CONFLICT")
        row, audits = current(cases, case)
        assert (row[2], row[5], row[6]) == (winner["title"], winner["status"], 2)
        assert len(audits) == 1 and audits[0][:2] == ("success", owner)


@pytest.mark.parametrize("first", ["archive", "attach"])
def test_attach_archive_race_observes_release_order_and_reconciles_new_set(cases, scenario, first):
    lab, _, records, case = scenario
    name, contributor = cases.auth.create("concurrent-contributor")
    owner = current(cases, case)[0][1]
    cases.member(case, contributor, owner, "contributor")
    with cases.signed_in(lab.actor) as (editor, editor_headers), cases.signed_in(name) as (writer, writer_headers):
        running, waiting, resume = Event(), Event(), Event()
        if first == "archive":
            assert cases.attach(editor, editor_headers, case, records[0]).status_code == 201
            first_client, first_sql = editor, releasing
            second_client, second_sql = writer, releasing
            win = lambda: patch(cases, editor, editor_headers, case, {"status": "archived"}, '"2"')
            lose = lambda: cases.attach(writer, writer_headers, case, records[1], '"2"')
        else:
            first_client, first_sql = writer, inserting_attachment
            second_client, second_sql = editor, locking_case
            win = lambda: cases.attach(writer, writer_headers, case, records[0])
            lose = lambda: patch(cases, editor, editor_headers, case, {"status": "archived"})
        release_calls = []

        def listen(conn, cursor, statement, parameters, context, many):
            if releasing(statement):
                release_calls.append(parameters["release"])

        engine = editor.app.state.database.engine
        event.listen(engine, "before_cursor_execute", listen)
        try:
            with pause_sql(first_client, "after_cursor_execute", first_sql, running, resume), pause_sql(
                second_client, "before_cursor_execute", second_sql, waiting,
            ), ThreadPoolExecutor(max_workers=2) as work:
                a = work.submit(win)
                try:
                    assert running.wait(5)
                    b = work.submit(lose)
                    assert waiting.wait(5)
                finally:
                    resume.set()
                assert a.result(timeout=8).status_code == (200 if first == "archive" else 201)
                rejected = b.result(timeout=8)
                problem(rejected, 409, "STATE_CONFLICT")
        finally:
            event.remove(engine, "before_cursor_execute", listen)
        stored, audits = current(cases, case)
        assert len(cases.state(case)[1]) == 1
        if first == "archive":
            assert stored[5:7] == ("archived", 3) and len(audits) == len(release_calls) == 1
        else:
            assert stored[5:7] == ("draft", 2) and audits == release_calls == []
            assert rejected.json()["message"] == "Case state has changed"


@pytest.mark.parametrize("first", ["revocation", "lifecycle"])
def test_lifecycle_uses_current_rights_after_release_lock(cases, scenario, first):
    lab, _, records, case = scenario
    revoker, _ = cases.auth.create("lifecycle-revoker", role="admin")
    with cases.signed_in(lab.actor) as (client, headers):
        assert cases.attach(client, headers, case, records[0]).status_code == 201
        before = current(cases, case)
        running, resume = Event(), Event()
        match = releasing if first == "revocation" else updating_case
        with pause_sql(client, "before_cursor_execute", match, running, resume), ThreadPoolExecutor(max_workers=1) as work:
            pending = work.submit(patch, cases, client, headers, case, {"title": "Rights protected"}, '"2"')
            try:
                assert running.wait(5)
                if first == "revocation":
                    with Session(lab.migration) as tx, tx.begin():
                        change_rights(tx, "genome", revoker, "analyze", "denied", lab.request_id())
                else:
                    with pytest.raises(DBAPIError) as error, Session(lab.migration) as tx, tx.begin():
                        tx.execute(text("SET LOCAL lock_timeout='150ms'"))
                        change_rights(tx, "genome", revoker, "analyze", "denied", lab.request_id())
                    assert error.value.orig.sqlstate == "55P03"
            finally:
                resume.set()
            response = pending.result(timeout=8)
        if first == "revocation":
            problem(response, 404, *HIDDEN)
            assert current(cases, case) == before
            version = 2
        else:
            updated(response, 3)
            assert len(current(cases, case)[1]) == 1
            with Session(lab.migration) as tx, tx.begin():
                change_rights(tx, "genome", revoker, "analyze", "denied", lab.request_id())
            version = 3
        assert ok(eligibility(cases, client, case)) == result("unknown", "INSUFFICIENT_PERMITTED_EVIDENCE", version)
        assert len(cases.state(case)[1]) == 1


def test_lifecycle_session_invalidation_and_lock_timeout(cases):
    name, _ = cases.auth.create("lifecycle-session")
    with cases.signed_in(name, db_lock_timeout_ms=150) as (client, headers):
        case = cases.create(client, headers).json()["id"]
        before = current(cases, case)
        with cases.auth.connect("migration") as db:
            db.execute("SELECT id FROM public.research_cases WHERE id=%s FOR UPDATE", (case,))
            problem(patch(cases, client, headers, case, {"title": "Blocked"}), 503, "DEPENDENCY_UNAVAILABLE")
        assert current(cases, case) == before
        updated(patch(cases, client, headers, case, {"title": "Recovered"}), 2)
        before = current(cases, case)
        running, resume = Event(), Event()
        with pause_sql(client, "before_cursor_execute", account_lock, running, resume), ThreadPoolExecutor(max_workers=1) as work:
            pending = work.submit(patch, cases, client, headers, case, {"status": "archived"}, '"2"')
            try:
                assert running.wait(5)
                cases.auth.operation("deactivate", name)
            finally:
                resume.set()
            problem(pending.result(timeout=8), 401, "AUTH_REQUIRED")
        assert current(cases, case) == before


def test_all_active_releases_lock_before_case_in_uuid_order(cases, scenario):
    lab, genome, records, case = scenario
    ast = publish(lab, "ast")["ast"]
    ast_record = occurrences(lab, ast)[0][0]
    with cases.signed_in(lab.actor) as (client, headers):
        for version, record in enumerate((records[0], ast_record), 1):
            assert cases.attach(client, headers, case, record, f'"{version}"').status_code == 201
        locks = []

        def capture(conn, cursor, statement, params, context, many):
            if account_lock(statement):
                locks.append("account")
            if releasing(statement):
                locks.append(params["release"])
            if locking_case(statement):
                locks.append("case")
            assert "raw_fields" not in statement

        engine = client.app.state.database.engine
        event.listen(engine, "before_cursor_execute", capture)
        try:
            updated(patch(cases, client, headers, case, {"question": "Scoped metadata edit"}, '"3"'), 4)
        finally:
            event.remove(engine, "before_cursor_execute", capture)
        assert locks == ["account", *sorted((ast, genome)), "case"]
