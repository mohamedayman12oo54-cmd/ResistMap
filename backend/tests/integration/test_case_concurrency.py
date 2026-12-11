from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from threading import Event

import pytest
from sqlalchemy import event, text
from sqlalchemy.exc import DBAPIError
from sqlalchemy.orm import Session

from app.modules.evidence.registration import change_rights
from test_case_evidence import scenario
from test_evidence_reads import HIDDEN, occurrences, ok, problem, publish, revoke
from test_research_cases import cases

pytestmark = pytest.mark.integration


@contextmanager
def pause_sql(client, when, match, reached, proceed=None):
    engine = client.app.state.database.engine

    def callback(conn, cursor, statement, params, context, many):
        if match(statement) and not reached.is_set():
            reached.set()
            if proceed is not None:
                assert proceed.wait(8), "Test did not release the paused SQL statement"

    event.listen(engine, when, callback)
    try:
        yield
    finally:
        event.remove(engine, when, callback)


def releasing(statement):
    return statement.startswith("SELECT public.rm_lock_evidence_release")


def locking_case(statement):
    return "FROM public.research_cases" in statement and "FOR UPDATE" in statement


def inserting_attachment(statement):
    return statement.startswith("INSERT INTO public.case_evidence")


@pytest.mark.parametrize("duplicate", [False, True])
def test_writers_overlap_on_real_resource_locks(cases, scenario, duplicate):
    lab, _, records, case = scenario
    if duplicate:
        target, second_version, expected, code = records[0], '"2"', 409, "STATE_CONFLICT"
    else:
        other = publish(lab, "ast")["ast"]
        target, second_version, expected, code = occurrences(lab, other)[0][0], '"1"', 412, "VERSION_CONFLICT"
    member, member_id = cases.auth.create("concurrent-writer")
    with lab.connect("backup") as db:
        owner, = db.execute("SELECT owner_id FROM public.research_cases WHERE id=%s", (case,)).fetchone()
    cases.member(case, member_id, owner, "contributor")
    first_locked, second_entered, proceed = Event(), Event(), Event()
    expected_wait = releasing if duplicate else locking_case
    with cases.signed_in(lab.actor) as (first, first_headers), cases.signed_in(member) as (second, second_headers):
        with pause_sql(first, "after_cursor_execute", locking_case, first_locked, proceed), pause_sql(
            second, "before_cursor_execute", expected_wait, second_entered
        ), ThreadPoolExecutor(max_workers=2) as work:
            first_request = work.submit(cases.attach, first, first_headers, case, records[0])
            try:
                assert first_locked.wait(5)
                second_request = work.submit(cases.attach, second, second_headers, case, target, second_version)
                assert second_entered.wait(5)
            finally:
                proceed.set()
            success = first_request.result(timeout=8)
            assert success.status_code == 201 and success.headers["ETag"] == '"2"'
            problem(second_request.result(timeout=8), expected, code)
    state, attachments, logs = cases.state(case)
    assert state[0] == 2 and len(attachments) == 1
    assert [row[0] for row in logs].count("case_attach") == 1


@pytest.mark.parametrize("first", ["revocation", "attachment"])
def test_rights_writer_serializes_with_attachment(cases, scenario, first):
    lab, _, records, case = scenario
    with cases.signed_in(lab.actor) as (client, headers):
        # The rights CLI uses the same actor lock as HTTP when run by the same
        # person. A distinct active operator isolates the release-lock conflict.
        operator, _ = cases.auth.create("rights-operator", role="admin")
        before = cases.state(case)
        reached, proceed = Event(), Event()
        match = releasing if first == "revocation" else inserting_attachment
        with pause_sql(client, "before_cursor_execute", match, reached, proceed), ThreadPoolExecutor(max_workers=1) as work:
            pending = work.submit(cases.attach, client, headers, case, records[0])
            try:
                assert reached.wait(5)
                if first == "revocation":
                    with Session(lab.migration) as tx, tx.begin():
                        change_rights(tx, "genome", operator, "analyze", "denied", lab.request_id())
                else:
                    with pytest.raises(DBAPIError) as failure, Session(lab.migration) as tx, tx.begin():
                        tx.execute(text("SET LOCAL lock_timeout='150ms'"))
                        change_rights(tx, "genome", operator, "analyze", "denied", lab.request_id())
                    assert failure.value.orig.sqlstate == "55P03"
            finally:
                proceed.set()
            response = pending.result(timeout=8)
        if first == "revocation":
            problem(response, 404, *HIDDEN)
            assert cases.state(case) == before
        else:
            assert response.status_code == 201 and response.headers["ETag"] == '"2"'
            saved = cases.state(case)
            revoke(lab, "genome", "analyze")
            assert ok(cases.request(client, "GET", f"/cases/{case}/evidence"))["items"] == []
            assert cases.state(case) == saved and len(saved[1]) == 1


@pytest.mark.parametrize("change", ["session", "membership"])
def test_revalidates_session_and_membership_after_preliminary_access(cases, scenario, change):
    lab, _, records, case = scenario
    name, member = cases.auth.create("revoked-writer")
    with lab.connect("backup") as db:
        owner, = db.execute("SELECT owner_id FROM public.research_cases WHERE id=%s", (case,)).fetchone()
    cases.member(case, member, owner, "contributor")
    with cases.signed_in(name) as (client, headers):
        reached, proceed = Event(), Event()
        if change == "session":
            def match(statement):
                return "pg_advisory_xact_lock" in statement
        else:
            match = locking_case
        before = cases.state(case)
        with pause_sql(client, "before_cursor_execute", match, reached, proceed), ThreadPoolExecutor(max_workers=1) as work:
            pending = work.submit(cases.attach, client, headers, case, records[0])
            try:
                assert reached.wait(5)
                if change == "session":
                    cases.auth.operation("deactivate", name)
                else:
                    with lab.connect("migration") as db:
                        db.execute("SELECT id FROM public.research_cases WHERE id=%s FOR UPDATE", (case,))
                        db.execute("UPDATE public.case_members SET revoked_at=now() WHERE case_id=%s AND user_id=%s",
                                   (case, member))
            finally:
                proceed.set()
            result = pending.result(timeout=8)
        if change == "session":
            problem(result, 401, "AUTH_REQUIRED")
        else:
            problem(result, 404, *HIDDEN)
        assert cases.state(case) == before


def test_attach_lock_timeout_is_bounded_and_rolls_back(cases, scenario):
    lab, _, records, case = scenario
    with cases.signed_in(lab.actor, db_lock_timeout_ms=150) as (client, headers):
        before = cases.state(case)
        with lab.connect("migration") as blocker:
            blocker.execute("SELECT id FROM public.research_cases WHERE id=%s FOR UPDATE", (case,))
            problem(cases.attach(client, headers, case, records[0]), 503, "DEPENDENCY_UNAVAILABLE")
        assert cases.state(case) == before
        assert cases.attach(client, headers, case, records[0]).headers["ETag"] == '"2"'
