"""Allow only scoped membership transitions and one-way attachment removal."""

from alembic import context, op

revision = "0009_case_actions"
down_revision = "0008_output"
branch_labels = None
depends_on = None


MEMBER = """
CREATE FUNCTION public.rm_change_member(p_case uuid, p_owner uuid, p_user uuid, p_level text)
RETURNS boolean LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog AS $$
BEGIN
    PERFORM 1 FROM public.research_cases
        WHERE id = p_case AND owner_id = p_owner AND status = 'draft' AND owner_id <> p_user
        FOR UPDATE;
    IF NOT FOUND THEN RETURN false; END IF;
    IF p_level IS NULL THEN
        UPDATE public.case_members SET revoked_at = clock_timestamp()
            WHERE case_id = p_case AND user_id = p_user AND revoked_at IS NULL;
    ELSE
        IF NOT EXISTS (SELECT 1 FROM public.users WHERE id = p_user AND is_active) THEN
            RETURN false;
        END IF;
        INSERT INTO public.case_members AS m (case_id,user_id,access_level,added_by,added_at)
            VALUES (p_case,p_user,p_level,p_owner,clock_timestamp())
        ON CONFLICT (case_id,user_id) DO UPDATE SET
            access_level = excluded.access_level,
            added_at = CASE WHEN m.revoked_at IS NULL THEN m.added_at ELSE excluded.added_at END,
            added_by = CASE WHEN m.revoked_at IS NULL THEN m.added_by ELSE excluded.added_by END,
            revoked_at = NULL
        WHERE m.revoked_at IS NOT NULL OR m.access_level <> excluded.access_level;
    END IF;
    RETURN FOUND;
END
$$
"""

DETACH = """
CREATE FUNCTION public.rm_detach(p_case uuid, p_owner uuid, p_attachment uuid)
RETURNS boolean LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog AS $$
BEGIN
    PERFORM 1 FROM public.research_cases
        WHERE id = p_case AND owner_id = p_owner AND status = 'draft' FOR UPDATE;
    IF NOT FOUND THEN RETURN false; END IF;
    UPDATE public.case_evidence SET removed_at = clock_timestamp(), removed_by = p_owner
        WHERE case_id = p_case AND id = p_attachment AND removed_at IS NULL;
    RETURN FOUND;
END
$$
"""


def upgrade():
    profile = context.config.attributes["profile"]
    if profile not in {"dev", "test"}:
        raise RuntimeError("Invalid migration profile")
    for ddl, signature in (
        (MEMBER, "public.rm_change_member(uuid,uuid,uuid,text)"),
        (DETACH, "public.rm_detach(uuid,uuid,uuid)"),
    ):
        op.execute(ddl)
        op.execute(f"REVOKE ALL ON FUNCTION {signature} FROM PUBLIC")
        op.execute(f"GRANT EXECUTE ON FUNCTION {signature} TO rm_{profile}_runtime")


def downgrade():
    raise RuntimeError("Case action migration is forward-only")
