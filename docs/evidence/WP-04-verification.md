# WP-04 verification

## Scope and environment

The authorized branch is resistmap/wp-04 from accepted main 55d33fa1d6abf9cc7c0a82191a19c32b7f42b991. Its second merge parent is the accepted WP-03 candidate 5f1dfa2dcc9d84ecd4422e2b49fb6cc32f2504c1 from PR #4. Their trees match. Initial regression on the accepted base passed 166 tests, with zero failures or skips. Verification reused Python 3.13.2, the existing hash lock and virtual environment, and native PostgreSQL 18.4.

The cluster controller checked Windows identity controls including the live data directory, system identifier, dedicated process, loopback listener on 5434, SCRAM, protected ACL and effective log settings. The application and test connections verified their selected database, role, host, port and system identifier. Separate backup-role probes found revision 0002_evidence, 13 domain tables and 109 domain columns on each profile. Before and after the full run, both databases had zero users, sessions, sources, releases and source records. The inherited suite restarted only the guarded dedicated cluster. Its PID went from 19540 to 8220 during the baseline and from 8220 to 16800 during final regression. The original Windows service stayed Running on both port-5432 listeners with PID 6272, and no test connected to it.

## Task completion and decision

| Task | Subtask | Implementation and evidence |
|---|---|---|
| T-04.01 | 1. Build permitted publication scope | queries.py batches the three pinned candidate identities and their view decisions. The existing rights evaluator checks the exact current tip, scope, authority, expiry, artifact registration and file digest. A succeeded run must carry the pinned parser and expected occurrence count. |
| T-04.01 | 2. Scope, order and page | service.py binds permitted release and successful-run IDs before selecting evidence, uses stable ordering and limit + 1, and explicitly maps approved database and wire kinds both ways. |
| T-04.01 | 3. Map provenance and typed DTOs | schemas.py and service.py allowlist columns, retain opaque claims and raw strings, format Decimal in fixed-point notation, and return candidate correction references only when both endpoints are visible and the reason is the approved project-authored text. |
| T-04.02 | 1. Route and compose | router.py and main.py wire only the five allocated P0 GET operations. The OpenAPI comparison validates each emitted route. |
| T-04.02 | 2. Validate and isolate | The request guard rejects malformed encoded query transport, unknown keys and repeated scalar keys. Typed validators handle bounded unsigned decimal pagination, hyphenated UUIDs and canonical enums. The runtime transaction is read-only. |
| T-04.02 | 3. Verify visibility at transport | Lists hide unsupported and unpublished evidence. Specifically requested hidden and missing IDs return the same 404 code and message. Native loopback runs login, all five GETs and logout. |
| T-04.03 | 1. Verify rights and races | test_evidence_reads.py and test_evidence_revocation.py cover current decisions, unavailable resources, and revocation on separate guarded connections before and after the actual read's MVCC statement. |
| T-04.03 | 2. Verify paging and fidelity | Mixed-rights pages, duplicate occurrences, AST bounds and exact filters are checked on PostgreSQL and HTTP JSON. DTO and transport tests cover fixed-point output, strict bounds and private canaries. |
| T-04.03 | 3. Run predecessor regression | 207 passed, 0 failed, 0 skipped on the committed implementation, including health, account/CSRF, disabled ML, import atomicity/replay, schema, roles and inherited lifecycle checks. |

The request authenticates through the existing per-user dependency. Both technical roles require the same internal view grant for these five browsing operations. AST listing and detail return existing observations without analysis. An analyze denial leaves view-only operations available. Analyze, export, retention and inference each require their own applicable authority.

The first MVCC statement in the new read-only REPEATABLE READ transaction calls pg_current_snapshot() and obtains the database clock for expiry. It is the explorer's release-authorization point. Publication, rights, protected queries, typed mapping, and both correction endpoints use that snapshot. No per-request allow decision is cached. An authorization-changing commit before that statement is observed. An in-flight read whose snapshot came first can finish with a coherent original view. Each new request obtains a new snapshot. Session validity is still checked by the existing dependency at request entry. Separate offset requests can see a changing permitted set.

Explorer transactions acquire no account advisory keys, row-level release locks or case locks. They use ordinary SQL read locks and the existing timeouts. Writers keep the established account, release UUID and case/child ordering where applicable. The explorer adds no migration, grant, index, or DDL and preserves both historical migration blobs. A PostgreSQL lock on the evidence relation produced a sanitized 503 and the next request recovered. Existing runtime prohibitions on evidence writes, release/rights changes, audit history changes, DDL, and importer-only functions were exercised. Authenticated reads left session expiry and audit count unchanged. A guarded pre-migration backup and restore are not applicable to this release's schema boundary.

## Observed HTTP and SQL evidence

- The genome fixture's first two occurrences had the same SHA-256, separate UUIDs and row ordinals 1 and 2. Wire identifiers preserved synthetic values 562.5690, 562.56900, 00017 and the padded claim " 562.5690 ". Record-kind and projection mapping were checked on actual detail responses for genome, AST and crosswalk. A crosswalk with null/missing source cells returned no fabricated claim and both projection keys were null.
- Source dates kept the exact year/month/day precision present in the original values. Tests distinguished null, blank, whitespace and the literal NA marker. Observations retained <=8/4 and 8/4 with null parsed scalars, censored comparator and fixed-point strings, an ambiguous sign conflict, ==6, and an unparsed Infinity literal. An explicit blank phenotype filter returned fixture ordinals 1, 2, and 7. Case, leading/trailing whitespace and substring alternatives produced no match.
- Deterministic ordering used UUID for source/release and row ordinal then UUID for record/AST pages. A revoked middle release disappeared before offset/limit. Two visible releases of one source yielded one source. Tests checked limits 1, 50 and 100, boundary and invalid offsets, duplicates, empty successful pages, and the lack of a total-count field. A restricted runtime EXPLAIN of the actual bound limit-1 occurrence query showed Limit over Incremental Sort in the final run. SQL interception verified rights preceded the eligible release/run SELECT and the bound fetch size was 2. Revoked records did not trigger a protected collection SELECT.
- The revocation tests paused the reader immediately before and after the real PostgreSQL snapshot statement and committed a view denial on a separate guarded writer connection. The earlier revocation omitted the other release's correction edge and UUID. The later revocation allowed the originally authorized edge to finish and excluded it on following requests. The cross-release edge was a guarded test-only relationship between two pinned fixtures. The production correction CLI retains its same-kind rule. An unapproved correction reason and edge remained private.
- The request suite checked every explorer route's cookie requirement, purpose, unknown and duplicate keys, safe headers, bounded integers and UUIDs where applicable, and error envelope. Tests for raw JSON, private flag details, reason, request inputs, password hashes and session digests found no payload or diagnostic leak. Invalid stored projection strings, missing projections and inconsistent stored record kinds returned sanitized 500. Diagnostics use a fixed route template and omit concrete IDs.

## Scenario evidence

These outcomes apply to each WP-04 portion. Remaining cross-package assertions retain their upstream status.

| Scenario | WP-04 outcome | Actual assertion |
|---|---|---|
| DB-01 | PASS | Exact identifier claims, duplicate occurrences, and matching stored row hashes round-tripped. |
| DB-05 | PASS | Compound, censored, malformed and missing values retained with tested typed uncertainty. |
| DB-09 | PASS | Missing, unknown, denied, expired, conflicting, wrong-scope, invalid-lineage and unverified rights hid releases and records. |
| DB-18 | PASS | Mixed rights filtered before paging, with independent occurrence order and bounded SQL. |
| API-06 | PASS | Five routes rejected duplicate/unknown keys and invalid required fields; UUID and applicable bounds tested. |
| API-07 | PASS | Trailing zeros, padded identifiers, leading zeros, duplicates and wire kinds verified. |
| API-08 | PASS | Explicit null versus blank and literal markers, unmodified categories and compound evidence verified. |
| API-10 | PASS | Both concurrent revocation orderings, hidden counts and correction visibility verified. |
| API-14 | PASS | Stable authorized offset pages and exact has_more under mixed rights verified. |
| OPS-01 | PASS | A technical admin was subject to the same live source-rights and publication checks. |
| OPS-02 | PASS | Colliding identifiers, unparsed and censored values, and malformed source measurements exposed their original uncertainty. |

Deferred investigation, analytics denominators, case authorization and report/disclosure history remain later work. This evidence is for small approved synthetic fixtures. It supplies no production capacity or latency target. RG-02 and M2 require WP-05 and coordinator acceptance.

## Executed checks

| Command or check | Observed outcome |
|---|---|
| .\.venv\Scripts\python.exe -I --version | Python 3.13.2, exit 0. |
| .\.venv\Scripts\python.exe -B -m pytest -q -s --tb=short -p no:cacheprovider on accepted main | Exit 0. 166 passed, 0 failed, 0 skipped. |
| Same full suite on a5262848f2333755e397c66b005129c82feddae2 | Exit 0. 207 passed, 0 failed, 0 skipped. The existing Starlette TestClient adapter warning was present. |
| Contract tests in the full run | Canonical and generated 0.5.0 specs semantically valid. Exact canonical mirror and the emitted 11 P0 and 3 conditional disabled P1 operations, parameters, response statuses, DTOs, headers and security/extension declarations verified. |
| .\.venv\Scripts\python.exe -B -m app.cli.cluster verify and guarded backup-role probes | Exit 0. Both dedicated profiles checked before and after regression. Both retained 13 domain tables/109 columns at 0002_evidence. |
| .\.venv\Scripts\python.exe -I -m pip check | Exit 0. No broken requirements. |
| .\.venv\Scripts\python.exe -I -B -m pip_audit --strict --no-deps --disable-pip -r requirements.lock --progress-spinner off | Exit 0. No known advisories returned for the current lock. |
| PowerShell syntax check for README fenced examples | Exit 0. All 16 PowerShell snippets parsed. |
| git diff --cached --check and predecessor blob comparison | Exit 0. Historical packages, canonical schema and mirror, both migrations, pinned fixtures and dependency lock retained. |

An earlier focused run encountered a transient Windows PostgreSQL connection-spawn failure during fixture setup. The committed full suite passed both concurrency orderings and the native smoke test. The pinned environment still emits one inherited Starlette TestClient deprecation warning.
