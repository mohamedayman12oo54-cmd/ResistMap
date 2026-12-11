"""Install the case and immutable attachment foundation.

Revision ID: 0003_research
Revises: 0002_evidence
"""
from alembic import context, op

revision = "0003_research"
down_revision = "0002_evidence"
branch_labels = None
depends_on = None

DDL = """
CREATE TABLE public.research_cases (
    id uuid PRIMARY KEY,
    owner_id uuid NOT NULL REFERENCES public.users(id),
    title text NOT NULL CONSTRAINT ck_case_title CHECK (char_length(title) BETWEEN 1 AND 200),
    question text NOT NULL CONSTRAINT ck_case_question CHECK (char_length(question) BETWEEN 1 AND 4000),
    purpose text NOT NULL CONSTRAINT ck_case_purpose CHECK (purpose = 'engineering_demo'),
    status text DEFAULT 'draft' NOT NULL CONSTRAINT ck_case_status CHECK (status IN ('draft','archived')),
    version integer DEFAULT 1 NOT NULL CONSTRAINT ck_case_version CHECK (version > 0),
    created_at timestamptz DEFAULT now() NOT NULL,
    updated_at timestamptz DEFAULT now() NOT NULL
);
CREATE INDEX ix_case_owner_updated ON public.research_cases (owner_id, updated_at DESC, id);
CREATE TABLE public.case_members (
    case_id uuid NOT NULL REFERENCES public.research_cases(id),
    user_id uuid NOT NULL REFERENCES public.users(id),
    access_level text NOT NULL CONSTRAINT ck_case_member_access CHECK (access_level IN ('viewer','contributor')),
    added_by uuid NOT NULL REFERENCES public.users(id),
    added_at timestamptz DEFAULT now() NOT NULL,
    revoked_at timestamptz,
    PRIMARY KEY (case_id,user_id)
);
CREATE INDEX ix_case_member_user_case ON public.case_members (user_id, case_id);
CREATE TABLE public.case_evidence (
    id uuid PRIMARY KEY,
    case_id uuid NOT NULL REFERENCES public.research_cases(id),
    source_record_id uuid NOT NULL REFERENCES public.source_records(id),
    added_by uuid NOT NULL REFERENCES public.users(id),
    added_at timestamptz DEFAULT now() NOT NULL,
    removed_at timestamptz,
    removed_by uuid REFERENCES public.users(id),
    CONSTRAINT uq_case_evidence_identity UNIQUE (case_id,id),
    CONSTRAINT ck_case_evidence_removal CHECK ((removed_at IS NULL) = (removed_by IS NULL))
);
CREATE UNIQUE INDEX uq_case_evidence_active ON public.case_evidence (case_id,source_record_id) WHERE removed_at IS NULL;
CREATE INDEX ix_case_evidence_source ON public.case_evidence (source_record_id);
CREATE INDEX ix_case_evidence_order ON public.case_evidence (case_id,added_at,id);
"""


def upgrade():
    profile = context.config.attributes["profile"]
    if profile not in {"dev", "test"}:
        raise RuntimeError("Invalid migration profile")
    for statement in DDL.strip().split(";"):
        if statement.strip():
            op.execute(statement)

    runtime = f"rm_{profile}_runtime"
    tables = "public.research_cases, public.case_members, public.case_evidence"
    op.execute(f"REVOKE ALL ON {tables} FROM PUBLIC")
    op.execute(f"GRANT SELECT ON {tables} TO {runtime}, rm_{profile}_backup")
    op.execute(f"GRANT INSERT (id,owner_id,title,question,purpose) ON public.research_cases TO {runtime}")
    op.execute(f"GRANT UPDATE (version,updated_at) ON public.research_cases TO {runtime}")
    op.execute(f"GRANT INSERT (id,case_id,source_record_id,added_by) ON public.case_evidence TO {runtime}")
    op.execute(f"GRANT EXECUTE ON FUNCTION public.rm_lock_evidence_release(uuid) TO {runtime}")


def downgrade():
    raise RuntimeError("The research foundation is forward-only")
