"""OPS-22 synthetic load through actual HTTP handlers and the shared runtime pool."""
from concurrent.futures import ThreadPoolExecutor
import json
from math import ceil
import os
import subprocess
from threading import Barrier
from time import perf_counter, process_time

import pytest

from test_evidence_reads import HIDDEN, occurrences, ok, problem
from test_research_cases import cases
from test_reviews import (
    attach, body, created, history, new_case, note, observe_sql, reviewed_case, reviews,
)

pytestmark = pytest.mark.integration


def summary(values):
    ordered = sorted(values)
    return {
        "count": len(ordered), "p50": round(ordered[ceil(len(ordered) * .50) - 1], 3),
        "p95": round(ordered[ceil(len(ordered) * .95) - 1], 3), "max": round(ordered[-1], 3),
    }


def working_set_bytes():
    return int(subprocess.check_output(
        ["powershell.exe", "-NoProfile", "-Command", f"(Get-Process -Id {os.getpid()}).WorkingSet64"],
        timeout=15, text=True,
    ).strip())


def test_ops22_review_workload(reviews, reviewed_case, monkeypatch):
    lab = reviews
    owner, owner_id, releases, source_case, version, ast_ref, _ = reviewed_case
    source_record = occurrences(lab.evidence, releases["ast"])[0][0]
    with lab.auth.client() as client:
        def identity(username):
            client.cookies.clear()
            headers = {**lab.login(client, username), "Cookie": "; ".join(
                f"{name}={value}" for name, value in client.cookies.items()
            )}
            client.cookies.clear()
            return headers

        first_headers = identity(owner)
        sessions = [(source_case, ast_ref, version, owner_id, first_headers)]
        for index in range(5):
            username, user_id = lab.auth.create(f"workload-{index}")
            headers = identity(username)
            case, version = new_case(lab, client, headers)
            chosen, version = attach(lab, client, headers, case, version, source_record)
            sessions.append((case, chosen, version, user_id, headers))
        problem(lab.request(client, "GET", f"/cases/{source_case}/notes", headers=sessions[-1][-1]), 404, *HIDDEN)

        pool = client.app.state.database.engine.pool
        connect = pool.connect
        acquisition = []

        def timed_acquire():
            started = perf_counter()
            try:
                return connect()
            finally:
                acquisition.append((perf_counter() - started) * 1000)

        monkeypatch.setattr(pool, "connect", timed_acquire)

        def exercise(session, gate, writes, conflict):
            case, chosen, version, author, headers = session
            read_ms, write_ms, receipts = [], [], []
            gate.wait(timeout=10)
            for index in range(30):
                started = perf_counter()
                if index % 2 == 0:
                    response = lab.request(client, "GET", f"/cases/{case}/comparison",
                                           params=[("attachment_id", chosen)], headers=headers)
                else:
                    response = lab.request(client, "GET", f"/cases/{case}/notes", headers=headers)
                read_ms.append((perf_counter() - started) * 1000)
                result = ok(response)
                if index % 2 == 0:
                    assert result["case_id"] == case and len(result["ast"]) == 1
                    assert result["prediction_status"] == "disabled" and result["predictions"] == []
                    assert result["comparability"] == "not_determined"
                    assert not result["predictions_truncated"] and not result["notes_truncated"]
                    assert result["review_notes"] == receipts
                else:
                    assert result["items"] == receipts and not result["has_more"]
                if index < writes:
                    draft = body(note_type="interpretation", case_evidence_ids=[chosen])
                    if receipts:
                        draft["supersedes_id"] = receipts[-1]["id"]
                    started = perf_counter()
                    saved, latest = created(note(lab, client, headers, case, version, draft))
                    write_ms.append((perf_counter() - started) * 1000)
                    assert saved["author_id"] == str(author) and saved["case_id"] == case
                    assert int(latest.strip('"')) == int(version.strip('"')) + 1
                    receipts.append(saved)
                    if index == 0 and conflict:
                        started = perf_counter()
                        rejected = note(lab, client, headers, case, version, draft)
                        write_ms.append((perf_counter() - started) * 1000)
                        problem(rejected, 412, "VERSION_CONFLICT")
                    version = latest
            return read_ms, write_ms, len(receipts), int(conflict), version

        for group, writes_per_client in ((sessions[:1], 5), (sessions[1:], 1)):
            gate = Barrier(len(group))
            before_ram = working_set_bytes()
            acquisition.clear()
            before_cpu = process_time()
            before_wall = perf_counter()
            with observe_sql(client) as statements, ThreadPoolExecutor(max_workers=len(group)) as workers:
                results = [
                    workers.submit(exercise, session, gate, writes_per_client, index == 0)
                    for index, session in enumerate(group)
                ]
                result = [future.result(timeout=60) for future in results]
            elapsed = perf_counter() - before_wall
            cpu = process_time() - before_cpu
            after_ram = working_set_bytes()
            reads = [ms for read_ms, _, _, _, _ in result for ms in read_ms]
            writes = [ms for _, write_ms, _, _, _ in result for ms in write_ms]
            mutations = sum(item[2] for item in result)
            conflicts = sum(item[3] for item in result)
            assert len(reads) == len(group) * 30 and mutations == 5 and conflicts == 1 and len(writes) == 6
            assert acquisition
            assert all(
                optional not in statement
                for statement in statements
                for optional in ("public.predictions", "public.model_versions", "public.genomic_findings")
            )
            for session, (_, _, successes, _, version) in zip(group, result, strict=True):
                state, persisted_notes, refs, audits = history(lab, session[0])
                assert state[0] == int(version.strip('"'))
                assert len(persisted_notes) == len(refs) == len(audits) == successes
                assert len({row[0] for row in persisted_notes}) == successes
            print("OPS-22 " + json.dumps({
                "clients": len(group), "reads_ms": summary(reads), "writes_ms": summary(writes),
                "accepted_writes": mutations, "expected_conflicts": conflicts, "unexpected_errors": 0,
                "wall_s": round(elapsed, 3), "harness_cpu_s": round(cpu, 3),
                "working_set_bytes_before": before_ram, "working_set_bytes_after": after_ram,
                "runtime_pool_acquisition_ms": summary(acquisition),
            }, sort_keys=True))
