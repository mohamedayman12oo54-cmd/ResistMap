# WP-05 verification

## Scope and execution

Accepted main 4e3b1609b3eab7935d46149dc826a0ea134c1003 contains WP-04 candidate 2dd836271d1d2baddb6e850a7a955d2d49ad2407 from PR #5. Their trees matched. The initial full run on the accepted base passed 207 tests with zero failures and zero skips. The implementation uses Python 3.13.2, the existing dependency lock and native PostgreSQL 18.4, with the source profile limited to the approved pinned synthetic fixtures.

| Task | Subtask | Evidence |
|---|---|---|
| T-05.01 | 1. Install the physical foundation | Forward revision 0003_research adds research_cases, case_members and case_evidence. Physical dictionary and Alembic/ORM comparison match PostgreSQL. |
| T-05.01 | 2. Scope ownership and membership | Case-policy SQL and authenticated tests cover owner, contributor, viewer, revoked member, foreign researcher, and foreign technical admin. |
| T-05.01 | 3. Serialize protected resources | Case writes take the existing account lock, release row and case row in that order. Real connections verified session and membership rechecks and both rights-revocation orderings. |
| T-05.02 | 1. Expose list, create and detail | Three research routes use strict DTOs and server-assigned owner, UUID, timestamps, draft state and version 1. |
| T-05.02 | 2. Enforce transport and audit | Exact Origin and session-bound CSRF protect creation. ETags come from committed rows. Injected audit failure rolls back creation. |
| T-05.02 | 3. Scope reads and archived state | Authorized SQL precedes pagination; archived cases remain readable to members and immutable through this API. |
| T-05.03 | 1. Versioned attach and retrieve | The two evidence routes require case scope, current view and analyze grants, and a matching published original. Actual 201, 403, 404, 409, 412, 422, 428 and 503 behavior was exercised where appropriate. |
| T-05.03 | 2. Commit reference, version and audit | The case lock protects the version comparison. Database constraints are the final duplicate guard. Trigger failures proved rollback of the attachment, version, timestamp and audit. |
| T-05.03 | 3. Filter active evidence and preserve history | SQL filters against permitted runs before limit/offset. Revoked and removed references stay stored. Reattachment creates a fresh occurrence. |
| T-05.04 | 1. Execute the approved journey | Native loopback authenticated, loaded capabilities, executed offline registration/import/replay, browsed originals, created a case, attached evidence and reloaded both. |
| T-05.04 | 2. Exercise negative paths | The checkpoint exercised viewer and foreign-admin denials, stale version, injected audit failure, rights revocation, and preserved data through dedicated restart. |
| T-05.04 | 3. Run complete regression | Exit 0, 234 passed, 0 failed, 0 skipped. Contract tests verified 16 P0 and three conditional disabled P1 operations. |

## Schema, authorization, and serialization decisions

Three tables and 22 columns bring the Core to 16 domain tables and 131 domain columns, excluding Alembic metadata. PostgreSQL enforces bounded case text, engineering purpose, positive version, status and membership vocabulary, non-cascading foreign keys, composite membership PK, composite attachment identity, paired removal fields, and partial uniqueness of active attachments. Version 1, draft status, and timestamps use server defaults. Account and case authority, archived write rejection, current evidence rights, lock orchestration, and the version transition are service invariants.

The migration role owns the DDL. Runtime reads research state, inserts only the specified case and attachment columns, and updates only case version and updated_at. The importer receives no research-table grants. The backup identity can read the three tables. Runtime may now execute the existing fixed-search-path SECURITY DEFINER release-lock function. It retains no UPDATE on release rows and no EXECUTE on the importer-only audit and account-operator helpers. Actual negative SQL returned 42501 for denied privileges and 23514 for invalid row combinations. The two historical migration blobs were preserved.

The current session and technical role are checked through access before the service and reread in its authorization boundary. Reads scope ownership or active membership through the same read-only REPEATABLE READ snapshot as case and evidence results. Writers use READ COMMITTED. After taking the account advisory lock, attach establishes preliminary case access and locates the record's release. It acquires the release row, then the case row, and uses fresh statements for session, membership, purpose/state, publication, current rights and version. It checks the original release, successful run and physical kind without acquiring any new release lock after the case. Both view and analyze apply to attaching and viewing case references; the accepted explorer still needs only view.

After valid transport and a valid DTO, an authenticated write checks Origin, session and CSRF. If-Match syntax is checked before protected mutation. The service then checks visible case authority, draft state and source eligibility before version or duplicate state. It compares quoted digits exactly without integer conversion, checks stale versions before duplicates, and guards the PostgreSQL integer ceiling. A hidden case or record yields the same 404 as a nonexistent resource. Success audits use verified actor and resource identities with empty metadata. Applicable authorization denials and database failures use the fixed five-action bounded rejection budget after rollback. Malformed inputs, rate limits and expected state/version conflicts do not write rejection audits.

## Verified behavior

- Two distinct writers with the same ETag overlapped at real case locks. One received 201 with ETag "2", the other 412. PostgreSQL stored one new reference, one increment and one success audit. A concurrent request for the same record with the current version received 409. A forced case-lock timeout returned sanitized 503, preserved state and allowed the next request.
- If revocation committed before release locking, attach returned 404 with unchanged version, references and audit. With attachment authorization first, a separate rights writer attempting the same stable release row received 55P03 under a 150 ms lock budget. The attachment committed. Later revocation hid the reference on reads while the stored historical row remained. Commit-before-lock cases also proved account invalidation and membership revocation are honored.
- A discarded successful response was reconciled by reloading the version and attachment list. The old version yielded 412 and the current version with the same active record yielded 409. Logical removal and reattachment maintained separate history and one active occurrence.
- Guarded test triggers rejected a case audit, attachment insertion and an attachment success audit. Independent connections saw unchanged failed business state, timestamps and versions. A best-effort audit failure preserved the original denial and logged its request ID. HTTP/log canaries covered case text, cookie and CSRF values. Predecessor canaries covered raw evidence and PostgreSQL logs.
- Native loopback ran actual login, capabilities, synthetic registration, import and replay, source/release/record/detail reads, case creation, attachment, reload and denials. Replay returned the same import run and occurrence count. During the dedicated restart liveness stayed available and readiness returned 503. After recovery, a fresh login reloaded the same case version and reference. Source rights revocation hid the reference and its identifiers while preserving the PostgreSQL row.

## Acceptance mapping

The result applies to the WP-05 assertion in each scenario. Later notes, disputes, membership and lifecycle writes, reporting and analytics retain their own obligations.

| Scenario | WP-05 evidence |
|---|---|
| DB-10 | PASS — composite attachment reference target and constrained active/history state. Future note/dispute foreign keys deferred. |
| DB-11 | PASS — real same-version writes serialized with one increment and one stale response. |
| API-03 | PASS — contributor and owner controls, viewer denial and technical-admin case isolation. |
| API-04 | PASS — missing and foreign case/resource IDs were scoped before mutation. |
| API-05 | PASS — missing, malformed and stale headers and committed ETags exercised. |
| API-10 | PASS — current rights and successful publication revalidated; revoked reference and count hidden. |
| API-11 | PASS — case and attachment persistence and audit rollback. |
| OPS-09 | PASS — viewer, hidden-case and technical-admin authorization boundaries. |
| OPS-10 | PASS — real same-ETag conflict and lost-response reconciliation. |
| OPS-25 | PASS — atomic success audit and bounded independent denial auditing verified. |

## Commands and environment evidence

| Check | Result |
|---|---|
| Guarded cluster verification and profile probes | Exit 0. Both profiles finished at 0003_research with 16 domain tables/131 columns. Development data and audit counts stayed at zero. The test profile finished with no users, sessions, evidence, rights, cases, memberships or attachments and its existing nine audit entries. Original service postgresql-x64-18 remained Running with PID 6272 on the IPv4/IPv6 port-5432 listeners. The dedicated cluster finished at PID 18500 on 127.0.0.1:5434. |
| Baseline full pytest run | Exit 0. 207 passed, 0 failed, 0 skipped. |
| Isolated empty rehearsal | Exit 0. 0001_foundation → 0002_evidence → 0003_research, with a predecessor source marker preserved. |
| Final full pytest on 6fdb791667954aaac67fd49dc060760a1b0b0f19 | Exit 0, 234 passed, 0 failed, 0 skipped. The inherited Starlette TestClient deprecation warning remained. |
| Canonical and generated OpenAPI contract tests | Semantic validation and operation/request/response comparison passed. Both canonical blobs were unchanged. |
| Installed dependency and locked-advisory checks | pip check and pip_audit both exited 0. No broken requirements or known locked dependency advisories. |
| Dedicated development backup and migration | Restricted custom-format backup wp05-pre-2i7sis_i/resistmap-dev.dump outside Git. Source revision 0002_evidence, candidate 6fdb791667954aaac67fd49dc060760a1b0b0f19. Archive inventory passed and Get-FileHash matched SHA-256 f9cbede23aba6adc882af3ac3b2c8acdaa10aac53b36bae2b4667e189be9e81a. Guarded development migration and runtime readiness passed. An actual restore was not run. |

Run the full suite from backend with .\.venv\Scripts\python.exe -B -m pytest -q -s --tb=short -p no:cacheprovider. The runtime snapshot tests and native checkpoint cover only the local synthetic profile. No frontend integration, independent scientific validation or public release is implied. RG-02 is eligible for coordinator review and M2 awaits coordinator and owner acceptance.

The first implementation regression exposed the predecessor metadata assertion's old table inventory. The correction expands it to the three authorized research models and retains the full dictionary and catalog checks. The complete suite then passed on the corrected commit. All 18 PowerShell snippets in the operator runbook parsed successfully.
