from uuid import uuid4

from sqlalchemy import event
import pytest
from sqlalchemy.orm import Session

from app.modules.evidence.corrections import register_correction
from app.modules.evidence.fixtures import approved_fixture
from app.modules.evidence.registration import change_rights

pytestmark = pytest.mark.integration
PURPOSE = {"purpose": "engineering_demo"}
HIDDEN = ("NOT_FOUND", "Resource unavailable")
PAGES = ("/sources", "/releases", "/records", "/ast-observations")


def publish(lab, *keys):
    releases = {kind: lab.register(kind) for kind in keys}
    for kind in keys:
        lab.run(kind)
    return releases


def occurrences(lab, release):
    with lab.connect("backup") as db:
        return db.execute(
            "SELECT id, row_ordinal, row_sha256 FROM public.source_records WHERE release_id=%s ORDER BY row_ordinal",
            (release,),
        ).fetchall()


def browse(lab, client, path, **params):
    response = lab.request(client, "GET", path, params={**PURPOSE, **params})
    assert response.headers["Cache-Control"] == "no-store"
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    return response


def problem(response, status, code, message=None):
    assert response.status_code == status, response.text
    payload = response.json()
    assert set(payload) == {"code", "message", "request_id", "details"}
    assert payload["code"] == code and payload["details"] == []
    assert payload["request_id"] == response.headers["X-Request-ID"]
    if message:
        assert payload["message"] == message


def ok(response):
    assert response.status_code == 200, response.text
    return response.json()


def revoke(lab, kind, operation="view"):
    with Session(lab.migration) as tx, tx.begin():
        change_rights(tx, kind, lab.actor, operation, "denied", lab.request_id())


@pytest.mark.parametrize("invalid_cookie", [False, True])
def test_all_routes_require_current_session(auth_lab, invalid_cookie):
    target = str(uuid4())
    with auth_lab.client() as client:
        if invalid_cookie:
            login, _ = auth_lab.create()
            assert auth_lab.login(client, login).status_code == 200
            auth_lab.operation("deactivate", login)
        for path in (*PAGES, f"/records/{target}"):
            params = {"release_id": target} if path in {"/records", "/ast-observations"} else {}
            problem(browse(auth_lab, client, path, **params), 401, "AUTH_REQUIRED")


@pytest.mark.parametrize("role", ["researcher", "admin"])
def test_authorized_pages_and_read_only_session(auth_lab, evidence_lab, role):
    release = publish(evidence_lab, "genome")["genome"]
    identity, user_id = auth_lab.create(role=role)
    record_id = occurrences(evidence_lab, release)[0][0]
    with auth_lab.client() as client:
        assert auth_lab.login(client, identity).status_code == 200
        with evidence_lab.connect("migration") as db:
            read_session = "SELECT expires_at, revoked_at FROM public.sessions WHERE user_id=%s"
            before = db.execute(read_session, (user_id,)).fetchall()
            audits = db.execute("SELECT count(*) FROM public.audit_events").fetchone()
        for path in (*PAGES, f"/records/{record_id}"):
            params = {"release_id": release} if path in {"/records", "/ast-observations"} else {}
            ok(browse(auth_lab, client, path, **params))
        with evidence_lab.connect("migration") as db:
            assert db.execute(read_session, (user_id,)).fetchall() == before
            assert db.execute("SELECT count(*) FROM public.audit_events").fetchone() == audits


@pytest.mark.parametrize("state", [
    "missing", "unknown", "denied", "expired", "conflicting", "invalid_lineage", "unverified",
    "purpose", "audience", "real", "digest", "provider", "artifact",
])
def test_admin_cannot_read_hidden_publications(auth_lab, evidence_lab, state):
    lab = evidence_lab
    release = publish(lab, "ast")["ast"]
    record = occurrences(lab, release)[0][0]
    where_view = " WHERE release_id=%s AND operation='view'"
    with lab.connect("migration") as db:
        if state == "missing":
            db.execute("DELETE FROM public.usage_decisions" + where_view, (release,))
        elif state in {"unknown", "denied"}:
            db.execute("UPDATE public.usage_decisions SET status=%s" + where_view, (state, release))
        elif state == "expired":
            db.execute("UPDATE public.usage_decisions SET expires_at=now()-interval '1 second'" + where_view, (release,))
        elif state == "conflicting":
            db.execute(
                "INSERT INTO public.usage_decisions "
                "(id,release_id,purpose,operation,audience,status,authority_label,basis_ref,recorded_by) "
                "SELECT %s,release_id,purpose,operation,audience,status,authority_label,basis_ref,recorded_by "
                "FROM public.usage_decisions" + where_view, (uuid4(), release),
            )
        elif state == "invalid_lineage":
            # The guarded test owner manufactures an invalid existing edge.
            db.execute(
                "UPDATE public.usage_decisions v SET supersedes_id=i.id FROM public.usage_decisions i "
                "WHERE v.release_id=%s AND v.operation='view' AND i.release_id=v.release_id AND i.operation='import'",
                (release,),
            )
        elif state == "unverified":
            db.execute("UPDATE public.usage_decisions SET basis_ref='untrusted-canary'" + where_view, (release,))
        elif state == "purpose":
            db.execute("UPDATE public.usage_decisions SET purpose='unapproved-purpose'" + where_view, (release,))
        elif state == "audience":
            db.execute("UPDATE public.usage_decisions SET audience='unapproved-audience'" + where_view, (release,))
        elif state == "real":
            db.execute("UPDATE public.dataset_releases SET source_kind='real' WHERE id=%s", (release,))
        elif state == "digest":
            db.execute("UPDATE public.dataset_releases SET file_sha256=repeat('f',64) WHERE id=%s", (release,))
        elif state == "provider":
            db.execute(
                "UPDATE public.data_sources SET provider_name='Unsupported fixture provider' "
                "WHERE id=(SELECT source_id FROM public.dataset_releases WHERE id=%s)", (release,),
            )
        elif state == "artifact":
            db.execute("UPDATE public.dataset_releases SET artifact_locator='private-artifact-canary' WHERE id=%s", (release,))
    with auth_lab.client() as client:
        assert auth_lab.login(client, lab.actor).status_code == 200
        for path in ("/sources", "/releases"):
            assert ok(browse(auth_lab, client, path, limit=1)) == {
                "items": [], "limit": 1, "offset": 0, "has_more": False,
            }
        for path in ("/records", "/ast-observations"):
            for target in (release, uuid4()):
                problem(browse(auth_lab, client, path, release_id=target), 404, *HIDDEN)
        for target in (record, uuid4()):
            problem(browse(auth_lab, client, f"/records/{target}"), 404, *HIDDEN)


def test_publication_and_view_are_both_required(auth_lab, evidence_lab):
    lab = evidence_lab
    releases = publish(lab, "ast")
    releases.update({kind: lab.register(kind) for kind in ("genome", "crosswalk")})
    revoke(lab, "ast", "analyze")
    fixture = approved_fixture("crosswalk")
    with auth_lab.client() as client:
        assert auth_lab.login(client, lab.actor).status_code == 200
        assert [row["id"] for row in ok(browse(auth_lab, client, "/releases"))["items"]] == [str(releases["ast"])]
        with lab.connect("migration") as db:
            for release in (releases["crosswalk"], releases["genome"]):
                db.execute(
                    "INSERT INTO public.import_runs (id,release_id,actor_id,parser_version,status) "
                    "SELECT %s,%s,id,%s,'started' FROM public.users WHERE username=%s",
                    (uuid4(), release, fixture.parser, lab.actor),
                )
            db.execute(
                "UPDATE public.import_runs SET status='failed',finished_at=now(),error_code='ABANDONED' "
                "WHERE release_id=%s", (releases["crosswalk"],),
            )
        assert [row["id"] for row in ok(browse(auth_lab, client, "/releases"))["items"]] == [str(releases["ast"])]
        assert len(ok(browse(auth_lab, client, "/ast-observations", release_id=releases["ast"]))["items"]) == 12
        for release in (releases["crosswalk"], releases["genome"]):
            problem(browse(auth_lab, client, "/records", release_id=release), 404, *HIDDEN)
        revoke(lab, "ast")
        assert ok(browse(auth_lab, client, "/sources"))["items"] == []


def test_filtered_pagination_uses_only_authorized_occurrences(auth_lab, evidence_lab):
    lab = evidence_lab
    releases = publish(lab, "ast", "genome", "crosswalk")
    first, middle, last = sorted(releases, key=releases.get)
    revoke(lab, middle)
    expected = [str(releases[key]) for key in (first, last)]
    with auth_lab.client() as client:
        assert auth_lab.login(client, lab.actor).status_code == 200
        for offset, more in ((0, True), (1, False)):
            result = ok(browse(auth_lab, client, "/releases", limit=1, offset=offset))
            assert [item["id"] for item in result["items"]] == [expected[offset]]
            assert result["has_more"] is more
            assert set(result) == {"items", "limit", "offset", "has_more"}
        result = ok(browse(auth_lab, client, "/sources", limit=100))
        assert len(result["items"]) == 1 and result["has_more"] is False
        assert set(result["items"][0]) == {"id", "namespace", "provider_name"}
        assert all(r["source_id"] == result["items"][0]["id"] for r in ok(browse(auth_lab, client, "/releases"))["items"])
        release = releases[first]
        rows = occurrences(lab, release)
        for limit in (1, 50, 100):
            result = ok(browse(auth_lab, client, "/records", release_id=release, limit=limit))
            assert [(r["id"], r["row_ordinal"], r["row_sha256"]) for r in result["items"]] == [
                (str(record), ordinal, digest) for record, ordinal, digest in rows[:limit]
            ]
            assert result["has_more"] is (len(rows) > limit)
        assert ok(browse(auth_lab, client, "/records", release_id=release, offset=1_000_000)) == {
            "items": [], "offset": 1_000_000, "limit": 50, "has_more": False,
        }
        unrelated = next(kind for kind in ("genome", "ast", "crosswalk") if kind != first)
        assert not ok(browse(auth_lab, client, "/records", release_id=release, record_kind=unrelated))["items"]


def test_protected_select_is_bounded_and_runs_after_rights(auth_lab, evidence_lab):
    lab = evidence_lab
    release = publish(lab, "genome")["genome"]
    queries = []

    def capture(conn, cursor, statement, params, context, many):
        queries.append((statement, params))

    with auth_lab.client() as client:
        assert auth_lab.login(client, lab.actor).status_code == 200
        engine = client.app.state.database.engine
        event.listen(engine, "before_cursor_execute", capture)
        try:
            ok(browse(auth_lab, client, "/records", release_id=release, limit=1, offset=1))
        finally:
            event.remove(engine, "before_cursor_execute", capture)
        rights_index = next(index for index, (sql, _) in enumerate(queries) if "FROM public.usage_decisions" in sql)
        sql, params = queries[rights_index + 1]
        assert rights_index + 2 == len(queries)
        assert "public.source_records.release_id =" in sql and "public.source_records.import_run_id =" in sql
        assert "ORDER BY public.source_records.row_ordinal, public.source_records.id" in sql
        assert "raw_fields" not in sql and " LIMIT " in sql and " OFFSET " in sql
        assert 2 in params.values() and 1 in params.values() and release in params.values()
        with lab.connect("runtime") as db:
            plan = db.execute("EXPLAIN (FORMAT JSON) " + sql, params).fetchone()[0][0]["Plan"]
        assert plan["Node Type"] == "Limit"
        print("Runtime EXPLAIN, authorized occurrence page:", plan["Node Type"], plan["Plans"][0]["Node Type"])

        revoke(lab, "genome")
        queries.clear()
        event.listen(engine, "before_cursor_execute", capture)
        try:
            problem(browse(auth_lab, client, "/records", release_id=release), 404, *HIDDEN)
        finally:
            event.remove(engine, "before_cursor_execute", capture)
        assert not any("FROM public.source_records" in sql for sql, _ in queries)


def test_wire_fidelity_and_exact_filters(auth_lab, evidence_lab):
    lab = evidence_lab
    publication = publish(lab, "genome", "ast", "crosswalk")
    genomes = occurrences(lab, publication["genome"])
    crosswalk = occurrences(lab, publication["crosswalk"])
    with Session(lab.importer) as tx, tx.begin():
        correction = register_correction(tx, lab.actor, genomes[0][0], genomes[3][0], lab.request_id())
    with auth_lab.client() as client:
        assert auth_lab.login(client, lab.actor).status_code == 200
        records = ok(browse(auth_lab, client, "/records", release_id=publication["genome"], record_kind="genome"))
        a, b, c, _ = records["items"]
        assert a["id"] != b["id"] and a["row_sha256"] == b["row_sha256"]
        assert (a["row_ordinal"], b["row_ordinal"], c["record_kind"]) == (1, 2, "genome")
        detail = ok(browse(auth_lab, client, f"/records/{a['id']}"))
        assert set(detail) == {"record", "release", "identifiers", "quality_flags", "genome", "ast", "corrections"}
        assert detail["record"] == a and detail["ast"] is None
        assert set(detail["release"]) == {
            "id", "source_id", "snapshot_key", "provider_release", "source_uri", "source_kind", "file_sha256", "retrieved_at",
        }
        assert detail["release"]["source_uri"] is None and detail["release"]["retrieved_at"] is None
        assert {claim["raw_value"] for claim in detail["identifiers"]} == {"562.5690", "00017"}
        assert set(detail["identifiers"][0]) == {"id", "source_record_id", "field_name", "namespace", "raw_value", "ordinal"}
        assert detail["genome"]["collection_date_raw"] == "2026-01"
        assert detail["genome"]["country_raw"] == "  " and detail["genome"]["assembly_raw"] is None
        assert detail["genome"]["strain_raw"] == "draft\nsample A"
        flags = detail["quality_flags"]
        assert "duplicate_occurrence" in {f["rule_code"] for f in flags}
        assert all(set(f) == {"id", "rule_code", "rule_version", "severity", "detected_at", "summary"} for f in flags)
        assert all(f["detected_at"].endswith("Z") for f in flags)
        relation = detail["corrections"][0]
        assert (relation["id"], relation["old_record_id"], relation["new_record_id"], relation["status"]) == (
            str(correction), a["id"], str(genomes[3][0]), "candidate",
        )
        assert ok(browse(auth_lab, client, f"/records/{genomes[3][0]}"))["corrections"] == [relation]
        c_detail = ok(browse(auth_lab, client, f"/records/{c['id']}"))
        assert c_detail["genome"]["collection_date_raw"] == "2026"
        assert c_detail["genome"]["submission_date_raw"] == "NA"
        assert c_detail["genome"]["strain_raw"] == "" and c_detail["genome"]["country_raw"] is None
        for (record, _, digest), raw in zip(crosswalk, ("562.5690", "562.56900", " 562.5690 ", None), strict=True):
            detail = ok(browse(auth_lab, client, f"/records/{record}"))
            assert detail["genome"] is None and detail["ast"] is None
            assert detail["record"]["record_kind"] == "crosswalk" and detail["record"]["row_sha256"] == digest
            values = {claim["raw_value"] for claim in detail["identifiers"]}
            if raw is None:
                assert not values
                assert [flag["rule_code"] for flag in detail["quality_flags"]] == ["missing_reported_value"]
            else:
                assert raw in values

        def ast(**filters):
            return ok(browse(auth_lab, client, "/ast-observations", release_id=publication["ast"], **filters))["items"]

        observations = ast()
        assert len(observations) == 12
        assert all(item["record"]["record_kind"] == "ast" for item in observations)
        assert [(item["parse_status"], item["parsed_comparator"], item["parsed_value"]) for item in observations] == [
            ("scalar", "=", "4"), ("scalar", "=", "4"), ("censored", ">", "16"), ("censored", "<", "0.25"),
            ("compound", None, None), ("compound", None, None), ("ambiguous", None, None), ("missing", None, None),
            ("missing", None, None), ("unparsed", None, None), ("ambiguous", None, None), ("scalar", "=", "4"),
        ]
        assert observations[3]["phenotype_raw"] is None and observations[3]["sign_raw"] == "<"
        assert observations[4]["measurement_raw"] == "<=8/4" and observations[4]["sign_raw"] == "<="
        assert observations[5]["phenotype_raw"] == observations[5]["standard_raw"] == "NA"
        assert observations[5]["measurement_raw"] == "8/4"
        assert observations[6]["measurement_raw"] == "==6" and observations[6]["phenotype_raw"] == ""
        assert observations[7]["measurement_raw"] == "" and observations[8]["measurement_raw"] is None
        assert observations[9]["measurement_raw"] == "Infinity"
        assert observations[10]["measurement_raw"] == ">8" and observations[10]["sign_raw"] == "<"
        assert observations[0]["test_date_raw"] == "2026-02" and observations[0]["standard_year_raw"] == "v1"
        assert ast(phenotype_raw="") == [observations[i] for i in (0, 1, 6)]
        assert ast(antibiotic_raw="synthetic-agent-b", phenotype_raw="NA") == [observations[5]]
        for label in ("Synthetic-agent-b", "synthetic-agent-b ", " synthetic-agent-b", "synthetic-agent"):
            assert ast(antibiotic_raw=label) == []
        detail = ok(browse(auth_lab, client, f"/records/{observations[3]['record']['id']}"))
        assert detail["ast"] == observations[3] and detail["genome"] is None
