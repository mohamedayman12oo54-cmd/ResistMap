"""Add internal report manifests and append-only disclosure assessments."""
from alembic import context, op

revision = "0008_output"
down_revision = "0007_disputes"
branch_labels = None
depends_on = None

REFS = ("attachment_ids", "source_record_ids", "release_ids", "note_ids", "dispute_ids",
        "identity_link_ids", "correction_ids", "limitations")
KEYS = "ARRAY[" + ",".join(f"'{key}'" for key in REFS) + "]"
ARRAYS = " AND ".join(
    f"""jsonb_typeof(snapshot->'{key}') = 'array'
        AND NOT jsonb_path_exists(snapshot->'{key}', '$[*] ? (@.type() != "string")')"""
    for key in REFS
)


def upgrade():
    profile = context.config.attributes["profile"]
    if profile not in {"dev", "test"}:
        raise RuntimeError("Invalid migration profile")
    op.execute(f"""
        CREATE TABLE public.research_reports (
            id uuid PRIMARY KEY,
            case_id uuid NOT NULL REFERENCES public.research_cases(id),
            created_by uuid NOT NULL REFERENCES public.users(id),
            case_version integer NOT NULL CONSTRAINT ck_report_version CHECK (case_version > 0),
            snapshot jsonb NOT NULL CONSTRAINT ck_report_snapshot CHECK (
                jsonb_typeof(snapshot) = 'object' AND snapshot ?& {KEYS}
                AND snapshot - {KEYS} = '{{}}'::jsonb AND octet_length(snapshot::text) <= 24576
                AND {ARRAYS}
            ),
            snapshot_sha256 text NOT NULL CONSTRAINT ck_report_digest CHECK (snapshot_sha256 ~ '^[0-9a-f]{{64}}$'),
            schema_version text NOT NULL CONSTRAINT ck_report_schema CHECK (char_length(schema_version) BETWEEN 1 AND 100),
            created_at timestamptz DEFAULT now() NOT NULL,
            CONSTRAINT uq_report_case_identity UNIQUE (case_id,id)
        )
    """)
    op.execute("CREATE INDEX ix_reports_case_created ON public.research_reports (case_id,created_at DESC,id)")
    op.execute("""
        CREATE TABLE public.disclosure_decisions (
            id uuid PRIMARY KEY,
            report_id uuid NOT NULL REFERENCES public.research_reports(id),
            requested_by uuid NOT NULL REFERENCES public.users(id),
            purpose text NOT NULL CONSTRAINT ck_disclosure_purpose CHECK (char_length(purpose) <= 100),
            audience text NOT NULL CONSTRAINT ck_disclosure_audience CHECK (char_length(audience) <= 100),
            status text NOT NULL CONSTRAINT ck_disclosure_status CHECK (status IN ('allowed','denied','unknown')),
            reason_codes jsonb NOT NULL CONSTRAINT ck_disclosure_reasons CHECK (
                CASE WHEN jsonb_typeof(reason_codes) = 'array' THEN
                    jsonb_array_length(reason_codes) BETWEEN 1 AND 10 AND NOT jsonb_path_exists(
                        reason_codes, '$[*] ? (@.type() != "string" || !(@ like_regex "^.{1,100}$" flag "s"))'
                    ) ELSE false END
            ),
            basis_refs jsonb NOT NULL CONSTRAINT ck_disclosure_basis CHECK (
                CASE WHEN jsonb_typeof(basis_refs) = 'object'
                    AND basis_refs ?& ARRAY['usage_decision_ids','authority_refs']
                    AND basis_refs - ARRAY['usage_decision_ids','authority_refs'] = '{}'::jsonb
                    AND jsonb_typeof(basis_refs->'usage_decision_ids') = 'array'
                    AND jsonb_typeof(basis_refs->'authority_refs') = 'array' THEN
                    jsonb_array_length(basis_refs->'usage_decision_ids') <= 256
                    AND jsonb_array_length(basis_refs->'authority_refs') <= 128
                    AND NOT jsonb_path_exists(basis_refs,
                        '$.usage_decision_ids[*] ? (@.type() != "string" || !(@ like_regex "^[0-9a-f-]{36}$"))'
                    )
                    AND NOT jsonb_path_exists(basis_refs,
                        '$.authority_refs[*] ? (@.type() != "string" || !(@ like_regex "^.{1,200}$" flag "s"))'
                    )
                ELSE false END
            ),
            policy_version text NOT NULL CONSTRAINT ck_disclosure_policy CHECK (char_length(policy_version) BETWEEN 1 AND 100),
            created_at timestamptz DEFAULT now() NOT NULL
        )
    """)
    op.execute("CREATE INDEX ix_disclosures_report_created ON public.disclosure_decisions (report_id,created_at DESC,id)")
    tables = "public.research_reports, public.disclosure_decisions"
    runtime = f"rm_{profile}_runtime"
    op.execute(f"REVOKE ALL ON {tables} FROM PUBLIC")
    op.execute(f"GRANT SELECT ON {tables} TO rm_{profile}_backup")
    op.execute(f"GRANT SELECT ON public.research_reports TO {runtime}")
    op.execute(f"GRANT SELECT (created_at) ON public.disclosure_decisions TO {runtime}")
    op.execute(f"GRANT INSERT (id,case_id,created_by,case_version,snapshot,snapshot_sha256,schema_version) "
               f"ON public.research_reports TO {runtime}")
    op.execute(f"GRANT INSERT (id,report_id,requested_by,purpose,audience,status,reason_codes,basis_refs,policy_version) "
               f"ON public.disclosure_decisions TO {runtime}")


def downgrade():
    raise RuntimeError("The output foundation is forward-only")
