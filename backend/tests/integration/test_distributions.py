"""Compare the public distributions with an independent PostgreSQL oracle."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from threading import Event

import pytest
from psycopg import sql

from app.modules.evidence import queries
from test_case_concurrency import pause_sql
from test_evidence_reads import HIDDEN, browse, occurrences, ok, problem, publish, revoke
from test_identifier_search import NS, PATH, explain
from test_overview import fixture_totals
from test_research_cases import cases

pytestmark = pytest.mark.integration
AST = "/analytics/ast-distribution"
QUALITY = "/analytics/quality-distribution"
FIELDS = ("phenotype_raw", "antibiotic_raw", "method_raw")


def verify(response, release, key, denominator, pairs):
    value = ok(response)
    assert value["limitations"]
    assert value == dict(release_ids=[str(release)], source_kind="synthetic", denominator=denominator,
                         count_unit="source_rows", group_by=key, limitations=value["limitations"],
                         groups=[dict(raw_value=raw, count=count) for raw, count in pairs])
    assert all(0 <= count <= denominator for _, count in pairs)
    if key != "rule_code":
        assert sum(count for _, count in pairs) == denominator


def test_ast_fixture(cases):
    lab = cases
    releases = publish(lab.evidence, "ast", "genome")
    release = releases["ast"]
    with lab.signed_in(lab.evidence.actor) as (client, _), lab.auth.connect("backup") as db:
        for field in FIELDS:
            for label in (None, "", "synthetic-agent-a", "synthetic-agent-b", "unsupported-synthetic-label",
                          "Synthetic-agent-a", "synthetic-agent-a "):
                params = {} if label is None else {"antibiotic_raw": label}
                pairs = db.execute(sql.SQL(
                    'SELECT a.{} COLLATE "C",count(*) FROM public.ast_observations a '
                    'JOIN public.source_records r ON r.id=a.source_record_id '
                    'JOIN public.import_runs u ON u.id=r.import_run_id '
                    "WHERE r.release_id=%s AND u.status='succeeded' "
                    'AND (%s::text IS NULL OR a.antibiotic_raw COLLATE "C"=%s) GROUP BY 1 ORDER BY 1 NULLS FIRST'
                ).format(sql.Identifier(field)), (release, label, label)).fetchall()
                denominator = sum(n for _, n in pairs)
                result = browse(lab, client, AST, release_id=release, group_by=field, **params)
                verify(result, release, field, denominator, pairs)
                if label is None or field == "phenotype_raw":
                    print("WP13 AST", field, repr(label), denominator, pairs)
                if label is None and field == "phenotype_raw":
                    assert dict(pairs)[None] == dict(pairs)[""] == 3
        with explain(lab, client, "public.ast_observations", "synthetic-agent-a"):
            ok(browse(lab, client, AST, release_id=release, group_by=FIELDS[0], antibiotic_raw="synthetic-agent-a"))
        other = releases["genome"]
        verify(browse(lab, client, AST, release_id=other, group_by=FIELDS[0]), other, FIELDS[0], 0, [])


def test_quality_fixture(cases):
    lab = cases
    releases = publish(lab.evidence, "ast", "genome", "crosswalk")
    with lab.signed_in(lab.evidence.actor) as (client, _):
        for label, release in releases.items():
            total, _, affected, flags, _ = fixture_totals(lab.evidence, release)
            with lab.auth.connect("backup") as db:
                pairs = db.execute(
                    'SELECT code,count(*) FROM (SELECT DISTINCT f.rule_code COLLATE "C" AS code,r.id '
                    'FROM public.source_records r JOIN public.data_quality_flags f ON f.source_record_id=r.id '
                    'JOIN public.import_runs u ON u.id=r.import_run_id '
                    "WHERE r.release_id=%s AND u.status='succeeded') hits GROUP BY code ORDER BY code", (release,),
                ).fetchall()
            verify(browse(lab, client, QUALITY, release_id=release), release, "rule_code", total, pairs)
            print("WP13 QUALITY", label, total, affected, flags, sum(n for _, n in pairs), pairs)
            if label == "ast":
                assert sum(n for _, n in pairs) > total
                with explain(lab, client, "public.data_quality_flags"):
                    ok(browse(lab, client, QUALITY, release_id=release))


def test_distinct_rule_versions_and_unflagged(cases):
    release = publish(cases.evidence, "crosswalk")["crosswalk"]
    source = occurrences(cases.evidence, release)[0][0]
    with cases.signed_in(cases.evidence.actor) as (client, _):
        with cases.auth.connect("migration") as db:
            db.execute("DELETE FROM public.data_quality_flags USING public.source_records r "
                       "WHERE source_record_id=r.id AND r.release_id=%s", (release,))
        verify(browse(cases, client, QUALITY, release_id=release), release, "rule_code", 4, [])
        with cases.auth.connect("migration") as db:
            db.execute("INSERT INTO public.data_quality_flags (id,source_record_id,rule_code,rule_version,severity,details) "
                       "SELECT gen_random_uuid(),%s,code,v,'info','{}' FROM "
                       "(VALUES ('rule','1'),('rule','2'),('Rule','1')) t(code,v)", (source,))
        verify(browse(cases, client, QUALITY, release_id=release), release, "rule_code", 4, [("Rule", 1), ("rule", 1)])


@pytest.mark.parametrize("groups", [0, 199, 200, 201])
def test_bounds(cases, monkeypatch, groups):
    lab = cases
    release = lab.evidence.register("ast")
    catalog = queries.catalog()
    fixture = next(f for f in catalog if f.key == "ast")
    size = groups + 2 if groups else 0
    local = replace(fixture, expected={**fixture.expected, "source": size})
    monkeypatch.setattr(queries, "catalog", lambda: (local,))
    with lab.auth.connect("migration") as db:
        run, = db.execute("INSERT INTO public.import_runs (id,release_id,actor_id,parser_version,status) "
                          "SELECT gen_random_uuid(),%s,id,%s,'started' FROM public.users WHERE username=%s RETURNING id",
                          (release, fixture.parser, lab.evidence.actor)).fetchone()
        db.execute("INSERT INTO public.source_records "
                   "(id,release_id,import_run_id,row_ordinal,record_kind,raw_fields,row_sha256) "
                   "SELECT gen_random_uuid(),%s,%s,n,'ast','{}',repeat('a',64) FROM generate_series(1,%s) n",
                   (release, run, size))
        db.execute("INSERT INTO public.ast_observations "
                   "(source_record_id,antibiotic_raw,method_raw,parse_status,projection_version) "
                   "SELECT id,'',least(row_ordinal,%s)::text,'missing','test' FROM public.source_records "
                   "WHERE release_id=%s", (groups, release))
        db.execute("INSERT INTO public.data_quality_flags (id,source_record_id,rule_code,rule_version,severity,details) "
                   "SELECT gen_random_uuid(),id,least(row_ordinal,%s)::text,'1','info','{}' FROM public.source_records "
                   "WHERE release_id=%s", (groups, release))
        db.execute("UPDATE public.import_runs SET status='succeeded',row_count=%s,finished_at=now() WHERE id=%s",
                   (size, run))
    with lab.signed_in(lab.evidence.actor) as (client, _):
        for path, key in ((AST, "method_raw"), (QUALITY, "rule_code")):
            params = dict(group_by=key, antibiotic_raw="") if path == AST else {}
            result = browse(lab, client, path, release_id=release, **params)
            if groups > 200:
                problem(result, 422, "SCOPE_TOO_BROAD")
            else:
                pairs = sorted((str(i), 3 if i == groups else 1) for i in range(1, groups + 1))
                verify(result, release, key, size, pairs)


def test_filter_integrity_and_scope(cases):
    lab = cases
    release = publish(lab.evidence, "ast")["ast"]
    source = occurrences(lab.evidence, release)[0][0]
    with lab.signed_in(lab.evidence.actor) as (client, _):
        def ast(**params):
            return browse(lab, client, AST, release_id=release, group_by="method_raw", **params)

        for path, params in ((AST, {}), (AST, {"group_by": "other"}), (QUALITY, {"limit": 1}),
                             (AST, {"group_by": "method_raw", "antibiotic_raw": "x"*2001})):
            problem(browse(lab, client, path, release_id=release, **params), 422, "VALIDATION_FAILED")
        with lab.auth.connect("migration") as db:
            db.execute("UPDATE public.ast_observations SET antibiotic_raw='',method_raw=' X ' WHERE source_record_id=%s",
                       (source,))
        assert ok(ast())["denominator"] == 12
        verify(ast(antibiotic_raw=""), release, "method_raw", 1, [(" X ", 1)])
        with lab.auth.connect("migration") as db:
            db.execute("DELETE FROM public.ast_observations WHERE source_record_id=%s", (source,))
        problem(ast(antibiotic_raw="synthetic-agent-b"), 500, "INTERNAL_ERROR")
        revoke(lab.evidence, "ast", "analyze")
        problem(ast(), 404, *HIDDEN)
        problem(browse(lab, client, QUALITY, release_id=release), 404, *HIDDEN)


def test_mixed_release_snapshot(cases):
    lab = cases
    releases = publish(lab.evidence, "ast", "genome", "crosswalk")
    user, _ = lab.auth.create("distribution-reader")
    with lab.auth.connect("migration") as db:
        db.execute("UPDATE public.usage_decisions SET status='unknown' WHERE release_id=%s AND operation='view'",
                   (releases["crosswalk"],))
    with lab.signed_in(user) as (client, _):
        def quality():
            return browse(lab, client, QUALITY, release_id=releases["ast"])

        def grouped(statement):
            return "public.data_quality_flags" in statement and "GROUP BY" in statement

        reached, resume = Event(), Event()
        with pause_sql(client, "before_cursor_execute", grouped, reached, resume), ThreadPoolExecutor(1) as pool:
            pending = pool.submit(quality)
            try:
                assert reached.wait(5)
                revoke(lab.evidence, "ast", "view")
            finally:
                resume.set()
            original = ok(pending.result(timeout=8))
            assert original["denominator"] == 12 and sum(g["count"] for g in original["groups"]) == 30
        search = dict(namespace=NS, raw_value="562.5690", limit=3)
        for key in ("crosswalk", "ast"):
            for path, args in ((PATH, search), (QUALITY, {}), (AST, dict(group_by="method_raw"))):
                problem(browse(lab, client, path, release_id=releases[key], **args), 404, *HIDDEN)
        visible = ok(browse(lab, client, PATH, release_id=releases["genome"], **search))
        assert len(visible["items"]) == 3 and not visible["has_more"]
        assert ok(browse(lab, client, QUALITY, release_id=releases["genome"]))["denominator"] == 4
