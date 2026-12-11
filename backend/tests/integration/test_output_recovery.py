"""Output rollback, protected diagnostics, and lost-response reconciliation."""
import secrets
from time import monotonic, sleep

from psycopg import sql
import pytest

from app.cli.cluster import Cluster
from test_disputes import dispute, dispute_state, disputes, trail
from test_evidence_reads import occurrences, ok, problem
from test_reports import assess, create_report, output, output_state, report, reports
from test_research_cases import cases, reject_insert
from test_review_transactions import server_marker
from test_reviews import created, history, reviewed_case, reviews

pytestmark = pytest.mark.integration


def test_output_rollback_at_parent_and_audit_and_protects_logs(output, trail, caplog):
    lab, t = output, trail
    caplog.set_level("INFO", logger="resistmap")
    canary = "wp10_synthetic_" + secrets.token_hex(16)
    start, finish = "wp10_start_" + secrets.token_hex(10), "wp10_finish_" + secrets.token_hex(10)
    logfile = Cluster().root / "logs/postgres.log"
    offset = logfile.stat().st_size
    with lab.signed_in(t.owner) as (client, headers):
        _, version = created(dispute(lab, client, headers, t.case, t.version, t.note_ids))
        saved, _ = created(create_report(lab, client, headers, t.case, version))
        before = output_state(lab, t.case)
        review_state, dispute_before = history(lab, t.case), dispute_state(lab, t.case)
        source = {kind: occurrences(lab.evidence, release) for kind, release in t.releases.items()}
        server_marker(lab, start)
        for operation, table, clause in (
            ("report_create", "research_reports", sql.SQL("NEW.case_id={}").format(sql.Literal(t.case))),
            ("report_create", "audit_events", sql.SQL("NEW.action='report_create' AND NEW.outcome='success'")),
            ("disclosure_assess", "disclosure_decisions", sql.SQL("NEW.report_id={}").format(sql.Literal(saved["id"]))),
            ("disclosure_assess", "audit_events", sql.SQL("NEW.action='disclosure_assess' AND NEW.outcome='success'")),
        ):
            with reject_insert(lab, table, clause):
                response = (create_report(lab, client, headers, t.case, version) if operation == "report_create"
                            else assess(lab, client, headers, t.case, saved["id"], audience=canary))
                problem(response, 500, "INTERNAL_ERROR")
                assert canary not in response.text and "ETag" not in response.headers
                assert output_state(lab, t.case) == before
                assert history(lab, t.case) == review_state and dispute_state(lab, t.case) == dispute_before
        with reject_insert(lab, "audit_events", sql.SQL("NEW.action='disclosure_assess' AND NEW.outcome='denied'")):
            rejected = assess(lab, client, {**headers, "X-CSRF-Token": "wrong"}, t.case, saved["id"], audience=canary)
            problem(rejected, 403, "CSRF_INVALID")
        assert any("denial_audit_unavailable" in row.message and rejected.headers["X-Request-ID"] in row.message
                   for row in caplog.records)
        with lab.auth.connect("migration") as lock:
            lock.execute("SELECT id FROM public.research_cases WHERE id=%s FOR UPDATE", (t.case,))
            then = monotonic()
            timed = assess(lab, client, headers, t.case, saved["id"], audience=canary)
            problem(timed, 503, "DEPENDENCY_UNAVAILABLE")
            assert 1.5 <= monotonic() - then < 5
        server_marker(lab, finish)
        assert output_state(lab, t.case) == before and history(lab, t.case) == review_state
        assert {kind: occurrences(lab.evidence, release) for kind, release in t.releases.items()} == source
        assert canary not in caplog.text
        deadline = monotonic() + 5
        while True:
            with logfile.open("rb") as stream:
                stream.seek(offset)
                window = stream.read(128 * 1024 + 1)
            assert len(window) <= 128 * 1024
            begin, end = window.find(start.encode()), window.find(finish.encode())
            if 0 <= begin < end:
                break
            assert monotonic() < deadline
            sleep(0.05)
        assert canary.encode() not in window[begin:end], "Output canary appeared in PostgreSQL diagnostics"
        first_sent = create_report(lab, client, headers, t.case, version)
        assert first_sent.status_code == 201
        report_request = first_sent.headers["X-Request-ID"]
        del first_sent
        assert lab.request(client, "GET", f"/cases/{t.case}").headers["ETag"] == version
        found = ok(reports(lab, client, t.case))["items"]
        recovered, = [value for value in found if value["id"] != saved["id"]]
        assert recovered["snapshot_sha256"] == saved["snapshot_sha256"]
        assert ok(report(lab, client, t.case, recovered["id"])) == recovered
        decision = assess(lab, client, headers, t.case, recovered["id"], audience=canary)
        assert decision.status_code == 201 and decision.json()["status"] == "denied"
        assessment_request = decision.headers["X-Request-ID"]
        del decision
        receipts = {row[3]: row for row in output_state(lab, t.case)[3]}
        assert receipts[report_request][1:] == ("report_create", "success", report_request, {}, recovered["id"])
        assert receipts[assessment_request][1:5] == ("disclosure_assess", "success", assessment_request, {})
        duplicate, unchanged = created(create_report(lab, client, headers, t.case, version))
        assert duplicate["id"] != recovered["id"] and unchanged == version
    print("Output rollback: four DB failures, original denial and correlation preserved, no log canary matches")
