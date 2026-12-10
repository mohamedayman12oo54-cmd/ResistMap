"""Initial access and audit tables."""
from alembic import context, op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB

revision = "0001_foundation"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "users",
        sa.Column("id", sa.Uuid(), primary_key=True, server_default=sa.text("gen_random_uuid()")),
        sa.Column("username", sa.Text(), nullable=False, unique=True),
        sa.Column("password_hash", sa.Text(), nullable=False),
        sa.Column("role", sa.Text(), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.CheckConstraint("role IN ('admin', 'researcher')", name="ck_users_role"),
        schema="public",
    )
    op.create_table(
        "sessions",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("user_id", sa.Uuid(), sa.ForeignKey("public.users.id"), nullable=False),
        sa.Column("token_hash", sa.Text(), nullable=False, unique=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("revoked_at", sa.DateTime(timezone=True)),
        sa.CheckConstraint("expires_at > created_at", name="ck_sessions_expiry"),
        schema="public",
    )
    op.create_index("ix_sessions_user_expiry", "sessions", ["user_id", "expires_at"], schema="public")
    op.create_table(
        "audit_events",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("actor_id", sa.Uuid(), sa.ForeignKey("public.users.id")),
        sa.Column("action", sa.Text(), nullable=False),
        sa.Column("resource_type", sa.Text(), nullable=False),
        sa.Column("resource_id", sa.Text()),
        sa.Column("outcome", sa.Text(), nullable=False),
        sa.Column("request_id", sa.Text()),
        sa.Column("metadata", JSONB(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.CheckConstraint("outcome IN ('success', 'denied', 'failed')", name="ck_audit_outcome"),
        schema="public",
    )
    op.create_index("ix_audit_resource_time", "audit_events", ["resource_type", "resource_id", "created_at"], schema="public")
    op.create_index("ix_audit_time_id", "audit_events", ["created_at", "id"], schema="public")
    profile = context.config.attributes["profile"]
    if profile not in {"dev", "test"}:
        raise RuntimeError("Invalid migration profile")
    runtime = f"rm_{profile}_runtime"
    backup = f"rm_{profile}_backup"
    op.execute(f"GRANT SELECT ON public.users, public.alembic_version TO {runtime}")
    op.execute(f"GRANT SELECT, INSERT, UPDATE ON public.sessions TO {runtime}")
    op.execute(f"GRANT INSERT ON public.audit_events TO {runtime}")
    op.execute(f"GRANT SELECT ON public.users, public.sessions, public.audit_events, public.alembic_version TO {backup}")


def downgrade():
    raise RuntimeError("Restore a verified dedicated backup instead of destructively downgrading")
