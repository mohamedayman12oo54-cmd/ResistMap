"""HTTP audit projection over the dedicated disposable PostgreSQL profile."""
from datetime import UTC, datetime
from uuid import UUID, uuid4

import pytest

from app.modules.operations.service import AUDIT_RESOURCES
from test_evidence_reads import ok, problem
from test_research_cases import cases
from test_reviews import observe_sql

pytestmark = pytest.mark.integration
PATH = "/audit-events"
FIELDS = {"id", "actor_id", "action", "resource_type", "resource_id", "outcome", "request_id", "created_at"}


def stored(lab):
    with lab.auth.connect("backup") as db:
        return db.execute(
            "SELECT id,actor_id,action,resource_type,resource_id,outcome,request_id,created_at,metadata "
            "FROM public.audit_events ORDER BY created_at DESC,id DESC"
        ).fetchall()


def test_audit_roles_and_validation(cases):
    admin, _ = cases.auth.create("operator", role="admin")
    reader, _ = cases.auth.create("reader")
    with cases.auth.client() as guest:
        problem(cases.request(guest, "GET", PATH), 401, "AUTH_REQUIRED")
    with cases.signed_in(reader) as (client, _), observe_sql(client) as statements:
        problem(cases.request(client, "GET", PATH), 403, "FORBIDDEN")
        assert not any("rm_audit_page" in s for s in statements)
    with cases.signed_in(admin) as (client, _):
        for query in ("limit=0", "limit=101", "offset=-1", "offset=1000001", "offset=1&offset=2",
                      "action=login", "actor_id=1", "limit=1.5"):
            problem(cases.request(client, "GET", PATH + "?" + query), 422, "VALIDATION_FAILED")
        assert ok(cases.request(client, "GET", PATH + "?offset=1000000")) == {
            "items": [], "limit": 50, "offset": 1000000, "has_more": False,
        }


def test_audit_business_events_and_read_only(cases):
    admin, actor = cases.auth.create("operator", role="admin")
    user, _ = cases.auth.create("reviewer")
    with cases.signed_in(user) as (author, headers):
        created = cases.create(author, headers)
        assert created.status_code == 201
    with cases.signed_in(admin) as (client, _):
        before = stored(cases)
        with observe_sql(client) as statements:
            page = ok(cases.request(client, "GET", PATH))
        assert any("REPEATABLE READ, READ ONLY" in query for query in statements)
        assert sum("rm_audit_page" in query for query in statements) == 1
        assert not any("public.audit_events" in query for query in statements)
        assert page["limit"] == 50 and page["offset"] == 0
        assert all(set(item) == FIELDS and item["resource_id"] is None for item in page["items"])
        assert any(item["actor_id"] == str(actor) and item["action"] == "login" for item in page["items"])
        event, = [item for item in page["items"] if item["request_id"] == created.headers["X-Request-ID"]]
        assert event["action"] == "case_create" and event["outcome"] == "success"
        assert any(str(row[0]) == event["id"] and row[4] == created.json()["id"] for row in before)
        assert stored(cases) == before


def test_audit_tied_pages_and_projection(cases):
    admin, actor = cases.auth.create("operator", role="admin")
    allowed = {**AUDIT_RESOURCES, "evidence_import": "evidence", "evidence_correction": "evidence"}
    with cases.signed_in(admin) as (client, _):
        # Fixture IDs provide exact cleanup even for system rows with null attribution.
        ids = [uuid4() for _ in range(107)]
        pairs = sorted(allowed.items())
        try:
            with cases.auth.connect("migration") as db:
                with db.cursor() as cursor:
                    cursor.executemany(
                        "INSERT INTO public.audit_events "
                        "(id,actor_id,action,resource_type,resource_id,outcome,request_id,created_at,metadata) "
                        "VALUES (%s,%s,%s,%s,%s,%s,%s,'2099-01-01 00:00:00+00','{\"fixture\":true}')",
                        [(key, actor if i % 2 else None,
                          *(pairs[i % len(pairs)] if i < 106 else ("unregistered", "other")),
                          str(uuid4()), ("success", "denied", "failed")[i % 3],
                          str(uuid4()) if i % 2 else None) for i, key in enumerate(ids)],
                    )
            before = stored(cases)
            expected = [r for r in before if allowed.get(r[2]) == r[3]]
            assert sum(row[0] in ids for row in expected) == 106
            for limit, offset in ((1, 0), (50, 0), (50, 50), (100, 0), (100, 99),
                                  (1, len(expected) - 1), (1, len(expected))):
                params = dict(limit=limit, offset=offset)
                page = ok(cases.request(client, "GET", PATH, params=params))
                assert page == dict(items=page["items"], **params, has_more=offset + limit < len(expected))
                assert page == ok(cases.request(client, "GET", PATH, params=params))
                for item, row in zip(page["items"], expected[offset:offset + limit], strict=True):
                    key, user, action, kind, _, outcome, correlation, stamp, _ = row
                    assert set(item) == FIELDS
                    assert UUID(item["id"]) == key and item["actor_id"] == (str(user) if user else None)
                    assert item["action"] == action and item["resource_type"] == kind
                    assert item["resource_id"] is None and item["outcome"] == outcome
                    assert item["request_id"] == correlation
                    assert datetime.fromisoformat(item["created_at"]) == stamp.astimezone(UTC)
            assert stored(cases) == before
        finally:
            with cases.auth.connect("migration") as db:
                db.execute("DELETE FROM public.audit_events WHERE id=ANY(%s)", (ids,))
