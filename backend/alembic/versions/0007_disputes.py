"""Install the immutable dispute trail.

Revision ID: 0007_disputes
Revises: 0006_reviews
"""
from alembic import context, op

revision = "0007_disputes"
down_revision = "0006_reviews"
branch_labels = None
depends_on = None

APPEND_SIGNATURE = "public.rm_append_dispute(uuid,uuid,uuid,text,uuid[])"
DDL = (
    """
    CREATE TABLE public.disputes (
        id uuid PRIMARY KEY,
        case_id uuid NOT NULL REFERENCES public.research_cases(id),
        opened_by uuid NOT NULL REFERENCES public.users(id),
        reason text NOT NULL CONSTRAINT ck_dispute_reason CHECK (char_length(reason) BETWEEN 1 AND 4000),
        status text DEFAULT 'open' NOT NULL CONSTRAINT ck_dispute_open CHECK (status = 'open'),
        opened_at timestamptz DEFAULT now() NOT NULL,
        CONSTRAINT uq_dispute_identity UNIQUE (case_id,id)
    )
    """,
    "CREATE INDEX ix_disputes_order ON public.disputes (case_id,opened_at,id)",
    """
    CREATE TABLE public.dispute_notes (
        case_id uuid NOT NULL REFERENCES public.research_cases(id),
        dispute_id uuid NOT NULL,
        note_id uuid NOT NULL,
        PRIMARY KEY (dispute_id,note_id),
        CONSTRAINT fk_dispute_notes_dispute FOREIGN KEY (case_id,dispute_id) REFERENCES public.disputes(case_id,id),
        CONSTRAINT fk_dispute_notes_note FOREIGN KEY (case_id,note_id) REFERENCES public.review_notes(case_id,id)
    )
    """,
    "CREATE INDEX ix_dispute_notes_note ON public.dispute_notes (note_id,dispute_id)",
    """
    CREATE FUNCTION public.rm_dispute_required_notes() RETURNS trigger
    LANGUAGE plpgsql SET search_path = pg_catalog AS $$
    BEGIN
        IF (SELECT count(*) FROM (
            SELECT 1 FROM public.dispute_notes WHERE case_id = NEW.case_id AND dispute_id = NEW.id LIMIT 2
        ) AS linked) < 2 THEN
            RAISE check_violation USING CONSTRAINT = 'dispute_required_notes',
                MESSAGE = 'Two distinct dispute notes required';
        END IF;
        RETURN NULL;
    END
    $$
    """,
    """
    CREATE CONSTRAINT TRIGGER dispute_required_notes AFTER INSERT ON public.disputes
        DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION public.rm_dispute_required_notes()
    """,
    """
    CREATE FUNCTION public.rm_append_dispute(
        p_id uuid, p_case uuid, p_opener uuid, p_reason text, p_notes uuid[]
    ) RETURNS timestamptz LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog AS $$
    DECLARE stamp timestamptz;
    BEGIN
        IF p_notes IS NULL OR cardinality(p_notes) NOT BETWEEN 2 AND 100
            OR array_ndims(p_notes) IS DISTINCT FROM 1 OR array_lower(p_notes, 1) IS DISTINCT FROM 1
            OR cardinality(p_notes) <> (SELECT count(DISTINCT id) FROM unnest(p_notes) AS chosen(id))
        THEN
            RAISE check_violation USING CONSTRAINT = 'dispute_note_array',
                MESSAGE = 'Invalid dispute note array';
        END IF;
        INSERT INTO public.disputes (id,case_id,opened_by,reason)
            VALUES (p_id,p_case,p_opener,p_reason) RETURNING opened_at INTO stamp;
        INSERT INTO public.dispute_notes (case_id,dispute_id,note_id)
            SELECT p_case,p_id,id FROM unnest(p_notes) AS chosen(id);
        RETURN stamp;
    END
    $$
    """,
)


def upgrade():
    profile = context.config.attributes["profile"]
    if profile not in {"dev", "test"}:
        raise RuntimeError("Invalid migration profile")
    for statement in DDL:
        op.execute(statement)
    tables = "public.disputes, public.dispute_notes"
    op.execute(f"REVOKE ALL ON {tables} FROM PUBLIC")
    op.execute(f"GRANT SELECT ON {tables} TO rm_{profile}_runtime, rm_{profile}_backup")
    op.execute("REVOKE ALL ON FUNCTION public.rm_dispute_required_notes() FROM PUBLIC")
    op.execute(f"REVOKE ALL ON FUNCTION {APPEND_SIGNATURE} FROM PUBLIC")
    op.execute(f"GRANT EXECUTE ON FUNCTION {APPEND_SIGNATURE} TO rm_{profile}_runtime")


def downgrade():
    raise RuntimeError("The dispute trail is forward-only")
