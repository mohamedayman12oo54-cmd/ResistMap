"""Critical synthetic research journey from offline replay to denied assessment."""
import json

from psycopg import sql
import pytest

from app.modules.output.codec import digest
from app.modules.output.schemas import Snapshot
from test_disputes import dispute, disputes, list_disputes
from test_evidence_reads import HIDDEN, occurrences, ok, problem, publish, revoke
from test_identity import IdentityLab
from test_overview import fixture_totals, overview
from test_reports import assess, correction, create_report, output, output_state, report, reports, rights
from test_research_cases import cases, reject_insert
from test_reviews import attach, body, comparison, created, new_case, note, notes, reviews

pytestmark = pytest.mark.integration


def test_critical_research_journey(output):
    lab = output
    owner, _ = lab.auth.create("journey-owner")
    collaborator, collaborator_id = lab.auth.create("journey-collaborator")
    identity = IdentityLab(lab.auth, lab.evidence)
    with lab.signed_in(owner) as (client, headers), lab.signed_in(collaborator) as (writer, writer_headers):
        profile = ok(lab.request(client, "GET", "/capabilities"))
        assert profile["data_mode"] == "synthetic_only" and profile["genomic"] == "unavailable"
        assert profile["ml"] == "disabled" and profile["external_disclosure"] == "disabled"
        assert profile["surveillance"] == "out_of_scope"
        published = publish(lab.evidence, "genome", "ast", "crosswalk")
        prior = occurrences(lab.evidence, published["ast"])
        replay = lab.evidence.run("ast")
        assert replay.replay and replay.row_count == len(prior)
        assert prior == occurrences(lab.evidence, published["ast"])
        purpose = {"purpose": "engineering_demo"}
        assert ok(lab.request(client, "GET", "/sources", params=purpose))["items"]
        assert {row["id"] for row in ok(lab.request(client, "GET", "/releases", params=purpose))["items"]} == (
            set(map(str, published.values()))
        )
        ast = prior[2][0]
        genome = occurrences(lab.evidence, published["genome"])[0][0]
        detail = ok(lab.request(client, "GET", f"/records/{ast}", params=purpose))
        dashboard = ok(overview(lab, client, published["ast"]))
        source_rows, _, flagged_rows, flag_occurrences, _ = fixture_totals(lab.evidence, published["ast"])
        assert dashboard["source_row_count"] == dashboard["ast_row_count"] == source_rows == 12
        assert dashboard["flagged_source_row_count"] == flagged_rows < flag_occurrences == 30
        case, etag = new_case(lab, client, headers)
        member_path = f"/cases/{case}/members/{collaborator_id}"
        assigned = lab.request(client, "PUT", member_path, headers={**headers, "If-Match": etag},
                               json={"access_level": "contributor"})
        assert ok(assigned)["access_level"] == "contributor"
        etag = assigned.headers["ETag"]
        ast_attachment, etag = attach(lab, client, headers, case, etag, ast)
        genome_attachment, etag = attach(lab, client, headers, case, etag, genome)
        eligibility = ok(lab.request(client, "GET", f"/cases/{case}/eligibility"))
        assert eligibility["status"] == "eligible_for_demo" and eligibility["scientific_approval"] == "not_established"
        same = identity.create(client, headers, ast, [published["crosswalk"]])
        collision = identity.create(client, headers, genome, [published["genome"]])
        assert same.status_code == collision.status_code == 201
        assert same.json()["outcome"] == "candidates_found" and collision.json()["outcome"] == "ambiguous"
        suggested, = same.json()["links"]
        assert suggested["status"] == "suggested"
        crosswalk, etag = attach(lab, client, headers, case, etag, suggested["basis"]["supporting_record_ids"][0])
        observed = ok(comparison(lab, client, case, ast_attachment, genome_attachment, crosswalk))
        assert observed["comparability"] == "not_determined" and observed["prediction_status"] == "disabled"
        assert observed["predictions"] == [] and observed["ast"]
        original, etag = created(note(lab, client, headers, case, etag, body(
            note_type="comparability", comparability="comparable_claim", case_evidence_ids=[genome_attachment],
        )))
        revision, etag = created(note(lab, client, headers, case, etag, body(
            note_type="comparability", supersedes_id=original["id"], case_evidence_ids=[ast_attachment],
        )))
        dissent, etag = created(note(lab, writer, writer_headers, case, etag, body(
            note_type="comparability", comparability="not_comparable_claim", case_evidence_ids=[ast_attachment],
        )))
        disagreement, etag = created(dispute(lab, writer, writer_headers, case, etag, [dissent["id"], original["id"]]))
        before = output_state(lab, case)
        with reject_insert(lab, "audit_events", sql.SQL("NEW.action='report_create' AND NEW.outcome='success'")):
            problem(create_report(lab, client, headers, case, etag), 500, "INTERNAL_ERROR")
        assert output_state(lab, case) == before
        draft, unchanged = created(create_report(lab, client, headers, case, etag))
        assert unchanged == etag and not draft["stale"]
        snap = draft["snapshot"]
        assert set(snap["attachment_ids"]) == {ast_attachment, genome_attachment, crosswalk}
        assert set(snap["note_ids"]) == {original["id"], revision["id"], dissent["id"]}
        assert snap["dispute_ids"] == [disagreement["id"]] and snap["identity_link_ids"] == [suggested["id"]]
        assert digest(Snapshot.model_validate_json(json.dumps(snap))) == draft["snapshot_sha256"]
        assert ok(report(lab, client, case, draft["id"])) == draft
        problem(report(lab, writer, case, draft["id"]), 404, *HIDDEN)
        denial = assess(lab, client, headers, case, draft["id"])
        assert denial.status_code == 201 and denial.json()["status"] == "denied"
        assert output_state(lab, case)[0] == before[0]
        assert not any("prediction" in key or "export" in key for key in snap)
        assert not any("/download" in path or "/export" in path for path in client.app.openapi()["paths"])
        saved = output_state(lab, case)
        revoke(lab.evidence, "genome", "analyze")
        problem(report(lab, client, case, draft["id"]), 404, *HIDDEN)
        problem(assess(lab, client, headers, case, draft["id"]), 404, *HIDDEN)
        assert ok(reports(lab, client, case))["items"] == []
        assert output_state(lab, case) == saved
        rights(lab, "genome", "analyze", "allowed")
        assert ok(report(lab, client, case, draft["id"])) == draft
        assert ok(notes(lab, client, case))["items"] == [original, revision, dissent]
        assert ok(list_disputes(lab, client, case))["items"] == [disagreement]
        correction(lab, ast, prior[3][0])
        assert ok(report(lab, client, case, draft["id"])) == {**draft, "stale": True}
        assert ok(lab.request(client, "GET", f"/records/{ast}", params=purpose))["record"] == detail["record"]
        removed = lab.request(client, "DELETE", f"/cases/{case}/evidence/{ast_attachment}",
                              headers={**headers, "If-Match": etag})
        assert removed.status_code == 204 and removed.content == b""
        restored, etag = attach(lab, client, headers, case, removed.headers["ETag"], ast)
        assert restored != ast_attachment
        revoked = lab.request(client, "DELETE", member_path, headers={**headers, "If-Match": etag})
        assert revoked.status_code == 204
        etag = revoked.headers["ETag"]
        assert ok(lab.request(client, "GET", f"/cases/{case}/members"))["items"][0]["revoked_at"]
        problem(notes(lab, writer, case), 404, *HIDDEN)
        assert ok(notes(lab, client, case))["items"] == [original, revision, dissent]
        assert ok(list_disputes(lab, client, case))["items"] == [disagreement]
        archived = lab.request(client, "PATCH", f"/cases/{case}",
                               headers={**headers, "If-Match": etag}, json={"status": "archived"})
        assert ok(archived)["status"] == "archived"
        problem(create_report(lab, client, headers, case, archived.headers["ETag"]), 409, "STATE_CONFLICT")
        problem(assess(lab, client, headers, case, draft["id"]), 409, "STATE_CONFLICT")
        assert ok(report(lab, client, case, draft["id"])) == {**draft, "stale": True}
        assert output_state(lab, case)[1:3] == saved[1:3]
        with lab.signed_in(lab.evidence.actor) as (admin, _):
            page = ok(lab.request(admin, "GET", "/audit-events", params={"limit": 100}))
            by_request = {event["request_id"]: event for event in page["items"]}
            for response, action in ((assigned, "member_add"), (removed, "case_detach"),
                                     (revoked, "member_revoke"), (denial, "disclosure_assess"),
                                     (archived, "case_update")):
                event = by_request[response.headers["X-Request-ID"]]
                assert event["action"] == action and event["outcome"] == "success"
                assert event["resource_id"] is None and "metadata" not in event
        assert output_state(lab, case)[1:3] == saved[1:3]
        print("Critical research journey: exact replay, dashboard, identity, note revision, dissent, dispute, report, denied assessment, revocation, restore, correction, archive, rollback")
