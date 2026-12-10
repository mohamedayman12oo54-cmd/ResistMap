# BE-04 — Modules, API & Integration Architecture
Date: 2026-12-06 | BE-DEC-004 accepted with conditions (2026-12-06) | BE-DEC-001/002/003 accepted with conditions.

## 1. Purpose and evidence
Translate the accepted engineering demonstrator scope and PostgreSQL schema into implementable module boundaries and candidate transport contracts. Reviewed BE-01/02/03, physical schema dictionary, SD v2 consolidated §7 and nested SD-06 original and CT-01–10 controlled register, enhanced-model notebook refit rule and CSV feature inventory. No upstream scientific/rights approval, real data, frontend source, or trusted model runtime has been established. No code execution of joblib, no server deployment. API contract is producer-proposed, not a verified consumer agreement. All 66 BA draft requirements and 12 gates retain their inherited statuses. Real data, clinical use, M2, Track B, external export and scientific signoff remain disabled.

## 2. Modules and ownership
| Module | Owned tables | Public responsibilities | Allowed business dependencies |
|---|---|---|---|
| MOD-01 access | users, sessions | authenticate, current principal, revoke session, technical access | none |
| MOD-02 evidence | data_sources, dataset_releases, usage_decisions, import_runs, source_records, identifier_claims, genome_metadata, ast_observations, genomic_findings (gated), data_quality_flags, source_corrections | offline import, authorized queries and rights policy, source corrections | none |
| MOD-03 identity | identity_investigations, identity_links | exact-text investigation and retrieval | evidence |
| MOD-04 research | research_cases, case_members, case_evidence | lifecycle, membership, attach/detach, eligibility, case policy | evidence |
| MOD-05 review | review_notes, review_evidence, disputes, dispute_notes | comparison, notes, revision, dissent | research, evidence, identity read contracts where needed; ML optional read port injected by composition root |
| MOD-06 output | research_reports, disclosure_decisions | consistent internal snapshot and assessment | research, evidence, review, identity |
| MOD-07 analytics | none | scoped read-only aggregates | evidence |
| MOD-08 ml | model_versions, predictions (conditional) | registry, gated inference | research, evidence; runner port |
| MOD-09 operations | audit_events | sanitized audit and health | infrastructure only |
Access and operations expose cross-cutting ports. Infrastructure imports no domain modules. Module internals may not import other modules' private ORM/query implementations for writes. Read service may use a specifically owned query port for joined projections; no cross-module uncontrolled repository. Composition root wires ports, including optional ML read port for comparison; avoid review↔ML cycles. One request-scoped SQLAlchemy sync session, one use-case transaction; service owns commit/rollback, repositories never commit independently. Audit success in same transaction; denial/failure separate sanitized transaction. No blanket generic repositories or service bus. Tests enforce import directions. All 27 table specs remain unchanged; genomic table is contract-only, conditional ML tables not mandatory core migrations.

## 3. Candidate repository layout
```text
backend/
  pyproject.toml
  alembic.ini
  alembic/versions/
  app/
    main.py                  # composition root / router registration
    core/                    # config, db, errors, auth primitives, request context
    modules/
      access/                # router.py, schemas.py, service.py, models.py
      evidence/              # same pattern + importer.py, rights.py, queries.py
      identity/
      research/
      review/
      output/
      analytics/             # router, schemas, service/queries; no ORM tables
      ml/                    # router, schemas, service, models, runner_port.py
      operations/
    cli/                     # seed synthetic fixtures, import, reconcile, operator setup
  ml_runner/                 # separately installed optional runtime, JSON stdin/stdout
  contracts/                 # approved OpenAPI and model manifest after gate
  tests/unit/
  tests/integration/
  tests/contract/
  tests/fixtures/synthetic/
  .env.example
  README.md
  compose.yaml               # conditional on host support
```
Proposed structure, not existing code. Adjust package root to actual repository without changing boundaries. No secrets or model artifacts in Git. `models.py` only where tables exist; avoid empty scaffolding.

## 4. HTTP contract
`BE-04_OpenAPI_Candidate.json` is producer candidate OpenAPI 3.1; endpoint register enumerates operations. Prefix `/api/v1`; JSON, snake_case fields, UUID for internal identifiers, exact source strings, no coercion of raw identifiers; decimals as strings for fidelity. All timestamps UTC ISO8601 for actual system times; scientific dates retain raw/event-type-specific strings. DTOs whitelist allowed fields, never return ORM entities, passwords, token hashes, arbitrary raw JSON or artifact paths. Null differs from empty string, missing genomic findings differ from negative. Unknown request keys rejected; strict Pydantic validation (do not allow numeric coercion for string IDs), bounded inputs; server generates actor/id/timestamps. `source_kind` and `data_mode` are prominent UI labels; no real-mode enable endpoint. API GETs are read only. HTTP status is transport outcome, not scientific outcome; a successful disclosure assessment can return denied. No clinical interpretation, genomic inference, live alerts or outbound export route. Default limits are engineering proposals, not clinical thresholds.

### Pagination and response policy
List: `{items,limit,offset,has_more}`. Default 50, max 100, offset max 1,000,000; fetch limit+1; stable order per endpoint (release records by row_ordinal,id; other collections by created_at/id or stable primary key, cases updated_at/id). No guarantee of snapshot across changing lists. Scope/authorization before filtering, ordering or counting; no hidden rows in totals or has_more. Comparison explicitly selects 1–20 active permitted case attachment IDs; caps relevant notes/predictions at 100 each with truncation flags; detail list endpoints for traversal. Return 422 SCOPE_TOO_BROAD rather than silently truncating diagnostic identity candidates or aggregate groups when complete scope cannot be inspected. Candidate caps: identity 200 links, analytics 200 groups, request body 64 KiB (BE-05 tune). API responses no-store; request correlation header `X-Request-ID`, generated if invalid/missing.

### Error mapping
Uniform `{code,message,request_id,details:[{field,reason}]}` with sanitized reasons, never request inputs or stack traces. 400 INVALID_REQUEST malformed syntax; 401 AUTH_REQUIRED/INVALID_CREDENTIALS; 403 FORBIDDEN/CSRF_INVALID when action on visible resource forbidden; 404 NOT_FOUND missing or nonvisible resource to prevent enumeration; 409 STATE_CONFLICT; 412 VERSION_CONFLICT; 428 PRECONDITION_REQUIRED; 422 VALIDATION_FAILED/INSUFFICIENT_INPUT/SCOPE_TOO_BROAD; 429 RATE_LIMITED with Retry-After; 503 FEATURE_DISABLED/MODEL_UNAVAILABLE/MODEL_TIMEOUT/DEPENDENCY_UNAVAILABLE; 500 INTERNAL_ERROR. Do not return fake prediction or substitute 200 empty success on failure. 204 logout/revoke/detach have no JSON body. Capability endpoint reflects actual available runtime; ML failure does not make core readiness fail.

### Access and concurrency
Local admin/researcher roles; admin not automatic data or case access. Case owner may edit/archive/manage members/detach/disclosure assess; contributor can attach and create notes/disputes/reports and request gated inference; viewer read only. All case access additionally checks current per-release view/analyze/infer rights, purpose, audience; archived read-only (no writes including disclosure assessment). No real-data rights grant endpoint. No public registration, account bootstrap via restricted CLI. Session cookie rm_session HttpOnly, SameSite=Lax, Secure on HTTPS; same-origin frontend proxy preferred; local HTTP exception loopback only. Validate Origin for login and all browser writes; CSRF token returned by login/me, tied to session, `X-CSRF-Token` on authenticated writes; token kept in memory; no cookie/session value in JS. Cross-origin exact allowlist only if verified deployment requires it, never wildcard credentials. Cookie attributes, expiry, rate limits and operator controls finalized BE-05. On authenticated reads without rights return 404 for hidden objects; no role grant by client assertion. All case changes use `If-Match: "<version>"`; lock case, check version and authorization; increment for membership/attachment/note/dispute changes, return ETag even 204. Report and prediction capture expected case version without changing it (neither modifies existing case); stale version after inference rejects save. Comparison and report use consistent case snapshot. Access revoked after model run means no prediction returned/saved. For lost response do not blindly retry writes: reload current case/version/list and reconcile; import replay uses exact snapshot+digest+parser. No universal exactly-once promise. Report creation after lost response may produce separate draft; reconcile before retry. No generic idempotency table added.

## 5. Integration workflows
### Frontend
Login → cookie/CSRF → capabilities → permitted source releases → overview/list/detail → case creation → attach → identity investigation/comparison → attributed review → report draft → disclosure assessment. For write use current ETag; on 412 reload; 401 login; 403 forbidden; 404 not accessible; 422 field error; 503 capability unavailable. For restricted evidence do not expose hidden counts. Distinguish observed AST, genomic unavailable, user-asserted inputs, prediction, human note. Dashboard counts source rows, not unique isolates. UI must not show percentages when denominator zero; display missing and empty separately and report grouping/limitations. Existing FE code not available: proposed endpoints do not claim exact match to existing routes. Required handoff: repo/branch or route/component inventory, existing mock schemas, auth origins, field names and UI states. Reconcile each UI action with OpenAPI and keep one canonical contract, mapping UI labels at FE boundary rather than duplicate backend schemas. Contract tests use synthetic examples only. If FE unavailable by deadline deliver API/Swagger + documented integration blocker, not a claimed integrated release.

### Offline data integration
Operator registers permitted synthetic snapshot metadata; digest and parser contract checked; immutable source occurrences + typed projection + identifier claims + quality flags transaction; publish only successful import; exact replay returns prior success, conflicting digest/parser rejected; separate failed attempt audit; reconcile stale started. Real acquisition, raw files and rights remain gated. Fixtures must include explicit duplicates, distinct trailing-zero strings, ambiguous IDs, null/empty, censored and compound MIC, method/sign conflict, and candidate source corrections; no real record impersonation. Source correction read through record detail; synthetic candidate correction fixture/operator CLI only, no real attestation or edit API. Provider re-export and canonical antibiotic mapping unresolved; no external connector or scheduled ingestion. Importer mapping manifest must identify column, namespace, type, source date semantics, parser version; reject unmapped mandatory fields and duplicate headers; retain original raw data in restricted storage, expose only allowlisted DTOs. Do not import training table as raw scientific source or treat its internal IDs as verified genomes.

### ML integration
`BE-04_ML_Feature_Contract.json` reconstructs expected ordered 31-column panel from CSV header order and notebook full-data >=50 nonmissing refit rule; digest of supplied artifact is identity, not trust proof. Reconcile loaded artifact feature_columns, estimator keys, classes_, missing_value and verified runtime manifest only in separately authorized safe environment; never accept uploaded joblib through public API. Default disabled, even if artifact exists. Only user_asserted input contract initially: keys exact `ast__...`, S/I/R or null/omitted, strict keys, no ceftazidime target, no IDs, no unsupported categories or case folding. Map omitted/null to internal `missing` only after validation; reject all missing (one nonmissing engineering floor is NOT scientific eligibility); actual validated minimum coverage, organism, input-context and model approval remain unresolved and block inference. Source-referenced inputs disabled until verified identity, approved mapping and conflict policy. Selected estimator candidate Logistic Regression; Random Forest not auto-selected; reported metrics are pooled study-held-out with majority fallback on uncovered rows, not runtime validation of final refit or calibrated confidence. No fallback in API. Request checked against fixed model/version/digest and explicit feature contract; launch runner using fixed argv, no shell, bounded JSON, limited environment (no DB creds), no network, restricted filesystem/process permissions; time and concurrency limits BE-05. Runner input `{contract_version,model_key,artifact_sha256,features_ordered}`; output `{contract_version,model_key,artifact_sha256,predicted_class,scores}` or sanitized error with nonzero exit; reject unexpected output/mismatch/nonfinite scores; if provided map scores via classes_, require S/I/R and valid finite probabilities; otherwise null. Runner does not write DB. Validate and authorize in short transaction, close transaction before runner, recheck permissions/version/model gate after runner, persist successful prediction+audit atomically. Failures are not prediction rows. Gate on approved use, runtime, artifact trust, scientific eligibility and rights. If gate not met, capability disabled and POST returns 503. No claim of genomic prediction. No network service, queue, retraining or online model switch.

## 6. Traceability
| Inherited semantic family | Producer interface | Notes |
|---|---|---|
| CT-01 | cases, eligibility, evidence rights | purpose is not permission |
| CT-02 | sources/releases/records/identifiers | opaque source references |
| CT-03 | identity investigations | candidates, no verified transition |
| CT-04 | ast-observations/records/comparison | raw phenotype, MIC, date type |
| CT-05 | notes/disputes/comparison | attributed human claims, not signoff |
| CT-06 | correction records via offline synthetic import/detail/report | no provider attestation |
| CT-07 | reports/disclosure-assessments | no export operation |
| CT-08 | import replay, case version and reconciliation | no blind retry or exactly-once claim |
| CT-09 | deferred matched-case research study | no fictitious metrics or comparative evaluation endpoint |
| CT-10 | capabilities and explicit disabled errors | genomic and surveillance excluded; separate conditional BE-DEC-001 phenotypic adapter |
FR-01/02 cases/eligibility; FR-03/04 source provenance and typed evidence; FR-05/06 identity investigation; FR-07–10 AST and comparison; FR-11/12 genomic unavailable and explicit modality; FR-13–17 comparison/notes/disputes; FR-18–20 reports/disclosure; FR-21/22 corrections/release; FR-23/24 raw context/date distinctions; FR-29 note version lifecycle. FR-25–28 deferred governance study. These are design mappings, not accepted requirement evidence. CAP-01 access; 02 importer; 03–04 evidence; 05 research; 06 identity; 07 review; 08 review; 09 output; 10 analytics; 11–12 ML; 13 operations. No additional upstream requirements granted approval.

## 7. Planned contract/integration acceptance (not executed)
| ID | Scenario | Expected |
|---|---|---|
| API-01 | Login invalid/expired/revoked | generic 401, no sensitive data |
| API-02 | Cross-origin or missing CSRF | denied, no mutation |
| API-03 | Viewer tries mutation, admin tries foreign case | denied, no authority escalation |
| API-04 | Foreign case/attachment/note ID | 404 or scoped 422, no cross-case write |
| API-05 | Version missing or stale | 428/412, no lost update |
| API-06 | Numeric ID or unknown request key | strict 422 |
| API-07 | Trailing zeros / duplicate raw rows | exact distinct source occurrences |
| API-08 | Null/blank/compound MIC | preserved, no reclassification |
| API-09 | Candidate collisions/no match/unavailable | explicit distinct outcomes |
| API-10 | Unknown rights / revoked release | no data, counts or reports exposed |
| API-11 | Attach/review/dispute transaction failure | all writes rolled back |
| API-12 | Review revision / dissent | preserve history, no auto resolution |
| API-13 | Report created but disclosure denied | 201 assessment status denied; no export |
| API-14 | Pagination scope | stable order, no forbidden rows in has_more |
| API-15 | Model absent / disabled | 503, core ready |
| API-16 | Invalid feature / all missing / target leakage | 422; runner not invoked |
| API-17 | Runner timeout/crash/malformed output | 503, no prediction persisted |
| API-18 | Case version/rights changed during inference | reject, no saved result |
| API-19 | Authorized valid model response | conditional success with provenance; not clinical |
| API-20 | Import repeat and failure | no extra publication, source duplicates retained |
| API-21 | Error audit | sanitized correlation, no tokens/raw AST |
| API-22 | FE contract smoke test | blocked until actual consumer inspected |
| API-23 | Real data/genomic/alerts/export attempts | disabled, no bypass |
| API-24 | Case comparison scope caps | explicit truncation / unsupported scope, no silent claim |

## 8. Static verification and open decisions
42 operations, 34 paths, 56 component schemas, 541 internal references; JSON Schema dialect syntax checked, references resolved, unique operation IDs, path parameters and CSRF header presence checked. No full OpenAPI semantic validator, server contract generation, runtime, database or consumer tests executed. See endpoint register and model feature contract. Candidate limits/roles/auth protocol, exact error behavior and routes are engineering proposals; FE reconciliation, deployment origin, source fixture permissions, offline parser mappings, inference authorization/runtime, security defaults and exact package versions remain open. No implementation started. BE-DEC-004 A accepted with conditions by Product Owner on 2026-12-06: module-owned writes + versioned REST/JSON + offline ingest + isolated gated ML. Alternatives: B layer-only CRUD, loses explicit ownership; C network services, unjustified overhead. Next BE-05 security/reliability/operations; final BE-06 readiness review and handoff. No agent execution until separate plan and authorization.

## 9. BE-05 follow-on
BE-DEC-004 is accepted as an engineering direction, not consumer signoff. See BE-05 for candidate operational defaults and `BE-05_OpenAPI_Delta.json` for explicit proposed transport additions. Original OpenAPI 0.4.0 remains intact pending delta acceptance and reconciliation.


## 10. BE-06 baseline pointer
The original producer candidate 0.4.0 is historical. Implement against `BE-06_OpenAPI_Baseline.json` (0.5.0), together with the precedence/clarifications in `BE-06_Validation_and_Final_Handoff.md`. No consumer signoff. BE-05 controls accepted with conditions; no institutional gate closure.
