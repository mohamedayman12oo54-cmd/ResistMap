from uuid import uuid4

from alembic.autogenerate import compare_metadata
from alembic.migration import MigrationContext
import psycopg
from psycopg import sql
import pytest

from app.core.models import Base
from app.modules.evidence.fixtures import approved_fixture
from app.modules.research.models import RESEARCH_TABLES
from test_evidence_reads import HIDDEN, occurrences, ok, problem, publish, revoke
from test_research_cases import cases, reject_insert

pytestmark = pytest.mark.integration


@pytest.fixture
def scenario(cases):
    lab = cases.evidence
    release = publish(lab, "genome")["genome"]
    records = [row[0] for row in occurrences(lab, release)]
    with cases.signed_in(lab.actor) as (client, headers):
        response = cases.create(client, headers)
        assert response.status_code == 201
        case = response.json()["id"]
    return lab, release, records, case


def test_attach_versions_history_provenance_and_lost_response(cases, scenario):
    lab, release, records, case = scenario
    source_state = occurrences(lab, release)
    record = records[0]
    with cases.signed_in(lab.actor) as (client, headers):
        before = cases.state(case)
        problem(cases.attach(client, headers, case, record, None), 428, "PRECONDITION_REQUIRED")
        for malformed in ('1', '*', 'W/"1"', '"0"', '"01"', '"1", "2"', '"-2"'):
            problem(cases.attach(client, headers, case, record, malformed), 422, "VALIDATION_FAILED")
        repeated = cases.request(client, "POST", f"/cases/{case}/evidence", json={"source_record_id": str(record)},
                                 headers=[*headers.items(), ("If-Match", '"1"'), ("If-Match", '"2"')])
        problem(repeated, 422, "VALIDATION_FAILED")
        for payload in ({"source_record_id": "12"}, {"source_record_id": str(record), "added_by": str(uuid4())}):
            problem(cases.request(client, "POST", f"/cases/{case}/evidence", json=payload,
                                  headers={**headers, "If-Match": '"1"'}), 422, "VALIDATION_FAILED")
        problem(cases.attach(client, headers, case, record, '"' + "9" * 5000 + '"'), 412, "VERSION_CONFLICT")
        problem(cases.attach(client, headers, case, uuid4()), 404, *HIDDEN)
        assert cases.state(case) == before

        # An application-level transport discards the first successful response.
        assert cases.attach(client, headers, case, record).status_code == 201
        detail = cases.request(client, "GET", f"/cases/{case}")
        assert ok(detail)["version"] == 2 and detail.headers["ETag"] == '"2"'
        page = ok(cases.request(client, "GET", f"/cases/{case}/evidence"))
        attached, = page["items"]
        assert set(attached) == {"id", "case_id", "source_record_id", "added_at", "removed_at"}
        assert attached["removed_at"] is None and attached["source_record_id"] == str(record)
        assert page["has_more"] is False
        problem(cases.attach(client, headers, case, record), 412, "VERSION_CONFLICT")
        problem(cases.attach(client, headers, case, record, '"2"'), 409, "STATE_CONFLICT")
        metadata, rows, audits = cases.state(case)
        assert metadata[0] == 2 and metadata[1] >= before[0][1]
        assert len(rows) == 1 and str(rows[0][0]) == attached["id"]
        assert {action for action, outcome, actor, target, values in audits if outcome == "success" and values == {}} == {
            "case_create", "case_attach",
        }
        assert all(actor == rows[0][2] for _, _, actor, _, _ in audits)
        with lab.connect("migration") as db:
            db.execute("UPDATE public.case_evidence SET removed_at=now(),removed_by=added_by WHERE id=%s", (rows[0][0],))
        assert not ok(cases.request(client, "GET", f"/cases/{case}/evidence"))["items"]
        reattached = cases.attach(client, headers, case, record, '"2"')
        assert reattached.status_code == 201 and reattached.headers["ETag"] == '"3"'
        assert reattached.json()["id"] != attached["id"]
        assert len(cases.state(case)[1]) == 2
        assert occurrences(lab, release) == source_state


@pytest.mark.parametrize("mode", [
    "analyze", "view", "import_only", "unknown", "expired", "conflicting", "untrusted", "real", "digest",
])
def test_admin_attachment_requires_current_publication_and_both_grants(cases, scenario, mode):
    lab, release, records, case = scenario
    if mode in {"analyze", "view"}:
        revoke(lab, "genome", mode)
    else:
        suffix = " WHERE release_id=%s AND operation='analyze'"
        with lab.connect("migration") as db:
            if mode == "import_only":
                db.execute("DELETE FROM public.usage_decisions WHERE release_id=%s AND operation IN ('view','analyze')",
                           (release,))
            elif mode == "unknown":
                db.execute("UPDATE public.usage_decisions SET status='unknown'" + suffix, (release,))
            elif mode == "expired":
                db.execute("UPDATE public.usage_decisions SET expires_at=now()-interval '1 second'" + suffix, (release,))
            elif mode == "conflicting":
                db.execute("INSERT INTO public.usage_decisions "
                           "(id,release_id,purpose,operation,audience,status,authority_label,basis_ref,recorded_by) "
                           "SELECT %s,release_id,purpose,operation,audience,status,authority_label,basis_ref,recorded_by "
                           "FROM public.usage_decisions" + suffix, (uuid4(), release))
            elif mode == "untrusted":
                db.execute("UPDATE public.usage_decisions SET authority_label='unsupported-authority'" + suffix, (release,))
            elif mode == "real":
                db.execute("UPDATE public.dataset_releases SET source_kind='real' WHERE id=%s", (release,))
            else:
                db.execute("UPDATE public.dataset_releases SET file_sha256=repeat('a',64) WHERE id=%s", (release,))
    with cases.signed_in(lab.actor) as (client, headers):
        before = cases.state(case)
        if mode == "analyze":
            assert cases.request(client, "GET", f"/records/{records[0]}?purpose=engineering_demo").status_code == 200
        problem(cases.attach(client, headers, case, records[0]), 404, *HIDDEN)
        assert ok(cases.request(client, "GET", f"/cases/{case}/evidence"))["items"] == []
        assert cases.state(case) == before


@pytest.mark.parametrize("status", ["started", "failed"])
def test_attachment_checks_the_originals_successful_import_run(cases, scenario, status):
    lab, release, records, case = scenario
    run = uuid4()
    fixture = approved_fixture("genome")
    with lab.connect("migration") as db:
        db.execute(
            "INSERT INTO public.import_runs (id,release_id,actor_id,parser_version,status) "
            "SELECT %s,%s,id,%s,'started' FROM public.users WHERE username=%s",
            (run, release, fixture.parser, lab.actor),
        )
        if status == "failed":
            db.execute("UPDATE public.import_runs SET status='failed',finished_at=now(),error_code='ABANDONED' "
                       "WHERE id=%s", (run,))
        # The test owner simulates an inconsistent stored reference. The
        # production importer cannot insert this occurrence or rewrite its run.
        db.execute("UPDATE public.source_records SET import_run_id=%s WHERE id=%s", (run, records[0]))
    with cases.signed_in(lab.actor) as (client, headers):
        before = cases.state(case)
        problem(cases.attach(client, headers, case, records[0]), 404, *HIDDEN)
        assert cases.state(case) == before


def test_member_access_and_revoked_attachment_pagination(cases, scenario):
    lab, _, records, case = scenario
    other_release = publish(lab, "ast")["ast"]
    other = occurrences(lab, other_release)[0][0]
    contributor, contributor_id = cases.auth.create("contributor")
    viewer, viewer_id = cases.auth.create("viewer")
    with lab.connect("backup") as db:
        owner = db.execute("SELECT owner_id FROM public.research_cases WHERE id=%s", (case,)).fetchone()[0]
    cases.member(case, contributor_id, owner, "contributor")
    cases.member(case, viewer_id, owner, "viewer")
    with cases.signed_in(contributor) as (client, headers):
        for version, record in enumerate((records[0], other, records[1]), start=1):
            response = cases.attach(client, headers, case, record, f'"{version}"')
            assert response.status_code == 201 and response.headers["ETag"] == f'"{version+1}"'
    assert {row[2] for row in cases.state(case)[1]} == {contributor_id}
    with cases.signed_in(viewer) as (client, headers):
        problem(cases.attach(client, headers, case, records[2], '"4"'), 403, "FORBIDDEN")
        permitted = ok(cases.request(client, "GET", f"/cases/{case}/evidence"))
        assert len(permitted["items"]) == 3
        hidden_id = permitted["items"][1]["id"]
        revoke(lab, "ast", "analyze")
        for offset in (0, 1, 1_000_000):
            response = cases.request(client, "GET", f"/cases/{case}/evidence", params={"limit": 1, "offset": offset})
            page = ok(response)
            assert str(other) not in response.text and hidden_id not in response.text
            assert [row["source_record_id"] for row in page["items"]] == (
                [str(records[offset])] if offset < 2 else []
            )
            assert page["has_more"] is (offset == 0)
        assert len(cases.state(case)[1]) == 3


@pytest.mark.parametrize("failure", ["attachment", "audit"])
def test_attachment_and_audit_rollback(cases, scenario, failure):
    lab, _, records, case = scenario
    with cases.signed_in(lab.actor) as (client, headers):
        before = cases.state(case)
        if failure == "attachment":
            table, condition = "case_evidence", sql.SQL("NEW.case_id={}::uuid").format(sql.Literal(case))
        else:
            table, condition = "audit_events", sql.SQL("NEW.action='case_attach' AND NEW.outcome='success'")
        with reject_insert(cases, table, condition):
            response = cases.attach(client, headers, case, records[0])
            problem(response, 500, "INTERNAL_ERROR")
            assert "ETag" not in response.headers
        assert cases.state(case) == before
        with lab.connect("backup") as db:
            assert db.execute("SELECT outcome,resource_id,metadata FROM public.audit_events WHERE request_id=%s",
                              (response.headers["X-Request-ID"],)).fetchall() == [("failed", None, {})]
        assert cases.attach(client, headers, case, records[0]).headers["ETag"] == '"2"'


def test_research_schema_constraints_and_runtime_grants(cases, scenario):
    lab, release, records, case = scenario
    with lab.connect("runtime") as db:
        assert db.execute("SELECT public.rm_lock_evidence_release(%s)", (release,)).fetchone() == (True,)
        assert db.execute("SELECT public.rm_lock_evidence_release(%s)", (uuid4(),)).fetchone() == (False,)
        for statement in (
            "UPDATE public.research_cases SET owner_id=id",
            "UPDATE public.research_cases SET id=id", "UPDATE public.research_cases SET created_at=now()",
            "UPDATE public.research_cases SET purpose='engineering_demo'", "DELETE FROM public.research_cases",
            "INSERT INTO public.case_members DEFAULT VALUES", "UPDATE public.case_members SET revoked_at=now()",
            "UPDATE public.case_evidence SET removed_at=now()", "DELETE FROM public.case_evidence",
            "UPDATE public.dataset_releases SET registered_at=now()", "SELECT public.rm_evidence_operator('synthetic')",
            "SELECT public.rm_evidence_import_audit(NULL,NULL,NULL,NULL,NULL)",
        ):
            with pytest.raises(psycopg.errors.InsufficientPrivilege) as denial, db.transaction():
                db.execute(statement)
            assert denial.value.sqlstate == "42501"
    with lab.connect("import") as db:
        with pytest.raises(psycopg.errors.InsufficientPrivilege) as denial:
            db.execute("INSERT INTO public.research_cases DEFAULT VALUES")
        assert denial.value.sqlstate == "42501"
    with lab.connect("backup") as db:
        assert db.execute("SELECT count(*) FROM public.case_members").fetchone() is not None
        with pytest.raises(psycopg.errors.InsufficientPrivilege) as denial:
            db.execute("UPDATE public.research_cases SET version=42")
        assert denial.value.sqlstate == "42501"
    with lab.connect("migration") as db:
        keys = db.execute("SELECT pg_get_constraintdef(oid) FROM pg_constraint WHERE conname IN "
                          "('case_members_pkey','uq_case_evidence_identity')").fetchall()
        assert set(keys) == {("PRIMARY KEY (case_id, user_id)",), ("UNIQUE (case_id, id)",)}
        owner, = db.execute("SELECT owner_id FROM public.research_cases WHERE id=%s", (case,)).fetchone()
        for statement, params in (
            ("UPDATE public.research_cases SET version=0 WHERE id=%s", (case,)),
            ("UPDATE public.research_cases SET status='approved' WHERE id=%s", (case,)),
            ("INSERT INTO public.case_members (case_id,user_id,added_by,access_level) VALUES (%s,%s,%s,'admin')",
             (case, owner, owner)),
            ("INSERT INTO public.case_evidence (id,case_id,source_record_id,added_by,removed_at) "
             "VALUES (%s,%s,%s,%s,now())", (uuid4(), case, records[0], owner)),
        ):
            with pytest.raises(psycopg.errors.CheckViolation) as denial, db.transaction():
                db.execute(statement, params)
            assert denial.value.sqlstate == "23514"


def test_research_models_match_migrated_postgresql_catalog(cases):
    tables = {model.__tablename__ for model in RESEARCH_TABLES}

    def include(item, name, kind, reflected, compare_to):
        table = item if kind == "table" else getattr(item, "table", None)
        return table is not None and table.name in tables

    with cases.evidence.migration.connect() as conn:
        context = MigrationContext.configure(conn, opts={
            "include_schemas": True, "include_object": include, "version_table_schema": "public",
            "compare_type": True, "compare_server_default": True,
        })
        assert compare_metadata(context, Base.metadata) == []
