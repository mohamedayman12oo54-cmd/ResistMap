"""Bounded OPS-22 replay on the newly restored fixture. Invoked by recovery_wp15."""
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from time import perf_counter, process_time

from sqlalchemy import event

from test_distributions import AST, QUALITY
from test_evidence_reads import ok, problem
from test_identifier_search import NS, PATH
from test_review_workload import summary, working_set_bytes
from test_reviews import new_case


def plans(lab, client, headers, base):
    engine = client.app.state.database.engine
    calls = []

    def capture(conn, cursor, statement, params, context, many):
        calls.append((statement, params))

    def nodes(node):
        yield node.get("Index Name", node["Node Type"])
        for child in node.get("Plans", []):
            yield from nodes(child)

    results = {}
    for table, path, params in (("public.identifier_claims", PATH, dict(namespace=NS, raw_value="562.5690")),
                                ("public.data_quality_flags", QUALITY, {})):
        calls.clear()
        event.listen(engine, "before_cursor_execute", capture)
        try:
            ok(lab.request(client, "GET", path, headers=headers, params=base | params))
        finally:
            event.remove(engine, "before_cursor_execute", capture)
        query, values = next((s, p) for s, p in calls if table in s and "LIMIT" in s)
        with lab.auth.connect("runtime") as db:
            db.execute("SET TRANSACTION READ ONLY")
            [plan], = db.execute("EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) " + query, values).fetchone()
        root = plan["Plan"]
        results[path] = dict(nodes=list(nodes(root)), rows=root["Actual Rows"],
                             execution_ms=plan["Execution Time"], shared_hits=root["Shared Hit Blocks"])
    return results


def measure(lab, owner, actor, snapshot, monkeypatch):
    with lab.auth.connect("backup") as db:
        (release,), = db.execute("SELECT DISTINCT release_id FROM public.source_records WHERE record_kind='ast'")
    base = dict(purpose="engineering_demo", release_id=str(release))
    history = "/cases/" + snapshot["case"]
    runs = []
    with lab.auth.client() as client:
        def login(account):
            headers = lab.login(client, account)
            headers["Cookie"] = "rm_session=" + client.cookies["rm_session"]
            client.cookies.clear()
            return headers

        researcher, admin = login(owner), login(actor)
        sessions = []
        for index in range(6):
            account, _ = lab.auth.create(f"wp15-load-{index}")
            headers = login(account)
            sessions.append((*new_case(lab, client, headers), headers))
        explain = plans(lab, client, researcher, base)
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
            reads = [
                (PATH, PATH, base | dict(namespace=NS, raw_value="562.5690"), headers),
                (AST, AST, base | dict(group_by="phenotype_raw"), headers),
                (QUALITY, QUALITY, base, headers),
                ("/analytics/overview", "/analytics/overview", base, headers),
                ("/records", "/records", base | dict(limit=2), headers),
                ("case", "/cases/" + case, {}, headers),
                ("notes", history + "/notes", {}, researcher),
                ("report", history + "/reports/" + snapshot["report"], {}, researcher),
                ("audit", "/audit-events", dict(limit=2), admin),
            ]
            samples = []
            barrier.wait(timeout=10)
            for index in range(30):
                name, path, params, context = reads[index % len(reads)]
                start = perf_counter()
                response = lab.request(client, "GET", path, headers=context, params=params)
                samples.append((name, (perf_counter() - start) * 1000))
                result = ok(response)
                if name == PATH:
                    assert len(result["items"]) == 10 and not result["has_more"]
                elif name in ("/records", "audit"):
                    assert len(result["items"]) == 2 and result["has_more"]
                elif name == "/analytics/overview":
                    assert result["source_row_count"] == 12
                elif name == "case":
                    assert result["id"] == case
                elif name == "notes":
                    assert len(result["items"]) == 3
                elif name == "report":
                    assert result["snapshot_sha256"] == snapshot["report_hash"]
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
            metrics = {p: summary([ms for key, ms in samples if key == p]) for p in sorted({key for key, _ in samples})}
            assert metrics["write"]["count"] == 5 and metrics["conflict"]["count"] == 1
            kinds = {"write", "conflict"}
            reads = [ms for k, ms in samples if k not in kinds]
            assert len(reads) == n * 30
            runs.append(dict(clients=n, operations=metrics, reads=summary(reads),
                             writes=summary([ms for k, ms in samples if k in kinds]), pool=summary(waits),
                             cpu_seconds=round(used, 3), wall_seconds=round(elapsed, 3),
                             working_set_bytes=[before, after], unexpected_errors=0))
    return dict(runs=runs, plans=explain)
