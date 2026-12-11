"""Report authorization, exact history, staleness and bounded completeness."""
import json
from dataclasses import replace
from uuid import uuid4

import pytest
from sqlalchemy.orm import Session

from app.modules.evidence import corrections as correction_policy, fixtures, queries as evidence_queries
from app.modules.evidence.corrections import register_correction
from app.modules.evidence.registration import change_rights
from app.modules.output.codec import digest
from app.modules.output.schemas import REFERENCE_KEYS, REFERENCE_LIMIT, REPORT_SCAN_LIMIT, Snapshot
from test_disputes import dispute, disputes, trail
from test_evidence_reads import HIDDEN, occurrences, ok, problem, publish, revoke
from test_identity import IdentityLab
from test_research_cases import cases
from test_reviews import attach, body, created, new_case, note, observe_sql, reviewed_case, reviews

pytestmark = pytest.mark.integration


@pytest.fixture
def output(disputes):
    try:
        yield disputes
    finally:
        with disputes.auth.connect("migration") as db:
            reports = db.execute(
                "SELECT r.id FROM public.research_reports r JOIN public.research_cases c ON c.id=r.case_id "
                "JOIN public.users u ON u.id=c.owner_id WHERE u.username LIKE %s", (disputes.auth.prefix + "-%",),
            ).fetchall()
            ids = [row[0] for row in reports]
            db.execute("DELETE FROM public.disclosure_decisions WHERE report_id=ANY(%s)", (ids,))
            db.execute("DELETE FROM public.research_reports WHERE id=ANY(%s)", (ids,))


def create_report(lab, client, headers, case, etag, **kw):
    if etag is not None:
        headers = {**headers, "If-Match": etag}
    return lab.request(client, "POST", f"/cases/{case}/reports", headers=headers, **kw)


def report(lab, client, case, report_id):
    return lab.request(client, "GET", f"/cases/{case}/reports/{report_id}")


def reports(lab, client, case, **params):
    return lab.request(client, "GET", f"/cases/{case}/reports", params=params)


def assess(lab, client, headers, case, report_id, **fields):
    return lab.request(client, "POST", f"/cases/{case}/reports/{report_id}/disclosure-assessments",
                       headers=headers, json={"purpose": "research_distribution", "audience": "external", **fields})


def output_state(lab, case):
    with lab.auth.connect("backup") as db:
        return (
            db.execute("SELECT version,updated_at FROM public.research_cases WHERE id=%s", (case,)).fetchone(),
            db.execute("SELECT * FROM public.research_reports WHERE case_id=%s ORDER BY id", (case,)).fetchall(),
            db.execute("SELECT d.* FROM public.disclosure_decisions d JOIN public.research_reports r ON r.id=d.report_id "
                       "WHERE r.case_id=%s ORDER BY d.id", (case,)).fetchall(),
            db.execute("SELECT a.actor_id,a.action,a.outcome,a.request_id,a.metadata,a.resource_id "
                       "FROM public.audit_events a WHERE a.outcome='success' AND a.resource_id IN ("
                       "SELECT id::text FROM public.research_reports WHERE case_id=%s UNION ALL "
                       "SELECT d.id::text FROM public.disclosure_decisions d JOIN public.research_reports r ON r.id=d.report_id "
                       "WHERE r.case_id=%s) ORDER BY a.created_at,a.id", (case, case)).fetchall(),
        )


def correction(lab, old_id, new_id):
    with Session(lab.evidence.migration) as tx, tx.begin():
        return str(register_correction(tx, lab.evidence.actor, old_id, new_id, lab.evidence.request_id()))


def rights(lab, fixture, operation, status):
    with Session(lab.evidence.migration) as tx, tx.begin():
        change_rights(tx, fixture, lab.evidence.actor, operation, status, lab.evidence.request_id())


def test_report_transport_and_nonmutating_version(output, trail):
    lab, t = output, trail
    outsider, _ = lab.auth.create("output-foreign", role="admin")
    viewer, viewer_id = lab.auth.create("output-viewer")
    lab.member(t.case, viewer_id, t.owner_id, "viewer")
    initial = output_state(lab, t.case)
    with lab.signed_in(t.owner) as (client, headers), lab.signed_in(t.contributor) as (writer, writer_headers):
        request_headers = {**headers, "Content-Type": "application/json"}
        for body_data in (b"{}", b"null", b"[]", b'""'):
            problem(create_report(lab, client, request_headers, t.case, t.version, content=body_data),
                    422, "VALIDATION_FAILED")
        for body_data in (b" ", b"raw"):
            problem(create_report(lab, client, request_headers, t.case, t.version, content=body_data),
                    400, "INVALID_REQUEST")
        problem(create_report(lab, client, headers, t.case, t.version, content=b"raw"), 400, "INVALID_REQUEST")
        problem(create_report(lab, client, headers, t.case, None), 428, "PRECONDITION_REQUIRED")
        for bad in ('5', '*', 'W/"5"', '"0"', '"05"', '"5", "6"'):
            problem(create_report(lab, client, headers, t.case, bad), 422, "VALIDATION_FAILED")
        repeated = lab.request(client, "POST", f"/cases/{t.case}/reports",
                               headers=[*headers.items(), ("If-Match", t.version), ("If-Match", t.version)])
        problem(repeated, 422, "VALIDATION_FAILED")
        problem(create_report(lab, client, headers, t.case, '"1"'), 412, "VERSION_CONFLICT")
        problem(create_report(lab, client, {**headers, "Origin": "http://untrusted.invalid"}, t.case, t.version),
                403, "FORBIDDEN")
        problem(create_report(lab, client, {**headers, "X-CSRF-Token": "wrong"}, t.case, t.version), 403, "CSRF_INVALID")
        with lab.signed_in(viewer) as (reader, read_headers):
            problem(create_report(lab, reader, read_headers, t.case, t.version), 403, "FORBIDDEN")
        with lab.signed_in(outsider) as (other, other_headers):
            problem(create_report(lab, other, other_headers, t.case, t.version), 404, *HIDDEN)
        with lab.auth.client() as guest:
            problem(create_report(lab, guest, headers, t.case, t.version), 401, "AUTH_REQUIRED")
        assert output_state(lab, t.case) == initial
        request = create_report(lab, client, headers, t.case, t.version)
        first, etag = created(request)
        assert etag == t.version
        assert set(first) == {"id", "case_id", "case_version", "snapshot_sha256", "schema_version", "created_at",
                              "snapshot", "stale", "disclosure_status"}
        assert first["case_version"] == initial[0][0] and first["created_at"].endswith("Z") and not first["stale"]
        assert first["disclosure_status"] == "not_authorized"
        assert set(first["snapshot"]) == {*REFERENCE_KEYS, "limitations"}
        assert digest(Snapshot.model_validate_json(json.dumps(first["snapshot"]))) == first["snapshot_sha256"]
        second, second_etag = created(create_report(lab, writer, writer_headers, t.case, etag))
        assert second["id"] != first["id"] and second_etag == etag and second["snapshot"] == first["snapshot"]
        saved = output_state(lab, t.case)
        assert saved[0] == initial[0] and len(saved[1]) == len(saved[3]) == 2
        assert saved[3][0][:5] == (t.owner_id, "report_create", "success", request.headers["X-Request-ID"], {})
        assert {row[2] for row in saved[1]} == {t.owner_id, t.contributor_id}
        assert ok(report(lab, client, t.case, first["id"])) == first
        assert output_state(lab, t.case) == saved
        with lab.auth.connect("migration") as db:
            db.execute("UPDATE public.research_cases SET version=2147483647 WHERE id=%s", (t.case,))
        final, maximum = created(create_report(lab, client, headers, t.case, '"2147483647"'))
        assert final["case_version"] == 2147483647 and maximum == '"2147483647"'


def test_report_scope_private_identity_history_and_pagination(output, trail):
    lab, t = output, trail
    viewer, viewer_id = lab.auth.create("output-reader")
    lab.member(t.case, viewer_id, t.owner_id, "viewer")
    published = publish(lab.evidence, "crosswalk")
    ast_source = occurrences(lab.evidence, t.releases["ast"])[2][0]
    identity = IdentityLab(lab.auth, lab.evidence)
    with lab.signed_in(t.owner) as (client, headers), lab.signed_in(t.contributor) as (writer, writer_headers), \
            lab.signed_in(viewer) as (reader, _):
        discovered = identity.create(client, headers, ast_source, [published["crosswalk"]])
        assert discovered.status_code == 201 and discovered.json()["links"]
        candidate = discovered.json()["links"][0]["basis"]["supporting_record_ids"][0]
        attachment, version = attach(lab, client, headers, t.case, t.version, ast_source)
        other_attachment, version = attach(lab, client, headers, t.case, version, candidate)
        revised, version = created(note(lab, client, headers, t.case, version, body(
            note_type="comparability", supersedes_id=t.original["id"], case_evidence_ids=[t.ast],
            body="Synthetic review private body",
        )))
        dissent, version = created(dispute(lab, writer, writer_headers, t.case, version, t.note_ids,
                                           "Synthetic dispute private reason"))
        first, _ = created(create_report(lab, writer, writer_headers, t.case, version))
        with observe_sql(client) as statements:
            private, _ = created(create_report(lab, client, headers, t.case, version))
        assert not any("public.review_notes.body" in sql or "public.disputes.reason" in sql
                       or "public.source_records.raw_fields" in sql or "public.predictions" in sql for sql in statements)
        last, _ = created(create_report(lab, writer, writer_headers, t.case, version))
        snapshot = private["snapshot"]
        assert set(snapshot["attachment_ids"]) == {t.ast, t.genome, attachment, other_attachment}
        assert set(snapshot["release_ids"]) == set(map(str, (*t.releases.values(), *published.values())))
        assert set(snapshot["note_ids"]) == {t.original["id"], t.dissent["id"], revised["id"]}
        assert snapshot["dispute_ids"] == [dissent["id"]]
        assert snapshot["identity_link_ids"] == sorted(
            link["id"] for link in discovered.json()["links"]
            if link["basis"]["supporting_record_ids"] == [candidate]
        )
        assert snapshot["identity_link_ids"] and first["snapshot"]["identity_link_ids"] == []
        assert "private body" not in str(snapshot) and "private reason" not in str(snapshot)
        assert ok(report(lab, reader, t.case, first["id"])) == first
        problem(report(lab, reader, t.case, private["id"]), 404, *HIDDEN)
        with observe_sql(reader) as sql:
            assert ok(reports(lab, reader, t.case, limit=1))["items"] == [last]
            assert ok(reports(lab, reader, t.case, limit=1, offset=1)) == {
                "items": [first], "limit": 1, "offset": 1, "has_more": False,
            }
        assert any("public.research_reports.snapshot #- " in query for query in sql)
        assert any("LIMIT" in query and "public.research_reports.id IN" in query for query in sql)
        for query in ("limit=0", "limit=101", "limit=1&limit=2", "offset=1000001", "extra=x"):
            problem(lab.request(reader, "GET", f"/cases/{t.case}/reports?{query}"), 422, "VALIDATION_FAILED")
        foreign_case, _ = new_case(lab, writer, writer_headers)
        problem(report(lab, writer, foreign_case, first["id"]), 404, *HIDDEN)
        before = output_state(lab, t.case)
        revoke(lab.evidence, "genome", "analyze")
        blocked = report(lab, client, t.case, private["id"])
        problem(blocked, 404, *HIDDEN)
        assert private["id"] not in blocked.text and private["snapshot_sha256"] not in blocked.text
        assert ok(reports(lab, client, t.case))["items"] == []
        assert output_state(lab, t.case) == before
        reduced, _ = created(create_report(lab, client, headers, t.case, version))
        assert t.genome not in reduced["snapshot"]["attachment_ids"]
        assert reduced["snapshot"]["note_ids"] == [t.dissent["id"]]
        assert reduced["snapshot"]["dispute_ids"] == []
        rights(lab, "genome", "analyze", "allowed")
        with lab.auth.connect("migration") as db:
            db.execute("UPDATE public.case_evidence SET removed_at=now(),removed_by=added_by WHERE id=%s", (t.genome,))
        assert ok(report(lab, client, t.case, private["id"])) == private
        preserved, _ = created(create_report(lab, client, headers, t.case, version))
        assert t.genome in preserved["snapshot"]["attachment_ids"]
        collaborator_link = identity.create(writer, writer_headers, ast_source, [published["crosswalk"]])
        assert collaborator_link.status_code == 201
        collaborator_draft, _ = created(create_report(lab, writer, writer_headers, t.case, version))
        assert collaborator_draft["snapshot"]["identity_link_ids"]
        problem(assess(lab, client, headers, t.case, collaborator_draft["id"]), 404, *HIDDEN)


def test_report_correction_staleness_scope_and_drift(output, trail):
    lab, t = output, trail
    original_sources = occurrences(lab.evidence, t.releases["ast"])
    linked_old, candidate, unrelated_old, unrelated_new = (row[0] for row in original_sources[:4])
    with lab.signed_in(t.owner) as (client, headers):
        first, _ = created(create_report(lab, client, headers, t.case, t.version))
        assert str(linked_old) in first["snapshot"]["source_record_ids"]
        correction(lab, unrelated_old, unrelated_new)
        assert ok(report(lab, client, t.case, first["id"])) == first
        relevant = correction(lab, linked_old, candidate)
        old = ok(report(lab, client, t.case, first["id"]))
        assert old == {**first, "stale": True}
        newer, _ = created(create_report(lab, client, headers, t.case, t.version))
        assert newer["snapshot"]["correction_ids"] == [relevant]
        assert str(candidate) in newer["snapshot"]["source_record_ids"]
        assert ok(report(lab, client, t.case, newer["id"])) == newer
        correction(lab, candidate, unrelated_new)
        assert ok(report(lab, client, t.case, newer["id"])) == newer
        assert occurrences(lab.evidence, t.releases["ast"]) == original_sources
        updated = lab.request(client, "PATCH", f"/cases/{t.case}",
                              headers={**headers, "If-Match": t.version}, json={"title": "Changed synthetic title"})
        assert ok(updated)["version"] == newer["case_version"] + 1
        assert ok(report(lab, client, t.case, newer["id"])) == {**newer, "stale": True}


def test_each_case_revision_makes_prior_report_stale(output, trail):
    lab, t = output, trail
    additional = occurrences(lab.evidence, t.releases["ast"])[1][0]
    with lab.signed_in(t.owner) as (client, headers):
        etag = t.version
        for mutation in (
            lambda version: attach(lab, client, headers, t.case, version, additional)[1],
            lambda version: created(note(lab, client, headers, t.case, version, body()))[1],
            lambda version: created(note(lab, client, headers, t.case, version, body(
                note_type="comparability", supersedes_id=t.original["id"], case_evidence_ids=[t.ast],
            )))[1],
            lambda version: created(dispute(lab, client, headers, t.case, version, t.note_ids))[1],
        ):
            saved, _ = created(create_report(lab, client, headers, t.case, etag))
            assert not saved["stale"]
            etag = mutation(etag)
            assert ok(report(lab, client, t.case, saved["id"])) == {**saved, "stale": True}


def test_report_complete_manifest_and_page_safety_budgets(output):
    lab = output
    owner, actor = lab.auth.create("output-budget")
    with lab.signed_in(owner) as (client, headers):
        case, version = new_case(lab, client, headers)
        with lab.auth.connect("migration") as db:
            db.execute("INSERT INTO public.review_notes (id,case_id,author_id,note_type,body) "
                       "SELECT gen_random_uuid(),%s,%s,'comment','Synthetic cap note' FROM generate_series(1,%s)",
                       (case, actor, REFERENCE_LIMIT - 1))
        below, _ = created(create_report(lab, client, headers, case, version))
        assert len(below["snapshot"]["note_ids"]) == REFERENCE_LIMIT - 1
        _, latest = created(note(lab, client, headers, case, version, body()))
        exact, _ = created(create_report(lab, client, headers, case, latest))
        assert len(exact["snapshot"]["note_ids"]) == REFERENCE_LIMIT
        _, over = created(note(lab, client, headers, case, latest, body()))
        problem(create_report(lab, client, headers, case, over), 422, "SCOPE_TOO_BROAD")
        assert len(output_state(lab, case)[1]) == 2
        with lab.auth.connect("migration") as db:
            db.execute(
                "INSERT INTO public.research_reports (id,case_id,created_by,case_version,snapshot,snapshot_sha256,schema_version) "
                "SELECT gen_random_uuid(),case_id,created_by,case_version,snapshot,snapshot_sha256,schema_version "
                "FROM public.research_reports CROSS JOIN generate_series(1,%s) WHERE id=%s",
                (REPORT_SCAN_LIMIT - 1, exact["id"]),
            )
        problem(reports(lab, client, case, limit=1), 422, "SCOPE_TOO_BROAD")
        assert ok(report(lab, client, case, exact["id"]))["snapshot"] == exact["snapshot"]


def test_restricted_correction_counterpart_does_not_change_staleness(output, trail, monkeypatch):
    lab, t = output, trail
    pinned = fixtures.catalog()
    original = fixtures.approved_fixture("ast")
    alternate = replace(original, key="synthetic-ast-alternate", snapshot="wp10-synthetic-alternate")
    for module in (fixtures, evidence_queries, correction_policy):
        monkeypatch.setattr(module, "catalog", lambda: (*pinned, alternate))
    release = publish(lab.evidence, alternate.key)[alternate.key]
    source = occurrences(lab.evidence, t.releases["ast"])[0][0]
    counterpart = occurrences(lab.evidence, release)[0][0]
    with lab.signed_in(t.owner) as (client, headers):
        saved, _ = created(create_report(lab, client, headers, t.case, t.version))
        edge = correction(lab, source, counterpart)
        revoke(lab.evidence, alternate.key, "analyze")
        assert ok(report(lab, client, t.case, saved["id"])) == saved
        assert edge not in str(ok(reports(lab, client, t.case)))
        rights(lab, alternate.key, "analyze", "allowed")
        assert ok(report(lab, client, t.case, saved["id"])) == {**saved, "stale": True}
        next_report, _ = created(create_report(lab, client, headers, t.case, t.version))
        assert next_report["snapshot"]["correction_ids"] == [edge]
        assert str(counterpart) in next_report["snapshot"]["source_record_ids"]
        assert str(release) in next_report["snapshot"]["release_ids"]


@pytest.mark.parametrize("damage", ["expired", "unknown", "multihead", "unverified"])
def test_report_conservatively_rechecks_current_publication_rights(output, trail, damage):
    lab, t = output, trail
    with lab.signed_in(t.owner) as (client, headers):
        saved, _ = created(create_report(lab, client, headers, t.case, t.version))
        before = output_state(lab, t.case)
        release = t.releases["genome"]
        with lab.auth.connect("migration") as db:
            if damage == "multihead":
                db.execute("INSERT INTO public.usage_decisions "
                           "(id,release_id,purpose,operation,audience,status,recorded_by) "
                           "SELECT %s,release_id,purpose,operation,audience,'denied',recorded_by "
                           "FROM public.usage_decisions WHERE release_id=%s AND operation='analyze'", (uuid4(), release))
            else:
                change = {"expired": "expires_at=clock_timestamp()-interval '1 hour'", "unknown": "status='unknown'",
                          "unverified": "authority_label='Unverified synthetic assertion'"}[damage]
                db.execute(f"UPDATE public.usage_decisions SET {change} WHERE release_id=%s AND operation='analyze'",
                           (release,))
        problem(report(lab, client, t.case, saved["id"]), 404, *HIDDEN)
        assert ok(reports(lab, client, t.case))["items"] == []
        problem(assess(lab, client, headers, t.case, saved["id"]), 404, *HIDDEN)
        assert output_state(lab, t.case) == before
