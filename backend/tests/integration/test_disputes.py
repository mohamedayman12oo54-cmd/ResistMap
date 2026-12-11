"""Exercise scoped dispute history against PostgreSQL and the actual HTTP application."""
from dataclasses import dataclass
import json
from uuid import uuid4

import pytest
from sqlalchemy.orm import Session

from app.modules.evidence.registration import change_rights
from test_evidence_reads import HIDDEN, occurrences, ok, problem, revoke
from test_research_cases import cases
from test_reviews import (
    body, comparison, created, new_case, note, notes, observe_sql, reviewed_case, reviews,
)

pytestmark = pytest.mark.integration


@pytest.fixture
def disputes(reviews):
    try:
        yield reviews
    finally:
        with reviews.auth.connect("migration") as db:
            owned = [
                row[0] for row in db.execute(
                    "SELECT c.id FROM public.research_cases c JOIN public.users u ON u.id=c.owner_id "
                    "WHERE u.username LIKE %s", (reviews.auth.prefix + "-%",),
                )
            ]
            db.execute("DELETE FROM public.dispute_notes WHERE case_id=ANY(%s)", (owned,))
            db.execute("DELETE FROM public.disputes WHERE case_id=ANY(%s)", (owned,))


@dataclass
class Trail:
    owner: str
    owner_id: object
    releases: dict
    case: str
    version: str
    ast: str
    genome: str
    original: dict
    dissent: dict
    contributor: str
    contributor_id: object

    @property
    def note_ids(self):
        return [self.original["id"], self.dissent["id"]]


@pytest.fixture
def trail(disputes, reviewed_case):
    owner, owner_id, releases, case, version, ast, genome = reviewed_case
    contributor, contributor_id = disputes.auth.create("dispute-contributor")
    disputes.member(case, contributor_id, owner_id, "contributor")
    with disputes.signed_in(owner) as (client, headers), disputes.signed_in(contributor) as (writer, writer_headers):
        original, version = created(note(disputes, client, headers, case, version, body(
            note_type="comparability", comparability="comparable_claim", case_evidence_ids=[genome],
        )))
        dissent, version = created(note(disputes, writer, writer_headers, case, version, body(
            note_type="comparability", comparability="not_comparable_claim", case_evidence_ids=[ast],
        )))
    return Trail(owner, owner_id, releases, case, version, ast, genome, original, dissent, contributor, contributor_id)


def dispute(lab, client, headers, case, etag, ids, reason="Synthetic attributed disagreement"):
    if etag is not None:
        headers = {**headers, "If-Match": etag}
    return lab.request(client, "POST", f"/cases/{case}/disputes", headers=headers,
                       json={"reason": reason, "note_ids": ids})


def list_disputes(lab, client, case, **params):
    return lab.request(client, "GET", f"/cases/{case}/disputes", params=params)


def dispute_state(lab, case):
    with lab.auth.connect("backup") as db:
        return (
            db.execute("SELECT version,updated_at FROM public.research_cases WHERE id=%s", (case,)).fetchone(),
            db.execute("SELECT * FROM public.disputes WHERE case_id=%s ORDER BY id", (case,)).fetchall(),
            db.execute("SELECT * FROM public.dispute_notes WHERE case_id=%s ORDER BY dispute_id,note_id", (case,)).fetchall(),
            db.execute(
                "SELECT a.actor_id,a.resource_type,a.outcome,a.resource_id,a.metadata,a.request_id "
                "FROM public.audit_events a JOIN public.disputes d ON d.id::text=a.resource_id "
                "WHERE d.case_id=%s AND a.action='dispute_create' ORDER BY a.created_at,a.id", (case,),
            ).fetchall(),
        )


def test_dispute_contract_attribution_reconciliation_and_terminal_archive(disputes, trail):
    lab, t = disputes, trail
    viewer, viewer_id = lab.auth.create("dispute-viewer")
    foreign, _ = lab.auth.create("dispute-foreign")
    admin, _ = lab.auth.create("dispute-admin", role="admin")
    lab.member(t.case, viewer_id, t.owner_id, "viewer")
    with lab.signed_in(t.owner) as (client, headers), lab.signed_in(t.contributor) as (writer, writer_headers):
        case = t.case
        assert ok(list_disputes(lab, client, case)) == {"items": [], "offset": 0, "limit": 50, "has_more": False}
        for query in ("limit=0", "limit=101", "limit=1&limit=2", "offset=-1", "offset=1000001", "offset=1.1", "other=x"):
            problem(lab.request(client, "GET", f"/cases/{case}/disputes?{query}"), 422, "VALIDATION_FAILED")
        for identity in (foreign, admin):
            with lab.signed_in(identity) as (outside, external_headers):
                problem(list_disputes(lab, outside, case), 404, *HIDDEN)
                problem(dispute(lab, outside, external_headers, case, t.version, t.note_ids), 404, *HIDDEN)
        with lab.signed_in(viewer) as (reader, reader_headers):
            problem(dispute(lab, reader, reader_headers, case, t.version, t.note_ids), 403, "FORBIDDEN")
            assert ok(list_disputes(lab, reader, case))["items"] == []
            with lab.auth.connect("migration") as db:
                db.execute("UPDATE public.case_members SET revoked_at=now() WHERE case_id=%s AND user_id=%s",
                           (case, viewer_id))
            problem(list_disputes(lab, reader, case), 404, *HIDDEN)
        with lab.auth.client() as anonymous:
            problem(list_disputes(lab, anonymous, case), 401, "AUTH_REQUIRED")
            problem(dispute(lab, anonymous, headers, case, t.version, t.note_ids), 401, "AUTH_REQUIRED")
        assert dispute_state(lab, case)[1:] == ([], [], [])
        problem(dispute(lab, client, headers, case, None, t.note_ids), 428, "PRECONDITION_REQUIRED")
        for invalid in ("1", "*", 'W/"5"', '"0"', '"05"', '"5","6"'):
            problem(dispute(lab, client, headers, case, invalid, t.note_ids), 422, "VALIDATION_FAILED")
        valid = {"reason": "Synthetic", "note_ids": t.note_ids}
        path = f"/cases/{case}/disputes"
        protected = {**headers, "If-Match": t.version}
        for payload in (
            {"note_ids": t.note_ids}, {"reason": "x"},
            *({**valid, "reason": value} for value in ("", None, 1, [], "x" * 4001, "bad\x00text")),
            *({**valid, "note_ids": value} for value in (
                None, [], t.note_ids[:1], [t.note_ids[0], t.note_ids[0].upper()], [None, t.note_ids[0]],
                ["not-a-uuid", t.note_ids[0]], [str(uuid4()) for _ in range(101)],
            )),
            *({**valid, field: "forged"} for field in (
                "opened_by", "status", "case_id", "id", "opened_at", "winner", "resolution", "scientific_approval",
            )),
        ):
            problem(lab.request(client, "POST", path, headers=protected, json=payload), 422, "VALIDATION_FAILED")
        problem(lab.request(client, "POST", path, headers={**protected, "Content-Type": "application/json"},
                            content=json.dumps({**valid, "reason": "\ud800"})), 422, "VALIDATION_FAILED")
        problem(dispute(lab, client, {**headers, "Origin": "http://untrusted.invalid"}, case, t.version, t.note_ids),
                403, "FORBIDDEN")
        problem(dispute(lab, client, {**headers, "X-CSRF-Token": "wrong"}, case, t.version, t.note_ids),
                403, "CSRF_INVALID")
        foreign_case, foreign_version = new_case(lab, writer, writer_headers)
        foreign_note, _ = created(note(lab, writer, writer_headers, foreign_case, foreign_version, body()))
        with observe_sql(client) as sql:
            for missing in (foreign_note["id"], str(uuid4())):
                problem(dispute(lab, client, headers, case, t.version, [t.note_ids[0], missing]), 404, *HIDDEN)
        assert not any("public.review_notes.body" in statement for statement in sql)
        before = dispute_state(lab, case)
        receipt = dispute(lab, client, headers, case, t.version, t.note_ids[::-1], "é")
        correlation = receipt.headers["X-Request-ID"]
        assert receipt.status_code == 201
        del receipt
        response = lab.request(client, "GET", f"/cases/{case}")
        assert ok(response)["version"] == before[0][0] + 1
        fresh = response.headers["ETag"]
        saved, = ok(list_disputes(lab, writer, case))["items"]
        assert set(saved) == {"id", "case_id", "opened_by", "status", "reason", "note_ids", "opened_at"}
        assert saved["note_ids"] == sorted(t.note_ids) and saved["reason"] == "é"
        assert saved["opened_by"] == str(t.owner_id) and saved["status"] == "open" and saved["opened_at"].endswith("Z")
        assert dispute_state(lab, case)[3] == [
            (t.owner_id, "dispute", "success", saved["id"], {}, correlation),
        ]
        problem(dispute(lab, client, headers, case, t.version, t.note_ids), 412, "VERSION_CONFLICT")
        extra, advanced = created(dispute(lab, writer, writer_headers, case, fresh, t.note_ids, "é" * 4000))
        assert extra["opened_by"] == str(t.contributor_id) and extra["reason"] == "é" * 4000
        assert int(advanced.strip('"')) == int(fresh.strip('"')) + 1
        with lab.auth.connect("migration") as db:
            db.execute("UPDATE public.research_cases SET version=2147483647 WHERE id=%s", (case,))
        problem(dispute(lab, client, headers, case, '"2147483647"', t.note_ids), 409, "STATE_CONFLICT")
        with lab.auth.connect("migration") as db:
            db.execute("UPDATE public.research_cases SET version=%s WHERE id=%s", (int(advanced.strip('"')), case))
        response = lab.request(client, "PATCH", f"/cases/{case}", headers={**headers, "If-Match": advanced},
                               json={"status": "archived"})
        assert ok(response)["status"] == "archived"
        problem(dispute(lab, writer, writer_headers, case, response.headers["ETag"], t.note_ids),
                409, "STATE_CONFLICT")
        assert ok(list_disputes(lab, client, case))["items"] == [saved, extra]


def test_historical_dispute_visibility_and_pagination(disputes, trail):
    lab, t = disputes, trail
    case = t.case
    viewer, viewer_id = lab.auth.create("historical-viewer")
    lab.member(case, viewer_id, t.owner_id, "viewer")
    source = {key: occurrences(lab.evidence, release) for key, release in t.releases.items()}
    with lab.signed_in(t.owner) as (client, headers), lab.signed_in(viewer) as (reader, _):
        revision, version = created(note(lab, client, headers, case, t.version, body(
            note_type="comparability", supersedes_id=t.original["id"], case_evidence_ids=[t.ast],
        )))
        comments = []
        for index in range(2):
            item, version = created(note(lab, client, headers, case, version, body(body=f"Comment {index}")))
            comments.append(item)
        comment_ids = [item["id"] for item in comments]
        first, version = created(dispute(lab, client, headers, case, version, comment_ids))
        hidden, version = created(dispute(lab, client, headers, case, version, [revision["id"], t.dissent["id"]]))
        last, version = created(dispute(lab, client, headers, case, version, comment_ids))
        historical, version = created(dispute(lab, client, headers, case, version, t.note_ids))
        revised_again, version = created(note(lab, client, headers, case, version, body(
            note_type="comparability", supersedes_id=revision["id"], case_evidence_ids=[t.ast],
        )))
        assert [t.original, t.dissent, revision, *comments, revised_again] == ok(notes(lab, reader, case))["items"]
        assert ok(list_disputes(lab, reader, case))["items"] == [first, hidden, last, historical]
        assert historical["note_ids"] == sorted(t.note_ids)
        assert ok(comparison(lab, reader, case, t.ast, t.genome))["comparability"] == "not_determined"
        before = dispute_state(lab, case)
        revoke(lab.evidence, "genome", "analyze")
        with observe_sql(client) as observed:
            first_page = ok(list_disputes(lab, client, case, limit=1))
            second_page = ok(list_disputes(lab, client, case, limit=1, offset=1))
        assert first_page == {"items": [first], "offset": 0, "limit": 1, "has_more": True}
        assert second_page == {"items": [last], "offset": 1, "limit": 1, "has_more": False}
        page_sql = [statement for statement in observed if "SELECT public.disputes.id, public.disputes.case_id" in statement]
        assert len(page_sql) == 2
        for statement in page_sql:
            assert "WITH RECURSIVE hidden_review_notes" in statement and "NOT (EXISTS" in statement and "LIMIT" in statement
        assert not any("public.review_notes.body" in statement or any(
            table in statement for table in ("public.predictions", "public.genomic_findings", "public.model_versions")
        ) for statement in observed)
        for ids in ([revision["id"], t.dissent["id"]], t.note_ids):
            with observe_sql(client) as guarded:
                rejected = dispute(lab, client, headers, case, version, ids)
                problem(rejected, 404, *HIDDEN)
            assert not any("public.review_notes.body" in statement or "rm_append_dispute" in statement for statement in guarded)
            assert all(token not in rejected.text for token in ids)
        assert dispute_state(lab, case) == before
        with Session(lab.evidence.migration) as tx, tx.begin():
            change_rights(tx, "genome", lab.evidence.actor, "analyze", "allowed", lab.evidence.request_id())
        with lab.auth.connect("migration") as db:
            db.execute("UPDATE public.case_evidence SET removed_at=now(),removed_by=added_by WHERE id=%s", (t.genome,))
        assert ok(list_disputes(lab, reader, case))["items"] == [first, hidden, last, historical]
        assert dispute_state(lab, case) == before
        assert {key: occurrences(lab.evidence, release) for key, release in t.releases.items()} == source


def test_dispute_hundred_exact_versions(disputes):
    lab = disputes
    owner, actor = lab.auth.create("hundred-versions")
    with lab.signed_in(owner) as (client, headers):
        case, version = new_case(lab, client, headers)
        with lab.auth.connect("migration") as db:
            rows = db.execute(
                "INSERT INTO public.review_notes (id,case_id,author_id,note_type,body) "
                "SELECT gen_random_uuid(),%s,%s,'comment','Synthetic note' FROM generate_series(1,101) RETURNING id",
                (case, actor),
            ).fetchall()
        ids = [str(row[0]) for row in rows]
        problem(dispute(lab, client, headers, case, version, ids), 422, "VALIDATION_FAILED")
        with observe_sql(client) as observed:
            saved, updated = created(dispute(lab, client, headers, case, version, ids[:100][::-1]))
        assert updated == '"2"' and saved["note_ids"] == sorted(ids[:100])
        assert not any("rm_lock_evidence_release" in sql or "public.review_notes.body" in sql for sql in observed)
        assert ok(list_disputes(lab, client, case))["items"] == [saved]


@pytest.mark.parametrize("mode", ["expired", "unknown", "ambiguous", "authority", "fixture"])
def test_dispute_denies_unverified_publication_rights(disputes, trail, mode):
    lab, t = disputes, trail
    with lab.signed_in(t.owner) as (client, headers):
        saved, etag = created(dispute(lab, client, headers, t.case, t.version, t.note_ids))
        before = dispute_state(lab, t.case)
        with lab.auth.connect("migration") as db:
            release = t.releases["genome"]
            if mode == "ambiguous":
                db.execute(
                    "INSERT INTO public.usage_decisions "
                    "(id,release_id,purpose,operation,audience,status,recorded_by) "
                    "SELECT %s,release_id,purpose,operation,audience,'denied',recorded_by "
                    "FROM public.usage_decisions WHERE release_id=%s AND operation='analyze'",
                    (uuid4(), release),
                )
            elif mode == "fixture":
                db.execute("UPDATE public.dataset_releases SET file_sha256=repeat('f',64) WHERE id=%s", (release,))
            else:
                change = {
                    "expired": "expires_at=clock_timestamp()-interval '1 hour'",
                    "unknown": "status='unknown'",
                    "authority": "authority_label='Unverified fixture assertion'",
                }[mode]
                db.execute(
                    f"UPDATE public.usage_decisions SET {change} WHERE release_id=%s AND operation='analyze'", (release,),
                )
        with observe_sql(client) as sql:
            problem(dispute(lab, client, headers, t.case, etag, t.note_ids), 404, *HIDDEN)
            page = ok(list_disputes(lab, client, t.case))
        assert page["items"] == [] and not page["has_more"]
        assert saved["id"] not in str(page)
        assert not any("public.review_notes.body" in statement or "rm_append_dispute" in statement for statement in sql)
        assert dispute_state(lab, t.case) == before
