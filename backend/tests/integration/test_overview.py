"""Verify Analytics overview through real HTTP and guarded PostgreSQL."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from threading import Event
from uuid import uuid4

import pytest
from sqlalchemy import event

from app.modules.evidence import queries as evidence_queries
from app.modules.evidence.fixtures import approved_fixture
from test_case_concurrency import pause_sql
from test_evidence_reads import HIDDEN, ok, problem, publish, revoke
from test_research_cases import cases
from test_reviews import observe_sql

pytestmark = pytest.mark.integration
PATH = "/analytics/overview"
FIELDS = {
    "release_id", "source_kind", "source_row_count", "genome_metadata_row_count", "ast_row_count",
    "crosswalk_row_count", "flagged_source_row_count", "limitations",
}
KIND_FIELDS = {
    "genome_metadata": "genome_metadata_row_count", "ast": "ast_row_count", "crosswalk": "crosswalk_row_count",
}
FIXTURE_TOTALS = {"genome": (4, 10), "ast": (12, 30), "crosswalk": (4, 3)}


def overview(lab, client, release, *, purpose="engineering_demo", **kwargs):
    return lab.request(client, "GET", PATH, params={"release_id": str(release), "purpose": purpose}, **kwargs)


def fixture_totals(evidence, release):
    """Independent JOIN-based verification under the guarded backup role."""
    with evidence.connect("backup") as db:
        buckets = dict(db.execute(
            "SELECT r.record_kind,count(*) FROM public.source_records r "
            "JOIN public.import_runs run ON run.id=r.import_run_id AND run.release_id=r.release_id "
            "WHERE r.release_id=%s AND run.status='succeeded' GROUP BY r.record_kind", (release,),
        ))
        row_count, hashes, flagged, flags = db.execute(
            "SELECT count(DISTINCT r.id),count(DISTINCT r.row_sha256),count(DISTINCT f.source_record_id),count(f.id) "
            "FROM public.source_records r JOIN public.import_runs run ON run.id=r.import_run_id "
            "LEFT JOIN public.data_quality_flags f ON f.source_record_id=r.id "
            "WHERE r.release_id=%s AND run.status='succeeded'", (release,),
        ).fetchone()
        return row_count, hashes, flagged, flags, buckets


def count_statement(sql):
    return "flagged_source_row_count" in sql


def test_overview_fixture_denominator_and_distinct_flags(cases):
    lab = cases
    releases = publish(lab.evidence, "genome", "ast", "crosswalk")
    saw_duplicate = False
    with lab.signed_in(lab.evidence.actor) as (client, headers):
        with lab.auth.connect("backup") as db:
            before = tuple(db.execute(query).fetchone() for query in (
                "SELECT count(*) FROM public.audit_events",
                "SELECT count(*) FROM public.research_cases",
                "SELECT count(*) FROM public.sessions",
                "SELECT max(expires_at), count(revoked_at) FROM public.sessions",
            ))
        engine = client.app.state.database.engine
        statements = []

        def capture(conn, cursor, statement, params, context, many):
            statements.append((statement, params))

        event.listen(engine, "before_cursor_execute", capture)
        try:
            for label, release in releases.items():
                expected_rows, expected_flags = FIXTURE_TOTALS[label]
                row_count, hashes, flagged, flags, buckets = fixture_totals(lab.evidence, release)
                assert (row_count, flags) == (expected_rows, expected_flags)
                assert approved_fixture(label).expected["source"] == expected_rows
                saw_duplicate |= row_count > hashes
                start = len(statements)
                value = ok(overview(lab, client, release))
                assert set(value) == FIELDS
                assert value["release_id"] == str(release) and value["source_kind"] == "synthetic"
                assert value["source_row_count"] == sum(value[name] for name in KIND_FIELDS.values()) == row_count
                assert 0 <= value["flagged_source_row_count"] == flagged <= row_count
                for kind, field in KIND_FIELDS.items():
                    assert value[field] == buckets.get(kind, 0)
                assert any("biological isolates" in entry for entry in value["limitations"])
                scoped = statements[start:]
                index = next(i for i, (query, _) in enumerate(scoped) if count_statement(query))
                assert any("REPEATABLE READ, READ ONLY" in query for query, _ in scoped[:index])
                assert any("public.usage_decisions" in query for query, _ in scoped[:index])
                query, params = scoped[index]
                with lab.auth.connect("backup") as db:
                    run, = db.execute(
                        "SELECT id FROM public.import_runs WHERE release_id=%s AND status='succeeded'", (release,),
                    ).fetchone()
                assert all(part in query for part in (
                    "public.source_records.release_id", "public.source_records.import_run_id", "EXISTS", "FILTER",
                ))
                assert {str(release), str(run)} <= {str(param) for param in params.values()}
                if label == "ast":
                    with lab.auth.connect("runtime") as db:
                        [plan], = db.execute("EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) " + query, params).fetchone()
                    assert plan["Plan"]["Node Type"] == "Aggregate" and plan["Plan"]["Actual Rows"] == 1
                    children = [item["Node Type"] for item in plan["Plan"]["Plans"]]
                    print("WP-11 runtime EXPLAIN AST:", plan["Plan"]["Node Type"], children)
                assert not any(
                    field in query for query, _ in scoped for field in (
                        "raw_fields", "row_sha256", "public.predictions", "public.model_versions", "public.genomic_findings",
                    )
                )
                print(f"WP-11 fixture {label}: {row_count} source occurrences, {flags} flags, {flagged} distinct flagged rows")
        finally:
            event.remove(engine, "before_cursor_execute", capture)
        with lab.auth.connect("backup") as db:
            after = tuple(db.execute(query).fetchone() for query in (
                "SELECT count(*) FROM public.audit_events",
                "SELECT count(*) FROM public.research_cases",
                "SELECT count(*) FROM public.sessions",
                "SELECT max(expires_at), count(revoked_at) FROM public.sessions",
            ))
        assert after == before
    assert saw_duplicate


def test_overview_validation_and_authentication(cases):
    release = publish(cases.evidence, "genome")["genome"]
    researcher, _ = cases.auth.create("overview-reader")
    with cases.auth.client() as anonymous:
        problem(overview(cases, anonymous, release), 401, "AUTH_REQUIRED")
    with cases.signed_in(researcher) as (client, _):
        bad = (
            "",
            "?purpose=engineering_demo",
            f"?release_id={release}",
            "?release_id=invalid&purpose=engineering_demo",
            f"?release_id={release}&purpose=wrong",
            f"?release_id={release}&release_id={release}&purpose=engineering_demo",
            f"?release_id={release}&purpose=engineering_demo&purpose=engineering_demo",
            f"?release_id={release}&purpose=engineering_demo&limit=1",
        )
        for query in bad:
            problem(cases.request(client, "GET", PATH + query), 422, "VALIDATION_FAILED")
        problem(cases.request(client, "GET", PATH + "?release_id=%ZZ&purpose=engineering_demo"),
                400, "INVALID_REQUEST")
        assert ok(overview(cases, client, release))["source_row_count"] == 4
        cases.auth.operation("deactivate", researcher)
        problem(overview(cases, client, release), 401, "AUTH_REQUIRED")


@pytest.mark.parametrize("condition", ["missing", "view_revoked", "analyze_revoked", "expired", "unknown", "unpublished", "real"])
def test_unavailable_release_never_reaches_aggregate(cases, condition):
    lab = cases
    releases = publish(lab.evidence, "ast")
    release = lab.evidence.register("genome") if condition == "unpublished" else publish(lab.evidence, "genome")["genome"]
    if condition == "view_revoked":
        revoke(lab.evidence, "genome", "view")
    elif condition == "analyze_revoked":
        revoke(lab.evidence, "genome", "analyze")
    elif condition in {"expired", "unknown", "missing", "real"}:
        with lab.auth.connect("migration") as db:
            if condition == "expired":
                db.execute("UPDATE public.usage_decisions SET expires_at=clock_timestamp()-interval '1 hour' "
                           "WHERE release_id=%s AND operation='analyze'", (release,))
            elif condition == "unknown":
                db.execute("UPDATE public.usage_decisions SET status='unknown' WHERE release_id=%s AND operation='analyze'",
                           (release,))
            elif condition == "missing":
                db.execute("DELETE FROM public.usage_decisions WHERE release_id=%s AND operation='analyze'", (release,))
            else:
                db.execute("UPDATE public.dataset_releases SET source_kind='real' WHERE id=%s", (release,))
    with lab.signed_in(lab.evidence.actor) as (client, _):
        with observe_sql(client) as statements:
            problem(overview(lab, client, release), 404, *HIDDEN)
            problem(overview(lab, client, uuid4()), 404, *HIDDEN)
        assert not any(count_statement(query) or "public.data_quality_flags" in query for query in statements)
        assert ok(overview(lab, client, releases["ast"]))["source_row_count"] == 12
        if condition == "view_revoked":
            for _ in range(2):
                page = ok(lab.request(client, "GET", "/releases", params={"purpose": "engineering_demo", "limit": 1}))
                assert [item["id"] for item in page["items"]] == [str(releases["ast"])]
                assert not page["has_more"]


def test_overview_authorized_empty_publication(cases, monkeypatch):
    lab = cases
    release = lab.evidence.register("crosswalk")
    pinned = evidence_queries.catalog()
    monkeypatch.setattr(evidence_queries, "catalog", lambda: tuple(
        replace(item, expected={**item.expected, "source": 0}) if item.key == "crosswalk" else item
        for item in pinned
    ))
    fixture = approved_fixture("crosswalk")
    run = uuid4()
    with lab.auth.connect("migration") as db:
        actor, = db.execute("SELECT id FROM public.users WHERE username=%s", (lab.evidence.actor,)).fetchone()
        db.execute("INSERT INTO public.import_runs (id,release_id,actor_id,parser_version,status) "
                   "VALUES (%s,%s,%s,%s,'started')", (run, release, actor, fixture.parser))
        db.execute("UPDATE public.import_runs SET status='succeeded',finished_at=now(),row_count=0 WHERE id=%s", (run,))
    with lab.signed_in(lab.evidence.actor) as (client, _):
        value = ok(overview(lab, client, release))
        assert value["release_id"] == str(release)
        assert {value[field] for field in ("source_row_count", "flagged_source_row_count", *KIND_FIELDS.values())} == {0}


def test_overview_zero_and_all_flagged_nonempty_release(cases):
    lab = cases
    release = publish(lab.evidence, "crosswalk")["crosswalk"]
    with lab.signed_in(lab.evidence.actor) as (client, _):
        with lab.auth.connect("migration") as db:
            db.execute("DELETE FROM public.data_quality_flags USING public.source_records r "
                       "WHERE source_record_id=r.id AND r.release_id=%s", (release,))
        zero = ok(overview(lab, client, release))
        assert zero["source_row_count"] == 4 and zero["flagged_source_row_count"] == 0
        with lab.auth.connect("migration") as db:
            db.execute("INSERT INTO public.data_quality_flags "
                       "(id,source_record_id,rule_code,rule_version,severity,details) "
                       "SELECT gen_random_uuid(),id,'synthetic_overview_test','1','info','{}' "
                       "FROM public.source_records WHERE release_id=%s", (release,))
        all_flagged = ok(overview(lab, client, release))
        assert all_flagged == {**zero, "flagged_source_row_count": 4}


def test_overview_snapshot_and_database_failure_recovery(cases):
    lab = cases
    release = publish(lab.evidence, "genome")["genome"]
    other_release = publish(lab.evidence, "crosswalk")["crosswalk"]
    with lab.signed_in(lab.evidence.actor) as (client, _):
        reached, proceed = Event(), Event()
        with pause_sql(client, "before_cursor_execute", count_statement, reached, proceed), ThreadPoolExecutor() as jobs:
            pending = jobs.submit(overview, lab, client, release)
            try:
                assert reached.wait(5)
                revoke(lab.evidence, "genome", "analyze")
            finally:
                proceed.set()
            assert ok(pending.result(timeout=10))["source_row_count"] == 4
        problem(overview(lab, client, release), 404, *HIDDEN)
        with lab.auth.connect("migration") as blocker:
            blocker.execute("LOCK TABLE public.source_records IN ACCESS EXCLUSIVE MODE")
            problem(overview(lab, client, other_release), 503, "DEPENDENCY_UNAVAILABLE")
        assert ok(overview(lab, client, other_release))["source_row_count"] == 4
