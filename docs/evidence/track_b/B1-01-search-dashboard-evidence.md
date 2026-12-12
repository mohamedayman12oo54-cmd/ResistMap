# B1-01 · Search and dashboard evidence

**Ordinary consolidation complete. All four scenarios remain PARTIAL.** Each row cites the integrated regression at d713105. The original WP-15 measurement used 70fd768. The backend is unchanged at 59ca90b3a5fbc83c8686a22140ff30ffa8ee61b1. References below are relative to backend/tests/integration for Python files and docs/evidence for evidence files.

| Scenario | Original IP-04 requirement | Demonstrated ordinary assertion | Observed result | Tested revision | References | Remaining requirement | Handoff |
|---|---|---|---|---|---|---|---|
| DB-18 | Authorized aggregate and stable pagination | Independent SQL totals and consistent in-flight snapshots | Genome, AST and crosswalk counted 4, 12 and 4 rows. Distinct flagged counts were 4, 12 and 3. | d713105 | test_overview.py, test_distributions.py, WP-11 and WP-13 | Independent combined scope and tied-order acceptance | B2-04 |
| API-07 | Exact raw text and duplicate occurrences | Matching claims retain source identities and text | 562.5690 matched 3/10/1 genome/AST/crosswalk occurrences. 562.56900 matched 1/2/1. Ten AST record IDs survived even with repeated row content. | d713105 | test_identifier_search.py, test_exact_claims, WP-13 | Independent exact-search review | B2-05 |
| API-14 | Stable authorized pages and continuation | Repeated offset pages equal independent slices | Limits 1, 50 and 100, final and empty pages checked. A mixed-release search returned three visible items with has_more false. | d713105 | test_claim_pagination_and_opaque_text, test_mixed_release_snapshot, test_evidence_reads.py | Combined paging and visibility assessment | B2-06 |
| OPS-22 | Bounded workload, scope and explicit bounds | Per-operation outcomes, timing, process resources and plans recorded | 180 reads, ten successful changes, two expected 412s and zero unexpected errors | 70fd768 restored workload, d713105 ordinary workload tests | performance.json, workload_wp15.py, test_distribution_workload.py | Restricted-result and completeness assessment separate from D-006 | B2-07 |

## Independent counts and ordering

[WP-11](../WP-11-verification.md) and [WP-13](../WP-13-verification.md) use the [approved synthetic manifest](../../../backend/tests/fixtures/synthetic/manifest.json). Repeated source occurrences count separately. Identifier ordering uses row ordinal, record ID, field name under C collation, claim ordinal and claim ID. The repeated-page checks compare the requested slice and whether more items exist beyond offset plus limit. The padded identifier matched only the crosswalk. Exact 562.56901 matched none.

The AST denominator of 12 includes three nulls, three blanks, one I, one literal NA, two R and two S. The three exact antibiotic group sizes were 9, 2 and 1. Quality uses all release rows and distinct source rows per rule. Genome had ten flag occurrences (4 collisions, 2 duplicates, 4 missing values). AST had 30 (12 collisions, 2 duplicates, 1 sign conflict, 5 uncertain measurements, 9 missing values and 1 unsupported label). Crosswalk had three (2 collisions and 1 missing value). Groups overlap. A four-row unflagged case kept denominator four with no groups. Both distributions returned full 0, 199 and 200 group results over 0, 201 and 202 rows respectively. At 201 groups over 203 rows both returned 422 SCOPE_TOO_BROAD.

## Measurement provenance

[Restored workload](../performance.json) on the 20-row fixture used one and five clients, 30 reads each. Read p50/p95/max were 13.638/44.665/68.812 and 64.391/144.260/197.705 ms. Write-attempt p95 was 30.703 and 85.517 ms, pool p95 0.318 and 7.216 ms. Python CPU was 0.625 and 2.766 s. Working sets increased from 139730944 to 142254080 bytes and from 142254080 to 146055168 bytes. The file includes query plans and per-operation distributions. Small local TestClient measurements do not establish production performance. No workload was rerun.

[Integrated results](../WP-15-A1-test_results.xml) establish the named regression outcomes. Numerical fixture observations come from published tables and test assertions, not inferred from a suite total.
