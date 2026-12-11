"""Actual PostgreSQL Output integrity and historical grant boundary."""
import json
from uuid import uuid4

import psycopg
from psycopg.types.json import Jsonb
import pytest

from app.modules.output.codec import digest
from app.modules.output.schemas import REFERENCE_KEYS, Snapshot
from test_disputes import disputes, trail
from test_evidence_reads import HIDDEN, ok, problem
from test_reports import create_report, output, output_state, report, reports
from test_research_cases import cases
from test_reviews import created, reviewed_case, reviews

pytestmark = pytest.mark.integration
REPORT_SQL = (
    "INSERT INTO public.research_reports "
    "(id,case_id,created_by,case_version,snapshot,snapshot_sha256,schema_version) VALUES (%s,%s,%s,%s,%s,%s,%s)"
)
DECISION_SQL = (
    "INSERT INTO public.disclosure_decisions "
    "(id,report_id,requested_by,purpose,audience,status,reason_codes,basis_refs,policy_version) "
    "VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)"
)


def test_output_roundtrip_constraints_and_corruption(output, trail):
    lab, t = output, trail
    with lab.signed_in(t.owner) as (client, headers):
        saved, _ = created(create_report(lab, client, headers, t.case, t.version))
        rid = saved["id"]
        snapshot = saved["snapshot"]
        reordered = {key: list(reversed(value)) for key, value in reversed(list(snapshot.items()))}
        assert digest(Snapshot.model_validate_json(json.dumps(reordered))) == saved["snapshot_sha256"]
        before = output_state(lab, t.case)
        for version, document, checksum, code in (
            (0, snapshot, saved["snapshot_sha256"], "23514"),
            (1, [], saved["snapshot_sha256"], "23514"),
            (1, {**snapshot, "invented": []}, saved["snapshot_sha256"], "23514"),
            (1, {**snapshot, "note_ids": [None]}, saved["snapshot_sha256"], "23514"),
            (1, snapshot, "INVALID", "23514"),
        ):
            with pytest.raises(psycopg.Error) as failure, lab.auth.connect("runtime") as db:
                db.execute(REPORT_SQL, (uuid4(), t.case, t.owner_id, version, Jsonb(document), checksum, "1.0.0"))
            assert failure.value.sqlstate == code
        for report_id, state, reasons, basis, code in (
            (uuid4(), "denied", ["REASON"], {"usage_decision_ids": [], "authority_refs": []}, "23503"),
            (rid, "invalid", ["REASON"], {"usage_decision_ids": [], "authority_refs": []}, "23514"),
            (rid, "denied", [None], {"usage_decision_ids": [], "authority_refs": []}, "23514"),
            (rid, "denied", ["x" * 101], {"usage_decision_ids": [], "authority_refs": []}, "23514"),
            (rid, "denied", ["REASON"], {"usage_decision_ids": {}, "authority_refs": []}, "23514"),
            (rid, "denied", ["REASON"], {"usage_decision_ids": [], "invented": []}, "23514"),
        ):
            with pytest.raises(psycopg.Error) as failure, lab.auth.connect("runtime") as db:
                db.execute(DECISION_SQL, (uuid4(), report_id, t.owner_id, "", "", state, Jsonb(reasons), Jsonb(basis), "1"))
            assert failure.value.sqlstate == code
        assert output_state(lab, t.case) == before
        with lab.auth.connect("migration") as db:
            db.execute("UPDATE public.research_reports SET schema_version='9' WHERE id=%s", (rid,))
        response = report(lab, client, t.case, rid)
        problem(response, 500, "INTERNAL_ERROR")
        assert saved["snapshot_sha256"] not in response.text
        with lab.auth.connect("migration") as db:
            db.execute("UPDATE public.research_reports SET schema_version='1.0.0',snapshot_sha256=%s WHERE id=%s",
                       ("0" * 64, rid))
        problem(report(lab, client, t.case, rid), 500, "INTERNAL_ERROR")
        problem(reports(lab, client, t.case), 500, "INTERNAL_ERROR")
        with lab.auth.connect("migration") as db:
            fictitious = {**snapshot, "source_record_ids": [str(uuid4())]}
            db.execute("UPDATE public.research_reports SET snapshot=%s,snapshot_sha256=%s WHERE id=%s", (
                Jsonb(fictitious), digest(Snapshot.model_validate_json(json.dumps(fictitious))), rid,
            ))
        problem(report(lab, client, t.case, rid), 404, *HIDDEN)
        assert ok(reports(lab, client, t.case))["items"] == []
    print("Output SQLSTATEs: 23503 foreign report, 23514 invalid manifest, version, digest or policy fields")


@pytest.mark.parametrize(("role", "statement"), [
    ("runtime", "UPDATE public.research_reports SET case_version=1 WHERE false"),
    ("runtime", "DELETE FROM public.research_reports WHERE false"),
    ("runtime", "TRUNCATE public.research_reports"),
    ("runtime", "ALTER TABLE public.research_reports ADD COLUMN unexpected text"),
    ("runtime", "UPDATE public.disclosure_decisions SET status='allowed' WHERE false"),
    ("runtime", "DELETE FROM public.disclosure_decisions WHERE false"),
    ("runtime", "TRUNCATE public.disclosure_decisions"),
    ("runtime", "SELECT basis_refs FROM public.disclosure_decisions LIMIT 0"),
    ("runtime", "INSERT INTO public.research_reports(created_at) VALUES (now())"),
    ("runtime", "INSERT INTO public.disclosure_decisions(created_at) VALUES (now())"),
    ("import", "SELECT * FROM public.research_reports LIMIT 0"),
    ("import", "SELECT * FROM public.disclosure_decisions LIMIT 0"),
    ("backup", "INSERT INTO public.research_reports DEFAULT VALUES"),
    ("backup", "INSERT INTO public.disclosure_decisions DEFAULT VALUES"),
])
def test_output_restricted_privileges(dedicated_test, role, statement):
    _, connect = dedicated_test
    with pytest.raises(psycopg.errors.InsufficientPrivilege) as failure, connect(role) as db:
        db.execute(statement)
    assert failure.value.sqlstate == "42501"


def test_output_catalog_and_backup_read(dedicated_test):
    _, connect = dedicated_test
    with connect("migration") as db:
        names = dict(db.execute("SELECT relname,pg_get_userbyid(relowner) FROM pg_class "
                                "WHERE relnamespace='public'::regnamespace AND relkind='r'"))
        assert len(names) == 25
        assert [names[key] for key in ("research_reports", "disclosure_decisions")] == ["rm_test_migration"] * 2
        assert not {"genomic_findings", "model_versions", "predictions"} & names.keys()
        for key in ("ix_reports_case_created", "ix_disclosures_report_created"):
            index = db.execute("SELECT pg_get_indexdef(%s::regclass)", (f"public.{key}",)).fetchone()[0]
            assert "created_at DESC, id" in index
    with connect("backup") as db:
        assert db.execute("SELECT count(*) FROM public.research_reports").fetchone() == (0,)
        assert db.execute("SELECT count(*) FROM public.disclosure_decisions").fetchone() == (0,)
