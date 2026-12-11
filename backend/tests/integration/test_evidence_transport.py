import logging
import socket
import subprocess
import sys
from uuid import uuid4

import httpx
from psycopg.types.json import Jsonb
import pytest

from test_evidence_reads import PAGES, PURPOSE, browse, occurrences, ok, problem, publish
from tools.verify_lifecycle import wait_for

pytestmark = pytest.mark.integration


def test_request_validation_and_safe_envelopes(auth_lab):
    target = uuid4()
    user, _ = auth_lab.create()
    with auth_lab.client() as client:
        assert auth_lab.login(client, user).status_code == 200
        for path in (*PAGES, f"/records/{target}"):
            base = {"release_id": str(target)} if path in {"/records", "/ast-observations"} else {}
            cases = [base, {**base, "purpose": "elsewhere"}, {**base, **PURPOSE, "extra": "private-query-value"},
                     [*base.items(), ("purpose", "engineering_demo"), ("purpose", "elsewhere")]]
            for params in cases:
                response = auth_lab.request(client, "GET", path, params=params)
                problem(response, 422, "VALIDATION_FAILED", "Invalid request fields")
                assert "private-query-value" not in response.text
        for path in PAGES:
            base = {"release_id": str(target)} if path in {"/records", "/ast-observations"} else {}
            for params in ({"limit": "0"}, {"limit": "101"}, {"limit": "1.0"}, {"limit": "1e1"},
                           {"limit": "+1"}, {"limit": " 1 "}, {"offset": "-1"},
                           {"offset": "1000001"}, {"offset": "1.0"}, {"limit": ["1", "2"]}):
                problem(browse(auth_lab, client, path, **base, **params), 422, "VALIDATION_FAILED")
        assert ok(browse(auth_lab, client, "/sources", limit="01"))["limit"] == 1
        for path in ("/records", "/ast-observations"):
            for invalid in (None, "123", target.hex, f"{{{target}}}"):
                params = {"release_id": invalid} if invalid is not None else {}
                problem(browse(auth_lab, client, path, **params), 422, "VALIDATION_FAILED")
        problem(browse(auth_lab, client, "/records/123"), 422, "VALIDATION_FAILED")
        problem(browse(auth_lab, client, "/records", release_id=target, record_kind="genomic"), 422, "VALIDATION_FAILED")
        for field in ("antibiotic_raw", "phenotype_raw"):
            problem(browse(auth_lab, client, "/ast-observations", release_id=target, **{field: "a" * 2001}),
                    422, "VALIDATION_FAILED")
        for raw in ("%ff", "%00", "%malformed"):
            response = auth_lab.request(client, "GET", f"/sources?purpose=engineering_demo&unknown={raw}")
            problem(response, 400, "INVALID_REQUEST", "Malformed query")
        problem(browse(auth_lab, client, "/sources", extra="a" * 4096), 400, "INVALID_REQUEST", "Query too large")


def test_rate_limit_uses_existing_per_user_budget(auth_lab):
    user, _ = auth_lab.create()
    with auth_lab.client(auth_requests_per_user_per_60s=1) as client:
        assert auth_lab.login(client, user).status_code == 200
        ok(browse(auth_lab, client, "/sources"))
        response = browse(auth_lab, client, "/releases")
        problem(response, 429, "RATE_LIMITED")
        assert int(response.headers["Retry-After"]) > 0


def test_native_loopback_login_and_all_explorer_routes(auth_lab, evidence_lab):
    lab = evidence_lab
    release = publish(lab, "ast")["ast"]
    record = occurrences(lab, release)[0][0]
    with socket.socket() as check:
        check.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        check.bind(("127.0.0.1", auth_lab.settings.api_port))
    process = subprocess.Popen(
        [sys.executable, "-B", "-m", "app.cli.serve", "--profile", "test"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    try:
        with httpx.Client(base_url=auth_lab.origin, timeout=5, trust_env=False) as client:
            wait_for(client, process, "live", 200)
            wait_for(client, process, "ready", 200)
            login = auth_lab.login(client, lab.actor)
            assert login.status_code == 200
            assert len(ok(browse(auth_lab, client, "/sources"))["items"]) == 1
            assert ok(browse(auth_lab, client, "/releases"))["items"][0]["id"] == str(release)
            assert ok(browse(auth_lab, client, "/records", release_id=release))["items"][0]["id"] == str(record)
            assert ok(browse(auth_lab, client, f"/records/{record}"))["ast"]["parsed_value"] == "4"
            assert len(ok(browse(auth_lab, client, "/ast-observations", release_id=release, phenotype_raw=""))["items"]) == 3
            logout = auth_lab.request(client, "POST", "/auth/logout", headers={
                "Origin": auth_lab.origin, "X-CSRF-Token": login.json()["csrf_token"],
            })
            assert logout.status_code == 204
            problem(browse(auth_lab, client, "/sources"), 401, "AUTH_REQUIRED")
    finally:
        process.terminate()
        process.wait(timeout=10)


def test_allowlists_and_invalid_stored_evidence_are_sanitized(auth_lab, evidence_lab, caplog):
    lab = evidence_lab
    release = publish(lab, "genome")["genome"]
    record, _, _ = occurrences(lab, release)[0]
    raw_canary, flag_canary, length_canary, query_canary = (
        "private-raw-canary", "private-flag-canary", "private-length-canary", "private-query-canary",
    )
    caplog.set_level(logging.INFO, logger="resistmap")
    with lab.connect("migration") as db:
        db.execute("UPDATE public.source_records SET raw_fields=%s WHERE id=%s", (Jsonb({"secret": raw_canary}), record))
        db.execute("UPDATE public.data_quality_flags SET details=%s WHERE source_record_id=%s",
                   (Jsonb({"secret": flag_canary}), record))
        account_hash = db.execute("SELECT password_hash FROM public.users WHERE username=%s", (lab.actor,)).fetchone()[0]
    with auth_lab.client() as client:
        assert auth_lab.login(client, lab.actor).status_code == 200
        with lab.connect("migration") as db:
            digest = db.execute(
                "SELECT token_hash FROM public.sessions JOIN public.users ON users.id=sessions.user_id WHERE username=%s",
                (lab.actor,),
            ).fetchone()[0]
        detail = browse(auth_lab, client, f"/records/{record}")
        ok(detail)
        invalid = browse(auth_lab, client, "/sources", unexpected=query_canary)
        problem(invalid, 422, "VALIDATION_FAILED")
        with lab.connect("migration") as db:
            db.execute("UPDATE public.genome_metadata SET organism_raw=%s WHERE source_record_id=%s",
                       (length_canary * 150, record))
        too_long = browse(auth_lab, client, f"/records/{record}")
        problem(too_long, 500, "INTERNAL_ERROR", "Unexpected application failure")
        with lab.connect("migration") as db:
            db.execute("DELETE FROM public.genome_metadata WHERE source_record_id=%s", (record,))
        missing = browse(auth_lab, client, f"/records/{record}")
        problem(missing, 500, "INTERNAL_ERROR", "Unexpected application failure")
        with lab.connect("migration") as db:
            db.execute("UPDATE public.source_records SET record_kind='ast' WHERE id=%s", (record,))
        wrong_kind = browse(auth_lab, client, f"/records/{record}")
        problem(wrong_kind, 500, "INTERNAL_ERROR", "Unexpected application failure")
    external = "\n".join([caplog.text, detail.text, invalid.text, too_long.text, missing.text, wrong_kind.text])
    for private in (raw_canary, flag_canary, length_canary, query_canary, account_hash, str(digest), str(record),
                    "raw_fields", "artifact_locator", "password_hash", "token_hash"):
        # An authorized record UUID is public on its successful DTO only.
        inspected = external.replace(detail.text, "") if private == str(record) else external
        assert private not in inspected
    assert "/api/v1/records/{record_id}" in caplog.text
