"""Disclosure records a denied policy evaluation under current report rights."""
import json
from uuid import uuid4

import pytest

from test_disputes import disputes, trail
from test_evidence_reads import HIDDEN, ok, problem, revoke
from test_reports import assess, create_report, output, output_state, report, reports, rights
from test_research_cases import cases
from test_reviews import created, new_case, reviewed_case, reviews

pytestmark = pytest.mark.integration

ASSESS_PATH = "/cases/{case}/reports/{report_id}/disclosure-assessments"


def test_disclosure_policy_current_basis_and_immutable_history(output, trail):
    lab, t = output, trail
    viewer, viewer_id = lab.auth.create("assessment-viewer")
    outside, _ = lab.auth.create("assessment-admin", role="admin")
    lab.member(t.case, viewer_id, t.owner_id, "viewer")
    with lab.signed_in(t.owner) as (client, headers), lab.signed_in(t.contributor) as (writer, writer_headers):
        captured, etag = created(create_report(lab, writer, writer_headers, t.case, t.version))
        rid = captured["id"]
        path = ASSESS_PATH.format(case=t.case, report_id=rid)
        before = output_state(lab, t.case)
        problem(assess(lab, writer, writer_headers, t.case, rid), 403, "FORBIDDEN")
        with lab.signed_in(viewer) as (reader, read_headers):
            problem(assess(lab, reader, read_headers, t.case, rid), 403, "FORBIDDEN")
        with lab.signed_in(outside) as (intruder, outside_headers):
            problem(assess(lab, intruder, outside_headers, t.case, rid), 404, *HIDDEN)
        other_case, _ = new_case(lab, client, headers)
        problem(assess(lab, client, headers, other_case, rid), 404, *HIDDEN)
        problem(assess(lab, client, headers, t.case, uuid4()), 404, *HIDDEN)
        for values in (
            {}, {"purpose": "demo"}, {"audience": "test"},
            *({"purpose": value, "audience": "test"} for value in (None, 1, [], "x" * 101, "x\x00")),
            *({"purpose": "test", "audience": value} for value in (None, 1, [], "x" * 101, "x\x00")),
            *({"purpose": "test", "audience": "test", extra: "forged"} for extra in (
                "status", "requested_by", "reason_codes", "basis_refs", "policy_version", "authority",
            )),
        ):
            problem(lab.request(client, "POST", path, headers=headers, json=values), 422, "VALIDATION_FAILED")
        problem(lab.request(client, "POST", path, headers={**headers, "Content-Type": "application/json"},
                            content=json.dumps({"purpose": "\ud800", "audience": "test"})), 422, "VALIDATION_FAILED")
        problem(assess(lab, client, {**headers, "Origin": "http://untrusted.invalid"}, t.case, rid), 403, "FORBIDDEN")
        problem(assess(lab, client, {**headers, "X-CSRF-Token": "wrong"}, t.case, rid), 403, "CSRF_INVALID")
        with lab.auth.client() as anonymous:
            problem(assess(lab, anonymous, headers, t.case, rid), 401, "AUTH_REQUIRED")
        assert output_state(lab, t.case) == before
        first = assess(lab, client, headers, t.case, rid)
        assert first.status_code == 201 and "ETag" not in first.headers
        receipt = first.json()
        assert set(receipt) == {"id", "report_id", "purpose", "audience", "status", "reason_codes", "policy_version",
                                "created_at"}
        assert receipt["status"] == "denied" and receipt["created_at"].endswith("Z") and receipt["report_id"] == rid
        assert receipt["reason_codes"] == ["EXTERNAL_DISCLOSURE_DISABLED", "EXPORT_NOT_AUTHORIZED",
                                           "PURPOSE_NOT_SUPPORTED", "AUDIENCE_NOT_AUTHORIZED"]
        with lab.auth.connect("backup") as db:
            basis = [str(row[0]) for row in db.execute(
                "SELECT id FROM public.usage_decisions WHERE release_id=ANY(%s::uuid[]) AND operation IN ('view','analyze') "
                "ORDER BY id", (captured["snapshot"]["release_ids"],),
            )]
            persisted = db.execute(
                "SELECT requested_by,basis_refs FROM public.disclosure_decisions WHERE id=%s", (receipt["id"],),
            ).fetchone()
        assert persisted == (t.owner_id, {"usage_decision_ids": basis, "authority_refs": []})
        assert len(basis) == 4
        state = output_state(lab, t.case)
        assert state[:2] == before[:2] and len(state[2]) == 1
        assert state[3][-1][:5] == (t.owner_id, "disclosure_assess", "success", first.headers["X-Request-ID"], {})
        empty = assess(lab, client, headers, t.case, rid, purpose="", audience="")
        assert empty.status_code == 201 and empty.json()["status"] == "denied"
        supported = assess(lab, client, headers, t.case, rid, purpose="engineering_demo", audience="internal_engineering")
        assert supported.status_code == 201
        assert supported.json()["reason_codes"] == ["EXTERNAL_DISCLOSURE_DISABLED", "EXPORT_NOT_AUTHORIZED"]
        assert len({receipt["id"], empty.json()["id"], supported.json()["id"]}) == 3
        # A reserved historical vocabulary value is fixture-only and confers no capability.
        with lab.auth.connect("migration") as db:
            db.execute("UPDATE public.disclosure_decisions SET status='allowed' WHERE id=%s", (receipt["id"],))
        assert ok(report(lab, client, t.case, rid)) == captured
        caps = ok(lab.request(client, "GET", "/capabilities"))
        assert caps["external_disclosure"] == "disabled"
        paths = set(client.app.openapi()["paths"])
        assert not any(word in path for path in paths for word in ("/exports", "/download", "/share", "/publish"))

        saved = output_state(lab, t.case)
        revoke(lab.evidence, "genome", "analyze")
        problem(assess(lab, client, headers, t.case, rid), 404, *HIDDEN)
        problem(report(lab, client, t.case, rid), 404, *HIDDEN)
        assert ok(reports(lab, client, t.case))["items"] == []
        assert output_state(lab, t.case) == saved
        rights(lab, "genome", "analyze", "allowed")
        restored = assess(lab, client, headers, t.case, rid)
        assert restored.status_code == 201 and restored.json()["status"] == "denied"
        with lab.auth.connect("backup") as db:
            refreshed, = db.execute(
                "SELECT basis_refs FROM public.disclosure_decisions WHERE id=%s", (restored.json()["id"],),
            ).fetchone()
        assert len(refreshed["usage_decision_ids"]) == 4
        assert len(set(basis) & set(refreshed["usage_decision_ids"])) == 3
        archived = lab.request(client, "PATCH", f"/cases/{t.case}",
                               headers={**headers, "If-Match": etag}, json={"status": "archived"})
        assert ok(archived)["status"] == "archived"
        problem(assess(lab, client, headers, t.case, rid), 409, "STATE_CONFLICT")
        problem(create_report(lab, client, headers, t.case, archived.headers["ETag"]), 409, "STATE_CONFLICT")
        assert ok(report(lab, client, t.case, rid)) == {**captured, "stale": True}
