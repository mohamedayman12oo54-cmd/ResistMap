"""Add immutable attributed reviews and same-case evidence dependencies."""
from alembic import context, op

revision = "0006_reviews"
down_revision = "0005_case_lifecycle"
branch_labels = None
depends_on = None

APPEND_SIGNATURE = "public.rm_append_review_note(uuid,uuid,uuid,text,text,text,text,text,uuid,uuid[])"

DDL = (
    """
    CREATE TABLE public.review_notes (
        id uuid PRIMARY KEY,
        case_id uuid NOT NULL REFERENCES public.research_cases(id),
        author_id uuid NOT NULL REFERENCES public.users(id),
        note_type text NOT NULL CONSTRAINT ck_review_note_type CHECK (
            note_type IN ('comment','comparability','interpretation','discordance','non_conclusion')
        ),
        body text NOT NULL CONSTRAINT ck_review_body CHECK (char_length(body) BETWEEN 1 AND 8000),
        claimed_capacity text CONSTRAINT ck_review_capacity CHECK (char_length(claimed_capacity) <= 200),
        comparability text CONSTRAINT ck_review_comparability CHECK (
            comparability IN ('not_determined','comparable_claim','not_comparable_claim')
        ),
        uncertainty text CONSTRAINT ck_review_uncertainty CHECK (char_length(uncertainty) <= 4000),
        supersedes_id uuid,
        created_at timestamptz DEFAULT now() NOT NULL,
        CONSTRAINT uq_review_note_identity UNIQUE (case_id,id),
        CONSTRAINT fk_review_note_predecessor FOREIGN KEY (case_id,supersedes_id)
            REFERENCES public.review_notes(case_id,id),
        CONSTRAINT ck_review_no_self CHECK (id <> supersedes_id)
    )
    """,
    "CREATE UNIQUE INDEX uq_review_note_successor ON public.review_notes (supersedes_id) WHERE supersedes_id IS NOT NULL",
    "CREATE INDEX ix_review_notes_order ON public.review_notes (case_id,created_at,id)",
    """
    CREATE TABLE public.review_evidence (
        case_id uuid NOT NULL REFERENCES public.research_cases(id),
        note_id uuid NOT NULL,
        case_evidence_id uuid NOT NULL,
        PRIMARY KEY (note_id,case_evidence_id),
        CONSTRAINT fk_review_evidence_note FOREIGN KEY (case_id,note_id) REFERENCES public.review_notes(case_id,id),
        CONSTRAINT fk_review_evidence_attachment FOREIGN KEY (case_id,case_evidence_id)
            REFERENCES public.case_evidence(case_id,id)
    )
    """,
    "CREATE INDEX ix_review_evidence_attachment ON public.review_evidence (case_evidence_id,note_id)",
    """
    CREATE FUNCTION public.rm_review_predecessor() RETURNS trigger
    LANGUAGE plpgsql SET search_path = pg_catalog AS $$
    DECLARE parent public.review_notes%ROWTYPE;
    BEGIN
        IF NEW.supersedes_id IS NULL THEN
            RETURN NEW;
        END IF;
        IF NEW.id = NEW.supersedes_id THEN
            RAISE check_violation USING CONSTRAINT = 'ck_review_no_self', MESSAGE = 'Invalid review predecessor';
        END IF;
        SELECT * INTO parent FROM public.review_notes
            WHERE case_id = NEW.case_id AND id = NEW.supersedes_id;
        IF NOT FOUND THEN
            RAISE foreign_key_violation USING CONSTRAINT = 'fk_review_note_predecessor',
                MESSAGE = 'Invalid review predecessor';
        END IF;
        IF parent.author_id <> NEW.author_id OR parent.note_type <> NEW.note_type THEN
            RAISE check_violation USING CONSTRAINT = 'ck_review_predecessor_identity',
                MESSAGE = 'Invalid review predecessor';
        END IF;
        RETURN NEW;
    END
    $$
    """,
    """
    CREATE TRIGGER review_predecessor BEFORE INSERT ON public.review_notes
        FOR EACH ROW EXECUTE FUNCTION public.rm_review_predecessor()
    """,
    """
    CREATE FUNCTION public.rm_review_required_evidence() RETURNS trigger
    LANGUAGE plpgsql SET search_path = pg_catalog AS $$
    BEGIN
        IF NOT EXISTS (SELECT 1 FROM public.review_evidence
                       WHERE case_id = NEW.case_id AND note_id = NEW.id) THEN
            RAISE check_violation USING CONSTRAINT = 'review_required_evidence',
                MESSAGE = 'Review evidence required';
        END IF;
        RETURN NULL;
    END
    $$
    """,
    """
    CREATE CONSTRAINT TRIGGER review_required_evidence AFTER INSERT ON public.review_notes
        DEFERRABLE INITIALLY DEFERRED FOR EACH ROW
        WHEN (NEW.note_type IN ('comparability','interpretation','discordance'))
        EXECUTE FUNCTION public.rm_review_required_evidence()
    """,
    """
    CREATE FUNCTION public.rm_append_review_note(
        p_id uuid, p_case uuid, p_author uuid, p_type text, p_body text,
        p_capacity text, p_comparability text, p_uncertainty text, p_parent uuid, p_evidence uuid[]
    ) RETURNS timestamptz LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog AS $$
    DECLARE stamp timestamptz;
    BEGIN
        IF p_evidence IS NULL OR cardinality(p_evidence) > 100 OR array_ndims(p_evidence) > 1 THEN
            RAISE check_violation USING MESSAGE = 'Invalid review evidence array';
        END IF;
        INSERT INTO public.review_notes
            (id,case_id,author_id,note_type,body,claimed_capacity,comparability,uncertainty,supersedes_id)
        VALUES (p_id,p_case,p_author,p_type,p_body,p_capacity,p_comparability,p_uncertainty,p_parent)
        RETURNING created_at INTO stamp;
        INSERT INTO public.review_evidence (case_id,note_id,case_evidence_id)
            SELECT p_case,p_id,attachment_id FROM unnest(p_evidence) AS chosen(attachment_id);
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
    tables = "public.review_notes, public.review_evidence"
    op.execute(f"REVOKE ALL ON {tables} FROM PUBLIC")
    op.execute(f"GRANT SELECT ON {tables} TO rm_{profile}_runtime, rm_{profile}_backup")
    op.execute("REVOKE ALL ON FUNCTION public.rm_review_predecessor(), public.rm_review_required_evidence() FROM PUBLIC")
    op.execute(f"REVOKE ALL ON FUNCTION {APPEND_SIGNATURE} FROM PUBLIC")
    op.execute(f"GRANT EXECUTE ON FUNCTION {APPEND_SIGNATURE} TO rm_{profile}_runtime")


def downgrade():
    raise RuntimeError("The review foundation is forward-only")
