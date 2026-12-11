from contextlib import contextmanager
from dataclasses import dataclass
import json
import logging
from uuid import uuid4

from psycopg import sql
import pytest

from test_evidence_reads import HIDDEN, ok, problem

pytestmark = pytest.mark.integration


@dataclass
class CaseLab:
    auth: object
    evidence: object

    @contextmanager
    def signed_in(self, username, **overrides):
        with self.auth.client(**overrides) as client:
            yield client, self.login(client, username)

    def login(self, client, username):
        response = self.auth.login(client, username)
        assert response.status_code == 200, response.text
        return {"Origin": self.auth.origin, "X-CSRF-Token": response.json()["csrf_token"]}

    def request(self, client, method, path, **kwargs):
        response = self.auth.request(client, method, path, **kwargs)
        assert response.headers["Cache-Control"] == "no-store"
        assert response.headers["X-Content-Type-Options"] == "nosniff"
        return response

    def create(self, client, headers, **fields):
        return self.request(client, "POST", "/cases", json={
            "title": "Synthetic case", "question": "Synthetic research question", "purpose": "engineering_demo", **fields,
        }, headers=headers)

    def attach(self, client, headers, case, record, version='"1"'):
        if version is not None:
            headers = {**headers, "If-Match": version}
        return self.request(client, "POST", f"/cases/{case}/evidence", headers=headers,
                            json={"source_record_id": str(record)})

    def member(self, case, user, owner, level, *, revoked=False):
        with self.auth.connect("migration") as db:
            db.execute(
                "INSERT INTO public.case_members (case_id,user_id,added_by,access_level,revoked_at) "
                "VALUES (%s,%s,%s,%s,CASE WHEN %s THEN now() ELSE NULL END)",
                (case, user, owner, level, revoked),
            )

    def state(self, case):
        with self.auth.connect("backup") as db:
            metadata = db.execute("SELECT version,updated_at FROM public.research_cases WHERE id=%s", (case,)).fetchone()
            rows = db.execute(
                "SELECT id,source_record_id,added_by,removed_at,removed_by FROM public.case_evidence "
                "WHERE case_id=%s ORDER BY added_at,id", (case,),
            ).fetchall()
            audits = db.execute(
                "SELECT action,outcome,actor_id,resource_id,metadata FROM public.audit_events "
                "WHERE (resource_id=%s AND action='case_create') OR "
                "(resource_id=ANY(%s) AND action='case_attach') ORDER BY action,created_at,id",
                (str(case), [str(row[0]) for row in rows]),
            ).fetchall()
            return metadata, rows, audits


@pytest.fixture
def cases(auth_lab, evidence_lab):
    lab = CaseLab(auth_lab, evidence_lab)
    try:
        yield lab
    finally:
        with auth_lab.connect("migration") as db:
            owned = [
                row[0] for row in db.execute(
                    "SELECT c.id FROM public.research_cases c JOIN public.users u ON u.id=c.owner_id "
                    "WHERE u.username LIKE %s", (auth_lab.prefix + "-%",),
                )
            ]
            db.execute("DELETE FROM public.case_evidence WHERE case_id=ANY(%s)", (owned,))
            db.execute("DELETE FROM public.case_members WHERE case_id=ANY(%s)", (owned,))
            db.execute("DELETE FROM public.research_cases WHERE id=ANY(%s)", (owned,))


@contextmanager
def reject_insert(lab, table, condition):
    """Temporarily fail only the qualifying synthetic insert on the guarded test owner connection."""
    name = sql.Identifier("wp05_fail_" + uuid4().hex)
    target = sql.Identifier("public", table)
    with lab.auth.connect("migration") as db:
        db.execute(sql.SQL(
            "CREATE FUNCTION public.{}() RETURNS trigger LANGUAGE plpgsql SET search_path=pg_catalog AS $$ "
            "BEGIN RAISE check_violation USING MESSAGE='Synthetic guarded test failure'; END $$",
        ).format(name))
        db.execute(sql.SQL(
            "CREATE TRIGGER {} BEFORE INSERT ON {} FOR EACH ROW WHEN ({}) EXECUTE FUNCTION public.{}()",
        ).format(name, target, condition, name))
    try:
        yield
    finally:
        with lab.auth.connect("migration") as db:
            db.execute(sql.SQL("DROP TRIGGER {} ON {}").format(name, target))
            db.execute(sql.SQL("DROP FUNCTION public.{}()").format(name))


def test_case_scope_paging_and_read_only(cases):
    auth = cases.auth
    owner, owner_id = auth.create("owner")
    admin, admin_id = auth.create("foreign-admin", role="admin")
    member, member_id = auth.create("member")
    other, _ = auth.create("other")
    with cases.signed_in(owner) as (client, headers):
        owned = cases.create(client, headers)
        assert owned.status_code == 201 and owned.headers["ETag"] == '"1"'
        case = owned.json()
        assert set(case) == {"id", "owner_id", "title", "question", "purpose", "status", "version", "created_at", "updated_at"}
        assert case["owner_id"] == str(owner_id) and case["status"] == "draft"
        assert case["created_at"].endswith("Z") and case["version"] == 1
        cid = case["id"]
        assert ok(cases.request(client, "GET", f"/cases/{cid}")) == case
    cases.member(cid, member_id, owner_id, "viewer")
    with cases.signed_in(admin) as (client, headers):
        assert ok(cases.request(client, "GET", "/cases"))["items"] == []
        problem(cases.request(client, "GET", f"/cases/{cid}"), 404, *HIDDEN)
        problem(cases.request(client, "GET", f"/cases/{uuid4()}"), 404, *HIDDEN)
        problem(cases.attach(client, headers, cid, uuid4()), 404, *HIDDEN)
        foreign = cases.create(client, headers).json()
        assert foreign["owner_id"] == str(admin_id)
    with cases.signed_in(other) as (client, _):
        problem(cases.request(client, "GET", f"/cases/{cid}/evidence"), 404, *HIDDEN)
    with cases.signed_in(member) as (client, headers):
        own = cases.create(client, headers).json()
        with auth.connect("migration") as db:
            db.execute(
                "UPDATE public.research_cases SET updated_at='2026-01-01T00:00:00Z' WHERE id=ANY(%s::uuid[])",
                ([cid, own["id"], foreign["id"]],),
            )
            db.execute("UPDATE public.research_cases SET status='archived' WHERE id=%s", (cid,))
        expected = sorted([cid, own["id"]])
        for offset, more in ((0, True), (1, False)):
            page = ok(cases.request(client, "GET", "/cases", params={"limit": 1, "offset": offset}))
            assert [row["id"] for row in page["items"]] == [expected[offset]]
            assert page["has_more"] is more and set(page) == {"items", "offset", "limit", "has_more"}
        saved = cases.state(cid)
        detail = cases.request(client, "GET", f"/cases/{cid}")
        assert ok(detail)["status"] == "archived" and detail.headers["ETag"] == '"1"'
        problem(cases.attach(client, headers, cid, uuid4()), 403, "FORBIDDEN")
        assert cases.state(cid) == saved
        with auth.connect("migration") as db:
            db.execute("UPDATE public.case_members SET revoked_at=now() WHERE case_id=%s", (cid,))
        problem(cases.request(client, "GET", f"/cases/{cid}"), 404, *HIDDEN)
        assert [item["id"] for item in ok(cases.request(client, "GET", "/cases"))["items"]] == [own["id"]]
        auth.operation("deactivate", member)
        problem(cases.request(client, "GET", "/cases"), 401, "AUTH_REQUIRED")
    with cases.signed_in(owner) as (client, headers):
        problem(cases.attach(client, headers, cid, uuid4()), 409, "STATE_CONFLICT")
    with auth.connect("backup") as db:
        assert db.execute("SELECT count(*) FROM public.case_members WHERE user_id=%s", (owner_id,)).fetchone() == (0,)


def test_research_input_contract_and_write_guards(cases):
    name, _ = cases.auth.create("creator")
    with cases.auth.client() as client:
        problem(cases.request(client, "GET", "/cases"), 401, "AUTH_REQUIRED")
        headers = cases.login(client, name)
        for fields in (
            {"owner_id": str(uuid4())}, {"id": str(uuid4())}, {"status": "archived"}, {"version": 7},
            {"title": []}, {"title": "x" * 201}, {"title": ""}, {"question": False}, {"question": "x" * 4001},
            {"question": "\x00"}, {"purpose": "outside"}, {"access_level": "contributor"},
        ):
            problem(cases.create(client, headers, **fields), 422, "VALIDATION_FAILED")
        for params in ({"limit": "1.0"}, {"limit": 101}, {"offset": -1}, {"offset": 1000001},
                       {"owner_id": str(uuid4())}, [("limit", "1"), ("limit", "2")]):
            problem(cases.request(client, "GET", "/cases", params=params), 422, "VALIDATION_FAILED")
        problem(cases.request(client, "GET", "/cases?unknown=%FF"), 400, "INVALID_REQUEST")
        problem(cases.request(client, "GET", "/cases?" + "x" * 4097), 400, "INVALID_REQUEST")
        problem(cases.request(client, "GET", "/cases/not-a-uuid"), 422, "VALIDATION_FAILED")
        problem(cases.create(client, {**headers, "Origin": "https://untrusted.invalid"}), 403, "FORBIDDEN")
        problem(cases.create(client, {"Origin": cases.auth.origin}), 403, "CSRF_INVALID")
        assert ok(cases.request(client, "GET", "/cases"))["items"] == []


def test_success_audit_failure_rolls_back_create_and_denial_survives(cases, caplog):
    name, actor = cases.auth.create("audit")
    caplog.set_level(logging.INFO, logger="resistmap")
    with cases.signed_in(name) as (client, headers):
        with reject_insert(cases, "audit_events", sql.SQL("NEW.action='case_create'")):
            failed = cases.create(client, headers, title="private-case-title-canary", question="private-question-canary")
            problem(failed, 500, "INTERNAL_ERROR")
            denied = cases.create(client, {**headers, "X-CSRF-Token": "private-CSRF-canary"})
            problem(denied, 403, "CSRF_INVALID")
        assert ok(cases.request(client, "GET", "/cases"))["items"] == []
        with cases.auth.connect("backup") as db:
            assert db.execute("SELECT count(*) FROM public.research_cases WHERE owner_id=%s", (actor,)).fetchone() == (0,)
            assert db.execute("SELECT count(*) FROM public.audit_events WHERE action='case_create' AND request_id=ANY(%s)",
                              ([failed.headers["X-Request-ID"], denied.headers["X-Request-ID"]],)).fetchone() == (0,)
        fallback = [
            json.loads(entry.message) for entry in caplog.records
            if entry.name == "resistmap" and "denial_audit_unavailable" in entry.message
        ]
        assert {item["request_id"] for item in fallback} == {failed.headers["X-Request-ID"], denied.headers["X-Request-ID"]}
        for canary in ("private-case-title-canary", "private-question-canary", "private-CSRF-canary",
                       headers["X-CSRF-Token"], client.cookies.get("rm_session")):
            assert canary not in caplog.text + failed.text + denied.text
