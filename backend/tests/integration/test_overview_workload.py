"""OPS-22 measured synthetic overview workload with real HTTP handlers."""
from concurrent.futures import ThreadPoolExecutor
import json
from threading import Barrier
from time import perf_counter, process_time

import pytest

from test_evidence_reads import HIDDEN, occurrences, ok, problem, publish, revoke
from test_overview import fixture_totals, overview
from test_research_cases import cases
from test_review_workload import summary, working_set_bytes
from test_reviews import new_case, observe_sql

pytestmark = pytest.mark.integration


def test_ops22_dashboard_workload(cases, monkeypatch):
    lab = cases
    releases = publish(lab.evidence, "ast", "crosswalk")
    release = releases["ast"]
    rows, _, flagged, _, _ = fixture_totals(lab.evidence, release)
    expected_ids = [str(item[0]) for item in occurrences(lab.evidence, release)[:2]]
    revoke(lab.evidence, "crosswalk", "view")
    with lab.auth.client() as client:
        sessions = []
        for index in range(6):
            account, _ = lab.auth.create(f"overview-load-{index}")
            client.cookies.clear()
            headers = lab.login(client, account)
            headers["Cookie"] = "; ".join(f"{name}={value}" for name, value in client.cookies.items())
            client.cookies.clear()
            case, version = new_case(lab, client, headers)
            sessions.append((case, version, headers))
        problem(overview(lab, client, releases["crosswalk"], headers=sessions[0][2]), 404, *HIDDEN)

        pool = client.app.state.database.engine.pool
        acquire = pool.connect
        acquisitions = []

        def timed_acquire():
            start = perf_counter()
            try:
                return acquire()
            finally:
                acquisitions.append((perf_counter() - start) * 1000)

        monkeypatch.setattr(pool, "connect", timed_acquire)

        def exercise(session, gate, mutations, expected_conflict):
            case, version, headers = session
            overview_ms, record_ms, write_ms = [], [], []
            gate.wait(timeout=10)
            for index in range(30):
                start = perf_counter()
                if index % 2 == 0:
                    response = overview(lab, client, release, headers=headers)
                    overview_ms.append((perf_counter() - start) * 1000)
                    value = ok(response)
                    assert value["release_id"] == str(release)
                    assert value["source_row_count"] == value["ast_row_count"] == rows
                    assert value["flagged_source_row_count"] == flagged
                    assert value["genome_metadata_row_count"] == value["crosswalk_row_count"] == 0
                else:
                    response = lab.request(client, "GET", "/records", headers=headers, params={
                        "release_id": str(release), "purpose": "engineering_demo", "limit": 2,
                    })
                    record_ms.append((perf_counter() - start) * 1000)
                    page = ok(response)
                    assert page["has_more"] and [item["id"] for item in page["items"]] == expected_ids
                    assert all(item["release_id"] == str(release) for item in page["items"])
                if index < mutations:
                    draw = {"title": f"Synthetic dashboard workload edit {index + 1}"}
                    write_headers = {**headers, "If-Match": version}
                    start = perf_counter()
                    changed = lab.request(client, "PATCH", f"/cases/{case}", headers=write_headers, json=draw)
                    write_ms.append((perf_counter() - start) * 1000)
                    item = ok(changed)
                    assert item["id"] == case and item["title"] == draw["title"]
                    assert item["version"] == int(version.strip('"')) + 1
                    version = changed.headers["ETag"]
                    if index == 0 and expected_conflict:
                        start = perf_counter()
                        rejected = lab.request(client, "PATCH", f"/cases/{case}", headers=write_headers, json=draw)
                        write_ms.append((perf_counter() - start) * 1000)
                        problem(rejected, 412, "VERSION_CONFLICT")
            return overview_ms, record_ms, write_ms, mutations, int(expected_conflict), version

        for group, mutations in ((sessions[:1], 5), (sessions[1:], 1)):
            barrier = Barrier(len(group))
            acquisitions.clear()
            ram_start = working_set_bytes()
            cpu_start = process_time()
            wall_start = perf_counter()
            with observe_sql(client) as sql, ThreadPoolExecutor(max_workers=len(group)) as jobs:
                futures = [
                    jobs.submit(exercise, session, barrier, mutations, index == 0)
                    for index, session in enumerate(group)
                ]
                results = [task.result(timeout=60) for task in futures]
            wall = perf_counter() - wall_start
            cpu = process_time() - cpu_start
            ram_end = working_set_bytes()
            a = [ms for overview_ms, _, _, _, _, _ in results for ms in overview_ms]
            b = [ms for _, record_ms, _, _, _, _ in results for ms in record_ms]
            writes = [ms for _, _, write_ms, _, _, _ in results for ms in write_ms]
            accepted = sum(item[3] for item in results)
            conflicts = sum(item[4] for item in results)
            assert len(a) == len(b) == len(group) * 15 and len(writes) == 6 and accepted == 5 and conflicts == 1
            assert acquisitions
            assert len([query for query in sql if "flagged_source_row_count" in query]) == len(a)
            assert not any(table in query for query in sql for table in (
                "public.genomic_findings", "public.predictions", "public.model_versions",
            ))
            with lab.auth.connect("backup") as db:
                for (case, _, _), (_, _, _, successes, _, version) in zip(group, results, strict=True):
                    assert db.execute("SELECT version FROM public.research_cases WHERE id=%s", (case,)).fetchone() == (
                        int(version.strip('"')),
                    )
                    assert db.execute(
                        "SELECT count(*) FROM public.audit_events "
                        "WHERE resource_id=%s AND action='case_update' AND outcome='success'", (case,),
                    ).fetchone() == (successes,)
            print("WP-11 OPS-22 " + json.dumps({
                "clients": len(group), "read_ms": summary(a + b), "overview_ms": summary(a),
                "records_ms": summary(b), "write_ms": summary(writes), "accepted_writes": accepted,
                "expected_conflicts": conflicts, "unexpected_errors": 0, "harness_cpu_s": round(cpu, 3),
                "wall_s": round(wall, 3), "working_set_bytes_before": ram_start, "working_set_bytes_after": ram_end,
                "pool_acquisition_ms": summary(acquisitions),
            }, sort_keys=True))
