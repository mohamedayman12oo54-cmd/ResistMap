from concurrent.futures import ThreadPoolExecutor
from threading import Event
from uuid import uuid4

import pytest
from sqlalchemy import event
from sqlalchemy.orm import Session

from app.modules.evidence.corrections import CANDIDATE_REASON
from app.modules.evidence.registration import change_rights

from test_evidence_reads import HIDDEN, browse, occurrences, ok, problem, publish

pytestmark = pytest.mark.integration


@pytest.mark.parametrize("event_name", ["before_cursor_execute", "after_cursor_execute"])
def test_real_concurrent_revocation_linearizes_at_snapshot(auth_lab, evidence_lab, event_name):
    lab = evidence_lab
    releases = publish(lab, "crosswalk", "genome")
    old = occurrences(lab, releases["genome"])[0][0]
    new = occurrences(lab, releases["crosswalk"])[0][0]
    correction, private_edge = uuid4(), uuid4()
    with lab.connect("migration") as db:
        # The sole pinned fixtures have distinct physical kinds. Build a test-only
        # cross-release edge under the guarded test owner to exercise the HTTP
        # visibility rule. The accepted correction CLI still requires same kind.
        for edge, target, reason in (
            (correction, new, CANDIDATE_REASON),
            (private_edge, occurrences(lab, releases["crosswalk"])[1][0], "private-correction-canary"),
        ):
            db.execute(
                "INSERT INTO public.source_corrections (id,old_record_id,new_record_id,status,reason,recorded_by) "
                "SELECT %s,%s,%s,'candidate',%s,id FROM public.users WHERE username=%s",
                (edge, old, target, reason, lab.actor),
            )

    snapshot_boundary, committed = Event(), Event()
    seen_runtime = []

    def pause_at_snapshot(conn, cursor, statement, params, context, many):
        if statement.startswith("SELECT pg_current_snapshot()") and not snapshot_boundary.is_set():
            seen_runtime.append((conn.engine.url.username, conn.engine.url.database))
            snapshot_boundary.set()
            assert committed.wait(5), "rights writer did not commit inside the verification window"

    with auth_lab.client() as client:
        assert auth_lab.login(client, lab.actor).status_code == 200
        engine = client.app.state.database.engine
        event.listen(engine, event_name, pause_at_snapshot)
        try:
            with ThreadPoolExecutor(max_workers=1) as executor:
                request = executor.submit(browse, auth_lab, client, f"/records/{old}")
                try:
                    assert snapshot_boundary.wait(5), "HTTP read did not reach its authorization point"
                    with Session(lab.migration) as tx, tx.begin():
                        change_rights(tx, "crosswalk", lab.actor, "view", "denied", lab.request_id())
                finally:
                    committed.set()
                payload = ok(request.result(timeout=5))
        finally:
            event.remove(engine, event_name, pause_at_snapshot)
        assert seen_runtime == [("rm_test_runtime", "resistmap_test")]
        expected = [str(correction)] if event_name == "after_cursor_execute" else []
        assert [row["id"] for row in payload["corrections"]] == expected
        assert str(private_edge) not in str(payload) and "private-correction-canary" not in str(payload)
        if expected:
            assert payload["corrections"][0]["new_record_id"] == str(new)
        else:
            assert str(new) not in str(payload)
        assert ok(browse(auth_lab, client, f"/records/{old}"))["corrections"] == []
        problem(browse(auth_lab, client, f"/records/{new}"), 404, *HIDDEN)
        problem(browse(auth_lab, client, "/records", release_id=releases["crosswalk"]), 404, *HIDDEN)
        permitted = ok(browse(auth_lab, client, "/releases", limit=1))
        assert [row["id"] for row in permitted["items"]] == [str(releases["genome"])]
        assert permitted["has_more"] is False


def test_locked_evidence_table_maps_to_sanitized_503(auth_lab, evidence_lab):
    lab = evidence_lab
    release = publish(lab, "ast")["ast"]
    with auth_lab.client(db_lock_timeout_ms=150) as client:
        assert auth_lab.login(client, lab.actor).status_code == 200
        with lab.connect("migration") as db:
            db.execute("LOCK TABLE public.source_records IN ACCESS EXCLUSIVE MODE")
            problem(browse(auth_lab, client, "/records", release_id=release), 503, "DEPENDENCY_UNAVAILABLE")
        assert len(ok(browse(auth_lab, client, "/records", release_id=release))["items"]) == 12
