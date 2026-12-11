"""Grant only the case metadata columns required by the lifecycle API."""

from alembic import context, op

revision = "0005_case_lifecycle"
down_revision = "0004_identity"
branch_labels = None
depends_on = None


def upgrade():
    profile = context.config.attributes["profile"]
    if profile not in {"dev", "test"}:
        raise RuntimeError("Invalid migration profile")
    op.execute(f"GRANT UPDATE (title, question, status) ON public.research_cases TO rm_{profile}_runtime")


def downgrade():
    raise RuntimeError("The case lifecycle migration is forward-only")
