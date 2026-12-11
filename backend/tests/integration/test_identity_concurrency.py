from concurrent.futures import ThreadPoolExecutor
from threading import Event
import json
import logging

from psycopg import sql
import pytest
from sqlalchemy import event, text
from sqlalchemy.exc import DBAPIError
from sqlalchemy.orm import Session

from app.modules.evidence.registration import change_rights
from test_case_concurrency import pause_sql, releasing
from test_evidence_reads import HIDDEN, ok, problem
from test_identity import created, identity, library
from test_research_cases import reject_insert

pytestmark = pytest.mark.integration


@pytest.mark.parametrize("first", ["revocation", "diagnostic"])
def test_rights_writer_and_diagnostic_serialize(identity, library, first):
    releases, records = library
    lab, auth = identity.evidence, identity.auth
    operator, _ = auth.create("identity-rights-admin", role="admin")
    anchor = records["ast"][2]
    started, resume = Event(), Event()
    match = releasing if first == "revocation" else lambda sql: sql.startswith("INSERT INTO public.identity_investigations")
    with auth.client() as client:
        headers = identity.login(client)
        before = identity.state()
        with pause_sql(client, "before_cursor_execute", match, started, resume), ThreadPoolExecutor(max_workers=1) as work:
            pending = work.submit(identity.create, client, headers, anchor, [releases["crosswalk"]])
            try:
                assert started.wait(6)
                if first == "revocation":
                    with Session(lab.migration) as tx, tx.begin():
                        change_rights(tx, "crosswalk", operator, "analyze", "denied", lab.request_id())
                else:
                    with pytest.raises(DBAPIError) as locked, Session(lab.migration) as tx, tx.begin():
                        tx.execute(text("SET LOCAL lock_timeout='150ms'"))
                        change_rights(tx, "crosswalk", operator, "analyze", "denied", lab.request_id())
                    assert locked.value.orig.sqlstate == "55P03"
            finally:
                resume.set()
            result = pending.result(timeout=9)
        if first == "revocation":
            problem(result, 404, *HIDDEN)
            assert identity.state() == before
        else:
            diagnostic = created(result)
            saved = identity.state()
            assert len(saved[0]) == len(saved[1]) == 1
            with Session(lab.migration) as tx, tx.begin():
                change_rights(tx, "crosswalk", operator, "analyze", "denied", lab.request_id())
            problem(identity.get(client, diagnostic["id"]), 404, *HIDDEN)
            assert identity.state() == saved


def test_overlapping_reversed_scopes_take_same_sorted_release_order(identity, library):
    releases, records = library
    auth = identity.auth
    user, _ = auth.create("concurrent-identity")
    scopes = [releases["genome"], releases["crosswalk"]]
    sorted_expected = sorted([*scopes, releases["ast"]])
    entered, waiting, resume = Event(), Event(), Event()
    order = [[], []]
    with auth.client() as first, auth.client() as second:
        headers = [identity.login(first), identity.login(second, user)]
        engines = [client.app.state.database.engine for client in (first, second)]

        def receiver(index):
            def receive(conn, cursor, statement, params, context, many):
                if releasing(statement):
                    order[index].append(params["release"])
            return receive

        listeners = [receiver(i) for i in range(2)]
        for engine, listener in zip(engines, listeners, strict=True):
            event.listen(engine, "before_cursor_execute", listener)
        try:
            with pause_sql(first, "after_cursor_execute", releasing, entered, resume), pause_sql(
                second, "before_cursor_execute", releasing, waiting
            ), ThreadPoolExecutor(max_workers=2) as work:
                one = work.submit(identity.create, first, headers[0], records["ast"][2], scopes)
                try:
                    assert entered.wait(6)
                    two = work.submit(identity.create, second, headers[1], records["ast"][2], scopes[::-1])
                    assert waiting.wait(6)
                finally:
                    resume.set()
                a = created(one.result(timeout=9))
                b = created(two.result(timeout=9))
        finally:
            for engine, listener in zip(engines, listeners, strict=True):
                event.remove(engine, "before_cursor_execute", listener)
    assert order == [sorted_expected, sorted_expected]
    assert a["scope_snapshot_ids"] == b["scope_snapshot_ids"] == list(map(str, sorted(scopes)))
    assert a["outcome"] == b["outcome"] == "ambiguous"


def test_protected_session_recheck_and_bounded_release_lock(identity, library):
    releases, records = library
    lab, auth = identity.evidence, identity.auth
    user, _ = auth.create("identity-session")
    with auth.client(db_lock_timeout_ms=150) as client:
        headers = identity.login(client, user)
        with lab.connect("migration") as blocking:
            blocking.execute("SELECT public.rm_lock_evidence_release(%s)", (releases["crosswalk"],))
            problem(identity.create(client, headers, records["ast"][2], [releases["crosswalk"]]),
                    503, "DEPENDENCY_UNAVAILABLE")
        assert identity.state() == ([], [])
        started, resume = Event(), Event()
        with pause_sql(client, "before_cursor_execute", lambda sql: "pg_advisory_xact_lock" in sql,
                       started, resume), ThreadPoolExecutor(max_workers=1) as work:
            pending = work.submit(identity.create, client, headers, records["ast"][2], [releases["crosswalk"]])
            try:
                assert started.wait(6)
                auth.operation("deactivate", user)
            finally:
                resume.set()
            problem(pending.result(timeout=9), 401, "AUTH_REQUIRED")
        assert identity.state() == ([], [])


@pytest.mark.parametrize("fail_at", ["investigation", "link", "audit"])
def test_rollback_and_bounded_denial_preserve_original_error(identity, library, fail_at, caplog):
    releases, records = library
    lab, auth = identity.evidence, identity.auth
    caplog.set_level(logging.INFO, logger="resistmap")
    anchor = records["ast"][2]
    conditions = {
        "investigation": ("identity_investigations", sql.SQL("NEW.anchor_record_id={}::uuid").format(sql.Literal(anchor))),
        "link": ("identity_links", sql.SQL("NEW.status='suggested'")),
        "audit": ("audit_events", sql.SQL("NEW.action='identity_investigate'")),
    }
    table, condition = conditions[fail_at]
    with auth.client() as client:
        headers = identity.login(client)
        with reject_insert(identity, table, condition):
            response = identity.create(client, headers, anchor, [releases["crosswalk"]])
            problem(response, 500, "INTERNAL_ERROR")
            if fail_at == "audit":
                denied = identity.create(client, {**headers, "X-CSRF-Token": "synthetic-private-csrf"},
                                         anchor, [releases["crosswalk"]])
                problem(denied, 403, "CSRF_INVALID")
        assert identity.state() == ([], [])
        with lab.connect("backup") as db:
            audits = db.execute(
                "SELECT outcome,resource_id,metadata FROM public.audit_events WHERE request_id=%s",
                (response.headers["X-Request-ID"],),
            ).fetchall()
        if fail_at == "audit":
            assert audits == []
            fallback = [
                json.loads(entry.message)["request_id"] for entry in caplog.records
                if entry.name == "resistmap" and "denial_audit_unavailable" in entry.message
            ]
            assert set(fallback) == {response.headers["X-Request-ID"], denied.headers["X-Request-ID"]}
        else:
            assert audits == [("failed", None, {})]
        for value in (headers["X-CSRF-Token"], client.cookies.get("rm_session"), "562.56900",
                      "synthetic-private-csrf", str(anchor), "Exact text in the same reported namespace"):
            assert value not in caplog.text + response.text
        recovered = created(identity.create(client, headers, anchor, [releases["crosswalk"]]))
        assert ok(identity.get(client, recovered["id"])) == recovered
