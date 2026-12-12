"""OPS-22 mixed synthetic search and distribution workload."""
from concurrent.futures import ThreadPoolExecutor
import json
from threading import Barrier
from time import perf_counter, process_time

import pytest

from test_distributions import AST, QUALITY
from test_evidence_reads import ok, problem, publish
from test_identifier_search import NS, PATH
from test_research_cases import cases
from test_review_workload import summary, working_set_bytes
from test_reviews import new_case

pytestmark = pytest.mark.integration


def test_search_distribution_workload(cases, monkeypatch):
    lab = cases
    release = publish(lab.evidence, "ast")["ast"]
    base = {"purpose": "engineering_demo", "release_id": str(release)}
    reads = [
        (PATH, dict(namespace=NS, raw_value="562.5690")),
        (AST, dict(group_by="phenotype_raw")),
        (QUALITY, {}),
        ("/analytics/overview", {}),
        ("/records", dict(limit=2)),
    ]
    with lab.auth.client() as client:
        sessions = []
        for index in range(6):
            account, _ = lab.auth.create(f"wp13-load-{index}")
            headers = lab.login(client, account)
            headers["Cookie"] = "; ".join(f"{k}={v}" for k, v in client.cookies.items())
            client.cookies.clear()
            sessions.append((*new_case(lab, client, headers), headers))

        pool = client.app.state.database.engine.pool
        acquire = pool.connect
        waits = []

        def timed_acquire():
            start = perf_counter()
            try:
                return acquire()
            finally:
                waits.append((perf_counter() - start) * 1000)

        monkeypatch.setattr(pool, "connect", timed_acquire)

        def exercise(session, barrier, changes, conflict):
            case, version, headers = session
            samples = []
            barrier.wait(timeout=10)
            for index in range(30):
                path, params = reads[index % len(reads)]
                start = perf_counter()
                response = lab.request(client, "GET", path, headers=headers, params=base | params)
                samples.append((path, (perf_counter() - start) * 1000))
                result = ok(response)
                if path == PATH:
                    assert len(result["items"]) == 10 and not result["has_more"]
                elif path == "/records":
                    assert len(result["items"]) == 2 and result["has_more"]
                elif path == "/analytics/overview":
                    assert result["source_row_count"] == 12
                else:
                    assert result["denominator"] == 12 and result["groups"]
                if index >= changes:
                    continue
                write = {**headers, "If-Match": version}
                for attempt in range(2 if conflict and index == 0 else 1):
                    start = perf_counter()
                    response = lab.request(client, "PATCH", f"/cases/{case}", headers=write,
                                           json={"title": f"Synthetic change {index}"})
                    samples.append(("conflict" if attempt else "write", (perf_counter() - start) * 1000))
                    if attempt:
                        problem(response, 412, "VERSION_CONFLICT")
                    else:
                        assert ok(response)["version"] == index + 2
                        version = response.headers["ETag"]
            return samples

        for group in (sessions[:1], sessions[1:]):
            n = len(group)
            barrier = Barrier(n)
            waits.clear()
            before = working_set_bytes()
            start, cpu = perf_counter(), process_time()
            with ThreadPoolExecutor(n) as executor:
                jobs = [executor.submit(exercise, session, barrier, 5 // n, i == 0)
                        for i, session in enumerate(group)]
                samples = [pair for job in jobs for pair in job.result(timeout=90)]
            elapsed, used = perf_counter() - start, process_time() - cpu
            after = working_set_bytes()
            metrics = {p: summary([ms for key, ms in samples if key == p]) for p, _ in reads}
            assert all(m["count"] == n * 6 for m in metrics.values())
            assert sum(k == "write" for k, _ in samples) == 5
            assert sum(k == "conflict" for k, _ in samples) == 1
            print("WP13 LOAD", json.dumps(dict(
                clients=n, operations=metrics, reads=summary([ms for k, ms in samples if k.startswith("/")]),
                writes=summary([ms for k, ms in samples if not k.startswith("/")]), pool=summary(waits),
                cpu=round(used, 3), wall=round(elapsed, 3), memory=[before, after],
                successful_changes=5, expected_conflicts=1, unexpected_errors=0,
            )))
