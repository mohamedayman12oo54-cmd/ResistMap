# WP-13 verification — Exact identifier search and descriptive analytics

## Provenance and scope

Local synthetic integration only. [PR 13](https://github.com/mohamedayman12oo54-cmd/ResistMap/pull/13) merged into `4a1370487a6e41016e14805aa355fbc71722778d`. GitHub and fetched origin/main agreed. The accepted second parent `99bdc0626cb3134eb96734b9e1df0bb5eb19b4d1` had an empty tree diff against that merge. Branch `resistmap/wp-13` started there.

- `4603c0292b0a9993eae3284fb36f9ecc4eb7ebb7` — exact claim search
- `b9d21d7dd8be13969f326de48f1d9ac3e836d45b` — distributions and route logging
- `e381a642d491c166fa2c4e4240f12ff2fb266d38` — tests and final regression target
- Only this evidence and [backend README](../../backend/README.md) follow the tested implementation.

Requirements follow [WP-13](../resistmap/05_backend_implementation_plan/IP-03_Work_Packages/WP-13.md), IP-03/04 registers, BE-03 through BE-06, the synthetic manifest and prior evidence. Paths below are relative to backend.

## Implementation and task evidence

Both `app/modules/evidence` and `app/modules/analytics` extend router.py, schemas.py, service.py and queries.py. `app/core/logging.py` adds route templates. The operations are authenticated GETs under /api/v1. Evidence uses authorized_snapshot and selected_publication. Analytics shares the overview's revalidated principal and selected current view/analyze scope. Each read uses read-only REPEATABLE READ. Publication selection precedes data queries restricted by release and successful run. No mutation, new index, cache, service or migration was introduced.

| Task | Ordinary verification and result | Evidence |
| --- | --- | --- |
| T-13.01.1 | PASS. Required purpose and release, exact namespace and raw text, no numeric conversion or normalization. | test_identifier_search.py |
| T-13.01.2 | PASS. Candidate claims preserved by occurrence, deterministic limit-plus-one pages and selected publication. | test_claim_pagination_and_opaque_text |
| T-13.01.3 | PASS. Collisions, trailing zeros, whitespace, missing matches and unavailable releases. | test_exact_claims, test_search_validation_and_scope |
| T-13.02.1 | PASS. Three raw groupings, exact optional filter, complete denominator, separate null and blank, missing projection error. | test_distributions.py |
| T-13.02.2 | PASS. All-row denominator, distinct rows per rule, overlaps and unflagged rows. | test_quality_fixture, test_distinct_rule_versions_and_unflagged |
| T-13.02.3 | PASS. 0, 199, 200 and 201 groups on both routes. | test_bounds |
| T-13.03.1 | PASS. Mixed published, revoked and unknown rights, stable in-flight snapshot and subsequent scoped results. | test_mixed_release_snapshot |
| T-13.03.2 | PASS. Stable repeated pages, captured SQL parameters and runtime plans. | explain helper and independent SQL in both new test files |
| T-13.03.3 | PASS. Overview, Evidence, integrated journey, workload and contracts. | Focused and full runs below |

## Independent fixture results

The backup role independently selected claim rows by exact namespace and value, joined to successful runs and ordered by source row ordinal, source UUID, field name (C), claim ordinal, claim UUID. All six claim fields and four page fields matched. Namespace uses the indexed text column's native equality and raw_value has C collation. Parameters remain bound. No identity link or investigation is created.

| fictional-genome raw text | Genome | AST | Crosswalk |
| --- | ---: | ---: | ---: |
| `562.5690` | 3 | 10 | 1 |
| `562.56900` | 1 | 2 | 1 |
| `562.569` | 0 | 0 | 0 |
| `562.56901` | 0 | 0 | 0 |
| one space on either side of `562.5690` | 0 | 0 | 1 |
| empty | 0 | 0 | 0 |

The isolated 104-match case added 101 same-row claims with distinct ordinals. Repeated pages of 1, 50 and 100 matched the independent ordered slice through offset 1000000 with correct has_more. Separate namespaces, case, spaces and composed/decomposed Unicode were tested. The default page was 50 at offset zero.

Independent PostgreSQL grouping across AST projections and successful source rows matched every returned group and sum. Groups use C ordering with SQL NULL first. Original labels have no inferred interpretation.

| Group or exact filter | Denominator | Observed groups |
| --- | ---: | --- |
| phenotype_raw | 12 | NULL 3, empty 3, I 1, NA 1, R 2, S 2 |
| antibiotic_raw | 12 | synthetic-agent-a 9, synthetic-agent-b 2, unsupported-synthetic-label 1 |
| method_raw | 12 | synthetic-method-a 11, synthetic-method-b 1 |
| synthetic-agent-a | 9 | NULL 3, empty 3, R 2, S 1 |
| synthetic-agent-b | 2 | I 1, NA 1 |
| unsupported-synthetic-label | 1 | S 1 |
| empty, case change or trailing space on pinned fixture | 0 | none |

A test-local blank antibiotic matched one row with its spaced method label intact while omission included all 12. A removed projection triggered the existing 500 integrity response even with a filter. A permitted non-AST release gave an empty AST distribution.

For quality, an independent DISTINCT rule/row relation was grouped and checked against COUNT(DISTINCT source ID). The denominator counts all release/run rows separately.

| Release | Rows | Distinct flagged | Flags | Group sum | Rule counts |
| --- | ---: | ---: | ---: | ---: | --- |
| Genome | 4 | 4 | 10 | 10 | colliding_identifier 4, duplicate_occurrence 2, missing_reported_value 4 |
| AST | 12 | 12 | 30 | 30 | colliding_identifier 12, duplicate_occurrence 2, measurement_sign_conflict 1, measurement_uncertain 5, missing_reported_value 9, unsupported_label 1 |
| Crosswalk | 4 | 3 | 3 | 3 | colliding_identifier 2, missing_reported_value 1 |

A test-local four-row release with zero flags returned denominator 4 and no groups. Two versions of rule and one Rule on one row yielded two groups of one. The bound test used disposable rows and a pytest-local expected source count, following the overview empty fixture pattern. No pinned files changed. Both routes returned complete results for 0/0, 199/201 and 200/202 groups/rows. At 201 groups over 203 rows both rejected with 422 SCOPE_TOO_BROAD. The query fetches at most 201 groups independently of denominator calculation.

## Query plans

Expanded focused run, authorized runtime EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) on the actual bound statements. All three used nested loops and ix_record_release_kind_ordinal for the source side.

| Query | Other plan features | Returned | Execution ms |
| --- | --- | ---: | ---: |
| Exact AST claim | Sequential scan on small claims relation, sort and limit | 10 | 0.215 |
| Filtered AST phenotype | Projection sequential scan, sort, sorted aggregate and limit | 4 | 0.339 |
| Quality | uq_flag_rule, sort, sorted aggregate and limit | 6 | 0.201 |

The namespace comparison was aligned to the existing index definition after the first run. PostgreSQL still chose a small sequential scan over ix_claim_namespace_exact. No forced plan or extrapolation to large releases.

## OPS-22 measured workload

The expanded focused run used TestClient against the application and dedicated PostgreSQL pool. Six independent synthetic sessions operated on separate cases across the two phases. Each client cycled six times through five GETs. Both phases produced five successful PATCH operations and one expected stale 412 apiece. All 180 reads succeeded, 36 per route. Ten changes, two conflicts and zero unexpected errors matched the target. Timings below are nearest-rank p50 / p95 / maximum milliseconds, including all write attempts. Pool timing covers acquisition calls and is not a separate server wait statistic.

| Operation | One client n | One client ms | Five clients n | Five clients ms |
| --- | ---: | --- | ---: | --- |
| /identifiers | 6 | 12.946 / 20.303 / 20.303 | 30 | 55.719 / 139.576 / 142.219 |
| /analytics/ast-distribution | 6 | 14 / 63.651 / 63.651 | 30 | 59.461 / 68.524 / 70.443 |
| /analytics/quality-distribution | 6 | 13.863 / 17.068 / 17.068 | 30 | 61.179 / 76.211 / 76.458 |
| /analytics/overview | 6 | 13.325 / 16.132 / 16.132 | 30 | 58.093 / 69.791 / 77.45 |
| /records | 6 | 11.837 / 13.358 / 13.358 | 30 | 50.011 / 56.335 / 57.387 |
| reads | 30 | 13.415 / 20.303 / 63.651 | 150 | 55.99 / 75.421 / 142.219 |
| writes | 6 | 17.689 / 32.772 / 32.772 | 6 | 63.708 / 80.426 / 80.426 |
| pool | 72 | 0.236 / 0.422 / 0.624 | 312 | 1.795 / 5.001 / 87.633 |

| Clients | Process CPU s | Wall s | Working set before (bytes) | After (bytes) |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0.484 | 0.582 | 158457856 | 158658560 |
| 5 | 2.422 | 1.857 | 158658560 | 159444992 |

Python harness and application share the process. PostgreSQL CPU and RAM were not separately measured. Small synthetic samples, local TestClient overhead and process snapshots cannot establish production capacity, network latency or an SLA.

## Contract, regression and environment

`tests/contract/test_baseline.py` validates canonical Git bytes and generated OpenAPI 0.5.0 semantics. GET /identifiers (identifierSearch, ClaimPage), /analytics/ast-distribution (astDistribution, Analytics) and /analytics/quality-distribution (qualityDistribution, Analytics) match paths, methods, tags, parameters, pagination, vocabulary, Claim, nullable CountGroup, required fields and standard response headers and bodies. Both baselines remain intact. Inventory is 38 P0 and three conditional disabled P1.

Commands from backend with the existing CPython 3.13.2 environment. The full command ran at the unchanged base and again at the tested commit.

```powershell
$run = '.\.venv\Scripts\python.exe'
& $run -B -m app.cli.cluster start
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider tests/integration/test_identifier_search.py tests/integration/test_distributions.py tests/contract/test_baseline.py tests/integration/test_distribution_workload.py tests/integration/test_evidence_reads.py tests/integration/test_overview.py tests/integration/test_research_journey.py
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider tests/integration/test_identifier_search.py tests/integration/test_distributions.py tests/contract/test_baseline.py tests/integration/test_distribution_workload.py
& $run -I -B -m pip --isolated check
& $run -I -B -m openapi_spec_validator contracts/BE-06_OpenAPI_Baseline.json
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider
& $run -B -m app.cli.cluster stop
```

| Run | Passed | Failed / skipped | Seconds | Exit |
| --- | ---: | --- | ---: | ---: |
| Base | 425 | 0 / 0 | 571.17 | 0 |
| Focused including predecessor reads, overview and journey | 48 | 0 / 0 | 86.80 | 0 |
| Expanded WP-13 tests including mixed snapshot, contracts and workload | 15 | 0 / 0 | 41.36 | 0 |
| Full | 438 | 0 / 0 | 589.45 | 0 |

The existing FastAPI TestClient Starlette deprecation warning remained. Dependency consistency and canonical validator both succeeded, exit 0. No package or lock changes.

PostgreSQL 18.4 at 127.0.0.1:5434. The controller verified the dedicated cluster. Read-only migration connections checked identity, profile and role, queried public.alembic_version and counted public columns and domain rows excluding alembic_version. Both profiles retained 24 domain tables, 190 columns and 0009_case_actions. Nine migration files unchanged. Development had zero domain rows before and after. Test had nine before and after. Only the disposable profile received fixtures. The dedicated cluster returned to its initial stopped state. No action targeted 5432.

## Acceptance traceability

Statuses cover only the stated ordinary portions. Consolidation belongs to WP-15.

| ID | Expected and observed | Evidence under tests/integration | Portion |
| --- | --- | --- | --- |
| DB-01 | Opaque strings and duplicate occurrences preserved as independently selected | test_identifier_search.py | PASS |
| DB-18 | Allowed scope only, stable order, exact denominators and consistent snapshot during rights change | test_distributions.py | PASS |
| API-07 | Trailing-zero variants and duplicate source rows returned separately | test_exact_claims | PASS |
| API-10 | Unknown or revoked view returned 404, analyze denial withheld distributions, view-only search remained available. Report obligation D-001 remains. | test_mixed_release_snapshot, test_search_validation_and_scope, test_filter_integrity_and_scope | PASS for these routes only |
| API-14 | Independent slices matched repeated pages, including final and empty pages and scoped has_more | test_claim_pagination_and_opaque_text, test_mixed_release_snapshot | PASS |
| OPS-22 | 180 reads, 10 successful changes, two expected conflicts, zero unexpected errors and explicit rejection over 200 | test_distribution_workload.py, test_bounds | PASS |

## Deferred Tasks & Outstanding Obligations

| Origin | Status and reason | Remaining verification, dependencies and gate impact |
| --- | --- | --- |
| D-001 WP-10 T-10.02 F-WP10-001 | OPEN_DEFERRED_TO_WP15. Report authorization and cardinality remediation deferred by [coordinator decision](https://github.com/mohamedayman12oo54-cmd/ResistMap/pull/11#issuecomment-7633146600). Conditional synthetic integration only. | WP-15 correction and verification of DB-14, API-10 and OPS-04 for RG-05/M5. See [WP-10](WP-10-verification.md) and app/modules/output. |
| D-002 WP-11 T-11.02.3 | Functional work complete. Formal S2/M3 and RG-03 acceptance outstanding. Specialized verification unexecuted. | Coordinator and authorized verification of outstanding predecessor evidence. [WP-11](WP-11-verification.md). RG-03 not fully cleared. |
| D-003 WP-12 T-12.03.1–3 | Functional implementation and ordinary coordinator review accepted locally. Remaining specialized assessment outside assignment. | Authorized assessment of [WP-12](WP-12-verification.md) and Research workflows remains outstanding for RG-04 and RG-05. |
| WP-13 T-13.03 | Ordinary work complete. Independent acceptance pending. No specialized assessment was assigned or run. | Coordinator review of this evidence and IP-04 consolidation. No new deferred functional finding. RG-04 requires later scope and 39 accepted P0 operations. RG-05 remains uncleared. |

No WP-14 implementation, real data, genuine ML, external disclosure or release approval.
