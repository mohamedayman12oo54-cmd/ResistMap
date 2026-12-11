from uuid import uuid4

import psycopg
import pytest

from test_evidence_reads import occurrences
from test_research_cases import cases
from test_reviews import attach, new_case, reviewed_case, reviews

pytestmark = pytest.mark.integration

INSERT_NOTE = (
    "INSERT INTO public.review_notes (id,case_id,author_id,note_type,body,supersedes_id) "
    "VALUES (%s,%s,%s,%s,'Synthetic constraint fixture',%s)"
)
APPEND = "SELECT public.rm_append_review_note(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s::uuid[])"


def arguments(case, owner, evidence=(), *, kind="interpretation", predecessor=None, key=None):
    return (key or uuid4(), case, owner, kind, "Synthetic constraint fixture",
            None, None, None, predecessor, list(evidence))


def test_review_sqlstate_composite_history_and_required_evidence(reviews, reviewed_case):
    lab = reviews
    owner, owner_id, releases, case, _, ast, _ = reviewed_case
    other, other_id = lab.auth.create("other")
    with lab.signed_in(other) as (client, headers):
        foreign, etag = new_case(lab, client, headers)
        foreign_att, _ = attach(lab, client, headers, foreign, etag, occurrences(lab.evidence, releases["ast"])[0][0])
    foreign_note = arguments(foreign, other_id, [foreign_att])
    original = arguments(case, owner_id, [ast])
    successor = arguments(case, owner_id, [ast], predecessor=original[0])
    with lab.auth.connect("runtime") as runtime:
        for args in (foreign_note, original, successor):
            assert runtime.execute(APPEND, args).fetchone()[0].tzinfo is not None

    self_id = uuid4()
    for args, code, name in (
        (arguments(case, owner_id, [foreign_att]), "23503", "fk_review_evidence_attachment"),
        (arguments(case, owner_id, [ast, ast]), "23505", "review_evidence_pkey"),
        (arguments(case, owner_id, [ast], predecessor=foreign_note[0]), "23503", "fk_review_note_predecessor"),
        (arguments(case, owner_id, [ast], predecessor=self_id, key=self_id), "23514", "ck_review_no_self"),
        (arguments(case, other_id, [ast], predecessor=original[0]), "23514", "ck_review_predecessor_identity"),
        (arguments(case, owner_id, [ast], kind="discordance", predecessor=original[0]),
         "23514", "ck_review_predecessor_identity"),
        (arguments(case, owner_id, [ast], predecessor=original[0]), "23505", "uq_review_note_successor"),
    ):
        with pytest.raises(psycopg.Error) as failure, lab.auth.connect("runtime") as db:
            db.execute(APPEND, args)
        assert (failure.value.sqlstate, failure.value.diag.constraint_name) == (code, name)
        if args[0] != self_id:
            with lab.auth.connect("backup") as db:
                assert db.execute("SELECT 1 FROM public.review_notes WHERE id=%s", (args[0],)).fetchone() is None
                assert db.execute("SELECT 1 FROM public.review_evidence WHERE note_id=%s", (args[0],)).fetchone() is None

    required = arguments(case, owner_id)
    with pytest.raises(psycopg.Error) as failure, lab.auth.connect("runtime") as db:
        assert db.execute(APPEND, required).fetchone()[0] is not None
        assert db.execute("SELECT 1 FROM public.review_notes WHERE id=%s", (required[0],)).fetchone() == (1,)
        db.commit()
    assert (failure.value.sqlstate, failure.value.diag.constraint_name) == ("23514", "review_required_evidence")

    with pytest.raises(psycopg.Error) as failure, lab.auth.connect("migration") as db:
        db.execute("INSERT INTO public.review_evidence VALUES (%s,%s,%s)", (foreign, original[0], foreign_att))
    assert (failure.value.sqlstate, failure.value.diag.constraint_name) == ("23503", "fk_review_evidence_note")

    left, right = uuid4(), uuid4()
    with pytest.raises(psycopg.Error) as failure, lab.auth.connect("migration") as db:
        db.execute(INSERT_NOTE + ", (%s,%s,%s,%s,'Synthetic cycle fixture',%s)",
                   (left, case, owner_id, "comment", right, right, case, owner_id, "comment", left))
    assert (failure.value.sqlstate, failure.value.diag.constraint_name) == ("23503", "fk_review_note_predecessor")
    with lab.auth.connect("backup") as db:
        assert db.execute("SELECT count(*) FROM public.review_notes WHERE case_id=%s", (case,)).fetchone() == (2,)
        assert db.execute("SELECT count(*) FROM public.review_evidence WHERE case_id=%s", (case,)).fetchone() == (2,)
    print("Review constraints at execution/commit: 23503, 23505, 23514; atomic reference set, no orphan rows")


@pytest.mark.parametrize(("role", "statement"), [
    ("runtime", "INSERT INTO public.review_notes DEFAULT VALUES"),
    ("runtime", "UPDATE public.review_notes SET body='altered' WHERE false"),
    ("runtime", "DELETE FROM public.review_notes WHERE false"),
    ("runtime", "TRUNCATE public.review_notes"),
    ("runtime", "ALTER TABLE public.review_notes ADD COLUMN unexpected text"),
    ("runtime", "INSERT INTO public.review_evidence DEFAULT VALUES"),
    ("runtime", "UPDATE public.review_evidence SET case_id=NULL WHERE false"),
    ("runtime", "DELETE FROM public.review_evidence WHERE false"),
    ("import", "SELECT * FROM public.review_notes LIMIT 0"),
    ("import", "SELECT * FROM public.review_evidence LIMIT 0"),
    ("backup", "INSERT INTO public.review_notes DEFAULT VALUES"),
    ("backup", "DELETE FROM public.review_evidence WHERE false"),
    ("backup", "SELECT public.rm_append_review_note(NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL)"),
    ("import", "SELECT public.rm_append_review_note(NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL)"),
])
def test_review_restricted_privileges(dedicated_test, role, statement):
    _, connect = dedicated_test
    with pytest.raises(psycopg.errors.InsufficientPrivilege) as failure, connect(role) as db:
        db.execute(statement)
    assert failure.value.sqlstate == "42501"


def test_review_owner_and_absence_of_optional_storage(dedicated_test):
    _, connect = dedicated_test
    with connect("migration") as db:
        names = dict(db.execute(
            "SELECT relname,pg_get_userbyid(relowner) FROM pg_class "
            "WHERE relnamespace='public'::regnamespace AND relkind='r'",
        ))
        assert len(names) == 21 and all(names[name] == "rm_test_migration" for name in ("review_notes", "review_evidence"))
        for optional in ("genomic_findings", "model_versions", "predictions", "disputes", "dispute_notes", "reports"):
            assert optional not in names
        expected = ("rm_test_migration", True, ["search_path=pg_catalog"], True, False, False)
        assert db.execute(
            "SELECT pg_get_userbyid(proowner),prosecdef,proconfig,"
            "has_function_privilege('rm_test_runtime',oid,'EXECUTE'),"
            "has_function_privilege('rm_test_import',oid,'EXECUTE'),"
            "has_function_privilege('rm_test_backup',oid,'EXECUTE') FROM pg_proc "
            "WHERE pronamespace='public'::regnamespace AND proname='rm_append_review_note'",
        ).fetchone() == expected
    for role in ("runtime", "backup"):
        with connect(role) as db:
            for table in ("review_notes", "review_evidence"):
                assert db.execute("SELECT has_table_privilege(%s,'SELECT')", (f"public.{table}",)).fetchone() == (True,)
