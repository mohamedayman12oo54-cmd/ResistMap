from uuid import uuid4

import psycopg
import pytest

from test_disputes import dispute_state, disputes, trail
from test_research_cases import cases
from test_reviews import body, created, new_case, note, reviewed_case, reviews

pytestmark = pytest.mark.integration
APPEND = "SELECT public.rm_append_dispute(%s,%s,%s,%s,%s::uuid[])"
INSERT = "INSERT INTO public.disputes (id,case_id,opened_by,reason,status) VALUES (%s,%s,%s,%s,%s)"
LINK = "INSERT INTO public.dispute_notes (case_id,dispute_id,note_id) VALUES (%s,%s,%s)"


def test_dispute_composite_foreign_keys_arrays_and_commit_guard(disputes, trail):
    lab, t = disputes, trail
    with lab.signed_in(t.owner) as (client, headers):
        foreign_case, v = new_case(lab, client, headers)
        foreign_note, v = created(note(lab, client, headers, foreign_case, v, body()))
        second_foreign, _ = created(note(lab, client, headers, foreign_case, v, body()))
    first_id, second_id = t.note_ids
    before = dispute_state(lab, t.case)

    def append(target, options, reason="Synthetic stored reason"):
        with lab.auth.connect("runtime") as db:
            return db.execute(APPEND, (target, t.case, t.owner_id, reason, options)).fetchone()[0]

    for options, state, constraint in (
        (None, "23514", "dispute_note_array"),
        ([], "23514", "dispute_note_array"),
        ([first_id], "23514", "dispute_note_array"),
        ([first_id, first_id], "23514", "dispute_note_array"),
        ([first_id, None], "23514", "dispute_note_array"),
        ([str(uuid4()) for _ in range(101)], "23514", "dispute_note_array"),
        ([[first_id, second_id], [second_id, first_id]], "23514", "dispute_note_array"),
        (f"[0:1]={{{first_id},{second_id}}}", "23514", "dispute_note_array"),
        ([first_id, str(uuid4())], "23503", "fk_dispute_notes_note"),
        ([first_id, foreign_note["id"]], "23503", "fk_dispute_notes_note"),
    ):
        with pytest.raises(psycopg.Error) as error:
            append(uuid4(), options)
        assert (error.value.sqlstate, error.value.diag.constraint_name) == (state, constraint)

    for reason, status, constraint in (
        ("", "open", "ck_dispute_reason"),
        ("x" * 4001, "open", "ck_dispute_reason"),
        ("Synthetic", "resolved", "ck_dispute_open"),
    ):
        with pytest.raises(psycopg.Error) as failure, lab.auth.connect("migration") as db:
            db.execute(INSERT, (uuid4(), t.case, t.owner_id, reason, status))
        assert (failure.value.sqlstate, failure.value.diag.constraint_name) == ("23514", constraint)

    for count in (0, 1):
        with pytest.raises(psycopg.Error) as failure, lab.auth.connect("migration") as db:
            key = uuid4()
            db.execute(INSERT, (key, t.case, t.owner_id, "Synthetic commit check", "open"))
            if count:
                db.execute(LINK, (t.case, key, first_id))
            assert db.execute("SELECT 1 FROM public.disputes WHERE id=%s", (key,)).fetchone() == (1,)
            db.commit()
        assert (failure.value.sqlstate, failure.value.diag.constraint_name) == ("23514", "dispute_required_notes")
    assert dispute_state(lab, t.case) == before

    stored = uuid4()
    assert append(stored, t.note_ids).tzinfo is not None
    foreign_dispute = uuid4()
    with lab.auth.connect("runtime") as db:
        db.execute(APPEND, (foreign_dispute, foreign_case, t.owner_id, "Other case",
                            [foreign_note["id"], second_foreign["id"]]))
    for row, state, constraint in (
        ((t.case, stored, first_id), "23505", "dispute_notes_pkey"),
        ((foreign_case, stored, foreign_note["id"]), "23503", "fk_dispute_notes_dispute"),
        ((t.case, foreign_dispute, first_id), "23503", "fk_dispute_notes_dispute"),
    ):
        with pytest.raises(psycopg.Error) as failure, lab.auth.connect("migration") as db:
            db.execute(LINK, row)
        assert (failure.value.sqlstate, failure.value.diag.constraint_name) == (state, constraint)
    state = dispute_state(lab, t.case)
    assert len(state[1]) == 1 and len(state[2]) == 2 and state[0] == before[0]
    print("Dispute PostgreSQL SQLSTATEs: 23503 scope, 23505 duplicate, 23514 array, column, and commit-time cardinality")


@pytest.mark.parametrize(("role", "statement"), [
    ("runtime", "INSERT INTO public.disputes DEFAULT VALUES"),
    ("runtime", "INSERT INTO public.dispute_notes DEFAULT VALUES"),
    ("runtime", "UPDATE public.disputes SET status='open' WHERE false"),
    ("runtime", "UPDATE public.dispute_notes SET note_id=NULL WHERE false"),
    ("runtime", "DELETE FROM public.disputes WHERE false"),
    ("runtime", "DELETE FROM public.dispute_notes WHERE false"),
    ("runtime", "TRUNCATE public.disputes"),
    ("runtime", "TRUNCATE public.dispute_notes"),
    ("runtime", "ALTER TABLE public.disputes ADD COLUMN unexpected text"),
    ("import", "SELECT * FROM public.disputes LIMIT 0"),
    ("import", "SELECT * FROM public.dispute_notes LIMIT 0"),
    ("import", "SELECT public.rm_append_dispute(NULL,NULL,NULL,NULL,NULL)"),
    ("backup", "SELECT public.rm_append_dispute(NULL,NULL,NULL,NULL,NULL)"),
    ("backup", "INSERT INTO public.dispute_notes DEFAULT VALUES"),
])
def test_dispute_restricted_roles(dedicated_test, role, statement):
    _, connect = dedicated_test
    with pytest.raises(psycopg.errors.InsufficientPrivilege) as failure, connect(role) as db:
        db.execute(statement)
    assert failure.value.sqlstate == "42501"


def test_dispute_function_acl_and_optional_storage(dedicated_test):
    _, connect = dedicated_test
    with connect("migration") as db:
        names = dict(db.execute(
            "SELECT relname,pg_get_userbyid(relowner) FROM pg_class "
            "WHERE relnamespace='public'::regnamespace AND relkind='r'",
        ))
        assert len(names) == 23
        assert all(names[name] == "rm_test_migration" for name in ("disputes", "dispute_notes"))
        assert not {"genomic_findings", "predictions", "model_versions", "reports"} & names.keys()
        assert db.execute(
            "SELECT pg_get_userbyid(proowner),prosecdef,proconfig,"
            "has_function_privilege('rm_test_runtime',oid,'EXECUTE'),"
            "EXISTS(SELECT 1 FROM aclexplode(proacl) WHERE grantee=0 AND privilege_type='EXECUTE') "
            "FROM pg_proc WHERE pronamespace='public'::regnamespace AND proname='rm_append_dispute'",
        ).fetchone() == ("rm_test_migration", True, ["search_path=pg_catalog"], True, False)
    for role in ("runtime", "backup"):
        with connect(role) as db:
            assert db.execute("SELECT count(*) FROM public.disputes").fetchone() == (0,)
            assert db.execute("SELECT count(*) FROM public.dispute_notes").fetchone() == (0,)
