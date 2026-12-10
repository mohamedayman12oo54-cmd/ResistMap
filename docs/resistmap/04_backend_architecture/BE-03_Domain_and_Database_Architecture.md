# BE-03 — Domain & Database Architecture
Date: 2026-12-06 | Status: accepted with conditions (BE-DEC-003, 2026-12-06) | BE-DEC-001 and BE-DEC-002 accepted with conditions.

## 1. Purpose and source discipline
Design the PostgreSQL persistence boundary for the M1 engineering demonstrator with gated exploratory phenotypic ML. Not executable migrations, not a biological model, not institutional implementation GO. Core application must work on explicitly labelled synthetic fixtures without the ML or genomic projection. Actual data, rights, authority, retention, FE consumer contract and runtime remain unresolved. The delivery deadline is 2026-12-07, not a guarantee. Preserve all 66 BA requirements and 12 gates as inherited; no changes to their original status.

Reviewed sources: System Design v2.0 consolidated MD §§3–7; nested SD v1.0 controlled CT-01–10 register and nested SD03 `SD-03_Scientific_Data_and_Provenance.md` §§2–6; BA v2.0 `BA_REQUIREMENTS_ORIGINAL_SOURCE_66.csv` FR-01–24,29; BE-01/02; Backend Architecture Skill `02-concepts/data-modeling.md`; Data/ML/Integration Reference §§5–9,12–18; enhanced-model contract previously captured in BE-02. No raw three original CSV files, real FE repo or runnable ML environment in hand. Do not present row counts as isolates, or data rights as granted. No new model load or training.

## 2. Architecture decision and alternatives
A (recommended): normalized relational evidence-first model; one PostgreSQL database, module-owned tables, immutable technical source occurrences, typed projections, separate candidate relationships and authority/rights records. B: canonical Genome PK linked directly to AST; rejected because source identity is ambiguous, text match is not biological proof. C: JSON-only or generic EAV; raw JSON is useful for fidelity but alone weakens query/constraint clarity; not preferred. D: event sourcing/distributed databases; defer absent demonstrated need. Use UUID surrogate PKs (application-generated UUIDv4; no extension), original source strings and local snapshot/row coordinates, not inferred biological uniqueness. One source record may contain many reported identifiers; a candidate investigation may contain zero or many links. No canonical organism/isolate/genome or antibiotic master is asserted; exact raw labels support descriptive grouping. A reviewed taxonomy/antibiotic alias registry can be added by migration if authoritative semantics are supplied. SRA crosswalk uses source_records + identifier_claims, not fabricated gene data. Do not normalize co-trimoxazole or category values silently. No user-upload endpoint; controlled offline CLI only.

## 3. Domain and ownership map
- Access: users and sessions. Application role is technical, never scientific delegation.
- Evidence: source namespace, snapshot, import, raw row, typed AST/genome projection, identifier claims, quality flags, provider correction and rights decisions. Core imported evidence immutable. Raw file storage separate restricted path if permitted; no patient/host data imported before minimization/rights review.
- Identity: append diagnostic investigations and link assessments. No direct genome→AST FK. A claim identifies what a row says, not what a sample is. `no_match_in_scope` only after a completed scoped inspection.
- Research: cases, members, evidence attachments. Membership does not grant source permission. Eligibility is computed, not a signed scientific result.
- Review: immutable notes and exact attachment references, disputes and membership. Distinguish claimed capacity from authority. No signoff/resolution action in demo.
- Output: immutable internal report snapshots and disclosure assessments; rendered draft not automatically shareable.
- ML: model registry and successful predictions conditional. No genomic prediction or surveillance alerts. Analytics is a read-only query service, not another persistence model. Operations: audit events. BE-04 may combine code modules without changing table ownership.

## 4. Physical schema conventions
27 logical physical-table specifications: 24 P0 core, 1 gated genomic projection (contract only, do not migrate/activate now), 2 P1 conditional ML. P0 is a target, not a claim of implemented scope; deliver vertical slices. Model metadata may be published read-only only if rights permit; no inference until gate. Types below are PostgreSQL candidates, not executed DDL. `no` means NOT NULL; `yes` means nullable. UUID PKs generated on server. All FK deletes RESTRICT/NO ACTION by default; no cascade destroying history; explicit archive/revocation. Use UTC timestamptz for actual system times; source date strings preserve original precision and event type; unknown != ingestion time. No arbitrary clinical defaults. Text length/body/page limits engineering configurable at BE-04/05, not scientific thresholds. JSONB for raw original string map and bounded versioned metadata; service rejects duplicate header names, malformed JSON or nonstring source cells; raw bytes hash is separate from canonical row hash (canonical ordered fields, explicit null/empty, UTF-8). JSONB does not preserve byte formatting, column order or original CSV quoting; immutable authorized original artifact retained separately where permitted. No raw sensitive fields in API/logs by default. Table-specific CHECKs and constraints below are required where declaratively expressible; cross-table/role/state semantics enforced in transactional services plus restricted DB grants. No physical DDL or migrations produced yet.

### 4.1 Table catalogue and data dictionary
### 1. `users` — P0 / access
Local demo identities; not scientific authority.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK generated server-side |
| username | text | no | unique normalized login name |
| password_hash | text | no | Argon2id encoded hash; never exposed |
| role | text | no | admin or researcher; proposed technical roles only |
| is_active | boolean | no | default true |
| created_at | timestamptz | no | server timestamp |

**Invariants:** CHECK role in allowed technical roles; no automatic data grant for admin.

**Index candidates:** UNIQUE username

### 2. `sessions` — P0 / access
Revocable opaque browser sessions.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| user_id | uuid | no | FK users.id |
| token_hash | text | no | unique cryptographic digest of random token |
| created_at | timestamptz | no | server timestamp |
| expires_at | timestamptz | no | server expiry |
| revoked_at | timestamptz | yes | null means not explicitly revoked |

**Invariants:** expires_at > created_at; expired/revoked/inactive user denied; no raw token stored.

**Index candidates:** UNIQUE token_hash; (user_id, expires_at)

### 3. `data_sources` — P0 / evidence
Provider namespace, not source rights or biological identity.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| namespace | text | no | unique stable internal source namespace |
| provider_name | text | no | source name |
| provider_uri | text | yes | known reference only |
| created_at | timestamptz | no | server timestamp |

**Invariants:** UNIQUE namespace; no fabricated URI.

**Index candidates:** UNIQUE namespace

### 4. `dataset_releases` — P0 / evidence
Immutable local snapshot identity; publisher version may be unknown.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| source_id | uuid | no | FK data_sources.id |
| snapshot_key | text | no | stable local import key within source |
| provider_release | text | yes | literal publisher version if known |
| source_uri | text | yes | original export locator |
| file_name | text | no | safe display basename |
| file_sha256 | text | no | 64 lowercase hex characters |
| source_kind | text | no | synthetic or real |
| retrieved_at | timestamptz | yes | known acquisition time, not collection date |
| registered_at | timestamptz | no | server timestamp |
| artifact_locator | text | yes | restricted immutable original bytes locator if permitted |

**Invariants:** UNIQUE(source_id,snapshot_key); same key different digest rejected; source_kind immutable; no implied rights; original bytes retained only with permission.

**Index candidates:** (source_id, file_sha256) nonunique

### 5. `usage_decisions` — P0 / evidence
Append-only purpose- and action-specific rights evidence.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| release_id | uuid | no | FK dataset_releases.id |
| purpose | text | no | explicit purpose code |
| operation | text | no | import, view, analyze, infer, retain, export |
| audience | text | no | explicit audience key; internal distinct from external |
| status | text | no | allowed, denied, unknown |
| basis_ref | text | yes | evidence of source authority, required for allowed |
| authority_label | text | yes | attribution, not app role |
| recorded_by | uuid | no | FK users.id |
| recorded_at | timestamptz | no | server timestamp |
| expires_at | timestamptz | yes | if applicable |
| supersedes_id | uuid | yes | FK usage_decisions.id |

**Invariants:** CHECK operation/status vocab; allowed requires basis and authority; supersession same scope, no fork/cycle (service + transaction); deny on missing, conflict, expiry or unverified authority; no real-data grant endpoint in demo.

**Index candidates:** (release_id,purpose,operation,audience,recorded_at DESC); UNIQUE supersedes_id where nonnull

### 6. `import_runs` — P0 / evidence
Offline attempts, with one successful publication per snapshot.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| release_id | uuid | no | FK dataset_releases.id |
| actor_id | uuid | no | FK users.id |
| parser_version | text | no | immutable code/mapping version |
| status | text | no | started, succeeded, failed |
| started_at | timestamptz | no | server timestamp |
| finished_at | timestamptz | yes | terminal timestamp |
| row_count | bigint | yes | published count on success |
| error_code | text | yes | sanitized failure code |

**Invariants:** Partial UNIQUE release_id WHERE status=succeeded; UNIQUE(id,release_id); status transitions only started→terminal; import and publication atomic; retry after stale started reconciled.

**Index candidates:** (release_id,started_at DESC)

### 7. `source_records` — P0 / evidence
One occurrence in a specific imported file, not an isolate or unique biological event.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| release_id | uuid | no | FK dataset_releases.id |
| import_run_id | uuid | no | composite FK (import_run_id,release_id) to import_runs |
| row_ordinal | bigint | no | 1-based data record ordinal, not physical line number |
| record_kind | text | no | genome_metadata, ast, crosswalk, genomic_finding, other |
| raw_fields | jsonb | no | source column names and original text/null, no numeric coercion |
| row_sha256 | text | no | digest of deterministic lossless row serialization |
| created_at | timestamptz | no | server timestamp |

**Invariants:** UNIQUE(release_id,row_ordinal); ordinal > 0; immutable; row hash NOT unique; JSON object and string/null values validated; duplicate header/encoding rejected; no unsupported genomic import.

**Index candidates:** (release_id,record_kind,row_ordinal); (release_id,row_sha256) nonunique

### 8. `identifier_claims` — P0 / evidence
Opaque identifier reported on any record.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| source_record_id | uuid | no | FK source_records.id |
| field_name | text | no | literal source column |
| namespace | text | no | identifier scheme e.g. provider genome, SRA, BioSample |
| raw_value | text COLLATE "C" | no | exact nonempty reported text |
| ordinal | integer | no | occurrence in field, default 1 |

**Invariants:** UNIQUE(source_record_id,field_name,ordinal); ordinal > 0; no UNIQUE raw_value; no trim/cast for identity; missing handled by source context.

**Index candidates:** (namespace,raw_value,source_record_id); (source_record_id)

### 9. `genome_metadata` — P0 / evidence
Typed projection of a metadata row; not canonical genome.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| source_record_id | uuid | no | PK/FK source_records.id |
| organism_raw | text | yes | reported name |
| strain_raw | text | yes | reported strain |
| country_raw | text | yes | reported geography |
| collection_date_raw | text | yes | reported collection date text |
| submission_date_raw | text | yes | reported submission date text |
| assembly_raw | text | yes | reported assembly if present |
| projection_version | text | no | parser version |

**Invariants:** One per metadata source record; kind consistency enforced at publication; identifiers in identifier_claims; no patient-specific fields projected.

**Index candidates:** (organism_raw,source_record_id); (country_raw,source_record_id)

### 10. `ast_observations` — P0 / evidence
Typed source AST projection with separate lexical parsing.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| source_record_id | uuid | no | PK/FK source_records.id |
| antibiotic_raw | text | yes | literal name, not canonical antibiotic id |
| phenotype_raw | text | yes | source category exactly as reported |
| measurement_raw | text | yes | original expression |
| sign_raw | text | yes | separate reported sign field |
| unit_raw | text | yes | original unit |
| method_raw | text | yes | original method |
| standard_raw | text | yes | original standard, including literal missing |
| standard_year_raw | text | yes | original version/year string |
| test_date_raw | text | yes | reported AST event date only |
| parse_status | text | no | missing, scalar, censored, compound, ambiguous, unparsed |
| parsed_comparator | text | yes | lexical extraction only |
| parsed_value | numeric | yes | exact decimal scalar only; censored value is bound |
| projection_version | text | no | parser/rule version |

**Invariants:** One per AST row; kind checked at publication; scalar/censored require numeric and comparator; compound/ambiguous/missing/unparsed have no scalar or parsed comparator; never infer phenotype, no verified genome FK, no UNIQUE genome+drug.

**Index candidates:** (antibiotic_raw,source_record_id); (antibiotic_raw,phenotype_raw,source_record_id)

### 11. `genomic_findings` — GATED / evidence
Future observed gene/variant projection, schema contract only; no ingestion route.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| source_record_id | uuid | no | PK/FK source_records.id |
| finding_type | text | no | reported modality |
| finding_raw | text | no | reported finding |
| tool_name | text | yes | reported tool |
| tool_version | text | yes | reported version |
| reference_release | text | yes | reported reference database release |
| projection_version | text | no | parser version |

**Invariants:** No row or live import until separate scope/data approval; missing genomic evidence not negative; no direct AST relationship.

**Index candidates:** None until activated

### 12. `data_quality_flags` — P0 / evidence
Derived record-level warning with rule provenance.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| source_record_id | uuid | no | FK source_records.id |
| rule_code | text | no | stable rule identifier |
| rule_version | text | no | derived rule version |
| severity | text | no | engineering warning classification |
| details | jsonb | no | sanitized operands/limitations |
| detected_at | timestamptz | no | server timestamp |

**Invariants:** UNIQUE(source_record_id,rule_code,rule_version); append new rule version; quality flag is not scientific rejection/eligibility.

**Index candidates:** (rule_code,source_record_id)

### 13. `identity_investigations` — P0 / identity
One source-centered investigation, including no candidates.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| anchor_record_id | uuid | no | FK source_records.id |
| method | text | no | e.g. exact_text diagnostic |
| method_version | text | no | versioned diagnostic method |
| scope_snapshot_ids | uuid[] | no | explicit inspected release ids; validated by service |
| outcome | text | no | not_checked, no_match_in_scope, candidates_found, ambiguous, unavailable |
| reason | text | yes | limits and unavailable context |
| created_by | uuid | no | FK users.id |
| created_at | timestamptz | no | server timestamp |

**Invariants:** Append-only diagnostic snapshot; validate each release scope exists and permitted; no_match only after complete permitted scoped search; no inferred biological uniqueness.

**Index candidates:** (anchor_record_id,created_at DESC)

### 14. `identity_links` — P0 / identity
Candidate pair and separate authority assessment history.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| investigation_id | uuid | no | FK identity_investigations.id |
| left_claim_id | uuid | no | FK identifier_claims.id |
| right_claim_id | uuid | no | FK identifier_claims.id |
| status | text | no | suggested, disputed, verified, rejected |
| basis | jsonb | no | operands, reason, supporting/contradicting references |
| assessor_id | uuid | yes | FK users.id; actor, not scientific authority |
| authority_ref | text | yes | required for verified/rejected authority assessment |
| supersedes_id | uuid | yes | FK identity_links.id |
| created_at | timestamptz | no | server timestamp |

**Invariants:** CHECK left != right; validate anchor/scope and distinct underlying source records; supersession same pair/investigation, no fork/cycle; verified/rejected disabled for demo unless separately authorized. No unique claim across links.

**Index candidates:** (investigation_id,created_at,id); (left_claim_id); (right_claim_id); UNIQUE supersedes_id where nonnull

### 15. `source_corrections` — P0 / evidence
Explicit correction relationship; provider is authoritative.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| old_record_id | uuid | no | FK source_records.id |
| new_record_id | uuid | no | FK source_records.id |
| status | text | no | candidate or provider_attested |
| authority_ref | text | yes | provider evidence, required for provider_attested |
| reason | text | no | recorded explanation |
| recorded_by | uuid | no | FK users.id |
| recorded_at | timestamptz | no | server timestamp |

**Invariants:** CHECK old != new; unique pair; no cycles; provider_attested requires independent authority verification; disabled in real demo scope; no overwrite.

**Index candidates:** (old_record_id); (new_record_id)

### 16. `research_cases` — P0 / research
Bounded research question; technical lifecycle only.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| owner_id | uuid | no | FK users.id |
| title | text | no | bounded text |
| question | text | no | research question |
| purpose | text | no | purpose key |
| status | text | no | draft or archived |
| version | integer | no | optimistic concurrency, default 1 |
| created_at | timestamptz | no | server timestamp |
| updated_at | timestamptz | no | server timestamp |

**Invariants:** version > 0; purpose immutable after evidence attached; archived read-only; eligibility computed separately from current permissions and evidence; no approved state.

**Index candidates:** (owner_id,updated_at DESC,id)

### 17. `case_members` — P0 / research
Explicit sharing inside case, not source use permission.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| case_id | uuid | no | FK research_cases.id |
| user_id | uuid | no | FK users.id |
| access_level | text | no | viewer or contributor |
| added_by | uuid | no | FK users.id |
| added_at | timestamptz | no | server timestamp |
| revoked_at | timestamptz | yes | explicit revocation |

**Invariants:** PK(case_id,user_id); owner implicit; member access never grants data rights; revoke/reactivate audited; role policy technical only.

**Index candidates:** (user_id,case_id)

### 18. `case_evidence` — P0 / research
Case references to immutable source records.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| case_id | uuid | no | FK research_cases.id |
| source_record_id | uuid | no | FK source_records.id |
| added_by | uuid | no | FK users.id |
| added_at | timestamptz | no | server timestamp |
| removed_at | timestamptz | yes | logical detach, never destroys prior reference |
| removed_by | uuid | yes | FK users.id |

**Invariants:** UNIQUE(case_id,id); partial UNIQUE(case_id,source_record_id) WHERE removed_at IS NULL; paired removed fields; authorized case + source view/analyze; reattach creates new occurrence.

**Index candidates:** (source_record_id); (case_id,added_at,id)

### 19. `review_notes` — P0 / review
Immutable attributed research note/version, not scientific signoff.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| case_id | uuid | no | FK research_cases.id |
| author_id | uuid | no | FK users.id |
| note_type | text | no | comment, comparability, interpretation, discordance, non_conclusion |
| body | text | no | bounded nonempty research text |
| claimed_capacity | text | yes | author assertion, not delegated authority |
| comparability | text | yes | not_determined, comparable_claim, not_comparable_claim |
| uncertainty | text | yes | explicit limitations |
| supersedes_id | uuid | yes | composite FK (case_id,supersedes_id) to review_notes(case_id,id) |
| created_at | timestamptz | no | server timestamp |

**Invariants:** UNIQUE(case_id,id); author-only revision unless explicit authority; same note type and same author for supersession; no fork/cycle; claimed comparison not approved adjudication; at least one evidence ref for interpretation/comparability/discordance.

**Index candidates:** (case_id,created_at,id); UNIQUE supersedes_id where nonnull

### 20. `review_evidence` — P0 / review
Exact case attachment references for a note.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| case_id | uuid | no | FK research_cases.id |
| note_id | uuid | no | composite FK (case_id,note_id) to review_notes |
| case_evidence_id | uuid | no | composite FK (case_id,case_evidence_id) to case_evidence |

**Invariants:** PK(note_id,case_evidence_id); same case enforced by composite FKs; immutable; note and refs atomic.

**Index candidates:** (case_evidence_id,note_id)

### 21. `disputes` — P0 / review
Open research disagreement, separate from lab truth.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| case_id | uuid | no | FK research_cases.id |
| opened_by | uuid | no | FK users.id |
| reason | text | no | nonempty reason |
| status | text | no | open (only enabled state) |
| opened_at | timestamptz | no | server timestamp |

**Invariants:** UNIQUE(case_id,id); at least two distinct note versions in same case; no auto winner or scientific resolution until authorized scope.

**Index candidates:** (case_id,opened_at,id)

### 22. `dispute_notes` — P0 / review
Dispute-to-note join preserving original disagreement.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| case_id | uuid | no | FK research_cases.id |
| dispute_id | uuid | no | composite FK (case_id,dispute_id) to disputes |
| note_id | uuid | no | composite FK (case_id,note_id) to review_notes |

**Invariants:** PK(dispute_id,note_id); immutable; at least two notes enforced in creation transaction.

**Index candidates:** (note_id,dispute_id)

### 23. `research_reports` — P0 / output
Immutable reproducible internal research draft snapshot.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| case_id | uuid | no | FK research_cases.id |
| created_by | uuid | no | FK users.id |
| case_version | integer | no | case revision captured |
| snapshot | jsonb | no | versioned manifest of source/attachment/note/dispute/link/correction refs, limitations and scope; no uncontrolled raw data copy |
| snapshot_sha256 | text | no | digest of deterministic snapshot serialization |
| schema_version | text | no | report contract version |
| created_at | timestamptz | no | server timestamp |

**Invariants:** UNIQUE(case_id,id); report refs checked against same case and permitted sources at creation; immutable; internal view rechecks rights for all referenced data; no public links.

**Index candidates:** (case_id,created_at DESC,id)

### 24. `disclosure_decisions` — P0 / output
Per-report per-recipient attempt assessment, not actual transmission.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| report_id | uuid | no | FK research_reports.id |
| requested_by | uuid | no | FK users.id |
| purpose | text | no | explicit use purpose |
| audience | text | no | recipient scope key |
| status | text | no | allowed, denied, unknown |
| reason_codes | jsonb | no | bounded policy outcome |
| basis_refs | jsonb | no | rights decision refs and any independent authority refs |
| policy_version | text | no | engineering policy version |
| created_at | timestamptz | no | server timestamp |

**Invariants:** Append-only; real external disclosure denied by default, even if report exists; synthetic local export only if explicitly allowed; re-evaluate every download, prior allow is not token.

**Index candidates:** (report_id,created_at DESC,id)

### 25. `audit_events` — P0 / operations
Sanitized append-only action audit, not event sourcing.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| actor_id | uuid | yes | FK users.id; null for system events |
| action | text | no | stable action code |
| resource_type | text | no | technical resource type |
| resource_id | text | yes | opaque internal reference; intentionally not polymorphic FK |
| outcome | text | no | success, denied, failed |
| request_id | text | yes | correlation id |
| metadata | jsonb | no | allowlisted non-sensitive data |
| created_at | timestamptz | no | server timestamp |

**Invariants:** No passwords/tokens/raw AST/host metadata/request bodies; successful writes audited same transaction, denials separate transaction; no automatic retention claim.

**Index candidates:** (resource_type,resource_id,created_at); (created_at,id)

### 26. `model_versions` — P1 / ml
Approved or disabled model registry, one row per estimator version.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| model_key | text | no | stable estimator name |
| version | text | no | release identifier |
| artifact_sha256 | text | no | approved digest, not trust proof |
| model_kind | text | no | phenotypic_ast |
| target_antibiotic | text | no | ceftazidime |
| feature_contract | jsonb | no | ordered feature list, category vocabulary, missing semantics, contract revision |
| evaluation_metadata | jsonb | no | reported metrics, cohort limitations, provenance |
| runtime_manifest | jsonb | no | verified dependencies before enablement |
| status | text | no | disabled, available, retired |
| approval_ref | text | yes | required for available |
| created_at | timestamptz | no | server timestamp |

**Invariants:** UNIQUE(model_key,version); immutable contract/artifact/metrics; status may change by gated operator, audited; approval and runtime verification required; one target only.

**Index candidates:** (model_key,status)

### 27. `predictions` — P1 / ml
Separate successful inference record, never AST observation.

| Column | Type | Nullable | Rule |
|---|---|---|---|
| id | uuid | no | PK |
| model_version_id | uuid | no | FK model_versions.id |
| case_id | uuid | no | FK research_cases.id |
| requested_by | uuid | no | FK users.id |
| input_origin | text | no | user_asserted or source_referenced |
| input_snapshot | jsonb | no | exact validated ordered features and source refs where applicable |
| input_sha256 | text | no | digest of deterministic input serialization |
| predicted_class | text | no | S, I, R |
| scores | jsonb | yes | raw model scores with class mapping, not calibrated confidence |
| limitations | jsonb | no | required scientific scope and uncertainty |
| created_at | timestamptz | no | server timestamp |

**Invariants:** Only successful gated inference; validate current rights and case membership before and after runner; verified reference linkage required for source-derived inputs; no target leakage; no fallback result; immutable; no FK to biological genome.

**Index candidates:** (case_id,created_at DESC,id); (model_version_id,created_at)

## 5. Relationships and cardinality
The Mermaid view shows principal relationships; the dictionary is authoritative for actor, supersession and composite FK details.
- Source 1:N snapshots; snapshot 1:N attempts and occurrences (0 or 1 successful publication). Source record 1:N identifier claims/quality flags; source record 0:1 matching typed projection. These are technical cardinalities only.
- Investigation N:1 anchor record and 1:0..N links; each link has two exact identifier claim references. Competing pairs, ambiguous/no-match and historical assessments retained. No FK directly linking a biological genome to an AST.
- Record 0:N corrections in either direction; correction graph acyclic; preserve old/new. A source correction is not an author revision of a note.
- User 1:N sessions/cases; case N:M users via case_members; case N:M source_records via case_evidence (multiple historical attachments). Case 1:N notes; notes N:M case attachments, disputes N:M notes; composite keys forbid cross-case evidence. Case 1:N report drafts and (conditional) predictions. Report 1:N disclosure attempts. Model version 1:N predictions.
- See BE-03_ERD.mmd for the relationship diagram. Scope of arrays/JSON references in investigations/reports/ML is validated at service boundary and tested; no hidden assumption of referential integrity by JSONB. Canonical IDs in reports are historical references; evidence tables cannot be hard-deleted in normal workflows. If lawful erasure required, pause use and follow an authority-approved retention/erasure procedure, not a blanket immutable-retention promise.

## 6. Source and scientific invariants
| Invariant | Enforcement / failure |
|---|---|
| Original IDs strings, trailing zeros distinct | Import CSV strings, `COLLATE "C"`, strict string DTO; no whitespace/numeric repair; index nonunique. |
| Source duplicates preserved | row_ordinal per immutable snapshot unique; content hash nonunique; exact duplicates flag only. |
| No silent phenotype remapping | raw phenotype/measurement/sign/unit/standard/year retained; scalar parse lexical only; mixed or contradictory context warned. |
| Missingness explicit | raw empty/null/literal missing preserved; API availability states separately computed; unavailable != no match != negative != denied. |
| No implicit biological join | links explicit; verified/rejected authority transitions blocked unless validated authority; no source->genome biology FK. |
| No automatic comparability/discordance | human claim and uncertainty separate; no supported rubric, so system does not conclude. |
| Data rights precede processing | deny missing/unknown/expired/conflicting grants; real-data mode closed; do not expose restricted counts or metadata; rights checks all reads/writes/imports/downloads. |
| Revision fidelity | old and new source records and notes remain; reports pin versions, display stale/reference drift when applicable; no retroactive overwrite. |
| Model != observation | separate model_versions/predictions, explicit origin and model version; disabled by default, no fake output, no fallback. |

### AST examples (synthetic, not actual evidence)
| raw measurement | raw phenotype | parse status | parsed comparator | parsed value | explanation |
|---|---|---|---|---|---|
| `<=8/4` | `Intermediate` | compound | NULL | NULL | preserve exact expression, no scalarization |
| `>16` | `Resistant` | censored | `>` | 16 | bound, not measured equality |
| `==6` | blank | ambiguous | NULL | NULL | no correction or inferred phenotype |
| blank | `Susceptible-dose dependent` | missing | NULL | NULL | label preserved, no MIC |
| `4` | blank | scalar | `=` | 4 | lexical implicit equality, no classification |
If source sign conflicts with measurement, retain both and flag; parsing may stay unparsed/ambiguous and no clinical inference. Unsupported drug names (`beta-lactam`, `publicatiion`) flagged, no ordinary canonical agent assignment; raw grouping may show them separately. Preserve exact measurement categories and denominator definitions in analytics.

## 7. Transaction, concurrency and access strategy
1. Import: pre-register release metadata with stable snapshot key and rights check before acquiring/reading bytes. Take release-row lock (or equivalent explicit serialization) for publication; verify digest, headers, parser contract, source kind and scope, stage bounded rows; transaction inserts occurrences, projections, claims, flags, success count and audit together. No partially visible snapshot; publish only on success. A separate committed started attempt is marked failed on rollback via separate transaction; stale started after crash is reconciled before retry; partial unique index prevents double successful publication. Replay same snapshot+digest+parser returns original success, no new rows. Same key/different digest or parser version after publication rejected; reprocessing policy later, new explicitly named derivation version only, never mutate raw evidence. Distinct provider snapshot may reuse bytes; do not globally dedup by content. Initial importer may batch within one transaction; measure real import size and memory before optimizing. No long network calls in transaction.
2. Cases: optimistic version on mutating case, membership and attachment/note/dispute changes; lock case row, validate current rights and ownership, compare expected version, increment on success, audit atomically. On conflict return stable conflict outcome; no lost updates. Exact historical report creation uses consistent case snapshot and pinned referenced rows; no overwrite. Archived cases cannot mutate; reads remain rights checked. Do not equate archived with scientifically signed.
3. Review/dispute: append note + refs or dispute + links atomically; validate current attachment for new note and same case; previous removed attachments remain reconstructable. Author revision with new row; unique supersedes prevents competing revision branches; conflicting independent notes allowed. No reviewer signoff workflow in P0.
4. Corrections/rights: append decision/correction, lock logical scope for supersession checks; no cycles, no update of source records. Real data import/view/export gated independently; no application grant from role. Deny precedence for unresolved conflicts. Recheck rights on report access and export; no cache of allow decisions as authority. Actual revocation semantics/retention owner must approve before real use; default closed. Under demo, no real data or external publication at all.
5. ML: validate request, model gate and permitted input before runner; no open DB transaction while process runs; after bounded runner completes recheck case/model/rights and persist success+audit atomically. Ineligible/timeout/error is not a prediction. Snapshot retains feature contract and exact origin; user-provided AST inputs remain user assertions. Do not infer from candidate links or missing-only features. Scores are raw and may be omitted, not calibrated confidence. No automatic clinical threshold.
6. Transactions: READ COMMITTED default; explicit locks/optimistic version for concurrent modifications; read-consistent report capture via case lock plus immutable source references and recheck rights; serializable transactions not global default. Use separate migration owner, runtime limited grants, offline importer restricted writer, ML runner no DB credentials. Service owns cross-module writes through explicit use cases, shared transaction where needed. Audit denial/failure sanitized separately if business transaction rolled back.

## 8. Query/index and capacity design
Baseline is historical ~195,795 AST rows, ~62,385 metadata and ~6,983 crosswalk rows (not biological counts, not verified current imports). PostgreSQL sufficient as candidate; actual benchmark pending. Default B-tree on PK/unique and high-value FK lookup/order keys listed above; do not duplicate implicit PK/unique indexes. Exact identifier lookup `(namespace,raw_value,source_record_id)`; AST raw antibiotic/category filtering; source release + kind + ordinal; case owner/member and timestamps; review/report history. For browse use bounded cursor `(sort_value,id)` with deterministic null handling or small offset where appropriate; default page 50, max 100 proposed, verify BE-04. Stable exact raw labels with explicit inclusion denominators and missing/unknown counts; no resistance rate for unverified grouped biological isolates; no MIC scalar aggregation on censored/compound or incomparable records. Rights filtered before aggregates, pagination or counts. No materialized views, partitioning, Redis, search cluster, GIN/trigram indexes by default. Use EXPLAIN (ANALYZE, BUFFERS) on representative permitted fixtures; add indexes only when query plan/latency warrants; no numeric SLA asserted. P0 analytics can query live filtered projections; not an independent data warehouse.

## 9. Traceability and planned acceptance
| BA requirements | CT / driver | Tables / behavior |
|---|---|---|
| FR-01,02 | CT-01 / AD-05,10 | research_cases, case_evidence, usage_decisions; explicit purpose & unknown eligibility |
| FR-03,04 | CT-02,04 / AD-06,08 | sources/releases/records and modality projections; independent review and predictions |
| FR-05,06 | CT-03 / AD-03 | identifier_claims, investigations, links; exact strings, ambiguous candidates |
| FR-07–10 | CT-04 / AD-04 | ast_observations, quality flags; round-trip raw MIC/phenotype and dates |
| FR-11,12,22 | CT-02,10 / AD-08,11 | gated genomic contract; explicit unavailable state, never fabricated |
| FR-13–17,29 | CT-05 / AD-07 | review_notes, review_evidence, disputes/dispute_notes; claimed status independent of signoff |
| FR-18–20 | CT-07 / AD-05,06 | report draft + separate disclosure; rights rechecked |
| FR-21,23,24 | CT-06,04 / AD-04,11 | correction refs, versions, raw date fields, quality/missingness |
| FR-25–28 | CT-09 / AD-02 | upstream option evaluation remains governance work, not application schema |
| BE-AD-03 | CT-10 (original exclusion retained) / AD-08 | conditional bounded phenotypic ML extension, not M2; no inference until approved |
| BE-AD-01,04 | CT-08 / AD-12,13 | idempotent publication, operational audit, bounded query benchmark |

Tests (NOT EXECUTED): DB-01 opaque strings `562.5690` vs `562.56900` round-trip and duplicate claims accepted; DB-02 repeated identical source rows persisted separately, same snapshot replay unchanged; DB-03 same key different digest rejected; DB-04 forced mid-import failure rollback; DB-05 compound/censored/invalid MIC fidelity; DB-06 missing phenotype no inferred label; DB-07 multiple conflicting links and no-match-in-scope; DB-08 unverified link cannot enable verified comparison; DB-09 unknown rights deny view/count/export/import; DB-10 cross-case note refs and dispute refs FK rejection; DB-11 concurrent edit rejects stale version; DB-12 conflicting notes and historical supersession; DB-13 correction cannot overwrite prior source/report; DB-14 report retrieval rechecks revoked rights; DB-15 restart persistence and migration from empty database; DB-16 all missing / timeout / disabled ML no prediction record; DB-17 successful authorized inference separate from AST (conditional); DB-18 rights-filtered aggregate and stable pagination; DB-19 secrets/raw evidence excluded from logs; DB-20 real data denied by default even for admin. Test exact SQL constraints and DB grants on PostgreSQL, not SQLite as substitute. Test synthetic cases explicitly labelled; no clinical validation claim.

## 10. Open decisions and handoff
BE-DEC-003 A accepted with conditions on 2026-12-06; BE-04 binds endpoints, permissions matrix, module structure and FE contracts; BE-05 freezes security/ops controls; BE-06 reviews traceability and readiness. Exact DDL/Alembic migration and ORM implementation belong to implementation plan/agents, not executed here. The dictionary specifies proposed columns, data types, nullability and invariants; constraint names, full SQL, FK indexes, limits, and tests must be derived/reviewed before execution. No PostgreSQL instance provisioned; no migration run. No raw schema mapping from actual source headers verified, so import mapping and data retention/usage policy are release gates. Confirm actual frontend needs, auth role visibility and permissible data; keep unsupported features unavailable. The proposed number of tables follows cardinalities and history; it is not a reason to implement future capabilities. No GATE-01–12 closed.


**BE-06 precedence:** the reconciliation annex fixes transport mapping and transaction clarifications; physical dictionary unchanged. BE-04 offset pagination is authoritative for v1; no cursor contract in this baseline. The ERD is a principal-relationship view, not all foreign keys.
