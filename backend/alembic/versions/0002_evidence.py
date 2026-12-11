"""Install the append-only synthetic evidence foundation.

Revision ID: 0002_evidence
Revises: 0001_foundation
"""
from alembic import context, op


revision = "0002_evidence"
down_revision = "0001_foundation"
branch_labels = None
depends_on = None

# The physical DDL is frozen here so future ORM changes cannot alter this revision.
TABLE_DDL = """
CREATE TABLE public.data_sources (
	id UUID NOT NULL,
	namespace TEXT NOT NULL,
	provider_name TEXT NOT NULL,
	provider_uri TEXT,
	created_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL,
	PRIMARY KEY (id),
	UNIQUE (namespace)
);

CREATE TABLE public.dataset_releases (
	id UUID NOT NULL,
	source_id UUID NOT NULL,
	snapshot_key TEXT NOT NULL,
	provider_release TEXT,
	source_uri TEXT,
	file_name TEXT NOT NULL,
	file_sha256 TEXT NOT NULL,
	source_kind TEXT NOT NULL,
	retrieved_at TIMESTAMP WITH TIME ZONE,
	registered_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL,
	artifact_locator TEXT,
	PRIMARY KEY (id),
	CONSTRAINT uq_release_snapshot UNIQUE (source_id, snapshot_key),
	CONSTRAINT ck_release_digest CHECK (file_sha256 ~ '^[a-f0-9]{64}$'),
	CONSTRAINT ck_release_kind CHECK (source_kind IN ('synthetic', 'real')),
	FOREIGN KEY(source_id) REFERENCES public.data_sources (id)
);

CREATE INDEX ix_release_source_digest ON public.dataset_releases (source_id, file_sha256);

CREATE TABLE public.usage_decisions (
	id UUID NOT NULL,
	release_id UUID NOT NULL,
	purpose TEXT NOT NULL,
	operation TEXT NOT NULL,
	audience TEXT NOT NULL,
	status TEXT NOT NULL,
	basis_ref TEXT,
	authority_label TEXT,
	recorded_by UUID NOT NULL,
	recorded_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL,
	expires_at TIMESTAMP WITH TIME ZONE,
	supersedes_id UUID,
	PRIMARY KEY (id),
	CONSTRAINT ck_usage_operation CHECK (operation IN ('import','view','analyze','infer','retain','export')),
	CONSTRAINT ck_usage_status CHECK (status IN ('allowed','denied','unknown')),
	CONSTRAINT ck_usage_authority CHECK (status <> 'allowed' OR (nullif(btrim(basis_ref), '') IS NOT NULL AND nullif(btrim(authority_label), '') IS NOT NULL)),
	FOREIGN KEY(release_id) REFERENCES public.dataset_releases (id),
	FOREIGN KEY(recorded_by) REFERENCES public.users (id),
	FOREIGN KEY(supersedes_id) REFERENCES public.usage_decisions (id)
);

CREATE INDEX ix_usage_scope_time ON public.usage_decisions (release_id, purpose, operation, audience, recorded_at DESC);

CREATE UNIQUE INDEX uq_usage_supersedes ON public.usage_decisions (supersedes_id) WHERE supersedes_id IS NOT NULL;

CREATE TABLE public.import_runs (
	id UUID NOT NULL,
	release_id UUID NOT NULL,
	actor_id UUID NOT NULL,
	parser_version TEXT NOT NULL,
	status TEXT NOT NULL,
	started_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL,
	finished_at TIMESTAMP WITH TIME ZONE,
	row_count BIGINT,
	error_code TEXT,
	PRIMARY KEY (id),
	CONSTRAINT uq_import_id_release UNIQUE (id, release_id),
	CONSTRAINT ck_import_state CHECK ((status='started' AND finished_at IS NULL AND row_count IS NULL AND error_code IS NULL) OR (status='succeeded' AND finished_at IS NOT NULL AND finished_at >= started_at AND row_count IS NOT NULL AND row_count >= 0 AND error_code IS NULL) OR (status='failed' AND finished_at IS NOT NULL AND finished_at >= started_at AND row_count IS NULL AND error_code IS NOT NULL AND error_code IN ('ABANDONED','ARTIFACT_INVALID','SNAPSHOT_CONFLICT','RIGHTS_DENIED','PUBLICATION_FAILED'))),
	FOREIGN KEY(release_id) REFERENCES public.dataset_releases (id),
	FOREIGN KEY(actor_id) REFERENCES public.users (id)
);

CREATE INDEX ix_import_release_started ON public.import_runs (release_id, started_at DESC);

CREATE UNIQUE INDEX uq_import_success ON public.import_runs (release_id) WHERE status = 'succeeded';

CREATE TABLE public.source_records (
	id UUID NOT NULL,
	release_id UUID NOT NULL,
	import_run_id UUID NOT NULL,
	row_ordinal BIGINT NOT NULL,
	record_kind TEXT NOT NULL,
	raw_fields JSONB NOT NULL,
	row_sha256 TEXT NOT NULL,
	created_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL,
	PRIMARY KEY (id),
	CONSTRAINT fk_record_import_release FOREIGN KEY(import_run_id, release_id) REFERENCES public.import_runs (id, release_id),
	CONSTRAINT uq_record_release_ordinal UNIQUE (release_id, row_ordinal),
	CONSTRAINT ck_record_ordinal CHECK (row_ordinal > 0),
	CONSTRAINT ck_record_kind CHECK (record_kind IN ('genome_metadata','ast','crosswalk')),
	CONSTRAINT ck_record_digest CHECK (row_sha256 ~ '^[a-f0-9]{64}$'),
	CONSTRAINT ck_record_raw_text CHECK (jsonb_typeof(raw_fields) = 'object' AND NOT
            jsonb_path_exists(raw_fields, '$.* ? (@.type() != "string" && @.type() != "null")')),
	FOREIGN KEY(release_id) REFERENCES public.dataset_releases (id)
);

CREATE INDEX ix_record_release_digest ON public.source_records (release_id, row_sha256);

CREATE INDEX ix_record_release_kind_ordinal ON public.source_records (release_id, record_kind, row_ordinal);

CREATE TABLE public.identifier_claims (
	id UUID NOT NULL,
	source_record_id UUID NOT NULL,
	field_name TEXT NOT NULL,
	namespace TEXT NOT NULL,
	raw_value TEXT COLLATE "C" NOT NULL,
	ordinal INTEGER DEFAULT 1 NOT NULL,
	PRIMARY KEY (id),
	CONSTRAINT uq_claim_occurrence UNIQUE (source_record_id, field_name, ordinal),
	CONSTRAINT ck_claim_occurrence CHECK (ordinal > 0 AND raw_value <> ''),
	FOREIGN KEY(source_record_id) REFERENCES public.source_records (id)
);

CREATE INDEX ix_claim_namespace_exact ON public.identifier_claims (namespace, raw_value, source_record_id);

CREATE INDEX ix_claim_record ON public.identifier_claims (source_record_id);

CREATE TABLE public.genome_metadata (
	source_record_id UUID NOT NULL,
	organism_raw TEXT,
	strain_raw TEXT,
	country_raw TEXT,
	collection_date_raw TEXT,
	submission_date_raw TEXT,
	assembly_raw TEXT,
	projection_version TEXT NOT NULL,
	PRIMARY KEY (source_record_id),
	FOREIGN KEY(source_record_id) REFERENCES public.source_records (id)
);

CREATE INDEX ix_genome_country ON public.genome_metadata (country_raw, source_record_id);

CREATE INDEX ix_genome_organism ON public.genome_metadata (organism_raw, source_record_id);

CREATE TABLE public.ast_observations (
	source_record_id UUID NOT NULL,
	antibiotic_raw TEXT,
	phenotype_raw TEXT,
	measurement_raw TEXT,
	sign_raw TEXT,
	unit_raw TEXT,
	method_raw TEXT,
	standard_raw TEXT,
	standard_year_raw TEXT,
	test_date_raw TEXT,
	parse_status TEXT NOT NULL,
	parsed_comparator TEXT,
	parsed_value NUMERIC,
	projection_version TEXT NOT NULL,
	PRIMARY KEY (source_record_id),
	CONSTRAINT ck_ast_parse CHECK (((parse_status='scalar' AND parsed_comparator='=') OR (parse_status='censored' AND parsed_comparator IN ('<','<=','>','>='))) AND parsed_comparator IS NOT NULL AND parsed_value IS NOT NULL AND parsed_value >= 0 AND parsed_value < 'Infinity'::numeric OR (parse_status IN ('missing','compound','ambiguous','unparsed') AND parsed_comparator IS NULL AND parsed_value IS NULL)),
	FOREIGN KEY(source_record_id) REFERENCES public.source_records (id)
);

CREATE INDEX ix_ast_antibiotic ON public.ast_observations (antibiotic_raw, source_record_id);

CREATE INDEX ix_ast_antibiotic_phenotype ON public.ast_observations (antibiotic_raw, phenotype_raw, source_record_id);

CREATE TABLE public.data_quality_flags (
	id UUID NOT NULL,
	source_record_id UUID NOT NULL,
	rule_code TEXT NOT NULL,
	rule_version TEXT NOT NULL,
	severity TEXT NOT NULL,
	details JSONB NOT NULL,
	detected_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL,
	PRIMARY KEY (id),
	CONSTRAINT uq_flag_rule UNIQUE (source_record_id, rule_code, rule_version),
	CONSTRAINT ck_flag_details CHECK (jsonb_typeof(details) = 'object' AND pg_column_size(details) <= 1024),
	FOREIGN KEY(source_record_id) REFERENCES public.source_records (id)
);

CREATE INDEX ix_flag_rule_record ON public.data_quality_flags (rule_code, source_record_id);

CREATE TABLE public.source_corrections (
	id UUID NOT NULL,
	old_record_id UUID NOT NULL,
	new_record_id UUID NOT NULL,
	status TEXT NOT NULL,
	authority_ref TEXT,
	reason TEXT NOT NULL,
	recorded_by UUID NOT NULL,
	recorded_at TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL,
	PRIMARY KEY (id),
	CONSTRAINT uq_correction_pair UNIQUE (old_record_id, new_record_id),
	CONSTRAINT ck_correction_distinct CHECK (old_record_id <> new_record_id),
	CONSTRAINT ck_correction_candidate CHECK (status = 'candidate' AND authority_ref IS NULL),
	FOREIGN KEY(old_record_id) REFERENCES public.source_records (id),
	FOREIGN KEY(new_record_id) REFERENCES public.source_records (id),
	FOREIGN KEY(recorded_by) REFERENCES public.users (id)
);

CREATE INDEX ix_correction_new ON public.source_corrections (new_record_id);

CREATE INDEX ix_correction_old ON public.source_corrections (old_record_id);
"""

GUARDS = (
    """
    CREATE FUNCTION public.rm_check_usage_parent() RETURNS trigger
    LANGUAGE plpgsql SET search_path = pg_catalog AS $$
    BEGIN
        IF NEW.supersedes_id IS NOT NULL AND (
            NEW.id = NEW.supersedes_id OR NOT EXISTS (
                SELECT 1 FROM public.usage_decisions p
                WHERE p.id = NEW.supersedes_id AND p.release_id = NEW.release_id
                AND p.purpose = NEW.purpose AND p.operation = NEW.operation AND p.audience = NEW.audience
            )
        ) THEN RAISE check_violation USING MESSAGE = 'Invalid decision lineage';
        END IF;
        RETURN NEW;
    END $$
    """,
    """CREATE TRIGGER usage_parent BEFORE INSERT ON public.usage_decisions
       FOR EACH ROW EXECUTE FUNCTION public.rm_check_usage_parent()""",
    """
    CREATE FUNCTION public.rm_check_import_transition() RETURNS trigger
    LANGUAGE plpgsql SET search_path = pg_catalog AS $$
    DECLARE published bigint;
    BEGIN
        IF TG_OP = 'INSERT' THEN
            IF NEW.status <> 'started' THEN
                RAISE check_violation USING MESSAGE = 'Invalid initial import state';
            END IF;
        ELSE
            IF OLD.status <> 'started' OR NEW.status NOT IN ('succeeded','failed')
               OR (NEW.id, NEW.release_id, NEW.actor_id, NEW.parser_version, NEW.started_at)
                  IS DISTINCT FROM
                  (OLD.id, OLD.release_id, OLD.actor_id, OLD.parser_version, OLD.started_at) THEN
                RAISE check_violation USING MESSAGE = 'Invalid import transition';
            END IF;
            SELECT count(*) INTO published FROM public.source_records WHERE import_run_id = OLD.id;
            IF (NEW.status = 'failed' AND published <> 0)
               OR (NEW.status = 'succeeded' AND published IS DISTINCT FROM NEW.row_count) THEN
                RAISE check_violation USING MESSAGE = 'Inconsistent import publication';
            END IF;
        END IF;
        RETURN NEW;
    END $$
    """,
    """CREATE TRIGGER import_transition BEFORE INSERT OR UPDATE ON public.import_runs
       FOR EACH ROW EXECUTE FUNCTION public.rm_check_import_transition()""",
    """
    CREATE FUNCTION public.rm_check_record_import() RETURNS trigger
    LANGUAGE plpgsql SET search_path = pg_catalog AS $$
    BEGIN
        PERFORM 1 FROM public.import_runs i JOIN public.dataset_releases r ON r.id = i.release_id
        WHERE i.id = NEW.import_run_id AND i.release_id = NEW.release_id
        AND i.status = 'started' AND r.source_kind = 'synthetic' FOR SHARE OF i;
        IF NOT FOUND THEN RAISE check_violation USING MESSAGE = 'Invalid source publication'; END IF;
        RETURN NEW;
    END $$
    """,
    """CREATE TRIGGER record_import BEFORE INSERT ON public.source_records
       FOR EACH ROW EXECUTE FUNCTION public.rm_check_record_import()""",
    """
    CREATE FUNCTION public.rm_check_projection_kind() RETURNS trigger
    LANGUAGE plpgsql SET search_path = pg_catalog AS $$
    BEGIN
        IF NOT EXISTS (SELECT 1 FROM public.source_records r
            WHERE r.id = NEW.source_record_id AND r.record_kind = TG_ARGV[0]) THEN
            RAISE check_violation USING MESSAGE = 'Projection kind mismatch';
        END IF;
        RETURN NEW;
    END $$
    """,
    """CREATE TRIGGER genome_kind BEFORE INSERT ON public.genome_metadata
       FOR EACH ROW EXECUTE FUNCTION public.rm_check_projection_kind('genome_metadata')""",
    """CREATE TRIGGER ast_kind BEFORE INSERT ON public.ast_observations
       FOR EACH ROW EXECUTE FUNCTION public.rm_check_projection_kind('ast')""",
    """
    CREATE FUNCTION public.rm_check_correction() RETURNS trigger
    LANGUAGE plpgsql SET search_path = pg_catalog AS $$
    BEGIN
        PERFORM pg_advisory_xact_lock(209701, 1);
        IF EXISTS (
            WITH RECURSIVE reach(id) AS (
                SELECT NEW.new_record_id
                UNION
                SELECT c.new_record_id FROM public.source_corrections c JOIN reach r ON r.id = c.old_record_id
            )
            SELECT 1 FROM reach WHERE id = NEW.old_record_id
        ) THEN RAISE check_violation USING MESSAGE = 'Correction cycle';
        END IF;
        RETURN NEW;
    END $$
    """,
    """CREATE TRIGGER correction_cycle BEFORE INSERT ON public.source_corrections
       FOR EACH ROW EXECUTE FUNCTION public.rm_check_correction()""",
)

RESTRICTED_FUNCTIONS = (
    ("""CREATE FUNCTION public.rm_evidence_operator(account_name text) RETURNS uuid
        LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog AS $$
        SELECT id FROM public.users WHERE username = account_name AND is_active AND role = 'admin'
        $$""", "rm_evidence_operator(text)"),
    ("""CREATE FUNCTION public.rm_lock_evidence_release(release_key uuid) RETURNS boolean
        LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog AS $$
        BEGIN
            PERFORM 1 FROM public.dataset_releases WHERE id = release_key FOR UPDATE;
            RETURN FOUND;
        END $$
        """, "rm_lock_evidence_release(uuid)"),
    ("""CREATE FUNCTION public.rm_evidence_import_audit(
            action_code text, result_code text, actor_key uuid, release_key uuid, request_key uuid
        ) RETURNS void LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog AS $$
        BEGIN
            IF action_code NOT IN ('evidence_import','evidence_correction')
               OR result_code NOT IN ('success','denied','failed')
               OR action_code IS NULL OR result_code IS NULL OR request_key IS NULL
               OR (result_code = 'success' AND actor_key IS NULL) THEN
                RAISE check_violation USING MESSAGE = 'Invalid import audit';
            END IF;
            INSERT INTO public.audit_events(id, actor_id, action, resource_type, resource_id, outcome, request_id, metadata)
            VALUES (gen_random_uuid(), actor_key, action_code, 'evidence', release_key::text,
                    result_code, request_key::text, '{}'::jsonb);
        END $$
        """, "rm_evidence_import_audit(text, text, uuid, uuid, uuid)"),
)

TABLES = (
    "data_sources", "dataset_releases", "usage_decisions", "import_runs", "source_records",
    "identifier_claims", "genome_metadata", "ast_observations", "data_quality_flags", "source_corrections",
)
WRITABLE = (
    "import_runs", "source_records", "identifier_claims", "genome_metadata",
    "ast_observations", "data_quality_flags", "source_corrections",
)


def upgrade():
    profile = context.config.attributes["profile"]
    if profile not in {"dev", "test"}:
        raise RuntimeError("Invalid migration profile")
    for statement in TABLE_DDL.strip().split(";\n"):
        if statement.strip():
            op.execute(statement)
    for statement in GUARDS:
        op.execute(statement)

    importer = f"rm_{profile}_import"
    for statement, signature in RESTRICTED_FUNCTIONS:
        op.execute(statement)
        op.execute(f"REVOKE ALL ON FUNCTION public.{signature} FROM PUBLIC")
        op.execute(f"GRANT EXECUTE ON FUNCTION public.{signature} TO {importer}")
    all_tables = ", ".join(f"public.{table}" for table in TABLES)
    insert_tables = ", ".join(f"public.{table}" for table in WRITABLE)
    op.execute(f"REVOKE ALL ON {all_tables} FROM PUBLIC")
    op.execute(f"GRANT SELECT ON {all_tables} TO rm_{profile}_runtime, {importer}, rm_{profile}_backup")
    op.execute(f"GRANT INSERT ON {insert_tables} TO {importer}")
    op.execute(f"GRANT UPDATE (status, finished_at, row_count, error_code) ON public.import_runs TO {importer}")


def downgrade():
    raise RuntimeError("The evidence foundation is forward-only")
