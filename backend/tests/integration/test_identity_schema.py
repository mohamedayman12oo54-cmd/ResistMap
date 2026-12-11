from uuid import uuid4

import psycopg
from psycopg.types.json import Jsonb
import pytest

from app.modules.identity.service import MATCH_REASON
from test_evidence_reads import ok
from test_identity import created, identity, library

pytestmark = pytest.mark.integration

INSERT_LINK = (
    "INSERT INTO public.identity_links (id,investigation_id,left_claim_id,right_claim_id,basis,supersedes_id) "
    "VALUES (%s,%s,%s,%s,%s,%s)"
)
INSERT_INV = (
    "INSERT INTO public.identity_investigations "
    "(id,anchor_record_id,method,method_version,scope_snapshot_ids,outcome,created_by) "
    "VALUES (%s,%s,'exact_text','1.0.0',%s,'not_checked',%s)"
)


def test_actual_identity_grants_and_scope_checks(identity, library):
    lab = identity.evidence
    releases, records = library
    anchor, release = records["genome"][0], releases["genome"]
    with lab.connect("backup") as db:
        actor = db.execute("SELECT id FROM public.users WHERE username=%s", (lab.actor,)).fetchone()[0]
        assert db.execute("SELECT count(*) FROM public.identity_links").fetchone() == (0,)
        with pytest.raises(psycopg.errors.InsufficientPrivilege) as failure:
            db.execute(INSERT_INV, (uuid4(), anchor, [release], actor))
        assert failure.value.sqlstate == "42501"
    with lab.connect("runtime") as db:
        for invalid in ([], [release, release], [release, None], [release, uuid4()], [[release]]):
            with pytest.raises(psycopg.errors.CheckViolation) as failure, db.transaction():
                db.execute(INSERT_INV, (uuid4(), anchor, invalid, actor))
            assert failure.value.sqlstate == "23514"
        db.execute(INSERT_INV, (uuid4(), anchor, [release], actor))
        assert db.execute("SELECT public.rm_lock_evidence_release(%s)", (release,)).fetchone() == (True,)
        for statement in (
            "UPDATE public.identity_investigations SET reason='synthetic'",
            "DELETE FROM public.identity_investigations",
            "TRUNCATE public.identity_investigations, public.identity_links",
            "UPDATE public.identity_links SET status='verified'",
            "DELETE FROM public.identity_links",
            "TRUNCATE public.identity_links",
            "ALTER TABLE public.identity_links ADD COLUMN forbidden integer",
            "UPDATE public.dataset_releases SET source_kind='real'",
            "SELECT public.rm_evidence_operator('synthetic')",
            "SELECT public.rm_evidence_import_audit(NULL,NULL,NULL,NULL,NULL)",
            "INSERT INTO public.identity_links (status) VALUES ('verified')",
            "INSERT INTO public.identity_links (supersedes_id) VALUES (NULL)",
        ):
            with pytest.raises(psycopg.errors.InsufficientPrivilege) as failure, db.transaction():
                db.execute(statement)
            assert failure.value.sqlstate == "42501"
    with lab.connect("import") as db:
        for statement in ("SELECT id FROM public.identity_investigations",
                          "INSERT INTO public.identity_links DEFAULT VALUES"):
            with pytest.raises(psycopg.errors.InsufficientPrivilege) as failure, db.transaction():
                db.execute(statement)
            assert failure.value.sqlstate == "42501"
    with lab.connect("migration") as db:
        constraints = db.execute(
            "SELECT pg_get_constraintdef(oid) FROM pg_constraint "
            "WHERE conrelid IN ('public.identity_links'::regclass,'public.identity_investigations'::regclass) "
            "AND contype='f' ORDER BY conname",
        ).fetchall()
        assert len(constraints) == 7
        assert all("CASCADE" not in constraint[0] for constraint in constraints)
        assert db.execute(
            "SELECT indexdef FROM pg_indexes WHERE indexname='uq_identity_link_supersedes'"
        ).fetchone()[0].endswith("WHERE (supersedes_id IS NOT NULL)")
        assert db.execute(
            "SELECT count(*) FROM pg_constraint WHERE conrelid='public.ast_observations'::regclass "
            "AND contype='f' AND confrelid='public.genome_metadata'::regclass"
        ).fetchone() == (0,)


def test_database_candidate_orientation_authority_and_supersession(identity, library):
    lab = identity.evidence
    releases, records = library
    with identity.auth.client() as client:
        headers = identity.login(client)
        first = created(identity.create(client, headers, records["ast"][2], [releases["crosswalk"]]))
        other = created(identity.create(client, headers, records["ast"][2], [releases["crosswalk"]]))
        different_scope = created(identity.create(client, headers, records["ast"][2], [releases["genome"]]))
        link, = first["links"]
        inv, predecessor, left, right = (first["id"], link["id"], link["left_claim_id"], link["right_claim_id"])
        basis = Jsonb(link["basis"])
        with lab.connect("migration") as db:
            extra = uuid4()
            db.execute(
                "INSERT INTO public.identifier_claims (id,source_record_id,field_name,namespace,raw_value) "
                "VALUES (%s,%s,'synthetic-same-occurrence','fictional-genome','562.56900')", (extra, records["ast"][2]),
            )
        with lab.connect("runtime") as db:
            attempt = (
                "INSERT INTO public.identity_links (id,investigation_id,left_claim_id,right_claim_id,basis) "
                "VALUES (%s,%s,%s,%s,%s)"
            )
            bad_basis = Jsonb({**link["basis"], "reason": "unapproved-raw-canary"})
            for values in ((uuid4(), inv, right, left, basis), (uuid4(), inv, left, extra, basis),
                           (uuid4(), inv, left, left, basis), (uuid4(), inv, left, right, bad_basis),
                           (uuid4(), different_scope["id"], left, right, basis)):
                with pytest.raises(psycopg.errors.CheckViolation) as failure, db.transaction():
                    db.execute(attempt, values)
                assert failure.value.sqlstate == "23514"
        with lab.connect("migration") as db:
            self_ref, a, b = uuid4(), uuid4(), uuid4()
            for target in ((self_ref, inv, left, right, basis, self_ref),
                           (uuid4(), other["id"], left, right, basis, predecessor),
                           (uuid4(), inv, extra, right, basis, predecessor),
                           (a, inv, left, right, basis, b)):
                with pytest.raises(psycopg.errors.CheckViolation) as failure, db.transaction():
                    db.execute(INSERT_LINK, target)
                assert failure.value.sqlstate == "23514"
            for status in ("verified", "rejected"):
                with pytest.raises(psycopg.errors.CheckViolation) as failure, db.transaction():
                    db.execute(
                        "INSERT INTO public.identity_links (id,investigation_id,left_claim_id,right_claim_id,basis,status,authority_ref) "
                        "VALUES (%s,%s,%s,%s,%s,%s,'fabricated-authority')", (uuid4(), inv, left, right, basis, status),
                    )
                assert failure.value.sqlstate == "23514"
            assert db.execute("SELECT count(*) FROM public.identity_links WHERE id=ANY(%s)", ([a, b],)).fetchone() == (0,)
            new = uuid4()
            db.execute(INSERT_LINK, (new, inv, left, right, basis, predecessor))
            # A separate transaction contends with the incumbent unique claim
            # on this history predecessor before the new assessment is visible.
            with lab.connect("migration") as competitor:
                competitor.execute("SET LOCAL lock_timeout='150ms'")
                with pytest.raises(psycopg.errors.LockNotAvailable) as blocked, competitor.transaction():
                    competitor.execute(INSERT_LINK, (uuid4(), inv, left, right, basis, predecessor))
                assert blocked.value.sqlstate == "55P03"
        with lab.connect("migration") as db:
            with pytest.raises(psycopg.errors.UniqueViolation) as denied, db.transaction():
                db.execute(INSERT_LINK, (uuid4(), inv, left, right, basis, predecessor))
            assert denied.value.sqlstate == "23505" and denied.value.diag.constraint_name == "uq_identity_link_supersedes"
        history = ok(identity.get(client, inv))["links"]
        assert {item["id"]: item["supersedes_id"] for item in history} == {predecessor: None, str(new): predecessor}
        assert {item["status"] for item in history} == {"suggested"}
        assert not any(item["status"] == "verified" for item in history)
