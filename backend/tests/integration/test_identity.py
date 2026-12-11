from dataclasses import dataclass
from uuid import uuid4

import pytest
from sqlalchemy import event
from sqlalchemy.orm import Session

from app.modules.evidence.registration import change_rights
from app.modules.identity.service import REASONS
from test_evidence_reads import HIDDEN, occurrences, ok, problem, publish, revoke

pytestmark = pytest.mark.integration
PATH = "/identity-investigations"
PURPOSE = {"purpose": "engineering_demo"}


@dataclass
class IdentityLab:
    auth: object
    evidence: object

    def login(self, client, name=None):
        response = self.auth.login(client, name or self.evidence.actor)
        assert response.status_code == 200
        return {"Origin": self.auth.origin, "X-CSRF-Token": response.json()["csrf_token"]}

    def create(self, client, headers, anchor, scope):
        return self.auth.request(client, "POST", PATH, params=PURPOSE, headers=headers,
                                 json={"anchor_record_id": str(anchor), "scope_snapshot_ids": list(map(str, scope))})

    def get(self, client, uid):
        return self.auth.request(client, "GET", f"{PATH}/{uid}", params=PURPOSE)

    def state(self):
        with self.evidence.connect("backup") as db:
            rows = db.execute(
                "SELECT i.id,i.anchor_record_id,i.scope_snapshot_ids,i.method,i.method_version,i.outcome,i.reason,"
                " i.created_by,i.created_at FROM public.identity_investigations i JOIN public.users u "
                "ON u.id=i.created_by WHERE u.username LIKE %s ORDER BY i.id",
                (self.auth.prefix + "-%",),
            ).fetchall()
            links = db.execute(
                "SELECT id,investigation_id,left_claim_id,right_claim_id,status,basis FROM public.identity_links "
                "WHERE investigation_id=ANY(%s) ORDER BY id", ([row[0] for row in rows],),
            ).fetchall()
            return rows, links


@pytest.fixture
def identity(auth_lab, evidence_lab):
    try:
        yield IdentityLab(auth_lab, evidence_lab)
    finally:
        with evidence_lab.connect("migration") as db:
            rows = db.execute(
                "SELECT i.id FROM public.identity_investigations i JOIN public.users u ON i.created_by=u.id "
                "WHERE u.username LIKE %s", (auth_lab.prefix + "-%",),
            ).fetchall()
            ids = [row[0] for row in rows]
            db.execute("DELETE FROM public.identity_links WHERE investigation_id=ANY(%s)", (ids,))
            db.execute("DELETE FROM public.identity_investigations WHERE id=ANY(%s)", (ids,))


@pytest.fixture
def library(identity):
    published = publish(identity.evidence, "genome", "ast", "crosswalk")
    records = {kind: [row[0] for row in occurrences(identity.evidence, key)] for kind, key in published.items()}
    return published, records


def created(response):
    assert response.status_code == 201, response.text
    for header, value in (("Cache-Control", "no-store"), ("X-Content-Type-Options", "nosniff")):
        assert response.headers[header] == value
    return response.json()


def test_genomes_exact_filters_and_provenance(identity, library):
    releases, records = library
    auth = identity.auth
    with auth.client() as client:
        params = {**PURPOSE, "release_id": str(releases["genome"])}
        problem(auth.request(client, "GET", "/genomes", params=params), 401, "AUTH_REQUIRED")
        identity.login(client)
        pages = ok(auth.request(client, "GET", "/genomes", params=params))
        assert set(pages) == {"items", "limit", "offset", "has_more"}
        items = pages["items"]
        expected = occurrences(identity.evidence, releases["genome"])
        assert [(r["record"]["id"], r["record"]["row_ordinal"], r["record"]["row_sha256"]) for r in items] == [
            (str(record), ordinal, digest) for record, ordinal, digest in expected
        ]
        assert all(r["record"]["record_kind"] == "genome" for r in items)
        assert set(items[0]) == {"record", "organism_raw", "strain_raw", "country_raw", "collection_date_raw",
                                 "submission_date_raw", "assembly_raw", "projection_version"}
        assert items[0]["record"]["row_sha256"] == items[1]["record"]["row_sha256"]
        assert items[0]["record"]["id"] != items[1]["record"]["id"]
        assert items[0]["country_raw"] == "  " and items[2]["country_raw"] is None
        assert items[0]["assembly_raw"] is None and items[2]["strain_raw"] == ""
        assert items[0]["collection_date_raw"] == "2026-01" and items[2]["collection_date_raw"] == "2026"
        assert items[2]["submission_date_raw"] == "NA"
        for filters, ordinals in (
            ({"organism_raw": "Synthetic organism A"}, [1, 2, 4]),
            ({"organism_raw": "synthetic organism A"}, []),
            ({"organism_raw": "Synthetic organism A "}, []),
            ({"country_raw": "  "}, [1, 2]), ({"country_raw": ""}, []),
        ):
            result = ok(auth.request(client, "GET", "/genomes", params={**params, **filters}))
            assert [row["record"]["row_ordinal"] for row in result["items"]] == ordinals
        for offset, more in ((0, True), (3, False), (1_000_000, False)):
            paged = ok(auth.request(client, "GET", "/genomes", params={**params, "limit": 1, "offset": offset}))
            assert paged["items"] == items[offset:offset + 1] and paged["has_more"] is more
        for invalid in ({"limit": 0}, {"limit": 101}, {"offset": 1000001}, {"country_raw": "a" * 2001},
                        {"country_raw": ["a", "b"]}, {"unexpected": "canary"}):
            problem(auth.request(client, "GET", "/genomes", params={**params, **invalid}), 422, "VALIDATION_FAILED")
        empty = ok(auth.request(client, "GET", "/genomes", params={**params, "release_id": str(releases["ast"])}))
        assert empty["items"] == [] and empty["has_more"] is False
        with identity.evidence.connect("migration") as db:
            db.execute("DELETE FROM public.genome_metadata WHERE source_record_id=%s", (records["genome"][0],))
        problem(auth.request(client, "GET", "/genomes", params=params), 500, "INTERNAL_ERROR")
        revoke(identity.evidence, "genome")
        for release in (releases["genome"], uuid4()):
            problem(auth.request(client, "GET", "/genomes", params={**params, "release_id": str(release)}), 404, *HIDDEN)


def test_registered_genome_release_without_publication_is_hidden(identity):
    release = identity.evidence.register("genome")
    with identity.auth.client() as client:
        identity.login(client)
        problem(identity.auth.request(client, "GET", "/genomes",
                                      params={**PURPOSE, "release_id": str(release)}), 404, *HIDDEN)
    with identity.evidence.connect("backup") as db:
        assert db.execute("SELECT count(*) FROM public.import_runs WHERE release_id=%s", (release,)).fetchone() == (0,)


def test_exact_outcomes_claims_and_immutable_history(identity, library):
    releases, records = library
    lab, auth = identity.evidence, identity.auth
    foreign, _ = auth.create("identity-foreign")
    admin, _ = auth.create("identity-foreign-admin", role="admin")
    with auth.client() as client:
        headers = identity.login(client)
        one = created(identity.create(client, headers, records["ast"][2], [releases["crosswalk"]]))
        assert one["outcome"] == "candidates_found" and len(one["links"]) == 1
        link, = one["links"]
        assert link["basis"]["supporting_record_ids"] == [str(records["crosswalk"][1])]
        assert set(link["basis"]) == {"reason", "supporting_record_ids", "contradicting_record_ids"}
        assert link["basis"]["contradicting_record_ids"] == [] and link["status"] == "suggested"
        assert link["supersedes_id"] is None
        with lab.connect("backup") as db:
            for side, occurrence in (("left", records["ast"][2]), ("right", records["crosswalk"][1])):
                assert db.execute(
                    "SELECT source_record_id, namespace, raw_value FROM public.identifier_claims WHERE id=%s",
                    (link[f"{side}_claim_id"],),
                ).fetchone() == (occurrence, "fictional-genome", "562.56900")
            audit = db.execute(
                "SELECT action,outcome,resource_type,metadata FROM public.audit_events WHERE resource_id=%s",
                (one["id"],),
            ).fetchone()
            assert audit == ("identity_investigate", "success", "investigation", {})
        collision = created(identity.create(client, headers, records["genome"][0], [releases["genome"]]))
        assert collision["outcome"] == "ambiguous"
        assert len({(item["left_claim_id"], item["right_claim_id"]) for item in collision["links"]}) == len(collision["links"])
        destinations = {item["basis"]["supporting_record_ids"][0] for item in collision["links"]}
        assert destinations == {str(item) for item in records["genome"][1:]}
        assert all(item["status"] == "suggested" for item in collision["links"])
        assert set(collision) == {"id", "anchor_record_id", "scope_snapshot_ids", "method", "method_version",
                                  "outcome", "reason", "created_at", "links"}
        assert collision["method"] == "exact_text" and collision["method_version"] == "1.0.0"
        for index, outcome in ((2, "no_match_in_scope"), (3, "not_checked")):
            state = created(identity.create(client, headers, records["crosswalk"][index], [releases["genome"]]))
            assert state["links"] == [] and state["outcome"] == outcome
        assert ok(identity.get(client, one["id"])) == one
        for viewer in (foreign, admin):
            with auth.client() as outside:
                identity.login(outside, viewer)
                problem(identity.get(outside, one["id"]), 404, *HIDDEN)
                problem(identity.get(outside, uuid4()), 404, *HIDDEN)
        before = identity.state()
        for kind in ("crosswalk", "ast"):
            revoke(lab, kind, "analyze")
            response = identity.get(client, one["id"])
            problem(response, 404, *HIDDEN)
            assert one["id"] not in response.text and link["id"] not in response.text
            assert identity.state() == before
            with Session(lab.migration) as tx, tx.begin():
                change_rights(tx, kind, lab.actor, "analyze", "allowed", lab.request_id())
            assert ok(identity.get(client, one["id"])) == one


def test_namespace_case_and_leading_zero_are_not_repaired(identity, library):
    releases, records = library
    lab = identity.evidence
    left, candidate = records["crosswalk"][3], records["genome"][2]
    with lab.connect("migration") as db:
        for record, namespace, field, values in (
            (left, "opaque-test-ns", "opaque-test-anchor", ("000017", "Case-Test", " padded ")),
            (candidate, "opaque-test-ns", "opaque-test-wrong", ("00017", "case-test", "padded")),
            (candidate, "distinct-test-ns", "opaque-test-namespace", ("000017", "Case-Test", " padded ")),
        ):
            for ordinal, value in enumerate(values, 1):
                db.execute(
                    "INSERT INTO public.identifier_claims (id,source_record_id,field_name,namespace,raw_value,ordinal) "
                    "VALUES (%s,%s,%s,%s,%s,%s)", (uuid4(), record, field, namespace, value, ordinal),
                )
    with identity.auth.client() as client:
        headers = identity.login(client)
        result = created(identity.create(client, headers, left, [releases["genome"]]))
        assert result["outcome"] == "no_match_in_scope" and not result["links"]
        exact_values = ("000017", "Case-Test", " padded ")
        with lab.connect("migration") as db:
            for ordinal, value in enumerate(exact_values, 1):
                db.execute(
                    "INSERT INTO public.identifier_claims (id,source_record_id,field_name,namespace,raw_value,ordinal) "
                    "VALUES (%s,%s,'opaque-test-match','opaque-test-ns',%s,%s)",
                    (uuid4(), candidate, value, ordinal),
                )
        matched = created(identity.create(client, headers, left, [releases["genome"]]))
        assert matched["outcome"] == "candidates_found" and len(matched["links"]) == 3
        assert all(item["basis"]["supporting_record_ids"] == [str(candidate)] for item in matched["links"])
        with lab.connect("backup") as db:
            pairs = [
                db.execute(
                    "SELECT a.raw_value,b.raw_value FROM public.identifier_claims a "
                    "CROSS JOIN public.identifier_claims b WHERE a.id=%s AND b.id=%s",
                    (item["left_claim_id"], item["right_claim_id"]),
                ).fetchone()
                for item in matched["links"]
            ]
        assert set(pairs) == {(value, value) for value in exact_values}


@pytest.mark.parametrize("state", ["view", "analyze", "unknown", "expired", "conflict", "untrusted", "absent", "unpublished"])
def test_complete_scope_denial_precedes_any_claim_sql(identity, library, state):
    releases, records = library
    lab, auth = identity.evidence, identity.auth
    subject = releases["ast"]
    if state in {"view", "analyze"}:
        revoke(lab, "ast", state)
    elif state == "absent":
        subject = uuid4()
    elif state == "unpublished":
        subject = uuid4()
        with lab.connect("migration") as db:
            db.execute(
                "INSERT INTO public.dataset_releases (id,source_id,snapshot_key,file_name,file_sha256,source_kind) "
                "SELECT %s,source_id,'isolated-unpublished-test',file_name,file_sha256,source_kind "
                "FROM public.dataset_releases WHERE id=%s", (subject, releases["ast"]),
            )
    else:
        where = " WHERE release_id=%s AND operation='view'"
        with lab.connect("migration") as db:
            if state == "unknown":
                db.execute("UPDATE public.usage_decisions SET status='unknown'" + where, (subject,))
            elif state == "expired":
                db.execute("UPDATE public.usage_decisions SET expires_at=now()-interval '1 day'" + where, (subject,))
            elif state == "untrusted":
                db.execute("UPDATE public.usage_decisions SET basis_ref='invalid-test-authority'" + where, (subject,))
            else:
                db.execute(
                    "INSERT INTO public.usage_decisions "
                    "(id,release_id,purpose,operation,audience,status,authority_label,basis_ref,recorded_by) "
                    "SELECT %s,release_id,purpose,operation,audience,status,authority_label,basis_ref,recorded_by "
                    "FROM public.usage_decisions" + where, (uuid4(), subject),
                )
    with auth.client() as client:
        headers = identity.login(client)
        statements = []

        def receive(conn, cursor, sql, args, context, many):
            statements.append(sql)

        engine = client.app.state.database.engine
        event.listen(engine, "before_cursor_execute", receive)
        try:
            before = identity.state()
            problem(identity.create(client, headers, records["genome"][0], [releases["crosswalk"], subject]), 404, *HIDDEN)
            if subject == releases["ast"]:
                problem(identity.create(client, headers, records["ast"][0], [releases["crosswalk"]]), 404, *HIDDEN)
        finally:
            event.remove(engine, "before_cursor_execute", receive)
        assert not any("identifier_claims" in sql for sql in statements)
        assert identity.state() == before
        if state in {"view", "expired", "unknown", "conflict", "untrusted", "absent", "unpublished"}:
            problem(auth.request(client, "GET", "/genomes", params={**PURPOSE, "release_id": str(subject)}), 404, *HIDDEN)


def test_scope_validation_and_creation_authority(identity, library):
    releases, records = library
    lab, auth = identity.evidence, identity.auth
    same = str(releases["genome"])
    request = {"anchor_record_id": str(records["genome"][0]), "scope_snapshot_ids": [same]}
    with auth.client() as client:
        problem(auth.request(client, "POST", PATH, params=PURPOSE, headers={"Origin": auth.origin}, json=request),
                401, "AUTH_REQUIRED")
        headers = identity.login(client)
        for invalid in (
            {}, {"anchor_record_id": 123, "scope_snapshot_ids": [same]},
            {**request, "scope_snapshot_ids": [same, same.upper()]},
            {**request, "scope_snapshot_ids": []},
            {**request, "scope_snapshot_ids": [same] * 51},
            {**request, "scope_snapshot_ids": ["invalid"]},
            {**request, "scope_snapshot_ids": same},
            {**request, "method": "client-asserted"},
            {**request, "created_by": str(uuid4())},
        ):
            problem(auth.request(client, "POST", PATH, params=PURPOSE, headers=headers, json=invalid),
                    422, "VALIDATION_FAILED")
        for params in ({}, {"purpose": "other"}, {**PURPOSE, "unknown": "private-query"},
                       [("purpose", "engineering_demo"), ("purpose", "engineering_demo")]):
            problem(auth.request(client, "POST", PATH, params=params, headers=headers, json=request),
                    422, "VALIDATION_FAILED")
        problem(auth.request(client, "POST", PATH, params=PURPOSE, headers={"Origin": "http://outside.invalid"}, json=request),
                403, "FORBIDDEN")
        problem(auth.request(client, "POST", PATH, params=PURPOSE, headers={"Origin": auth.origin}, json=request),
                403, "CSRF_INVALID")
        problem(auth.request(client, "POST", PATH + "?purpose=engineering_demo&x=" + "a" * 4096, headers=headers, json=request),
                400, "INVALID_REQUEST")
        problem(auth.request(client, "POST", PATH, params=PURPOSE, headers={**headers, "Content-Type": "application/json"},
                             content=b" " * 65537), 413, "PAYLOAD_TOO_LARGE")
        assert identity.state() == ([], [])
        auth.operation("deactivate", lab.actor)
        problem(identity.create(client, headers, records["genome"][0], [releases["genome"]]), 401, "AUTH_REQUIRED")


def test_historical_unavailable_is_distinct_and_remains_non_authoritative(identity, library):
    releases, records = library
    lab = identity.evidence
    key = uuid4()
    with lab.connect("migration") as db:
        db.execute(
            "INSERT INTO public.identity_investigations "
            "(id,anchor_record_id,scope_snapshot_ids,method,method_version,outcome,reason,created_by) "
            "SELECT %s,%s,%s,'exact_text','1.0.0','unavailable',%s,id FROM public.users WHERE username=%s",
            (key, records["genome"][0], [releases["genome"]], REASONS["unavailable"], lab.actor),
        )
    with identity.auth.client() as client:
        identity.login(client)
        historical = ok(identity.get(client, key))
        assert historical["outcome"] == "unavailable" and historical["links"] == []
        revoke(lab, "genome", "view")
        problem(identity.get(client, key), 404, *HIDDEN)
        assert len(identity.state()[0]) == 1
