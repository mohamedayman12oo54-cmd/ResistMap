from contextlib import contextmanager
import json
import logging
from uuid import uuid4

import psycopg
from psycopg import sql
import pytest

from test_case_evidence import scenario
from test_evidence_reads import HIDDEN, ok, problem
from test_research_cases import cases, reject_insert

pytestmark = pytest.mark.integration


def patch(lab, client, headers, case, payload, expected='"1"', **kwargs):
    if isinstance(headers, dict) and expected is not None:
        headers = {**headers, "If-Match": expected}
    return lab.request(client, "PATCH", f"/cases/{case}", json=payload, headers=headers, **kwargs)


def eligibility(lab, client, case, **kwargs):
    return lab.request(client, "GET", f"/cases/{case}/eligibility", **kwargs)


def result(status, reason, version):
    return {
        "status": status, "case_version": version, "scientific_approval": "not_established",
        "reason_codes": [reason, "SCIENTIFIC_APPROVAL_NOT_ESTABLISHED"],
    }


def current(lab, case):
    with lab.auth.connect("backup") as db:
        row = db.execute(
            "SELECT id,owner_id,title,question,purpose,status,version,created_at,updated_at "
            "FROM public.research_cases WHERE id=%s", (case,),
        ).fetchone()
        audits = db.execute(
            "SELECT outcome,actor_id,request_id,metadata FROM public.audit_events "
            "WHERE action='case_update' AND resource_id=%s ORDER BY created_at,id", (str(case),),
        ).fetchall()
    return row, audits


def updated(response, version):
    payload = ok(response)
    assert response.headers["ETag"] == f'"{version}"' and payload["version"] == version
    assert set(payload) == {"id", "owner_id", "title", "question", "purpose", "status", "version", "created_at", "updated_at"}
    return payload


@pytest.mark.parametrize("role", ["researcher", "admin"])
def test_owner_metadata_versioning_and_terminal_archive(cases, role):
    name, owner = cases.auth.create("editor", role=role)
    with cases.signed_in(name) as (client, headers):
        draft = cases.create(client, headers)
        assert draft.status_code == 201
        initial = draft.json()
        case = initial["id"]
        title = updated(patch(cases, client, headers, case, {"title": "  exact new title \N{GREEK SMALL LETTER PI}  "}), 2)
        assert title["title"] == "  exact new title \N{GREEK SMALL LETTER PI}  " and title["question"] == initial["question"]
        question = updated(patch(cases, client, headers, case, {"question": "new\nquestion"}, '"2"'), 3)
        assert question["title"] == title["title"] and question["question"] == "new\nquestion"
        same = updated(patch(cases, client, headers, case, {"question": question["question"]}, '"3"'), 4)
        assert same["question"] == question["question"]
        combined = updated(patch(cases, client, headers, case, {"title": "Combined", "question": "Combined Q"}, '"4"'), 5)
        assert combined["title"] == "Combined" and combined["question"] == "Combined Q"
        final = updated(patch(cases, client, headers, case, {"title": "Final", "status": "archived"}, '"5"'), 6)
        assert final["status"] == "archived" and final["title"] == "Final" and final["question"] == "Combined Q"
        assert final["owner_id"] == str(owner) and final["purpose"] == initial["purpose"]
        assert final["created_at"] == initial["created_at"] and final["updated_at"] >= initial["updated_at"]
        before = current(cases, case)
        assert len(before[1]) == 5 and all(row[0:2] == ("success", owner) and row[3] == {} for row in before[1])
        assert ok(cases.request(client, "GET", f"/cases/{case}")) == final
        assert ok(eligibility(cases, client, case)) == result("blocked", "CASE_ARCHIVED", 6)
        for payload in ({"status": "archived"}, {"title": "No"}, {"question": "No"}):
            problem(patch(cases, client, headers, case, payload, '"6"'), 409, "STATE_CONFLICT")
        problem(patch(cases, client, headers, case, {"status": "draft"}, '"6"'), 422, "VALIDATION_FAILED")
        problem(cases.attach(client, headers, case, uuid4(), '"6"'), 409, "STATE_CONFLICT")
        assert current(cases, case) == before


def test_patch_strict_transport_preconditions_and_maximum_version(cases):
    name, _ = cases.auth.create("strict-patch")
    with cases.signed_in(name) as (client, headers):
        case = cases.create(client, headers).json()["id"]
        before = current(cases, case)
        for payload in ({}, {"title": None}, {"question": None}, {"status": None}, {"title": ""},
                        {"question": ""}, {"title": False}, {"question": []}, {"title": {"bad": "x"}},
                        {"title": "a" * 201}, {"question": "a" * 4001}, {"title": "\x00"},
                        {"status": "approved"}, {"status": "draft"},
                        {"title": "Hello", "purpose": "engineering_demo"}, {"owner_id": str(uuid4())},
                        {"version": 2}, {"updated_at": "2026-01-01"}, {"eligibility": True}, {"role": "admin"}):
            problem(patch(cases, client, headers, case, payload), 422, "VALIDATION_FAILED")
        problem(patch(cases, client, headers, "not-a-uuid", {"title": "X"}), 422, "VALIDATION_FAILED")
        for params in ({"unexpected": "no"}, [("purpose", "a"), ("purpose", "b")]):
            problem(patch(cases, client, headers, case, {"title": "X"}, params=params), 422, "VALIDATION_FAILED")
        problem(patch(cases, client, headers, case, {"title": "X"}, expected=None), 428, "PRECONDITION_REQUIRED")
        for bad in ('1', 'W/"1"', '*', '"0"', '"01"', '"1", "2"'):
            problem(patch(cases, client, headers, case, {"title": "X"}, bad), 422, "VALIDATION_FAILED")
        duplicate = [*headers.items(), ("If-Match", '"1"'), ("If-Match", '"1"')]
        problem(patch(cases, client, duplicate, case, {"title": "X"}), 422, "VALIDATION_FAILED")
        for stale in ('"2"', '"' + '9' * 5000 + '"'):
            problem(patch(cases, client, headers, case, {"title": "X"}, stale), 412, "VERSION_CONFLICT")
        problem(patch(cases, client, {**headers, "Origin": "http://outside.invalid"}, case, {"title": "X"}),
                403, "FORBIDDEN")
        problem(patch(cases, client, {"Origin": cases.auth.origin}, case, {"title": "X"}), 403, "CSRF_INVALID")
        for malformed in (b'{"title":"x","title":"y"}', b'{"title":', b'{"title":"\xff"}'):
            response = cases.request(client, "PATCH", f"/cases/{case}", content=malformed, headers={
                **headers, "If-Match": '"1"', "Content-Type": "application/json",
            })
            problem(response, 400, "INVALID_REQUEST")
        surrogate = cases.request(client, "PATCH", f"/cases/{case}", content=br'{"title":"\ud800"}', headers={
            **headers, "If-Match": '"1"', "Content-Type": "application/json",
        })
        problem(surrogate, 422, "VALIDATION_FAILED")
        response = cases.request(client, "PATCH", f"/cases/{case}", content=b" " * 65537, headers={
            **headers, "If-Match": '"1"', "Content-Type": "application/json",
        })
        problem(response, 413, "PAYLOAD_TOO_LARGE")
        assert current(cases, case) == before
        boundary = updated(patch(cases, client, headers, case, {"title": "t" * 200, "question": "q" * 4000}), 2)
        assert len(boundary["title"]) == 200 and len(boundary["question"]) == 4000
        with cases.auth.connect("migration") as db:
            db.execute("UPDATE public.research_cases SET version=2147483647 WHERE id=%s", (case,))
        before = current(cases, case)
        problem(patch(cases, client, headers, case, {"status": "archived"}, '"2147483647"'), 409, "STATE_CONFLICT")
        assert current(cases, case) == before


def test_visibility_owner_only_and_eligibility_access(cases):
    auth = cases.auth
    name, owner = auth.create("case-owner")
    with cases.signed_in(name) as (client, headers):
        case = cases.create(client, headers).json()["id"]
    before = current(cases, case)
    with auth.client() as anonymous:
        problem(eligibility(cases, anonymous, case), 401, "AUTH_REQUIRED")
    for role, membership, revoked in (("researcher", "contributor", False), ("researcher", "viewer", False),
                                      ("researcher", "viewer", True), ("researcher", None, False), ("admin", None, False)):
        user, user_id = auth.create(role + uuid4().hex[:8], role)
        if membership:
            cases.member(case, user_id, owner, membership, revoked=revoked)
        with cases.signed_in(user) as (client, headers):
            if membership and not revoked:
                problem(patch(cases, client, headers, case, {"status": "archived"}), 403, "FORBIDDEN")
                assert ok(eligibility(cases, client, case)) == result("unknown", "INSUFFICIENT_PERMITTED_EVIDENCE", 1)
            else:
                problem(patch(cases, client, headers, case, {"status": "archived"}), 404, *HIDDEN)
                problem(eligibility(cases, client, case), 404, *HIDDEN)
                problem(eligibility(cases, client, uuid4()), 404, *HIDDEN)
    assert current(cases, case) == before


def test_lost_patch_response_is_reconciled_without_duplicate_audit(cases):
    name, _ = cases.auth.create("lost-patch")
    with cases.signed_in(name) as (client, headers):
        case = cases.create(client, headers).json()["id"]
        # The server-side test harness observes a successful write and discards the response.
        assert patch(cases, client, headers, case, {"title": "Recovered"}).status_code == 200
        reloaded = updated(cases.request(client, "GET", f"/cases/{case}"), 2)
        assert reloaded["title"] == "Recovered"
        problem(patch(cases, client, headers, case, {"title": "Recovered"}), 412, "VERSION_CONFLICT")
        assert patch(cases, client, headers, case, {"status": "archived"}, '"2"').status_code == 200
        assert updated(cases.request(client, "GET", f"/cases/{case}"), 3)["status"] == "archived"
        problem(patch(cases, client, headers, case, {"status": "archived"}, '"2"'), 409, "STATE_CONFLICT")
        assert len(current(cases, case)[1]) == 2


def test_lifecycle_grants_allow_only_required_columns(cases):
    name, _ = cases.auth.create("column-owner")
    with cases.signed_in(name) as (client, headers):
        case = cases.create(client, headers).json()["id"]
    with cases.auth.connect("runtime") as db:
        actual = db.execute(
            "SELECT attname FROM pg_attribute WHERE attrelid='public.research_cases'::regclass AND "
            "attnum>0 AND NOT attisdropped AND has_column_privilege(current_user,attrelid,attnum,'UPDATE')"
        ).fetchall()
        assert {column for column, in actual} == {"title", "question", "status", "version", "updated_at"}
        assert db.execute("SELECT has_table_privilege(current_user,'public.research_cases','UPDATE')").fetchone() == (False,)
        for statement in (
            "UPDATE public.research_cases SET id=id", "UPDATE public.research_cases SET owner_id=owner_id",
            "UPDATE public.research_cases SET purpose=purpose", "UPDATE public.research_cases SET created_at=created_at",
            "DELETE FROM public.research_cases", "TRUNCATE public.research_cases",
            "ALTER TABLE public.research_cases ADD COLUMN forbidden integer",
            "UPDATE public.case_members SET revoked_at=now()", "UPDATE public.case_evidence SET removed_at=now()",
        ):
            with pytest.raises(psycopg.errors.InsufficientPrivilege) as error, db.transaction():
                db.execute(statement)
            assert error.value.sqlstate == "42501"
    for role in ("backup", "import"):
        with cases.auth.connect(role) as db:
            with pytest.raises(psycopg.errors.InsufficientPrivilege) as error, db.transaction():
                db.execute("UPDATE public.research_cases SET title='Disallowed' WHERE id=%s", (case,))
            assert error.value.sqlstate == "42501"


@contextmanager
def reject_case_update(cases, case):
    key = sql.Identifier("wp07_fail_" + uuid4().hex)
    with cases.auth.connect("migration") as db:
        db.execute(sql.SQL(
            "CREATE FUNCTION public.{}() RETURNS trigger LANGUAGE plpgsql SET search_path=pg_catalog AS $$ "
            "BEGIN RAISE check_violation USING MESSAGE='Synthetic case update failure'; END $$",
        ).format(key))
        db.execute(sql.SQL(
            "CREATE TRIGGER {} BEFORE UPDATE ON public.research_cases FOR EACH ROW WHEN (NEW.id={}::uuid) "
            "EXECUTE FUNCTION public.{}()",
        ).format(key, sql.Literal(case), key))
    try:
        yield
    finally:
        with cases.auth.connect("migration") as db:
            db.execute(sql.SQL("DROP TRIGGER {} ON public.research_cases").format(key))
            db.execute(sql.SQL("DROP FUNCTION public.{}()").format(key))


@pytest.mark.parametrize("failure", ["update", "audit"])
def test_lifecycle_rollback_and_denial_audit(cases, failure, caplog):
    caplog.set_level(logging.INFO, logger="resistmap")
    name, _ = cases.auth.create("failing-mutation")
    with cases.signed_in(name) as (client, headers):
        case = cases.create(client, headers).json()["id"]
        before = current(cases, case)
        injected = (reject_case_update(cases, case) if failure == "update" else
                    reject_insert(cases, "audit_events", sql.SQL("NEW.action='case_update'")))
        with injected:
            failed = patch(cases, client, headers, case, {
                "title": "private-case-title-canary", "question": "private-question-canary", "status": "archived",
            })
            problem(failed, 500, "INTERNAL_ERROR")
            if failure == "audit":
                denied = patch(cases, client, {**headers, "X-CSRF-Token": "private-csrf-canary"}, case, {"title": "X"})
                problem(denied, 403, "CSRF_INVALID")
        assert current(cases, case) == before
        with cases.auth.connect("backup") as db:
            entries = db.execute(
                "SELECT outcome,resource_id,metadata FROM public.audit_events WHERE request_id=%s",
                (failed.headers["X-Request-ID"],),
            ).fetchall()
        if failure == "audit":
            assert entries == []
            observed = [json.loads(e.message)["request_id"] for e in caplog.records
                        if e.name == "resistmap" and "denial_audit_unavailable" in e.message]
            assert set(observed) == {failed.headers["X-Request-ID"], denied.headers["X-Request-ID"]}
        else:
            assert entries == [("failed", None, {})]
        for canary in ("private-case-title-canary", "private-question-canary", "private-csrf-canary",
                       headers["X-CSRF-Token"], client.cookies.get("rm_session"), case):
            assert canary not in caplog.text + failed.text
        updated(patch(cases, client, headers, case, {"title": "Recovered"}), 2)
