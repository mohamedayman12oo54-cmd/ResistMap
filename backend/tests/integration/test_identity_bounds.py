from dataclasses import replace
from uuid import uuid4

import pytest
from sqlalchemy import event

from app.modules.evidence import queries
from app.modules.evidence.fixtures import approved_fixture
from test_evidence_reads import ok, problem
from test_identity import created, identity, library

pytestmark = pytest.mark.integration


@pytest.mark.parametrize(("left_count", "right_count"), [(1, 199), (2, 100), (1, 201), (2, 150)])
def test_pair_cap_counts_distinct_claim_pairs(identity, library, left_count, right_count):
    lab, auth = identity.evidence, identity.auth
    releases, records = library
    anchor, candidate = records["crosswalk"][3], records["genome"][0]
    expected = {}
    with lab.connect("migration") as db:
        # The test owner adds deterministic synthetic claim occurrences only to
        # the existing disposable fixture rows, preserving the production catalog.
        for side, record, count in (("left", anchor, left_count), ("right", candidate, right_count)):
            keys = [uuid4() for _ in range(count)]
            expected[side] = {str(key) for key in keys}
            with db.cursor() as cursor:
                cursor.executemany(
                    "INSERT INTO public.identifier_claims (id,source_record_id,field_name,namespace,raw_value,ordinal) "
                    "VALUES (%s,%s,'test-only-cap-slot','test-only-cap-namespace','synthetic-exact-cap',%s)",
                    [(key, record, ordinal) for ordinal, key in enumerate(keys, 1)],
                )
    with auth.client() as client:
        headers = identity.login(client)
        sql_calls = []

        def capture(conn, cursor, statement, params, context, many):
            if " AS candidate_claim " in statement:
                sql_calls.append((statement, params))

        engine = client.app.state.database.engine
        event.listen(engine, "before_cursor_execute", capture)
        try:
            before = identity.state()
            response = identity.create(client, headers, anchor, [releases["genome"]])
        finally:
            event.remove(engine, "before_cursor_execute", capture)

        query, bound = sql_calls[0]
        assert len(sql_calls) == 1 and " LIMIT " in query and 201 in bound.values()
        with lab.connect("runtime") as db:
            plan = db.execute("EXPLAIN (FORMAT JSON) " + query, bound).fetchone()[0][0]["Plan"]
        assert plan["Node Type"] == "Limit"
        print(f"Identity EXPLAIN at synthetic pair count {left_count * right_count}: {plan['Node Type']}")

        if left_count * right_count > 200:
            problem(response, 422, "SCOPE_TOO_BROAD", "Investigation exceeds the diagnostic scope limit")
            assert identity.state() == before
            with lab.connect("backup") as db:
                assert db.execute(
                    "SELECT count(*) FROM public.audit_events WHERE request_id=%s AND outcome='success'",
                    (response.headers["X-Request-ID"],),
                ).fetchone() == (0,)
            assert "no_match_in_scope" not in response.text
        else:
            result = created(response)
            assert result["outcome"] == "candidates_found"
            pairs = {(link["left_claim_id"], link["right_claim_id"]) for link in result["links"]}
            assert pairs == {(left, right) for left in expected["left"] for right in expected["right"]}
            assert len(result["links"]) == len(pairs) == left_count * right_count
            assert ok(identity.get(client, result["id"])) == result


def test_scope_limit_uses_validated_fifty_releases(identity, library, monkeypatch):
    lab = identity.evidence
    releases, records = library
    fixture = approved_fixture("genome")
    extensions = []
    targets = [releases["genome"]]
    with lab.connect("migration") as db:
        source = db.execute("SELECT source_id FROM public.dataset_releases WHERE id=%s", (targets[0],)).fetchone()[0]
        actor = db.execute("SELECT id FROM public.users WHERE username=%s", (lab.actor,)).fetchone()[0]
        for index in range(49):
            release, run = uuid4(), uuid4()
            snapshot = f"test-only-empty-scope-{index}"
            extensions.append(replace(fixture, snapshot=snapshot, expected={"source": 0}))
            targets.append(release)
            db.execute(
                "INSERT INTO public.dataset_releases (id,source_id,snapshot_key,file_name,file_sha256,source_kind) "
                "VALUES (%s,%s,%s,%s,%s,'synthetic')", (release, source, snapshot, fixture.basename, fixture.digest),
            )
            db.execute(
                "INSERT INTO public.import_runs(id,release_id,actor_id,parser_version,status) VALUES (%s,%s,%s,%s,'started')",
                (run, release, actor, fixture.parser),
            )
            db.execute("UPDATE public.import_runs SET status='succeeded',finished_at=now(),row_count=0 WHERE id=%s",
                       (run,))
            for operation in ("view", "analyze"):
                db.execute(
                    "INSERT INTO public.usage_decisions "
                    "(id,release_id,purpose,operation,audience,status,authority_label,basis_ref,recorded_by) "
                    "VALUES (%s,%s,'engineering_demo',%s,'internal_engineering','allowed',%s,%s,%s)",
                    (uuid4(), release, operation, fixture.authority, fixture.basis, actor),
                )

    # This test-only catalog override preserves the same production query,
    # authority evaluator, restricted runtime and commit path.
    catalog = queries.catalog()
    monkeypatch.setattr(queries, "catalog", lambda: (*catalog, *extensions))
    with identity.auth.client() as client:
        headers = identity.login(client)
        checked = created(identity.create(client, headers, records["crosswalk"][2], targets[::-1]))
        assert checked["scope_snapshot_ids"] == list(map(str, sorted(targets)))
        assert checked["outcome"] == "no_match_in_scope" and checked["links"] == []
        assert ok(identity.get(client, checked["id"])) == checked
        problem(identity.create(client, headers, records["crosswalk"][2], [*targets, uuid4()]),
                422, "VALIDATION_FAILED")
