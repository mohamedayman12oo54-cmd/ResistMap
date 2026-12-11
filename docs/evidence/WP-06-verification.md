# WP-06 verification

## Predecessor and scope

Accepted main 5273bf4e353a3028982fee6301bcf19f714282df contains the accepted WP-05 candidate c563109357ec152ef85ffa53512551470cadedca from PR #6. Their trees match. The full baseline on accepted main exited 0 with 234 passed, 0 failed and 0 skipped. WP-06 reuses Python 3.13.2, the hash-locked environment and native dedicated PostgreSQL 18.4. It adds permitted genome metadata browsing and exact-text synthetic diagnostic snapshots.

| Task | Subtask | Evidence |
|---|---|---|
| T-06.01 | 1. Add identity schema | Forward 0004_identity migration installs the two identity tables. The physical dictionary, cumulative ORM check and isolated migration chain passed. |
| T-06.01 | 2. Enforce pair and history invariants | Invoker triggers check scope, distinct source occurrences, anchor orientation, exact pair operands, bounded basis shape and predecessor pair. PostgreSQL tests cover forks, cycles and concurrency. |
| T-06.01 | 3. Gate scientific authority | Runtime omits status, assessor, authority and predecessor from its insert grant. Database constraints gate verified/rejected even for an otherwise valid pair. |
| T-06.02 | 1. Add genome pagination | Evidence-owned route reuses the read-only snapshot and published release scope. HTTP JSON tests checked exact filters, original metadata and duplicate occurrences. |
| T-06.02 | 2. Add bounded diagnostic write | Identity locks the complete release set, revalidates the session and both grants, queries at most 201 exact pairs, and commits result, links and audit atomically. |
| T-06.02 | 3. Add creator-owned retrieval | Each historical read applies creator and current-source rights in one read-only transaction. It returns the recorded outcome and link provenance without rerunning the candidate search. |
| T-06.03 | 1. Verify scope and uncertainty | PostgreSQL cap, scope, unauthorized metadata, creator, revocation, same-namespace and competing-candidate cases passed. |
| T-06.03 | 2. Verify provenance and regression | Link operands, bounded basis, gated statuses, native restart persistence, canonical OpenAPI and predecessor evidence/research behavior passed verification. |

## Physical schema and privileges

The forward revision adds two tables and 19 columns, bringing the total to 18 domain tables and 150 columns. Alembic metadata is counted separately. The isolated upgrade from empty preserved its predecessor source and case markers. The three historical migration blobs, canonical OpenAPI source and mirror, fixtures and dependency lock remained byte-identical.

Investigations store a restrictive anchor and creator foreign key, one-dimensional bounded UUID scope, outcome, method and timestamp. The database checks 1–50 entries, validates release existence at insertion and rejects duplicate, null or malformed array shapes. Array membership is validated by a trigger. The service revalidates each release, current rights and published run, and stores UUIDs in sorted order.

Links have restrictive foreign keys and lookup indexes for investigation and both claims. The invoker trigger verifies an anchor-to-candidate pair on separate records, exact same-namespace text, the scoped candidate, and exactly the controlled source-reference basis. A predecessor must already exist in the same investigation and oriented pair. Insert-only history plus existing predecessors prevents cycles, and the partial unique index on non-null predecessors prevents a fork. Tests observed SQLSTATE 23514 for invalid shape, authority and predecessor attempts, 55P03 for a competing uncommitted successor under a 150 ms timeout, and 23505 for a competing committed successor.

Migration owns DDL and the invoker trigger functions. Runtime can select both tables and insert only the diagnostic and candidate columns used by WP-06. It cannot set authority, assessor, status or supersession through its grants. Import receives no identity-table grants and backup can select both tables. Runtime retains the earlier restricted release-lock helper and still lacks dataset release UPDATE and the importer-only account and audit helpers. Direct SQL verified 42501 for forbidden mutations, truncation, DDL and functions.

## Diagnostic decisions and observed behavior

The engineering method is exact_text version 1.0.0. The matching predicate compares namespace and raw text under PostgreSQL C collation. The anchor occurrence is excluded from destinations, including its other claims. Candidate claims must come from the requested release UUIDs and their successful pinned runs. Distinct claim occurrences remain separate SQL pairs. SQL orders by the two claim UUIDs. Historic rendering orders links by recorded timestamp and UUID.

An anchor with no usable claims records not_checked. A complete authorized search with zero pairs records no_match_in_scope. One distinct candidate record gives candidates_found, even when multiple claim pairs point to it. Multiple distinct candidate records give ambiguous. These are technical occurrence classifications. The unavailable value remains in the persisted contract for applicable authorized historical diagnostics. A current cap overflow returns 422 SCOPE_TOO_BROAD without committing an investigation, a link or a success audit. Both 201 and 300 available pairs failed as capped. Both 199 and 200 pairs completed. Runtime EXPLAIN showed Limit on the actual query, with a bound of 201. The scope tests verified 1 and 50 releases, plus 51 and duplicate rejection. High-cardinality tests used isolated synthetic claim arrangements and a test-only catalog overlay for the 50-release case. Production admission still uses the pinned manifest.

Automated links are suggested. Their supporting basis contains the candidate occurrence and a fixed technical reason. The contradicting list stays empty. The identity-owned read port returns explicit diagnostic outcomes and link statuses. It cannot turn an unverified link into a verified relationship. No WP-08 comparison operation was exercised.

Case-sensitive and namespace-sensitive results retained synthetic trailing zeros, leading zeros, case and padding. A same-text claim in another namespace and shortened or trimmed text failed to match. Genome pages retained exact raw values, reported date precision, source hashes and separate duplicate row occurrences. An admitted record missing its genome projection returned a sanitized integrity failure.

## Transaction, rights and failure verification

Investigation writes use READ COMMITTED. A preliminary source-record lookup locates the anchor release without retrieving claims. The service revalidates the account/session under its advisory lock, acquires the union of the anchor and requested release rows in sorted UUID order, then revalidates principal, publication and current internal view and analyze rights. Protected claim queries run only after the complete scope passes. Captured SQL showed zero identifier-claim SELECTs on denied complete scopes.

The real writer race tested revocation before lock acquisition and revocation while an authorized diagnostic held the release lock. The former returned 404 with no diagnostic; the latter received SQLSTATE 55P03 under the bounded test timeout and the authorized diagnostic committed. Reversed overlapping request scopes locked the same ordered UUID set. An account deactivated before lock acquisition produced 401. An HTTP lock timeout returned sanitized 503. Stored history stayed intact when anchor or scope rights were revoked. After rights restoration, creator retrieval returned the same historical result.

Guarded test triggers rejected investigation insertion, link insertion and success audit insertion separately. Each attempt left the committed diagnostic and link counts unchanged. When the independent rejection audit also failed, the original 403 remained and the fallback diagnostic contained its request ID. Canaries for raw identifiers, opaque record IDs, cookies, CSRF and technical basis were absent from inspected errors and structured logs.

Native loopback ran login, capabilities, fixture registration and import, permitted genomes, creation and historical retrieval. PostgreSQL restart interrupted readiness with a 503 while liveness remained 200. A fresh login returned the same original diagnostic and candidate links after dedicated readiness recovered.

## Scenario mapping

| Scenario | WP-06 outcome | Expected and observed evidence | Remaining scope |
|---|---|---|---|
| DB-01 | PASS | Exact strings, trailing zeros, leading zeros, padding and distinct repeated claim pairs. test_identity.py and test_identity_bounds.py verified UUID-backed operands and source occurrences. | WP-13 identifier search. |
| DB-07 | PASS | Distinct competing, no-match and unavailable outcomes observed in test_identity.py; schema preserved both link assessments in test_identity_schema.py. | Later historical consumers. |
| DB-08 | PASS | test_identity_schema.py verified suggested status stays unverified and PostgreSQL rejects authority escalation. | Actual comparison-side verification in WP-08. |
| API-09 | PASS | Native and HTTP fixtures exercised distinct diagnostic results and bounded 422 overflow. | No scientific adjudication in this profile. |
| OPS-01 | PASS | Real rights, query inspection and separate connection races proved complete-scope enforcement before protected reads. | Later report and analytics reauthorization. |
| OPS-02 | PASS | Exact collisions, ambiguity and inherited MIC fidelity passed. | Later scientific and workflow obligations remain assigned upstream. |

## Executed checks

| Check | Actual result |
|---|---|
| Initial full pytest suite on accepted main | Exit 0, 234 passed, 0 failed, 0 skipped. |
| Isolated migration rehearsal | Exit 0, 0001_foundation through 0004_identity, with predecessor markers retained. |
| Final full pytest on 368ba70e6044c314ba374d747a8213367c474047 | Exit 0, 263 passed, 0 failed, 0 skipped in 242.22 seconds. One inherited TestClient deprecation warning. |
| Canonical and generated OpenAPI | Both passed semantic validation and comparison of the 19 P0 and three conditional disabled P1 operations. |
| Dependencies | pip check and pip_audit exited 0. No broken requirements or known locked dependency advisories returned. |
| Dedicated environment | Both profiles finished at 0004_identity with 18 domain tables and 150 columns. Development predecessor rows remained at their baseline counts and no synthetic users, evidence, cases, investigations or links were seeded. The disposable profile finished without fixture rows and retained its existing nine audit entries. The original postgresql-x64-18 service stayed Running at PID 6272 on both port-5432 listeners. The dedicated listener finished at PID 28120 on 127.0.0.1:5434. |
| Development backup and migration | Restricted wp06-pre-txlz1mjf/resistmap-dev.dump outside Git, source revision 0003_research, verified candidate 368ba70e6044c314ba374d747a8213367c474047. Archive inventory and independent Get-FileHash check passed at SHA-256 c2e73b63505d3726e6264637d4d564341ddd44bccc04ba4a45f4bfdd6aa6606b. Guarded development migration and runtime readiness both exited 0. Restore verification remains open. |
| Operator PowerShell | All 20 runbook PowerShell snippets parsed successfully. |

Full suite command from backend is .\.venv\Scripts\python.exe -B -m pytest -q -s --tb=short -p no:cacheprovider. The accepted local synthetic profile supplies functional evidence and small fixture query plans. Comparison-side integration, identifier search, and reporting keep their allocated work. RG-02 is preserved. RG-03 and M3 still require WP-07 through WP-11 and approved cross-package verification.

The first implementation regression reported 260 passes, one UUID-array assertion failure, and one temporary predecessor password-verification error during fixture setup. The catalog check now verifies the UUID element type through information_schema.udt_name. Both paths passed the targeted rerun and the corrected complete suite. The follow-up commit adds direct unpublished-release and out-of-scope link checks.
