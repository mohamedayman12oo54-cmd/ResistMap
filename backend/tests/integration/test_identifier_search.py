"""Opaque occurrence search and runtime SQL evidence."""
from contextlib import contextmanager
from uuid import uuid4

import pytest
from sqlalchemy import event

from test_evidence_reads import HIDDEN, browse, occurrences, ok, problem, publish, revoke
from test_research_cases import cases

pytestmark = pytest.mark.integration
PATH = "/identifiers"
NS = "fictional-genome"


@contextmanager
def explain(lab, client, table, *bound):
    engine = client.app.state.database.engine
    calls = []

    def capture(conn, cursor, statement, params, context, many):
        calls.append((statement, params))

    def walk(node):
        yield node.get("Index Name", node["Node Type"]) + ":" + node.get("Strategy", "")
        for child in node.get("Plans", []):
            yield from walk(child)

    event.listen(engine, "before_cursor_execute", capture)
    try:
        yield
    finally:
        event.remove(engine, "before_cursor_execute", capture)
    assert any("REPEATABLE READ, READ ONLY" in stmt for stmt, _ in calls)
    query, params = next((s, p) for s, p in calls if table in s and "LIMIT" in s)
    assert all(value in params.values() and value not in query for value in bound)
    with lab.auth.connect("runtime") as db:
        [plan], = db.execute("EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) " + query, params).fetchone()
    root = plan["Plan"]
    print("WP13 PLAN", table, list(walk(root)), root["Actual Rows"], plan["Execution Time"])


def expected(lab, release, namespace, value):
    with lab.auth.connect("backup") as db:
        return [dict(id=str(i), source_record_id=str(source), field_name=field, namespace=ns,
                     raw_value=raw, ordinal=ordinal) for i, source, field, ns, raw, ordinal in db.execute(
            'SELECT c.id,r.id,c.field_name,c.namespace,c.raw_value,c.ordinal FROM public.source_records r '
            'JOIN public.import_runs u ON u.id=r.import_run_id JOIN public.identifier_claims c ON c.source_record_id=r.id '
            'WHERE r.release_id=%s AND u.status=\'succeeded\' AND c.namespace COLLATE "C"=%s AND c.raw_value=%s '
            'ORDER BY r.row_ordinal,r.id,c.field_name COLLATE "C",c.ordinal,c.id', (release, namespace, value),
        )]


def test_exact_claims(cases):
    lab = cases
    releases = publish(lab.evidence, "ast", "genome", "crosswalk")
    with lab.signed_in(lab.evidence.actor) as (client, _):
        for key, release in releases.items():
            for raw in ("562.5690", "562.56900", "562.569", "562.56901", " 562.5690 ", ""):
                items = expected(lab, release, NS, raw)
                result = ok(browse(lab, client, PATH, release_id=release, namespace=NS, raw_value=raw))
                assert result == dict(items=items, limit=50, offset=0, has_more=False)
                if items:
                    print("WP13 CLAIM", key, repr(raw), len(items))
        release = releases["ast"]
        with explain(lab, client, "public.identifier_claims", NS, "562.5690"):
            page = ok(browse(lab, client, PATH, release_id=release, namespace=NS, raw_value="562.5690"))
        assert len({row["source_record_id"] for row in page["items"]}) == 10
        assert occurrences(lab.evidence, release)[0][2] == occurrences(lab.evidence, release)[1][2]
        for ns in ("", NS.upper(), NS + " "):
            assert not ok(browse(lab, client, PATH, release_id=release, namespace=ns, raw_value="562.5690"))["items"]


def test_claim_pagination_and_opaque_text(cases):
    lab = cases
    release = publish(lab.evidence, "genome")["genome"]
    source = occurrences(lab.evidence, release)[0][0]
    with lab.auth.connect("migration") as db:
        db.execute("INSERT INTO public.identifier_claims (id,source_record_id,field_name,namespace,raw_value,ordinal) "
                   "SELECT gen_random_uuid(),%s,'extra',%s,'562.5690',n FROM generate_series(1,101) n", (source, NS))
        for i, (namespace, raw) in enumerate([("other", "562.5690"), (NS, " A "), (NS, "a"), (NS, "é"),
                                               (NS, "e\u0301")], 1):
            db.execute("INSERT INTO public.identifier_claims (id,source_record_id,field_name,namespace,raw_value,ordinal) "
                       "VALUES (gen_random_uuid(),%s,'opaque',%s,%s,%s)", (source, namespace, raw, i))
    with lab.signed_in(lab.evidence.actor) as (client, _):
        def search(ns, raw, **params):
            return ok(browse(lab, client, PATH, release_id=release, namespace=ns, raw_value=raw, **params))

        for ns, raw in [("other", "562.5690"), (NS, " A "), (NS, "a"), (NS, "A"), (NS, "é"), (NS, "e\u0301")]:
            assert search(ns, raw)["items"] == expected(lab, release, ns, raw)
        items = expected(lab, release, NS, "562.5690")
        assert len(items) == 104
        for limit, offset in ((1, 0), (50, 0), (50, 50), (100, 0), (100, 3), (1, 103), (1, 1000000)):
            page = search(NS, "562.5690", limit=limit, offset=offset)
            assert page == dict(items=items[offset:offset + limit], limit=limit, offset=offset,
                                has_more=len(items) > offset + limit)
            assert page == search(NS, "562.5690", limit=limit, offset=offset)


def test_search_validation_and_scope(cases):
    release = publish(cases.evidence, "ast")["ast"]
    params = dict(release_id=release, namespace=NS, raw_value="562.5690", purpose="engineering_demo")
    with cases.signed_in(cases.evidence.actor) as (client, _):
        for key in params:
            partial = {k: v for k, v in params.items() if k != key}
            problem(cases.request(client, "GET", PATH, params=partial), 422, "VALIDATION_FAILED")
        for extra in (dict(namespace="x"*101), dict(raw_value="x"*2001), dict(limit=101), dict(offset=-1)):
            problem(browse(cases, client, PATH, **(params | extra)), 422, "VALIDATION_FAILED")
        problem(browse(cases, client, PATH, **(params | dict(release_id=uuid4()))), 404, *HIDDEN)
        revoke(cases.evidence, "ast", "analyze")
        assert ok(browse(cases, client, PATH, **params))["items"]
        revoke(cases.evidence, "ast", "view")
        problem(browse(cases, client, PATH, **params), 404, *HIDDEN)
