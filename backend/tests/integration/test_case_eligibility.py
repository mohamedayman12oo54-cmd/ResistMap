from concurrent.futures import ThreadPoolExecutor
from threading import Event
from uuid import uuid4

import pytest
from sqlalchemy import event
from sqlalchemy.orm import Session

from app.modules.evidence.fixtures import approved_fixture
from app.modules.evidence.registration import change_rights
from test_case_concurrency import pause_sql
from test_case_evidence import scenario
from test_case_lifecycle import current, eligibility, patch, result, updated
from test_evidence_reads import HIDDEN, occurrences, ok, problem, publish, revoke
from test_research_cases import cases

pytestmark = pytest.mark.integration
UNKNOWN = "INSUFFICIENT_PERMITTED_EVIDENCE"


def test_eligibility_is_scoped_read_only_and_hides_denied_references(cases, scenario):
    lab, genome, records, case = scenario
    ast = publish(lab, "ast")["ast"]
    ast_record = occurrences(lab, ast)[0][0]
    with cases.signed_in(lab.actor) as (client, headers):
        assert ok(eligibility(cases, client, case)) == result("unknown", UNKNOWN, 1)
        for invalid in ({"extra": 1}, [("extra", "1"), ("extra", "2")]):
            problem(eligibility(cases, client, case, params=invalid), 422, "VALIDATION_FAILED")
        problem(eligibility(cases, client, "not-a-uuid"), 422, "VALIDATION_FAILED")
        problem(eligibility(cases, client, uuid4()), 404, *HIDDEN)
        assert cases.attach(client, headers, case, records[0]).status_code == 201
        assert ok(eligibility(cases, client, case)) == result("eligible_for_demo", "DEMO_SCOPE_ONLY", 2)
        assert cases.attach(client, headers, case, ast_record, '"2"').status_code == 201
        revoke(lab, "genome", "analyze")
        assert ok(eligibility(cases, client, case)) == result("eligible_for_demo", "DEMO_SCOPE_ONLY", 3)
        revoke(lab, "ast", "view")
        before = current(cases, case), cases.state(case)
        session_query = (
            "SELECT expires_at,revoked_at FROM public.sessions JOIN public.users ON users.id=sessions.user_id "
            "WHERE users.username=%s ORDER BY sessions.id"
        )
        with lab.connect("backup") as db:
            sessions_before = db.execute(session_query, (lab.actor,)).fetchall()
            audits_before = db.execute("SELECT count(*) FROM public.audit_events").fetchone()
        observed_sql = []

        def capture(conn, cursor, statement, args, context, many):
            observed_sql.append(statement)

        engine = client.app.state.database.engine
        event.listen(engine, "before_cursor_execute", capture)
        try:
            hidden = eligibility(cases, client, case)
        finally:
            event.remove(engine, "before_cursor_execute", capture)
        assert ok(hidden) == result("unknown", UNKNOWN, 3)
        assert "ETag" not in hidden.headers
        assert any("public.usage_decisions" in sql for sql in observed_sql)
        assert not any("public.case_evidence" in sql or "public.source_records" in sql for sql in observed_sql)
        for identifier in (genome, ast, records[0], ast_record):
            assert str(identifier) not in hidden.text
        assert (current(cases, case), cases.state(case)) == before
        with lab.connect("backup") as db:
            assert db.execute(session_query, (lab.actor,)).fetchall() == sessions_before
            assert db.execute("SELECT count(*) FROM public.audit_events").fetchone() == audits_before

        empty = cases.create(client, headers).json()["id"]
        for version in (1, 2):
            updated(patch(cases, client, headers, empty, {"title": "Synthetic case"}, f'"{version}"'), version + 1)
        assert ok(eligibility(cases, client, empty)) == hidden.json()
        with Session(lab.migration) as tx, tx.begin():
            change_rights(tx, "genome", lab.actor, "analyze", "allowed", lab.request_id())
        assert ok(eligibility(cases, client, case)) == result("eligible_for_demo", "DEMO_SCOPE_ONLY", 3)
        with lab.connect("migration") as db:
            db.execute("UPDATE public.case_evidence SET removed_at=now(),removed_by=added_by "
                       "WHERE case_id=%s AND source_record_id=%s", (case, records[0]))
        assert ok(eligibility(cases, client, case)) == result("unknown", UNKNOWN, 3)
        assert len(cases.state(case)[1]) == 2
        caps = ok(cases.request(client, "GET", "/capabilities"))
        assert caps == {"data_mode": "synthetic_only", "genomic": "unavailable", "surveillance": "out_of_scope",
                        "ml": "disabled", "external_disclosure": "disabled", "contract_version": "0.5.0"}


def test_untrusted_rights_and_unpublished_reference_never_supply_eligibility(cases, scenario):
    lab, release, records, case = scenario
    where = " WHERE release_id=%s AND operation='analyze'"
    with cases.signed_in(lab.actor) as (client, headers):
        assert cases.attach(client, headers, case, records[0]).status_code == 201
        before = current(cases, case)
        for fields, restore in (
            ("status='unknown'", "status='allowed'"),
            ("expires_at=now()-interval '1 day'", "expires_at=NULL"),
            ("basis_ref='untrusted-canary'", None),
        ):
            with lab.connect("migration") as db:
                db.execute("UPDATE public.usage_decisions SET " + fields + where, (release,))
            assert ok(eligibility(cases, client, case)) == result("unknown", UNKNOWN, 2)
            problem(patch(cases, client, headers, case, {"status": "archived"}, '"2"'), 404, *HIDDEN)
            with lab.connect("migration") as db:
                if restore is not None:
                    db.execute("UPDATE public.usage_decisions SET " + restore + where, (release,))
                else:
                    db.execute("UPDATE public.usage_decisions SET basis_ref=%s" + where,
                               (approved_fixture("genome").basis, release))
        conflict = uuid4()
        with lab.connect("migration") as db:
            db.execute(
                "INSERT INTO public.usage_decisions "
                "(id,release_id,purpose,operation,audience,status,authority_label,basis_ref,recorded_by) "
                "SELECT %s,release_id,purpose,operation,audience,status,authority_label,basis_ref,recorded_by "
                "FROM public.usage_decisions" + where, (conflict, release),
            )
        assert ok(eligibility(cases, client, case)) == result("unknown", UNKNOWN, 2)
        with lab.connect("migration") as db:
            db.execute("DELETE FROM public.usage_decisions WHERE id=%s", (conflict,))
            run = uuid4()
            db.execute(
                "INSERT INTO public.import_runs(id,release_id,actor_id,parser_version,status) "
                "SELECT %s,%s,id,%s,'started' FROM public.users WHERE username=%s",
                (run, release, approved_fixture("genome").parser, lab.actor),
            )
            # Test-owner corruption of the association exercises the publication
            # predicate. Runtime cannot change an original's run.
            db.execute("UPDATE public.source_records SET import_run_id=%s WHERE id=%s", (run, records[0]))
        assert ok(eligibility(cases, client, case)) == result("unknown", UNKNOWN, 2)
        problem(patch(cases, client, headers, case, {"title": "Hidden publication"}, '"2"'), 404, *HIDDEN)
        with lab.connect("migration") as db:
            db.execute("UPDATE public.source_records SET import_run_id=(SELECT id FROM public.import_runs "
                       "WHERE release_id=%s AND status='succeeded') WHERE id=%s", (release, records[0]))
            db.execute("DELETE FROM public.usage_decisions WHERE release_id=%s AND operation IN ('view','analyze')",
                       (release,))
        assert ok(eligibility(cases, client, case)) == result("unknown", UNKNOWN, 2)
        assert current(cases, case) == before


@pytest.mark.parametrize("change", ["archive", "revoke"])
@pytest.mark.parametrize("when", ["before_cursor_execute", "after_cursor_execute"])
def test_eligibility_snapshot_keeps_version_and_authority_coherent(cases, scenario, change, when):
    lab, _, records, case = scenario
    with cases.signed_in(lab.actor) as (reader, _), cases.signed_in(lab.actor) as (writer, writer_headers):
        assert cases.attach(writer, writer_headers, case, records[0]).status_code == 201
        old = result("eligible_for_demo", "DEMO_SCOPE_ONLY", 2)
        reached, resume = Event(), Event()
        with pause_sql(reader, when, lambda sql: sql.startswith("SELECT pg_current_snapshot()"), reached, resume),                 ThreadPoolExecutor(max_workers=1) as work:
            pending = work.submit(eligibility, cases, reader, case)
            try:
                assert reached.wait(5)
                if change == "archive":
                    updated(patch(cases, writer, writer_headers, case, {"status": "archived"}, '"2"'), 3)
                    new = result("blocked", "CASE_ARCHIVED", 3)
                else:
                    revoke(lab, "genome", "analyze")
                    new = result("unknown", UNKNOWN, 2)
            finally:
                resume.set()
            first = ok(pending.result(timeout=8))
        assert first == (old if when == "after_cursor_execute" else new)
        assert ok(eligibility(cases, reader, case)) == new
