"""Add append-only ML predictions and allow the prediction_create audit action."""
from alembic import context, op

revision = "0011_predictions"
down_revision = "0010_audit_read"
branch_labels = None
depends_on = None

SIGNATURE = "public.rm_audit_page(integer,integer)"
ACTIONS = """
        ('foundation_verify','foundation'), ('login','session'), ('logout','session'),
        ('infer_disabled','capability'), ('prediction_create','prediction'),
        ('account_provision','account'), ('account_reset','account'),
        ('account_deactivate','account'), ('account_role','account'),
        ('evidence_register','evidence'), ('evidence_rights','evidence'),
        ('evidence_import','evidence'), ('evidence_correction','evidence'),
        ('case_create','case'), ('case_update','case'), ('case_attach','attachment'),
        ('case_detach','attachment'), ('member_set','case'), ('member_add','case'),
        ('member_change','case'), ('member_reactivate','case'), ('member_revoke','case'),
        ('identity_investigate','investigation'), ('review_note_create','note'),
        ('dispute_create','dispute'), ('report_create','report'), ('disclosure_assess','disclosure_decision')
"""
AUDIT_PAGE = f"""
CREATE OR REPLACE FUNCTION public.rm_audit_page(page_size integer, start_at integer)
RETURNS TABLE (
    id uuid, actor_id uuid, action text, resource_type text, outcome text,
    request_id text, created_at timestamptz
)
LANGUAGE sql STABLE STRICT SECURITY DEFINER SET search_path = pg_catalog AS $$
    SELECT e.id, e.actor_id, e.action, e.resource_type, e.outcome,
           CASE WHEN e.request_id ~ '^[0-9a-fA-F]{{8}}(-[0-9a-fA-F]{{4}}){{3}}-[0-9a-fA-F]{{12}}$'
                THEN e.request_id END,
           e.created_at
    FROM public.audit_events AS e
    WHERE page_size BETWEEN 1 AND 100 AND start_at BETWEEN 0 AND 1000000
      AND (e.action, e.resource_type) IN ({ACTIONS})
    ORDER BY e.created_at DESC, e.id DESC
    LIMIT least(greatest(page_size, 1), 100) + 1 OFFSET greatest(start_at, 0)
$$
"""


def upgrade():
    profile = context.config.attributes["profile"]
    if profile not in {"dev", "test"}:
        raise RuntimeError("Invalid migration profile")
    op.execute("""
        CREATE TABLE public.model_predictions (
            id uuid PRIMARY KEY,
            case_id uuid NOT NULL REFERENCES public.research_cases(id),
            requested_by uuid NOT NULL REFERENCES public.users(id),
            case_version integer NOT NULL CONSTRAINT ck_prediction_version CHECK (case_version > 0),
            model_version_id uuid NOT NULL,
            input_origin text NOT NULL CONSTRAINT ck_prediction_origin CHECK (input_origin = 'user_asserted'),
            input_sha256 text NOT NULL CONSTRAINT ck_prediction_digest CHECK (input_sha256 ~ '^[0-9a-f]{64}$'),
            features jsonb NOT NULL CONSTRAINT ck_prediction_features CHECK (
                jsonb_typeof(features) = 'object' AND octet_length(features::text) <= 4096),
            predicted_class text NOT NULL CONSTRAINT ck_prediction_class CHECK (predicted_class IN ('S','I','R')),
            scores jsonb NOT NULL CONSTRAINT ck_prediction_scores CHECK (
                jsonb_typeof(scores) = 'object' AND scores ?& ARRAY['S','I','R']
                AND scores - ARRAY['S','I','R'] = '{}'::jsonb),
            created_at timestamptz DEFAULT now() NOT NULL
        )
    """)
    op.execute("CREATE INDEX ix_predictions_case_created ON public.model_predictions (case_id,created_at DESC,id)")
    runtime = f"rm_{profile}_runtime"
    op.execute(f"GRANT SELECT ON public.model_predictions TO {runtime}, rm_{profile}_backup")
    op.execute(f"GRANT INSERT (id,case_id,requested_by,case_version,model_version_id,input_origin,input_sha256,"
               f"features,predicted_class,scores) ON public.model_predictions TO {runtime}")
    op.execute(AUDIT_PAGE)


def downgrade():
    raise RuntimeError("Prediction migration is forward-only")
