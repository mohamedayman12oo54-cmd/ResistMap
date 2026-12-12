"""Owner-managed case membership through the application and the dedicated database."""
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from uuid import uuid4

from psycopg import sql
import pytest

from test_evidence_reads import HIDDEN, occurrences, ok, problem, publish, revoke
from test_research_cases import cases, reject_insert
from test_disputes import dispute, disputes, list_disputes, trail
from test_reports import assess, create_report, output, report
from test_reviews import body, created, new_case, note, notes, reviewed_case, reviews

pytestmark = pytest.mark.integration


def change(lab, client, headers, case, user, tag, level=None):
    if tag is not None:
        headers = {**headers, "If-Match": tag}
    path = f"/cases/{case}/members/{user}"
    if level is None:
        return lab.request(client, "DELETE", path, headers=headers)
    return lab.request(client, "PUT", path, headers=headers, json={"access_level": level})


def page(lab, client, case, **params):
    return ok(lab.request(client, "GET", f"/cases/{case}/members", params=params))


def events(lab, case):
    with lab.auth.connect("backup") as db:
        return db.execute(
            "SELECT action,actor_id,metadata FROM public.audit_events "
            "WHERE resource_id=%s AND resource_type='case' AND action LIKE 'member_%%' "
            "AND outcome='success' ORDER BY created_at,id", (str(case),),
        ).fetchall()


def test_membership_lifecycle(cases):
    lab = cases
    owner, actor = lab.auth.create("owner")
    user, target = lab.auth.create("reader")
    _, second = lab.auth.create("second", role="admin")
    release = publish(lab.evidence, "genome")["genome"]
    record = occurrences(lab.evidence, release)[0][0]
    with lab.signed_in(owner) as (client, headers), lab.signed_in(user) as (reader, rh):
        case, tag = new_case(lab, client, headers)
        root = f"/cases/{case}"
        assert page(lab, client, case) == {"items": [], "limit": 50, "offset": 0, "has_more": False}

        def assign(version, level, member=target):
            result = change(lab, client, headers, case, member, f'"{version}"', level)
            item = ok(result)
            assert result.headers["ETag"] == f'"{version + 1}"'
            assert item == {"user_id": str(member), "access_level": level, "added_at": item["added_at"],
                            "revoked_at": None}
            assert item["added_at"].endswith("Z")
            return item

        first = assign(1, "viewer")
        assert ok(lab.request(reader, "GET", root))["version"] == 2
        problem(lab.attach(reader, rh, case, record, '"2"'), 403, "FORBIDDEN")
        problem(lab.request(reader, "GET", root + "/members"), 403, "FORBIDDEN")
        before = lab.state(case)
        problem(change(lab, client, headers, case, target, tag, "viewer"), 412, "VERSION_CONFLICT")
        repeat = change(lab, client, headers, case, target, '"2"', "viewer")
        assert ok(repeat) == first and repeat.headers["ETag"] == '"2"'
        assert lab.state(case) == before and len(events(lab, case)) == 1
        other = assign(2, "contributor", second)
        assert page(lab, client, case, limit=1) == {"items": [first], "offset": 0, "limit": 1, "has_more": True}
        assert page(lab, client, case, offset=1, limit=1) == {
            "items": [other], "offset": 1, "limit": 1, "has_more": False,
        }
        assert assign(3, "contributor") == {**first, "access_level": "contributor"}
        assert lab.attach(reader, rh, case, record, '"4"').status_code == 201
        assert assign(5, "viewer") == first
        problem(lab.attach(reader, rh, case, record, '"6"'), 403, "FORBIDDEN")
        revoked = change(lab, client, headers, case, target, '"6"')
        assert revoked.status_code == 204 and revoked.content == b"" and revoked.headers["ETag"] == '"7"'
        stored = page(lab, client, case)["items"][0]
        assert stored == {**first, "revoked_at": stored["revoked_at"]} and stored["revoked_at"].endswith("Z")
        problem(lab.request(reader, "GET", root), 404, *HIDDEN)
        assert ok(lab.request(reader, "GET", "/cases"))["items"] == []
        before = lab.state(case)
        problem(change(lab, client, headers, case, target, '"6"'), 412, "VERSION_CONFLICT")
        again = change(lab, client, headers, case, target, '"7"')
        assert again.status_code == 204 and not again.content and again.headers["ETag"] == '"7"'
        assert page(lab, client, case)["items"][0] == stored and lab.state(case) == before
        revoke(lab.evidence, "genome", "analyze")
        renewed = assign(7, "contributor")
        assert renewed["added_at"] != first["added_at"]
        assert page(lab, client, case)["items"] == [other, renewed]
        assert ok(lab.request(reader, "GET", root))["version"] == 8
        assert ok(lab.request(reader, "GET", root + "/evidence"))["items"] == []
        with lab.auth.connect("backup") as db:
            assert db.execute(
                "SELECT m.added_by,u.role FROM public.case_members m JOIN public.users u ON m.user_id=u.id "
                "WHERE case_id=%s AND user_id=%s", (case, target),
            ).fetchall() == [(actor, "researcher")]
        assert events(lab, case) == [
            ("member_" + action, actor, {"user_id": str(member), "access_level": level})
            for action, member, level in (
                ("add", target, "viewer"), ("add", second, "contributor"),
                ("change", target, "contributor"), ("change", target, "viewer"),
                ("revoke", target, "viewer"), ("reactivate", target, "contributor"),
            )
        ]


def test_member_inputs_and_archive(cases):
    owner, actor = cases.auth.create()
    inactive, disabled = cases.auth.create("inactive")
    cases.auth.operation("deactivate", inactive)
    _, user = cases.auth.create("active")
    admin, _ = cases.auth.create("admin", role="admin")
    with cases.signed_in(owner) as (client, headers), cases.signed_in(admin) as (other, _):
        case, tag = new_case(cases, client, headers)
        root = f"/cases/{case}"
        problem(cases.request(other, "GET", root + "/members"), 404, *HIDDEN)
        for params in ({"limit": 0}, {"limit": 101}, {"offset": -1}, {"offset": 1000001}):
            problem(cases.request(client, "GET", root + "/members", params=params), 422, "VALIDATION_FAILED")
        for invalid in (actor, disabled, uuid4()):
            problem(change(cases, client, headers, case, invalid, tag, "viewer"), 404, *HIDDEN)
        problem(change(cases, client, headers, case, user, tag), 404, *HIDDEN)
        for level in ("viewer", None):
            problem(change(cases, client, headers, case, user, None, level), 428, "PRECONDITION_REQUIRED")
        for payload in ({"access_level": "owner"}, {"access_level": "viewer", "added_at": None}):
            problem(cases.request(client, "PUT", root + f"/members/{user}", json=payload,
                                  headers={**headers, "If-Match": tag}), 422, "VALIDATION_FAILED")
        assert page(cases, client, case)["items"] == []
        member = ok(change(cases, client, headers, case, user, tag, "viewer"))
        archived = cases.request(client, "PATCH", root, headers={**headers, "If-Match": '"2"'},
                                 json={"status": "archived"})
        assert ok(archived)["version"] == 3
        for level in ("viewer", "contributor", None):
            problem(change(cases, client, headers, case, user, '"3"', level), 409, "STATE_CONFLICT")
        assert page(cases, client, case)["items"] == [member]


def test_audit_rollback_and_reconciliation(cases):
    owner, _ = cases.auth.create()
    _, user = cases.auth.create("target")
    with cases.signed_in(owner) as (client, headers):
        case, tag = new_case(cases, client, headers)
        original = cases.state(case)
        with reject_insert(cases, "audit_events", sql.SQL("NEW.action='member_add'")):
            problem(change(cases, client, headers, case, user, tag, "viewer"), 500, "INTERNAL_ERROR")
        assert cases.state(case) == original and page(cases, client, case)["items"] == []
        # Ignore the write response and reconcile from committed reads.
        change(cases, client, headers, case, user, tag, "viewer")
        assert cases.request(client, "GET", f"/cases/{case}").headers["ETag"] == '"2"'
        item, = page(cases, client, case)["items"]
        assert item["user_id"] == str(user) and item["access_level"] == "viewer"
        assert len(events(cases, case)) == 1


def test_concurrent_assignments(cases):
    owner, _ = cases.auth.create()
    _, user = cases.auth.create("target")
    barrier = Barrier(2, timeout=10)
    with cases.signed_in(owner) as first, cases.signed_in(owner) as second:
        case, tag = new_case(cases, *first)

        def submit(session, level):
            barrier.wait()
            return change(cases, *session, case, user, tag, level)

        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(submit, (first, second), ("viewer", "contributor")))
        winner, stale = sorted(results, key=lambda response: response.status_code)
        problem(stale, 412, "VERSION_CONFLICT")
        assert page(cases, first[0], case)["items"] == [ok(winner)]
        assert cases.state(case)[0][0] == 2 and len(events(cases, case)) == 1


def test_nested_case_workflows_follow_membership(output, trail):
    lab, t = output, trail
    root = f"/cases/{t.case}"
    admin, target = lab.auth.create("unrelated", role="admin")
    source = occurrences(lab.evidence, t.releases["ast"])[1][0]
    with lab.signed_in(t.owner) as (client, headers), lab.signed_in(t.contributor) as (member, mh):
        draft, tag = created(create_report(lab, client, headers, t.case, t.version))
        report_path = "/reports/" + draft["id"]

        def check(session, auth, role, version):
            visible = role in {"viewer", "contributor"}
            denied = 403 if visible else 404
            before = lab.state(t.case), events(lab, t.case)
            for suffix in ("", "/eligibility", "/evidence", "/comparison?attachment_id=" + t.ast,
                           "/notes", "/disputes", "/reports", report_path):
                read = lab.request(session, "GET", root + suffix)
                assert read.status_code == (200 if visible else 404), (role, suffix, read.text)
            owner_only = [
                lab.request(session, "GET", root + "/members"),
                change(lab, session, auth, t.case, target, version, "viewer"),
                change(lab, session, auth, t.case, t.contributor_id, version),
                lab.request(session, "DELETE", root + "/evidence/" + t.ast, headers={**auth, "If-Match": version}),
                lab.request(session, "PATCH", root, headers={**auth, "If-Match": version}, json={"title": "Edit"}),
                assess(lab, session, auth, t.case, draft["id"]),
            ]
            assert all(response.status_code == denied for response in owner_only)
            if role != "contributor":
                writes = [
                    lab.attach(session, auth, t.case, source, version),
                    note(lab, session, auth, t.case, version, body()),
                    dispute(lab, session, auth, t.case, version, t.note_ids),
                    create_report(lab, session, auth, t.case, version),
                ]
                assert all(response.status_code == denied for response in writes)
            assert (lab.state(t.case), events(lab, t.case)) == before

        with lab.signed_in(admin) as (other, oh):
            check(other, oh, "unrelated", tag)
        check(member, mh, "contributor", tag)
        discussion, tag = created(dispute(lab, member, mh, t.case, tag, t.note_ids))
        authored, tag = created(create_report(lab, member, mh, t.case, tag))
        for level in ("viewer", None):
            result = change(lab, client, headers, t.case, t.contributor_id, tag, level)
            assert result.status_code == (200 if level else 204)
            tag = result.headers["ETag"]
            check(member, mh, level or "revoked", tag)
        assert ok(list_disputes(lab, client, t.case))["items"] == [discussion]
        assert ok(notes(lab, client, t.case))["items"] == [t.original, t.dissent]
        assert ok(report(lab, client, t.case, authored["id"])) == {**authored, "stale": True}


def test_denial_audit_fallback(cases, caplog):
    owner, actor = cases.auth.create()
    viewer, user = cases.auth.create("viewer")
    with cases.signed_in(owner) as session, cases.signed_in(viewer) as (client, headers):
        case, tag = new_case(cases, *session)
        cases.member(case, user, actor, "viewer")
        before = cases.state(case)
        with reject_insert(cases, "audit_events", sql.SQL("NEW.action='member_revoke' AND NEW.outcome='denied'")):
            result = change(cases, client, headers, case, user, tag)
        problem(result, 403, "FORBIDDEN")
        assert cases.state(case) == before
        assert any("denial_audit_unavailable" in row.message and result.headers["X-Request-ID"] in row.message
                   for row in caplog.records)
