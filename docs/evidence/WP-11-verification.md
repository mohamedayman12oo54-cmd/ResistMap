# WP-11 verification

## Accepted predecessor and scope

GitHub confirmed PR #11 merged with candidate `345ff30ecf14e546e11b601d79b55d9d91017c66` and merge `43bef99212afb5f7695b09132a3658f923940114`. Authenticated fetch and an independent remote lookup returned that main SHA. The candidate is a merge parent and ancestor with an identical tree. The branch began clean. The unchanged predecessor suite ran before source edits with 402 passed, zero failures and zero skips in 514.22 seconds, exit 0.

WP-11 implements one read-only backend action for the local synthetic profile. CPython 3.13.2 and the existing locked Windows x64 environment were reused. PostgreSQL 18.4 is the guarded dedicated cluster at `127.0.0.1:5434`, system identifier `7717734856410800736`.

## Task completion

| Subtask | Verified result |
|---|---|
| T-11.01.1 | Requested release resolves through approved Evidence publication rules for the exact engineering-demo purpose and current view and analyze rights. |
| T-11.01.2 | Source occurrences and kind counts are exact. Each occurrence with a flag contributes once to the flagged count. |
| T-11.01.3 | A parameterized scalar PostgreSQL aggregate uses one scoped base relation in the authorization snapshot. |
| T-11.02.1 | Actual PostgreSQL verified pinned fixture totals, duplicates, overlapping flags, zero flags, all flagged, an admitted empty publication, and inaccessible scope. |
| T-11.02.2 | Exact canonical/generated OpenAPI checks, the integrated research journey, and the measured one-client and five-client workloads passed. |
| T-11.02.3 | Recorded actual 31 P0 operations, three disabled conditional P1 operations, 24 tables, 190 columns, and `0008_output`. Formal gate clearance remains with the coordinator. |

## Implementation and observed aggregates

The Analytics router, service, query, and DTO live in `backend/app/modules/analytics`. The route is `GET /api/v1/analytics/overview` with operation ID `analyticsOverview` and required query inputs `release_id` and `purpose=engineering_demo`. It returns `release_id`, `source_kind`, `source_row_count`, `genome_metadata_row_count`, `ast_row_count`, `crosswalk_row_count`, `flagged_source_row_count`, and `limitations`.

The service establishes one read-only REPEATABLE READ snapshot, revalidates the principal, and resolves a permitted publication for the supplied release. The aggregate then binds the exact release UUID and successful import-run UUID. It uses PostgreSQL `COUNT(*) FILTER` for the kinds and a correlated `EXISTS` on quality flags. The aggregate selects no raw fields and has no row cap. Its existing release and flag relationship indexes require no schema changes. The real runtime AST plan observed an Aggregate with an Index Scan and a Seq Scan in the complete suite. The focused run chose two Seq Scans for the same small fixture. The independent verification used SQL grouped source rows and `COUNT(DISTINCT f.source_record_id)` over a join.

| Synthetic release | Source occurrences | Genome metadata | AST | Crosswalk | Persisted flag occurrences | Distinct flagged source occurrences |
|---|---:|---:|---:|---:|---:|---:|
| Genome | 4 | 4 | 0 | 0 | 10 | 4 |
| AST | 12 | 0 | 12 | 0 | 30 | 12 |
| Crosswalk | 4 | 0 | 0 | 4 | 3 | 3 |

Duplicates remained in the denominator. Independent tests showed overlapping flags, all rows flagged, no flags on a nonempty release, and a legitimately empty authorized release with zero counts. The empty test used a test-local catalog expectation and a successful zero-row publication in the guarded disposable database. The pinned runtime catalog is unchanged.

Unauthenticated or invalidated sessions received 401. Missing, invalid, and repeated query inputs were rejected. Unpublished, unknown, revoked, expired, missing-rights, and unsupported source scopes returned generic 404 with no aggregate query, including under a technical admin session. The snapshot test let an earlier authorized aggregate complete across concurrent revocation and the next request saw the committed revocation. A real table-lock timeout returned sanitized 503 and the following permitted read recovered. Successful overview reads did not change case, session, or audit state. The response is descriptive and contains no percentage or inferred unique isolate count.

## OPS-22 dashboard workload

A single shared FastAPI test instance and guarded five-connection SQLAlchemy pool served one account/session in the first phase and five concurrent accounts/sessions in the second. Each client ran 15 overview reads and 15 evidence-record page reads over the authorized synthetic AST publication. A denied crosswalk release stayed outside the workload scope. Each phase accepted five case metadata updates and recorded one intentional 412, for 180 reads, ten accepted writes, and two expected conflicts total. Each result was checked against independent fixture totals or exact permitted record IDs. Post-workload checks verified each case version and success audit count.

| Clients | Reads | All reads p50 / p95 / max, ms | Overview p50 / p95 / max, ms | Records p50 / p95 / max, ms | Write attempts p50 / p95 / max, ms | Pool checkouts | Pool p50 / p95 / max, ms | Wall / CPU, s | Working set, MiB |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 30 | 48.015 / 57.593 / 65.613 | 52.897 / 65.613 / 65.613 | 45.393 / 57.593 / 57.593 | 69.024 / 139.827 / 139.827 | 72 | 0.668 / 0.932 / 3.314 | 1.968 / 1.703 | 212.96 → 212.97 |
| 5 | 150 | 132.558 / 165.605 / 260.483 | 141.968 / 186.365 / 260.483 | 126.332 / 148.303 / 161.738 | 90.070 / 153.026 / 153.026 | 312 | 4.788 / 12.461 / 158.172 | 4.200 / 5.109 | 212.97 → 213.15 |

Client times use `perf_counter` around TestClient requests and nearest-rank p50/p95. Pool timing measures the guarded SQLAlchemy checkout, including pre-ping. CPU is Python application/test-harness process time. RAM is the Windows process working set sampled before and after each phase. PostgreSQL CPU and RAM were outside the measurement, and the run establishes no production SLA.

## Scenario evidence and regression

| Scenario | Applicable WP-11 execution and result |
|---|---|
| DB-18 | `test_overview_fixture_denominator_and_distinct_flags` compared all releases against independent guarded SQL. Exact authorized aggregates and denominators passed. |
| API-10 | `test_unavailable_release_never_reaches_aggregate` and snapshot recovery checks showed 404 without aggregate retrieval for hidden releases. Dashboard checks passed. The report-list portion remains affected by F-WP10-001. |
| API-14 | The denied-release test verified a stable authorized evidence page and correct `has_more` after revocation. The scalar overview takes no pagination parameters. |
| OPS-22 | `test_ops22_dashboard_workload` passed the measured one-client and five-client workloads with zero unexpected errors. |

The extended `test_critical_research_journey` ran exact offline replay, evidence browsing and the scoped dashboard before continuing through case and attachments, eligibility, identity and comparison, attributed notes and revisions, dissent, dispute, immutable report, denied disclosure, rights changes, correction, archive and rollback. Existing native case, evidence, identity, dispute and Output checkpoints passed in the full suite.

| Check | Command and result |
|---|---|
| Focused | `python -B -m pytest -q -s --tb=short -p no:cacheprovider tests/integration/test_overview.py tests/integration/test_overview_workload.py tests/integration/test_research_journey.py tests/contract/test_baseline.py`. 16 passed, zero failed and zero skipped in 109.16 seconds, exit 0. |
| Full baseline and final | `python -B -m pytest -q -s --tb=short -p no:cacheprovider`. Baseline 402 passed, zero failed or skipped, exit 0. Final 415 passed, zero failed and zero skipped in 1,212.65 seconds, exit 0. The existing TestClient emitted one deprecation warning. |
| Contract | Canonical `openapi_spec_validator` and generated subset checks passed. All canonical Git blobs retain `3ceb549a86a8ed477aee6ca96c2df7b94fa79cd8`. |
| Dependencies | `pip check` and locked `pip_audit` passed. No lockfile changes. |
| Database | Both restricted profiles confirmed `0008_output`, 24 domain tables and 190 domain columns, and HTTP 200 readiness. The read-only dev preservation receipts matched all 24 domain tables. No development rows were seeded and no migration was applied. Original port-5432 listener PID `6272` and SCM service PID `3592` remained unchanged. |
| Source control | Accepted base `43bef99212afb5f7695b09132a3658f923940114`. Runtime `d5ee76caff622794b90cd9b964b257a9370e6968`. Final tested implementation `5b4c28b473eb3b86782fa0c2fa18f5f3c056c088`, tree `47d6e8407b19cb83cd7b0ecb185e7870da3d5200`. This evidence record is the only addition after the full suite. |

Verification used the workspace `backend/.venv` interpreter. Sanitized runner output is under `%TEMP%` in `resistmap-wp11-baseline-43bef99.log`, `resistmap-wp11-focused.log`, and `resistmap-wp11-final.log`. The read-only comparison used `resistmap-wp11-dev-preservation.json`. [Tested operator workflow](../../backend/README.md)

## Deferred Tasks & Outstanding Obligations

| ID | Origin | Status | Affected scenarios | Remediation and closure |
|---|---|---|---|---|
| F-WP10-001 | WP-10 report-list authorization, resource bounds and pagination | **OPEN_DEFERRED_TO_WP15** | DB-14, API-10, OPS-04 | WP-15, RG-05 / M5. Corrective implementation evidence and independent coordinator acceptance are required. |

The owner conditionally accepted WP-10 for local synthetic integration. WP-11 provides functional S2/M3 evidence. Formal gate acceptance is pending and RG-03 is not unconditionally cleared. Later release work retains the deferred finding and its affected acceptance portions. [Coordinator decision in PR #11](https://github.com/mohamedayman12oo54-cmd/ResistMap/pull/11#issuecomment-7633146600)


WP-11 T-11.02.3 is implemented and its local functional, contract, journey and workload evidence is recorded above. Formal S2/M3 and RG-03 acceptance remains outstanding. The coordinator must independently review the WP-11 candidate and evaluate the WP-10 conditional exception before any gate decision. The applicable register is [IP-04 Release Gate Register](../resistmap/05_backend_implementation_plan/IP-04_Release_Gate_Register.csv). Specialized security or Daybreak verification was outside the authorized WP-11 execution. No ordinary WP-11 task is blocked.
