"""Real overlapping PostgreSQL operations under the accepted lock hierarchy."""
from concurrent.futures import ThreadPoolExecutor
from threading import Event

import pytest
from sqlalchemy import event, text
from sqlalchemy.exc import DBAPIError
from sqlalchemy.orm import Session

from app.modules.evidence.registration import change_rights
from test_case_concurrency import locking_case, pause_sql, releasing
from test_disputes import disputes, trail
from test_evidence_reads import HIDDEN, occurrences, ok, problem, publish, revoke
from test_reports import assess, create_report, output, output_state, report, reports
from test_research_cases import cases
from test_review_transactions import lock_account
from test_reviews import attach, created, observe_sql, reviewed_case, reviews

pytestmark = pytest.mark.integration


def archive(lab, client, headers, case, version):
    return lab.request(client, "PATCH", f"/cases/{case}",
                       headers={**headers, "If-Match": version}, json={"status": "archived"})


@pytest.mark.parametrize(("kind", "first"), [
    ("mutation", "case"), ("mutation", "output"), ("archive", "case"), ("archive", "output"),
    ("assessment", "case"), ("assessment", "output"),
])
def test_output_vs_case_mutation_or_archive(output, trail, kind, first):
    lab, t = output, trail
    archive_case = kind != "mutation"
    writer_name = t.owner if kind == "assessment" else t.contributor
    reached, competing, proceed = Event(), Event(), Event()
    with lab.signed_in(t.owner) as (owner, owner_headers), lab.signed_in(writer_name) as (writer, writer_headers):
        saved = None
        if kind == "assessment":
            saved, _ = created(create_report(lab, owner, owner_headers, t.case, t.version))

        def business():
            if saved is not None:
                return assess(lab, writer, writer_headers, t.case, saved["id"])
            return create_report(lab, writer, writer_headers, t.case, t.version)

        def case_change():
            if archive_case:
                return archive(lab, owner, owner_headers, t.case, t.version)
            return lab.request(owner, "PATCH", f"/cases/{t.case}", json={"title": "Changed synthetic metadata"},
                               headers={**owner_headers, "If-Match": t.version})

        before = output_state(lab, t.case)
        driver, follower = (owner, writer) if first == "case" else (writer, owner)
        first_call, second_call = (case_change, business) if first == "case" else (business, case_change)
        with pause_sql(driver, "after_cursor_execute", locking_case, reached, proceed), pause_sql(
            follower, "before_cursor_execute", lock_account, competing,
        ), ThreadPoolExecutor(max_workers=2) as jobs:
            initial = jobs.submit(first_call)
            try:
                assert reached.wait(5)
                second = jobs.submit(second_call)
                assert competing.wait(5)
            finally:
                proceed.set()
            first_response, second_response = initial.result(timeout=10), second.result(timeout=10)
        after = output_state(lab, t.case)
        assert after[0][0] == before[0][0] + 1
        if first == "case":
            assert ok(first_response)["status"] == ("archived" if archive_case else "draft")
            problem(second_response, 409 if archive_case else 412, "STATE_CONFLICT" if archive_case else "VERSION_CONFLICT")
            assert before[1:] == after[1:]
        else:
            assert first_response.status_code == 201 and second_response.status_code == 200
            if saved is None:
                value = first_response.json()
                assert first_response.headers["ETag"] == t.version
                assert ok(report(lab, writer, t.case, value["id"])) == {**value, "stale": True}
            else:
                assert first_response.json()["status"] == "denied"
                assert ok(report(lab, writer, t.case, saved["id"])) == {**saved, "stale": True}
            assert len(after[3]) == len(before[3]) + 1
            if archive_case:
                again = (assess(lab, writer, writer_headers, t.case, saved["id"]) if saved else
                         create_report(lab, writer, writer_headers, t.case, second_response.headers["ETag"]))
                problem(again, 409, "STATE_CONFLICT")


@pytest.mark.parametrize("operation", ["report", "assessment"])
def test_two_nonversionmutating_writes_commit(output, trail, operation):
    lab, t = output, trail
    name = t.contributor if operation == "report" else t.owner
    reached, attempt, proceed = Event(), Event(), Event()
    with lab.signed_in(t.owner) as (first, first_headers), lab.signed_in(name) as (second, second_headers):
        setup = None if operation == "report" else created(create_report(lab, first, first_headers, t.case, t.version))[0]
        before = output_state(lab, t.case)

        def write(client, headers):
            if setup is not None:
                return assess(lab, client, headers, t.case, setup["id"])
            return create_report(lab, client, headers, t.case, t.version)

        with pause_sql(first, "after_cursor_execute", locking_case, reached, proceed), pause_sql(
            second, "before_cursor_execute", lock_account if setup else releasing, attempt,
        ), ThreadPoolExecutor(max_workers=2) as jobs:
            left = jobs.submit(write, first, first_headers)
            try:
                assert reached.wait(5)
                right = jobs.submit(write, second, second_headers)
                assert attempt.wait(5)
            finally:
                proceed.set()
            a, b = left.result(timeout=10), right.result(timeout=10)
        assert a.status_code == b.status_code == 201 and a.json()["id"] != b.json()["id"]
        after = output_state(lab, t.case)
        assert after[0] == before[0] and len(after[3]) == len(before[3]) + 2
        if setup:
            assert len(after[2]) == 2 and a.json()["status"] == b.json()["status"] == "denied"
        else:
            assert len(after[1]) == 2 and a.headers["ETag"] == b.headers["ETag"] == t.version


@pytest.mark.parametrize("operation", ["report", "assessment"])
@pytest.mark.parametrize("first", ["rights", "output"])
def test_output_rights_lock_and_snapshot_revocation(output, trail, operation, first):
    lab, t = output, trail
    operator, _ = lab.auth.create("output-rights-writer", role="admin")
    reached, proceed = Event(), Event()
    with lab.signed_in(t.owner) as (client, headers):
        saved = None if operation == "report" else created(create_report(lab, client, headers, t.case, t.version))[0]
        before = output_state(lab, t.case)

        def write():
            if saved:
                return assess(lab, client, headers, t.case, saved["id"])
            return create_report(lab, client, headers, t.case, t.version)

        lock_order = []

        def observe(conn, cursor, statement, params, context, many):
            if lock_account(statement):
                lock_order.append("account")
            if releasing(statement):
                lock_order.append(str(params["release"]))
            if locking_case(statement):
                lock_order.append("case")

        engine = client.app.state.database.engine
        event.listen(engine, "before_cursor_execute", observe)
        try:
            with pause_sql(client, "before_cursor_execute", releasing if first == "rights" else locking_case,
                           reached, proceed), ThreadPoolExecutor() as jobs:
                pending = jobs.submit(write)
                try:
                    assert reached.wait(5)
                    if first == "rights":
                        revoke(lab.evidence, "genome", "analyze")
                    else:
                        with pytest.raises(DBAPIError) as waiting, Session(lab.evidence.migration) as tx, tx.begin():
                            tx.execute(text("SET LOCAL lock_timeout='150ms'"))
                            change_rights(tx, "genome", operator, "analyze", "denied", lab.evidence.request_id())
                        assert waiting.value.orig.sqlstate == "55P03"
                finally:
                    proceed.set()
                result = pending.result(timeout=10)
        finally:
            event.remove(engine, "before_cursor_execute", observe)
        assert lock_order == ["account", *sorted(map(str, t.releases.values())), "case"]
        if first == "rights":
            problem(result, 404, *HIDDEN)
            assert output_state(lab, t.case) == before
        else:
            assert result.status_code == 201
            persisted = output_state(lab, t.case)
            revoke(lab.evidence, "genome", "analyze")
            assert ok(reports(lab, client, t.case))["items"] == []
            assert output_state(lab, t.case) == persisted


@pytest.mark.parametrize("change", ["membership", "session", "release_set"])
def test_report_rechecks_protected_scope(output, trail, change):
    lab, t = output, trail
    gate, go = Event(), Event()
    potential = None
    if change == "release_set":
        release = publish(lab.evidence, "crosswalk")["crosswalk"]
        potential = occurrences(lab.evidence, release)[0][0]
    with lab.signed_in(t.contributor) as (writer, writer_headers), lab.signed_in(t.owner) as (owner, owner_headers):
        target = lock_account if change == "session" else locking_case
        with pause_sql(writer, "before_cursor_execute", target, gate, go), observe_sql(writer) as sql, \
                ThreadPoolExecutor() as jobs:
            pending = jobs.submit(create_report, lab, writer, writer_headers, t.case, t.version)
            try:
                assert gate.wait(5)
                if change == "session":
                    lab.auth.operation("deactivate", t.contributor)
                elif change == "membership":
                    with lab.auth.connect("migration") as db:
                        db.execute("SELECT id FROM public.research_cases WHERE id=%s FOR UPDATE", (t.case,))
                        db.execute("UPDATE public.case_members SET revoked_at=now() WHERE case_id=%s AND user_id=%s",
                                   (t.case, t.contributor_id))
                else:
                    _, etag = attach(lab, owner, owner_headers, t.case, t.version, potential)
                    assert etag != t.version
            finally:
                go.set()
            result = pending.result(timeout=10)
        expected = {"session": (401, "AUTH_REQUIRED"), "membership": (404, "NOT_FOUND"),
                    "release_set": (409, "STATE_CONFLICT")}
        problem(result, *expected[change])
        assert output_state(lab, t.case)[1:] == ([], [], [])
        if change == "release_set":
            case_lock = next(index for index, query in enumerate(sql) if locking_case(query))
            assert sum(releasing(query) for query in sql[:case_lock]) == 2
            assert not any(releasing(query) for query in sql[case_lock:])


@pytest.mark.parametrize("detail", [False, True])
def test_output_read_snapshot_is_consistent(output, trail, detail):
    lab, t = output, trail
    with lab.signed_in(t.owner) as (client, headers):
        value, _ = created(create_report(lab, client, headers, t.case, t.version))
        before = output_state(lab, t.case)
        gate, go = Event(), Event()
        get = report if detail else reports
        args = (lab, client, t.case, value["id"]) if detail else (lab, client, t.case)
        with pause_sql(client, "after_cursor_execute", lambda sql: "pg_current_snapshot()" in sql, gate, go), \
                ThreadPoolExecutor() as jobs:
            pending = jobs.submit(get, *args)
            try:
                assert gate.wait(5)
                revoke(lab.evidence, "genome", "analyze")
            finally:
                go.set()
            result = ok(pending.result(timeout=10))
        if detail:
            assert result == value
            problem(get(*args), 404, *HIDDEN)
        else:
            assert result["items"] == [value]
            assert ok(get(*args))["items"] == []
        assert output_state(lab, t.case) == before
