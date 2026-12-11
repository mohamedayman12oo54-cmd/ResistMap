from contextlib import contextmanager
from dataclasses import replace
import hashlib
import json
from uuid import UUID, uuid4

import pytest
from sqlalchemy import event
from sqlalchemy.orm import Session

from app.modules.evidence import queries as evidence_queries
from app.modules.evidence.fixtures import approved_fixture
from app.modules.evidence.registration import change_rights
from test_evidence_reads import HIDDEN, occurrences, ok, problem, publish, revoke
from test_identity import IdentityLab
from test_research_cases import cases

pytestmark = pytest.mark.integration


@pytest.fixture
def reviews(cases):
    try:
        yield cases
    finally:
        with cases.auth.connect("migration") as db:
            owned = db.execute(
                "SELECT c.id FROM public.research_cases c JOIN public.users u ON u.id=c.owner_id "
                "WHERE u.username LIKE %s", (cases.auth.prefix + "-%",),
            ).fetchall()
            ids = [row[0] for row in owned]
            db.execute("DELETE FROM public.review_evidence WHERE case_id=ANY(%s)", (ids,))
            db.execute("DELETE FROM public.review_notes WHERE case_id=ANY(%s)", (ids,))
            investigations = db.execute(
                "SELECT i.id FROM public.identity_investigations i JOIN public.users u ON u.id=i.created_by "
                "WHERE u.username LIKE %s", (cases.auth.prefix + "-%",),
            ).fetchall()
            ids = [row[0] for row in investigations]
            db.execute("DELETE FROM public.identity_links WHERE investigation_id=ANY(%s)", (ids,))
            db.execute("DELETE FROM public.identity_investigations WHERE id=ANY(%s)", (ids,))


def body(**changes):
    return {
        "note_type": "comment", "body": "Synthetic review observation", "claimed_capacity": None,
        "comparability": None, "uncertainty": None, "supersedes_id": None, "case_evidence_ids": [], **changes,
    }


def note(lab, client, headers, case, etag, payload):
    if etag is not None:
        headers = {**headers, "If-Match": etag}
    return lab.request(client, "POST", f"/cases/{case}/notes", headers=headers, json=payload)


def comparison(lab, client, case, *attachments):
    return lab.request(client, "GET", f"/cases/{case}/comparison",
                       params=[("attachment_id", str(item)) for item in attachments])


def notes(lab, client, case, **page):
    return lab.request(client, "GET", f"/cases/{case}/notes", params=page)


def created(response):
    assert response.status_code == 201, response.text
    return response.json(), response.headers["ETag"]


def attach(lab, client, headers, case, etag, record):
    result, version = created(lab.attach(client, headers, case, record, etag))
    return result["id"], version


def new_case(lab, client, headers):
    result, etag = created(lab.create(client, headers))
    return result["id"], etag


def history(lab, case):
    with lab.auth.connect("backup") as db:
        return (
            db.execute("SELECT version,updated_at FROM public.research_cases WHERE id=%s", (case,)).fetchone(),
            db.execute("SELECT * FROM public.review_notes WHERE case_id=%s ORDER BY id", (case,)).fetchall(),
            db.execute("SELECT * FROM public.review_evidence WHERE case_id=%s ORDER BY note_id,case_evidence_id",
                       (case,)).fetchall(),
            db.execute("SELECT a.actor_id,a.action,a.resource_type,a.outcome,a.resource_id,a.metadata,a.request_id "
                       "FROM public.audit_events a JOIN public.review_notes n ON n.id::text=a.resource_id "
                       "WHERE n.case_id=%s AND a.action='review_note_create' ORDER BY a.id", (case,)).fetchall(),
        )


@contextmanager
def observe_sql(client):
    engine = client.app.state.database.engine
    statements = []

    def before(conn, cursor, statement, params, context, many):
        statements.append(statement)

    event.listen(engine, "before_cursor_execute", before)
    try:
        yield statements
    finally:
        event.remove(engine, "before_cursor_execute", before)


@pytest.fixture
def reviewed_case(reviews):
    lab = reviews
    owner, owner_id = lab.auth.create("review-owner")
    releases = publish(lab.evidence, "ast", "genome")
    first = occurrences(lab.evidence, releases["ast"])[0][0]
    second = occurrences(lab.evidence, releases["genome"])[0][0]
    with lab.signed_in(owner) as (client, headers):
        case, etag = new_case(lab, client, headers)
        ast, etag = attach(lab, client, headers, case, etag, first)
        genome, etag = attach(lab, client, headers, case, etag, second)
    return owner, owner_id, releases, case, etag, ast, genome


def test_comparison_complete_scope_bounds_and_exact_ast(reviews):
    lab = reviews
    owner, _ = lab.auth.create("owner")
    foreign, _ = lab.auth.create("foreign", role="admin")
    releases = publish(lab.evidence, "ast", "genome", "crosswalk")
    with lab.signed_in(owner) as (client, headers), lab.signed_in(foreign) as (other, other_headers):
        case, etag = new_case(lab, client, headers)
        foreign_case, foreign_etag = new_case(lab, other, other_headers)
        foreign_att, _ = attach(lab, other, other_headers, foreign_case, foreign_etag,
                                occurrences(lab.evidence, releases["ast"])[0][0])
        selection = []
        for release in releases.values():
            for record, _, _ in occurrences(lab.evidence, release):
                attachment, etag = attach(lab, client, headers, case, etag, record)
                selection.append(attachment)
        assert len(selection) == 20
        before = history(lab, case)
        problem(comparison(lab, client, case), 422, "VALIDATION_FAILED")
        for invalid in ([""], ["invalid"], [f"{selection[0]},{selection[1]}"],
                        [selection[0], selection[0].upper()], [*selection, uuid4()]):
            problem(comparison(lab, client, case, *invalid), 422, "VALIDATION_FAILED")
        for query, status, code in (
            ("attachment_id=%ZZ", 400, "INVALID_REQUEST"),
            (f"attachment_id={selection[0]}&sample=no", 422, "VALIDATION_FAILED"),
        ):
            problem(lab.request(client, "GET", f"/cases/{case}/comparison?{query}"), status, code)
        problem(lab.request(client, "GET", f"/cases/{case}/notes?limit=1&limit=2"), 422, "VALIDATION_FAILED")
        problem(comparison(lab, other, case, selection[0]), 404, *HIDDEN)
        with observe_sql(client) as rejected:
            for denied in (foreign_att, uuid4()):
                problem(comparison(lab, client, case, selection[0], denied), 404, *HIDDEN)
        assert not any("public.ast_observations" in statement for statement in rejected)

        observed = ok(comparison(lab, client, case, *selection))
        original = ok(lab.request(client, "GET", "/ast-observations", params={
            "purpose": "engineering_demo", "release_id": str(releases["ast"]),
        }))["items"]
        assert observed["ast"] == original and len(original) == 12
        assert ok(comparison(lab, client, case, selection[0]))["ast"] == original[:1]
        non_ast = ok(comparison(lab, client, case, *selection[12:]))
        assert non_ast["ast"] == [] and "No AST observations were selected." in non_ast["limitations"]
        assert observed["case_version"] == int(etag.strip('"'))
        assert observed["comparability"] == "not_determined" and observed["genomic_status"] == "unavailable"
        assert (observed["prediction_status"], observed["predictions"], observed["predictions_truncated"]) == (
            "disabled", [], False,
        )
        assert history(lab, case) == before
        revoke(lab.evidence, "genome", "analyze")
        with observe_sql(client) as denied_sql:
            problem(comparison(lab, client, case, selection[0], selection[12]), 404, *HIDDEN)
        assert not any("public.ast_observations" in statement for statement in denied_sql)
        with lab.auth.connect("migration") as db:
            db.execute("UPDATE public.case_evidence SET removed_at=now(),removed_by=added_by WHERE id=%s", (selection[0],))
        problem(comparison(lab, client, case, selection[0]), 404, *HIDDEN)


def test_attribution_history_scope_relevance_and_rights(reviews, reviewed_case):
    lab = reviews
    owner, owner_id, _, case, version, ast, genome = reviewed_case
    member, member_id = lab.auth.create("contributor")
    viewer, viewer_id = lab.auth.create("viewer")
    other, _ = lab.auth.create("foreign-admin", role="admin")
    lab.member(case, member_id, owner_id, "contributor")
    lab.member(case, viewer_id, owner_id, "viewer")
    claim = body(note_type="comparability", comparability="comparable_claim",
                 claimed_capacity="Self-attributed synthetic capacity", case_evidence_ids=[genome, ast])
    with lab.signed_in(member) as (contributor, contributor_headers), lab.signed_in(owner) as (client, headers):
        original, v4 = created(note(lab, contributor, contributor_headers, case, version, claim))
        assert original["author_id"] == str(member_id) and original["case_id"] == case
        assert original["case_evidence_ids"] == sorted([genome, ast])
        revision = {**claim, "supersedes_id": original["id"], "case_evidence_ids": [ast], "body": "Amended"}
        problem(note(lab, client, headers, case, v4, revision), 403, "FORBIDDEN")
        problem(note(lab, contributor, contributor_headers, case, v4, {**revision, "note_type": "discordance"}),
                409, "STATE_CONFLICT")
        tip, v5 = created(note(lab, contributor, contributor_headers, case, v4, revision))
        problem(note(lab, contributor, contributor_headers, case, v5, revision), 409, "STATE_CONFLICT")
        dissent, v6 = created(note(lab, client, headers, case, v5,
                                   {**claim, "comparability": "not_comparable_claim", "case_evidence_ids": [ast]}))
        comment, v7 = created(note(lab, client, headers, case, v6, body()))
        assert v7 == '"7"' and dissent["author_id"] == str(owner_id)
        assert tip["supersedes_id"] == original["id"] and tip["id"] != original["id"]
        expected = [original, tip, dissent, comment]
        assert ok(notes(lab, contributor, case))["items"] == expected
        assert ok(comparison(lab, client, case, ast))["review_notes"] == [dissent]
        aggregate = ok(comparison(lab, client, case, ast, genome))
        assert aggregate["review_notes"] == expected[:3] and aggregate["comparability"] == "not_determined"
        with lab.signed_in(viewer) as (reader, reader_headers), lab.signed_in(other) as (admin, admin_headers):
            assert ok(notes(lab, reader, case))["items"] == expected
            assert ok(comparison(lab, reader, case, ast, genome))["review_notes"] == expected[:3]
            problem(note(lab, reader, reader_headers, case, v7, body()), 403, "FORBIDDEN")
            problem(notes(lab, admin, case), 404, *HIDDEN)
            problem(note(lab, admin, admin_headers, case, v7, body()), 404, *HIDDEN)
            foreign_case, foreign_v = new_case(lab, admin, admin_headers)
            problem(note(lab, admin, admin_headers, foreign_case, foreign_v, revision), 404, *HIDDEN)
            with lab.auth.connect("migration") as db:
                db.execute("UPDATE public.case_members SET revoked_at=now() WHERE user_id=%s", (viewer_id,))
            problem(notes(lab, reader, case), 404, *HIDDEN)
        stored = history(lab, case)
        assert len(stored[1]) == 4 and len(stored[2]) == 4 and len(stored[3]) == 4
        assert all(row[1:4] == ("review_note_create", "note", "success") and row[5] == {} for row in stored[3])
        revoke(lab.evidence, "genome")
        page = ok(notes(lab, client, case, limit=1))
        assert page == {"items": [dissent], "offset": 0, "limit": 1, "has_more": True}
        assert ok(notes(lab, client, case, limit=1, offset=1)) == {
            "items": [comment], "offset": 1, "limit": 1, "has_more": False,
        }
        problem(note(lab, contributor, contributor_headers, case, v7,
                     {**revision, "supersedes_id": tip["id"]}), 404, *HIDDEN)
        assert history(lab, case) == stored
        with Session(lab.evidence.migration) as tx, tx.begin():
            change_rights(tx, "genome", lab.evidence.actor, "view", "allowed", lab.evidence.request_id())
        with lab.auth.connect("migration") as db:
            db.execute("UPDATE public.case_evidence SET removed_at=now(),removed_by=added_by WHERE id=%s", (genome,))
        assert ok(notes(lab, client, case))["items"] == expected
        problem(note(lab, client, headers, case, v7, claim), 404, *HIDDEN)
        archived = lab.request(client, "PATCH", f"/cases/{case}", headers={**headers, "If-Match": v7},
                               json={"status": "archived"})
        assert ok(archived)["status"] == "archived"
        after = history(lab, case)
        problem(note(lab, client, headers, case, archived.headers["ETag"], body()), 409, "STATE_CONFLICT")
        problem(note(lab, contributor, contributor_headers, case, archived.headers["ETag"],
                     {**revision, "supersedes_id": tip["id"]}), 409, "STATE_CONFLICT")
        assert ok(notes(lab, client, case))["items"] == expected
        assert ok(comparison(lab, client, case, ast))["case_version"] == 8
        assert history(lab, case) == after


def test_live_identity_candidates_do_not_establish_comparability(reviews):
    lab = reviews
    identity = IdentityLab(lab.auth, lab.evidence)
    release = publish(lab.evidence, "ast", "genome", "crosswalk")
    anchor_ast = occurrences(lab.evidence, release["ast"])[2][0]
    anchor_genome = occurrences(lab.evidence, release["genome"])[0][0]
    with lab.signed_in(lab.evidence.actor) as (client, headers):
        suggested, ambiguous = [
            identity.create(client, headers, record, scope)
            for record, scope in ((anchor_ast, [release["crosswalk"]]), (anchor_genome, [release["genome"]]))
        ]
        assert suggested.status_code == ambiguous.status_code == 201
        assert suggested.json()["outcome"] == "candidates_found" and ambiguous.json()["outcome"] == "ambiguous"
        assert suggested.json()["links"] and ambiguous.json()["links"]
        assert {link["status"] for result in (suggested, ambiguous) for link in result.json()["links"]} == {"suggested"}
        case, version = new_case(lab, client, headers)
        ast, version = attach(lab, client, headers, case, version, anchor_ast)
        genome, version = attach(lab, client, headers, case, version, anchor_genome)
        saved = identity.state()
        with observe_sql(client) as statements:
            result = ok(comparison(lab, client, case, ast, genome))
        assert result["comparability"] == "not_determined"
        assert result["genomic_status"] == "unavailable" and result["predictions"] == []
        assert not any("public.identity_" in statement for statement in statements)
        assert identity.state() == saved


def test_note_transport_version_and_lost_response(reviews, reviewed_case):
    lab = reviews
    owner, _, _, case, version, ast, _ = reviewed_case
    with lab.signed_in(owner) as (client, headers):
        valid = body()
        for key in valid:
            problem(note(lab, client, headers, case, version, {k: v for k, v in valid.items() if k != key}),
                    422, "VALIDATION_FAILED")
        for changes in (
            {"body": ""}, {"body": "a" * 8001}, {"body": 10}, {"body": "a\x00b"},
            {"claimed_capacity": "a" * 201}, {"claimed_capacity": 1}, {"uncertainty": "a" * 4001},
            {"uncertainty": []}, {"note_type": "signoff"}, {"comparability": "verified"},
            {"author_id": str(uuid4())}, {"created_at": "2026-01-01"}, {"case_version": 3}, {"approval": True},
            {"case_evidence_ids": [ast, ast.upper()]}, {"case_evidence_ids": [str(uuid4()) for _ in range(101)]},
            {"supersedes_id": "invalid"}, {"case_evidence_ids": [None]},
            *({"note_type": kind} for kind in ("interpretation", "comparability", "discordance")),
        ):
            problem(note(lab, client, headers, case, version, body(**changes)), 422, "VALIDATION_FAILED")
        problem(lab.request(client, "POST", f"/cases/{case}/notes",
                            headers={**headers, "If-Match": version, "Content-Type": "application/json"},
                            content=json.dumps(body(body="\ud800"))), 422, "VALIDATION_FAILED")
        problem(note(lab, client, headers, case, None, valid), 428, "PRECONDITION_REQUIRED")
        for bad in ("1", "*", 'W/"3"', '"0"', '"03"', '"3","4"'):
            problem(note(lab, client, headers, case, bad, valid), 422, "VALIDATION_FAILED")
        problem(note(lab, client, {**headers, "Origin": "http://untrusted.invalid"}, case, version, valid),
                403, "FORBIDDEN")
        problem(note(lab, client, {**headers, "X-CSRF-Token": "invalid"}, case, version, valid), 403, "CSRF_INVALID")
        valid = body(body=" é" + "a" * 7997 + " ", claimed_capacity="c" * 200, uncertainty="u" * 4000)
        discarded = note(lab, client, headers, case, version, valid)
        assert discarded.status_code == 201
        request_id = discarded.headers["X-Request-ID"]
        del discarded
        detail = lab.request(client, "GET", f"/cases/{case}")
        assert ok(detail)["version"] == 4 and detail.headers["ETag"] == '"4"'
        saved, = ok(notes(lab, client, case))["items"]
        assert saved["body"] == valid["body"] and saved["claimed_capacity"] == valid["claimed_capacity"]
        assert saved["uncertainty"] == valid["uncertainty"]
        problem(note(lab, client, headers, case, version, valid), 412, "VERSION_CONFLICT")
        assert history(lab, case)[3][0][-1] == request_id
        with lab.auth.connect("migration") as db:
            db.execute("UPDATE public.research_cases SET version=2147483647 WHERE id=%s", (case,))
        problem(note(lab, client, headers, case, '"2147483647"', body()), 409, "STATE_CONFLICT")
        assert len(history(lab, case)[1]) == 1


def test_authorized_truncation_before_limit(reviews, reviewed_case):
    lab = reviews
    owner, owner_id, _, case, _, ast, genome = reviewed_case
    with lab.signed_in(owner) as (client, _):
        visible_ids = [UUID(int=uuid4().int) for _ in range(101)]
        visible_ids.sort()
        hidden_id = uuid4()
        with lab.auth.connect("migration") as db:
            db.execute("INSERT INTO public.review_notes (id,case_id,author_id,note_type,body,created_at) "
                       "VALUES (%s,%s,%s,'comment','Hidden synthetic canary','2025-01-01Z')",
                       (hidden_id, case, owner_id))
            db.execute("INSERT INTO public.review_evidence VALUES (%s,%s,%s)", (case, hidden_id, genome))
        revoke(lab.evidence, "genome")
        prior = 0
        for count in (99, 100, 101):
            with lab.auth.connect("migration") as db:
                batch = visible_ids[prior:count]
                db.execute("INSERT INTO public.review_notes (id,case_id,author_id,note_type,body,created_at) "
                           "SELECT id,%s,%s,'comment','Visible synthetic note','2026-01-01Z' FROM unnest(%s::uuid[]) id",
                           (case, owner_id, batch))
                db.execute("INSERT INTO public.review_evidence SELECT %s,id,%s FROM unnest(%s::uuid[]) id",
                           (case, ast, batch))
            with observe_sql(client) as statements:
                result = ok(comparison(lab, client, case, ast))
            protected, = [statement for statement in statements if "SELECT public.review_notes.id, public.review_notes.case_id" in statement]
            assert "WITH RECURSIVE hidden_review_notes" in protected and "LIMIT" in protected
            assert result["notes_truncated"] is (count == 101)
            assert [item["id"] for item in result["review_notes"]] == list(map(str, visible_ids[:min(count, 100)]))
            assert str(hidden_id) not in str(result)
            page = ok(notes(lab, client, case, offset=99, limit=1))
            assert [item["id"] for item in page["items"]] == list(map(str, visible_ids[99:count][:1]))
            assert page["has_more"] is (count == 101)
            prior = count


def test_hundred_current_references_round_trip(reviews, monkeypatch):
    lab = reviews
    owner, owner_id = lab.auth.create("bulk-owner")
    release = lab.evidence.register("crosswalk")
    fixture = approved_fixture("crosswalk")
    catalog = evidence_queries.catalog()
    expanded = replace(fixture, expected={**fixture.expected, "source": 100})
    monkeypatch.setattr(evidence_queries, "catalog", lambda: [
        expanded if item.kind == fixture.kind else item for item in catalog
    ])
    run = uuid4()
    with lab.auth.connect("migration") as db:
        db.execute("INSERT INTO public.import_runs (id,release_id,actor_id,parser_version,status) "
                   "VALUES (%s,%s,%s,%s,'started')", (run, release, owner_id, fixture.parser))
        digest = hashlib.sha256(b"{}").hexdigest()
        records = db.execute(
            "INSERT INTO public.source_records "
            "(id,release_id,import_run_id,row_ordinal,record_kind,raw_fields,row_sha256) "
            "SELECT gen_random_uuid(),%s,%s,ordinal,'crosswalk','{}'::jsonb,%s FROM generate_series(1,100) ordinal "
            "RETURNING id", (release, run, digest),
        ).fetchall()
        db.execute("UPDATE public.import_runs SET status='succeeded',finished_at=now(),row_count=100 WHERE id=%s", (run,))
    with lab.signed_in(owner) as (client, headers):
        case, etag = new_case(lab, client, headers)
        with lab.auth.connect("migration") as db:
            ids = db.execute(
                "INSERT INTO public.case_evidence (id,case_id,source_record_id,added_by) "
                "SELECT gen_random_uuid(),%s,record,%s FROM unnest(%s::uuid[]) record RETURNING id",
                (case, owner_id, [row[0] for row in records]),
            ).fetchall()
        selected = [str(row[0]) for row in ids]
        payload = body(note_type="interpretation", case_evidence_ids=selected)
        result, version = created(note(lab, client, headers, case, etag, payload))
        assert len(result["case_evidence_ids"]) == 100 and version == '"2"'
        assert ok(notes(lab, client, case))["items"] == [result]
        assert ok(comparison(lab, client, case, *selected[:20]))["review_notes"] == []
        problem(note(lab, client, headers, case, version, {**payload, "case_evidence_ids": [*selected, str(uuid4())]}),
                422, "VALIDATION_FAILED")
