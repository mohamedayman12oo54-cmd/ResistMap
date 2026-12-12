"""Logical evidence removal, active views and historical report references."""
from concurrent.futures import ThreadPoolExecutor
from threading import Event

from psycopg import sql
import pytest

from test_case_concurrency import pause_sql, releasing
from test_disputes import disputes
from test_evidence_reads import HIDDEN, occurrences, ok, problem, publish, revoke
from test_reports import create_report, output, report
from test_research_cases import cases, reject_insert
from test_reviews import attach, body, comparison, created, new_case, note, notes, reviews

pytestmark = pytest.mark.integration


def detach(lab, client, headers, case, occurrence, tag):
    if tag is not None:
        headers = {**headers, "If-Match": tag}
    return lab.request(client, "DELETE", f"/cases/{case}/evidence/{occurrence}", headers=headers)


def history(lab, case, source):
    with lab.auth.connect("backup") as db:
        return (
            db.execute("SELECT * FROM public.source_records WHERE id=%s", (source,)).fetchone(),
            db.execute("SELECT id,case_id,source_record_id,added_by,added_at,removed_at,removed_by "
                       "FROM public.case_evidence WHERE case_id=%s ORDER BY added_at,id", (case,)).fetchall(),
            db.execute("SELECT actor_id,resource_id FROM public.audit_events WHERE action='case_detach' "
                       "AND outcome='success' AND resource_id IN "
                       "(SELECT id::text FROM public.case_evidence WHERE case_id=%s)", (case,)).fetchall(),
        )


def test_occurrence_history_and_stale_reports(output):
    lab = output
    owner, actor = lab.auth.create()
    release = publish(lab.evidence, "ast")["ast"]
    source = occurrences(lab.evidence, release)[0][0]
    with lab.signed_in(owner) as (client, headers):
        case, tag = new_case(lab, client, headers)
        root = f"/cases/{case}"
        original, tag = attach(lab, client, headers, case, tag, source)
        review, tag = created(note(lab, client, headers, case, tag, body(case_evidence_ids=[original])))
        draft, unchanged = created(create_report(lab, client, headers, case, tag))
        assert unchanged == tag == '"3"' and not draft["stale"]
        assert draft["snapshot"]["attachment_ids"] == [original]
        before, (row,), _ = history(lab, case, source)
        assert before and row[-2:] == (None, None)
        removed = detach(lab, client, headers, case, original, tag)
        assert removed.status_code == 204 and removed.content == b"" and removed.headers["ETag"] == '"4"'
        # Reconcile from reads without replaying the mutation.
        assert lab.request(client, "GET", root).headers["ETag"] == '"4"'
        assert ok(lab.request(client, "GET", root + "/evidence"))["items"] == []
        assert ok(lab.request(client, "GET", root + "/eligibility"))["status"] == "unknown"
        problem(comparison(lab, client, case, original), 404, *HIDDEN)
        after, (old,), audit = history(lab, case, source)
        assert after == before and old[:5] == row[:5] and old[5] is not None and old[6] == actor
        assert audit == [(actor, original)]
        assert ok(notes(lab, client, case))["items"] == [review]
        stale = ok(report(lab, client, case, draft["id"]))
        assert stale["snapshot_sha256"] == draft["snapshot_sha256"] and stale == {**draft, "stale": True}
        problem(detach(lab, client, headers, case, original, '"4"'), 404, *HIDDEN)
        replacement, tag = attach(lab, client, headers, case, '"4"', source)
        assert replacement != original and tag == '"5"'
        problem(lab.attach(client, headers, case, source, tag), 409, "STATE_CONFLICT")
        current, = ok(lab.request(client, "GET", root + "/evidence"))["items"]
        assert current["id"] == replacement
        assert ok(comparison(lab, client, case, replacement))["ast"]
        assert ok(lab.request(client, "GET", root + "/eligibility"))["status"] == "eligible_for_demo"
        second, version = created(create_report(lab, client, headers, case, tag))
        assert version == tag and not second["stale"]
        assert set(second["snapshot"]["attachment_ids"]) == {original, replacement}
        assert ok(report(lab, client, case, draft["id"])) == stale
        assert ok(notes(lab, client, case))["items"] == [review]
        final, (earlier, active), events = history(lab, case, source)
        assert final == before and earlier == old and events == audit
        assert str(active[0]) == replacement and active[-2:] == (None, None)


def test_detach_scope_preconditions_rollback_and_archive(cases):
    lab = cases
    owner, actor = lab.auth.create()
    author, user = lab.auth.create("writer")
    release = publish(lab.evidence, "genome")["genome"]
    source = occurrences(lab.evidence, release)[0][0]
    with lab.signed_in(owner) as (client, headers), lab.signed_in(author) as (writer, wh):
        case, initial = new_case(lab, client, headers)
        other, _ = new_case(lab, client, headers)
        lab.member(case, user, actor, "contributor")
        item, tag = attach(lab, writer, wh, case, initial, source)
        before = lab.state(case), history(lab, case, source)
        problem(detach(lab, writer, wh, case, item, tag), 403, "FORBIDDEN")
        problem(detach(lab, client, headers, other, item, initial), 404, *HIDDEN)
        problem(detach(lab, client, headers, case, item, None), 428, "PRECONDITION_REQUIRED")
        problem(detach(lab, client, headers, case, item, initial), 412, "VERSION_CONFLICT")
        with reject_insert(lab, "audit_events", sql.SQL("NEW.action='case_detach' AND NEW.outcome='success'")):
            problem(detach(lab, client, headers, case, item, tag), 500, "INTERNAL_ERROR")
        assert (lab.state(case), history(lab, case, source)) == before
        archived = lab.request(client, "PATCH", f"/cases/{case}", headers={**headers, "If-Match": tag},
                               json={"status": "archived"})
        assert ok(archived)["version"] == 3
        problem(detach(lab, client, headers, case, item, '"3"'), 409, "STATE_CONFLICT")
        assert history(lab, case, source) == before[1]


@pytest.mark.parametrize("right", ["view", "analyze"])
def test_detach_requires_current_rights(cases, right):
    lab = cases
    owner, _ = lab.auth.create()
    release = publish(lab.evidence, "genome")["genome"]
    source = occurrences(lab.evidence, release)[0][0]
    with lab.signed_in(owner) as (client, headers):
        case, tag = new_case(lab, client, headers)
        item, tag = attach(lab, client, headers, case, tag, source)
        before = lab.state(case)
        reached, proceed = Event(), Event()
        with pause_sql(client, "before_cursor_execute", releasing, reached, proceed), ThreadPoolExecutor(1) as pool:
            pending = pool.submit(detach, lab, client, headers, case, item, tag)
            try:
                assert reached.wait(5)
                revoke(lab.evidence, "genome", right)
            finally:
                proceed.set()
            problem(pending.result(timeout=8), 404, *HIDDEN)
        assert lab.state(case) == before
