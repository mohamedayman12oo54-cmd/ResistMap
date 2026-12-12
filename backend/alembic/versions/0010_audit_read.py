"""Expose only bounded technical audit pages, leaving table privileges unchanged."""
from alembic import context, op

revision = "0010_audit_read"
down_revision = "0009_case_actions"
branch_labels = None
depends_on = None

SIGNATURE = "public.rm_audit_page(integer,integer)"
DDL = """
CREATE FUNCTION public.rm_audit_page(page_size integer, start_at integer)
RETURNS TABLE (
    id uuid, actor_id uuid, action text, resource_type text, outcome text,
    request_id text, created_at timestamptz
)
LANGUAGE sql STABLE STRICT SECURITY DEFINER SET search_path = pg_catalog AS $$
    SELECT e.id, e.actor_id, e.action, e.resource_type, e.outcome,
           CASE WHEN e.request_id ~ '^[0-9a-fA-F]{8}(-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}$'
                THEN e.request_id END,
           e.created_at
    FROM public.audit_events AS e
    WHERE page_size BETWEEN 1 AND 100 AND start_at BETWEEN 0 AND 1000000
      AND (e.action, e.resource_type) IN (
        ('foundation_verify','foundation'), ('login','session'), ('logout','session'),
        ('infer_disabled','capability'), ('account_provision','account'), ('account_reset','account'),
        ('account_deactivate','account'), ('account_role','account'),
        ('evidence_register','evidence'), ('evidence_rights','evidence'),
        ('evidence_import','evidence'), ('evidence_correction','evidence'),
        ('case_create','case'), ('case_update','case'), ('case_attach','attachment'),
        ('case_detach','attachment'), ('member_set','case'), ('member_add','case'),
        ('member_change','case'), ('member_reactivate','case'), ('member_revoke','case'),
        ('identity_investigate','investigation'), ('review_note_create','note'),
        ('dispute_create','dispute'), ('report_create','report'), ('disclosure_assess','disclosure_decision')
      )
    ORDER BY e.created_at DESC, e.id DESC
    LIMIT least(greatest(page_size, 1), 100) + 1 OFFSET greatest(start_at, 0)
$$
"""


def upgrade():
    profile = context.config.attributes["profile"]
    if profile not in {"dev", "test"}:
        raise RuntimeError("Invalid migration profile")
    op.execute(DDL)
    op.execute(f"REVOKE ALL ON FUNCTION {SIGNATURE} FROM PUBLIC")
    op.execute(f"GRANT EXECUTE ON FUNCTION {SIGNATURE} TO rm_{profile}_runtime")


def downgrade():
    raise RuntimeError("Audit read migration is forward-only")
