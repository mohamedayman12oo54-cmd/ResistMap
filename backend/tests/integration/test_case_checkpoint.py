"""Native loopback and PostgreSQL persistence for the approved S1 journey."""
import json
import socket
import subprocess
import sys

import httpx
from psycopg import sql
import pytest

from app.cli.cluster import Cluster
from app.core.database import REVISION
from test_disputes import dispute, dispute_state, disputes, list_disputes
from test_evidence_reads import HIDDEN, ok, problem, revoke
from test_reports import assess, create_report, output, output_state, report
from test_research_cases import cases, reject_insert
from test_reviews import attach, body, created, new_case, note, notes, reviews
from tools.verify_lifecycle import wait_for
from test_case_lifecycle import eligibility, patch, result, updated

pytestmark = pytest.mark.integration


def offline(module, lab, command):
    result = subprocess.run(
        [sys.executable, "-B", "-m", f"app.cli.{module}", "--profile", "test",
         "--actor", lab.actor, command, "genome"],
        capture_output=True, text=True, timeout=30,
    )
    assert result.returncode == 0, "Guarded synthetic fixture CLI failed"
    return json.loads(result.stdout)


def test_native_evidence_to_case_journey_survives_dedicated_restart(cases, disputes, output):
    lab, auth = cases.evidence, cases.auth
    cluster = Cluster()
    identity = cluster.verify_live()
    with lab.connect("backup") as db:
        assert db.execute("SELECT version_num FROM public.alembic_version").fetchone() == (REVISION,)
    viewer, viewer_id = auth.create("native-viewer")
    foreign, _ = auth.create("native-foreign-admin", role="admin")
    with socket.socket() as check:
        check.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        check.bind(("127.0.0.1", auth.settings.api_port))
    process = subprocess.Popen(
        [sys.executable, "-B", "-m", "app.cli.serve", "--profile", "test"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    stopped = False
    try:
        with (httpx.Client(base_url=auth.origin, timeout=5, trust_env=False) as client,
              httpx.Client(base_url=auth.origin, timeout=5, trust_env=False) as outside):
            wait_for(client, process, "live", 200)
            wait_for(client, process, "ready", 200)
            headers = cases.login(client, lab.actor)
            caps = ok(cases.request(client, "GET", "/capabilities"))
            assert caps["data_mode"] == "synthetic_only" and caps["ml"] == caps["external_disclosure"] == "disabled"
            offline("fixtures", lab, "register")
            original, replay = offline("import_data", lab, "import"), offline("import_data", lab, "import")
            assert original["run_id"] == replay["run_id"] and replay["replay"] and not original["replay"]
            assert replay["row_count"] == original["row_count"] == 4
            purpose = "?purpose=engineering_demo"
            assert len(ok(cases.request(client, "GET", "/sources" + purpose))["items"]) == 1
            release, = ok(cases.request(client, "GET", "/releases" + purpose))["items"]
            records = ok(cases.request(client, "GET", "/records" + purpose + f"&release_id={release['id']}"))["items"]
            first, second = records[:2]
            evidence_before = ok(cases.request(client, "GET", f"/records/{first['id']}" + purpose))
            response = cases.create(client, headers)
            assert response.status_code == 201 and response.headers["ETag"] == '"1"'
            case, owner = response.json()["id"], response.json()["owner_id"]
            cases.member(case, viewer_id, owner, "viewer")
            attached = cases.attach(client, headers, case, first["id"], response.headers["ETag"])
            assert attached.status_code == 201 and attached.headers["ETag"] == '"2"'
            assert ok(cases.request(client, "GET", f"/cases/{case}"))["version"] == 2
            assert ok(cases.request(client, "GET", f"/cases/{case}/evidence"))["items"] == [attached.json()]
            assert attached.json()["source_record_id"] == evidence_before["record"]["id"]
            assert ok(cases.request(client, "GET", f"/records/{first['id']}" + purpose)) == evidence_before
            assert len(cases.state(case)[1]) == 1

            problem(cases.attach(client, headers, case, second["id"]), 412, "VERSION_CONFLICT")
            viewer_headers = cases.login(outside, viewer)
            assert ok(cases.request(outside, "GET", f"/cases/{case}"))["version"] == 2
            problem(cases.attach(outside, viewer_headers, case, second["id"], '"2"'), 403, "FORBIDDEN")
            foreign_headers = cases.login(outside, foreign)
            problem(cases.request(outside, "GET", f"/cases/{case}/evidence"), 404, *HIDDEN)
            problem(cases.attach(outside, foreign_headers, case, first["id"], '"2"'), 404, *HIDDEN)
            before = cases.state(case)
            with reject_insert(cases, "audit_events", sql.SQL("NEW.action='case_attach' AND NEW.outcome='success'")):
                problem(cases.attach(client, headers, case, second["id"], '"2"'), 500, "INTERNAL_ERROR")
            assert cases.state(case) == before

            lifecycle_case = cases.create(client, headers).json()["id"]
            assert updated(patch(cases, client, headers, lifecycle_case, {"title": "Native lifecycle"}), 2)["status"] == "draft"
            assert ok(eligibility(cases, client, lifecycle_case)) == result("unknown", "INSUFFICIENT_PERMITTED_EVIDENCE", 2)
            lifecycle_link = cases.attach(client, headers, lifecycle_case, first["id"], '"2"')
            assert lifecycle_link.status_code == 201 and lifecycle_link.headers["ETag"] == '"3"'
            assert ok(eligibility(cases, client, lifecycle_case)) == result("eligible_for_demo", "DEMO_SCOPE_ONLY", 3)
            assert updated(patch(cases, client, headers, lifecycle_case, {"status": "archived"}, '"3"'), 4)["status"] == "archived"
            problem(cases.attach(client, headers, lifecycle_case, second["id"], '"4"'), 409, "STATE_CONFLICT")

            trail, version = new_case(disputes, client, headers)
            anchor, version = attach(disputes, client, headers, trail, version, first["id"])
            original_note, version = created(note(disputes, client, headers, trail, version, body(
                note_type="interpretation", case_evidence_ids=[anchor],
            )))
            revised_note, version = created(note(disputes, client, headers, trail, version, body(
                note_type="interpretation", supersedes_id=original_note["id"],
                case_evidence_ids=[anchor], body="A revised synthetic viewpoint",
            )))
            disagreement, trail_version = created(dispute(
                disputes, client, headers, trail, version, [original_note["id"], revised_note["id"]],
            ))
            persisted_trail = dispute_state(disputes, trail)
            draft, unchanged = created(create_report(output, client, headers, trail, trail_version))
            assert unchanged == trail_version
            assert draft["snapshot"]["dispute_ids"] == [disagreement["id"]]
            assessed = assess(output, client, headers, trail, draft["id"])
            assert assessed.status_code == 201 and assessed.json()["status"] == "denied"
            persisted_output = output_state(output, trail)

            cluster.stop()
            stopped = True
            wait_for(client, process, "live", 200)
            wait_for(client, process, "ready", 503)
            cluster.start()
            stopped = False
            assert cluster.verify_live() == identity
            wait_for(client, process, "ready", 200)
            current_headers = cases.login(client, lab.actor)
            reload = cases.request(client, "GET", f"/cases/{case}")
            assert reload.headers["ETag"] == '"2"' and ok(reload)["version"] == 2
            assert ok(cases.request(client, "GET", f"/cases/{case}/evidence"))["items"] == [attached.json()]
            assert cases.state(case) == before
            archived = updated(cases.request(client, "GET", f"/cases/{lifecycle_case}"), 4)
            assert archived["status"] == "archived" and archived["title"] == "Native lifecycle"
            assert ok(cases.request(client, "GET", f"/cases/{lifecycle_case}/evidence"))["items"] == [lifecycle_link.json()]
            assert ok(eligibility(cases, client, lifecycle_case)) == result("blocked", "CASE_ARCHIVED", 4)
            assert cases.request(client, "GET", f"/cases/{trail}").headers["ETag"] == trail_version
            assert ok(notes(disputes, client, trail))["items"] == [original_note, revised_note]
            assert ok(list_disputes(disputes, client, trail))["items"] == [disagreement]
            assert dispute_state(disputes, trail) == persisted_trail
            assert ok(report(output, client, trail, draft["id"])) == draft
            assert output_state(output, trail) == persisted_output
            revoke(lab, "genome", "analyze")
            assert ok(cases.request(client, "GET", f"/cases/{case}/evidence"))["items"] == []
            assert ok(list_disputes(disputes, client, trail))["items"] == []
            assert dispute_state(disputes, trail) == persisted_trail
            problem(report(output, client, trail, draft["id"]), 404, *HIDDEN)
            assert output_state(output, trail) == persisted_output
            problem(cases.attach(client, headers, case, second["id"], '"2"'), 403, "CSRF_INVALID")
            problem(cases.attach(client, current_headers, case, second["id"], '"2"'), 404, *HIDDEN)
            assert cases.state(case) == before
            print("Native synthetic S1 checkpoint: replay, case and attachment persisted; revoked reference hidden")
            print("Native lifecycle checkpoint: archived version 4 and permitted attachment survived restart")
            print("Native dispute checkpoint: exact original and revised note references survived restart; revoked trail hidden")
            print("Native Output checkpoint: report digest, references, and denied assessment persisted; revoked report hidden")
    finally:
        if process.poll() is None:
            process.terminate()
            process.wait(timeout=10)
        if stopped:
            cluster.start()
