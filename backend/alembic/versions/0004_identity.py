"""Install scoped, append-only identity diagnostics.

Revision ID: 0004_identity
Revises: 0003_research
"""
from alembic import context, op

revision = "0004_identity"
down_revision = "0003_research"
branch_labels = None
depends_on = None

DDL = """
CREATE TABLE public.identity_investigations (
    id uuid PRIMARY KEY,
    anchor_record_id uuid NOT NULL REFERENCES public.source_records(id),
    method text NOT NULL,
    method_version text NOT NULL,
    scope_snapshot_ids uuid[] NOT NULL,
    outcome text NOT NULL,
    reason text,
    created_by uuid NOT NULL REFERENCES public.users(id),
    created_at timestamptz DEFAULT now() NOT NULL,
    CONSTRAINT ck_identity_scope_size CHECK (cardinality(scope_snapshot_ids) BETWEEN 1 AND 50),
    CONSTRAINT ck_identity_method CHECK (char_length(method) BETWEEN 1 AND 100 AND
                                        char_length(method_version) BETWEEN 1 AND 100),
    CONSTRAINT ck_identity_outcome CHECK (outcome IN ('not_checked','no_match_in_scope','candidates_found',
                                                       'ambiguous','unavailable')),
    CONSTRAINT ck_identity_reason CHECK (char_length(reason) <= 2000)
);
CREATE INDEX ix_identity_anchor_created ON public.identity_investigations (anchor_record_id,created_at DESC);
CREATE TABLE public.identity_links (
    id uuid PRIMARY KEY,
    investigation_id uuid NOT NULL REFERENCES public.identity_investigations(id),
    left_claim_id uuid NOT NULL REFERENCES public.identifier_claims(id),
    right_claim_id uuid NOT NULL REFERENCES public.identifier_claims(id),
    status text DEFAULT 'suggested' NOT NULL,
    basis jsonb NOT NULL,
    assessor_id uuid REFERENCES public.users(id),
    authority_ref text,
    supersedes_id uuid REFERENCES public.identity_links(id),
    created_at timestamptz DEFAULT now() NOT NULL,
    CONSTRAINT ck_identity_distinct_claims CHECK (left_claim_id <> right_claim_id),
    CONSTRAINT ck_identity_distinct_predecessor CHECK (supersedes_id IS DISTINCT FROM id),
    CONSTRAINT ck_identity_link_vocabulary CHECK (status IN ('suggested','disputed','verified','rejected')),
    CONSTRAINT ck_identity_authority_gate CHECK (status IN ('suggested','disputed') AND authority_ref IS NULL)
);
CREATE INDEX ix_identity_link_investigation ON public.identity_links (investigation_id,created_at,id);
CREATE INDEX ix_identity_link_left ON public.identity_links (left_claim_id);
CREATE INDEX ix_identity_link_right ON public.identity_links (right_claim_id);
CREATE UNIQUE INDEX uq_identity_link_supersedes ON public.identity_links (supersedes_id) WHERE supersedes_id IS NOT NULL;
"""

GUARDS = (
    """
    CREATE FUNCTION public.rm_check_identity_scope() RETURNS trigger
    LANGUAGE plpgsql SET search_path = pg_catalog AS $$
    BEGIN
        IF array_ndims(NEW.scope_snapshot_ids) IS DISTINCT FROM 1
           OR array_lower(NEW.scope_snapshot_ids, 1) IS DISTINCT FROM 1
           OR cardinality(NEW.scope_snapshot_ids) <> (
               SELECT count(DISTINCT r.id)
               FROM unnest(NEW.scope_snapshot_ids) AS scope(id)
               JOIN public.dataset_releases r ON r.id = scope.id
           )
        THEN RAISE check_violation USING MESSAGE = 'Invalid diagnostic scope';
        END IF;
        RETURN NEW;
    END $$""",
    """
    CREATE FUNCTION public.rm_check_identity_link() RETURNS trigger
    LANGUAGE plpgsql SET search_path = pg_catalog AS $$
    DECLARE candidate_record uuid;
    BEGIN
        SELECT r.id INTO candidate_record
        FROM public.identity_investigations i
        JOIN public.identifier_claims l ON l.id = NEW.left_claim_id
        JOIN public.identifier_claims c ON c.id = NEW.right_claim_id
        JOIN public.source_records r ON r.id = c.source_record_id
        WHERE i.id = NEW.investigation_id
          AND i.outcome IN ('candidates_found','ambiguous')
          AND l.source_record_id = i.anchor_record_id AND r.id <> i.anchor_record_id
          AND r.release_id = ANY(i.scope_snapshot_ids)
          AND l.namespace COLLATE "C" = c.namespace COLLATE "C"
          AND l.raw_value COLLATE "C" = c.raw_value COLLATE "C"
          AND l.raw_value COLLATE "C" NOT IN ('', 'NA');
        IF NOT FOUND OR NEW.basis IS DISTINCT FROM jsonb_build_object(
            'reason','Exact text in the same reported namespace',
            'supporting_record_ids',jsonb_build_array(candidate_record),
            'contradicting_record_ids','[]'::jsonb
        ) THEN RAISE check_violation USING MESSAGE = 'Invalid candidate reference';
        END IF;
        IF NEW.supersedes_id IS NOT NULL AND (
            NEW.supersedes_id = NEW.id OR NOT EXISTS (
                SELECT 1 FROM public.identity_links p
                WHERE p.id = NEW.supersedes_id AND p.investigation_id = NEW.investigation_id
                  AND p.left_claim_id = NEW.left_claim_id AND p.right_claim_id = NEW.right_claim_id
            )
        ) THEN RAISE check_violation USING MESSAGE = 'Invalid assessment predecessor';
        END IF;
        RETURN NEW;
    END $$""",
)


def upgrade():
    profile = context.config.attributes["profile"]
    if profile not in {"dev", "test"}:
        raise RuntimeError("Invalid migration profile")
    for statement in DDL.strip().split(";"):
        if statement.strip():
            op.execute(statement)
    for statement in GUARDS:
        op.execute(statement)
    op.execute("CREATE TRIGGER identity_scope BEFORE INSERT ON public.identity_investigations "
               "FOR EACH ROW EXECUTE FUNCTION public.rm_check_identity_scope()")
    op.execute("CREATE TRIGGER identity_link BEFORE INSERT ON public.identity_links "
               "FOR EACH ROW EXECUTE FUNCTION public.rm_check_identity_link()")
    op.execute("REVOKE ALL ON FUNCTION public.rm_check_identity_scope(), public.rm_check_identity_link() FROM PUBLIC")

    runtime = f"rm_{profile}_runtime"
    tables = "public.identity_investigations, public.identity_links"
    op.execute(f"REVOKE ALL ON {tables} FROM PUBLIC")
    op.execute(f"GRANT SELECT ON {tables} TO {runtime}, rm_{profile}_backup")
    op.execute(f"GRANT INSERT (id,anchor_record_id,method,method_version,scope_snapshot_ids,outcome,reason,created_by) "
               f"ON public.identity_investigations TO {runtime}")
    op.execute(f"GRANT INSERT (id,investigation_id,left_claim_id,right_claim_id,basis) ON public.identity_links TO {runtime}")


def downgrade():
    raise RuntimeError("The identity foundation is forward-only")
