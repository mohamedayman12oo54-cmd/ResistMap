# WP-07 verification

## Predecessor and scope

Accepted main 2ec63af4db3ac09c9041f3422781dd16e527f527 is the merge of WP-06 candidate 35f7e8b3c1dfa5683f5fe81268172b3012b95c8e from PR #7. Their trees match. The initial complete suite passed 263 tests with zero failures and zero skips. WP-07 reused Python 3.13.2, the existing hash-locked environment and native dedicated PostgreSQL 18.4.

| Task | Subtask | Evidence |
|---|---|---|
| T-07.01 | 1. Owner-only patch and terminal archive | Strict CasePatch, owner policy and committed ETag tested for researcher and admin owners, contributors, viewers and foreign accounts. |
| T-07.01 | 2. Protected transaction, rights, version and audit | Account, sorted active releases and case lock observed in SQL. Row, timestamp, version and correlated audit commit together. Both rights race orderings and rollback exercised. |
| T-07.01 | 3. Shared archived-case protection | Metadata and attachment writes share require_draft. Native checkpoint demonstrated terminal archived behavior after database restart. Later case writers must reuse it. |
| T-07.02 | 1. Compute scoped eligibility | Read-only snapshot checks current principal, case membership and version, approved capabilities and existence of active permitted published references. |
| T-07.02 | 2. Preserve limits and scientific boundary | Eligibility has an explicit reason and scientific_approval always not_established. Hidden and removed references do not contribute. |
| T-07.02 | 3. Verify states, races and S1 | Actual PostgreSQL snapshot, denial and native S1/lifecycle tests passed. Exit 0, 286 passed, 0 failed, 0 skipped in 283.09 seconds. |

## Privilege and lifecycle decisions

0005_case_lifecycle changes the guarded runtime grant by adding UPDATE for research_cases.title, question and status. The earlier version and updated_at grants remain. Runtime lacks table-level UPDATE and privileges to change id, owner_id, purpose and created_at. Tests returned SQLSTATE 42501 for prohibited UPDATE, DELETE, TRUNCATE, DDL, membership and detach operations. Backup and import cannot update case metadata. The migration is forward-only and changes no domain table or column. All four predecessor migration blobs were retained.

The isolated chain rehearsal compared the exact column-grant set at 0004_identity and 0005_case_lifecycle and checked preservation of a source marker and case marker. The unchanged catalog and ORM contain 18 domain tables and 150 columns. Wire PATCH shape permits only a nonempty selection of title, question and archived status. Omission preserves stored fields. Explicit null, invalid Unicode, NUL, extra fields, forged actors and draft status are rejected. Valid nonempty same-value edits advance once. The stored version is compared to the expected canonical digits before a write; oversized but syntactically valid digit strings produce a stale-version response without integer conversion.

The owner check and terminal draft guard are enforced by the application. The database grant is limited to the required columns. PATCH has no purpose field even before attachment. The common require_draft guard is used by current lifecycle and attachment services. Future membership, detach, review, report, disclosure and inference mutations remain separate integration obligations.

Ingress and DTO validation apply first, followed by Origin, session and CSRF. If-Match validation requires one strong quoted positive integer. Protected lifecycle writes use READ COMMITTED and acquire the account lock, then the current active release IDs in ascending UUID order, then the case lock. The service verifies the principal and ownership again and rereads active publication references. It returns a generic 409 if the release set changed while waiting, without taking a late release lock. It requires current view and analyze for every active source publication, then checks draft state, stale version and capacity. Already archived cases are rejected during the preliminary scope check. Missing rights return the canonical hidden-resource 404 before a stale-version disclosure. Archive preserves source, attachment, identity and audit history.

The single case_update audit stores verified actor, committed case ID and request correlation with empty metadata. Its transaction also changes metadata, state, updated_at and version. Authorization and dependency rejection auditing stays independent, limited to 20 attempts per fixed action per minute. Invalid DTO, ordinary version and state conflicts and rate-limit rejections do not create denial writes.

## Eligibility decision

Authorized owners, viewers and contributors receive one read-only REPEATABLE READ decision. The first PostgreSQL read takes the snapshot. The service revalidates session, case membership and version in that snapshot and evaluates the shared capability state and current publication rights. The existence query is restricted to permitted release, import-run and kind references. It excludes removed rows. An empty permitted publication set bypasses the reference query entirely.

| Condition in decision order | Result | Leading reason |
|---|---|---|
| Archived case | blocked | CASE_ARCHIVED |
| Unsupported purpose | blocked | PURPOSE_NOT_SUPPORTED |
| Synthetic demo profile unavailable | blocked | DEMO_PROFILE_UNAVAILABLE |
| Draft with no currently permitted active evidence | unknown | INSUFFICIENT_PERMITTED_EVIDENCE |
| Draft with at least one currently permitted active evidence reference | eligible_for_demo | DEMO_SCOPE_ONLY |

Every result has the final reason SCIENTIFIC_APPROVAL_NOT_ESTABLISHED and the literal scientific_approval not_established. Purpose and capability validation restrict the running profile to engineering_demo and synthetic_only. The two fallback blocks describe defensive policy for incompatible configurations. Verified results from the active profile were archived, unknown and demo-eligible. A mixed permitted and hidden reference set does not produce hidden counts, IDs, or special indicators. An empty case and a case with fully inaccessible attachments returned identical responses at the same version. Reads left case state, attachments, session expiry and audit counts unchanged. Optional genomic, surveillance, ML and disclosure capabilities remain restricted.

## Observed reliability

- Two sessions for the same owner competed at the actual account advisory lock. Concurrent same-ETag edits produced one 200, one 412, version 2 and precisely one success audit. Edit-first versus archive produced stale 412; archive-first produced 409 and terminal state. Neither path silently overwrote state.
- A contributor attachment and owner archive overlapped on actual release/case locks. Archive first made the attachment return 409. Attachment first changed the lock set and made the archive return a generic 409, with no reverse acquisition and one preserved attachment. A two-release edit separately observed account, releases in UUID order, then case, with no raw payload selected.
- Revocation before lifecycle release locking yielded 404 and unchanged business state. The writer running after the authorized lifecycle lock hit 55P03 with a 150 ms budget. After the lifecycle commit and subsequent revocation, eligibility recalculated to unknown. Scope-restoration tests recalculated eligibility without saving approval.
- Eligibility readers were paused before and after the actual MVCC statement while archive or revocation committed on another connection. A snapshot taken first completed coherently and later reads saw the new state and version. An earlier archive or revocation commit was immediately visible to the new snapshot.
- Deactivation before the actual write boundary produced 401. A held case lock produced a sanitized 503, no change and later recovery. Injected UPDATE and success-audit errors rolled back metadata, state, version and timestamp. Denial-audit failure retained the original 403 with a correlated fallback. Inspected logs and errors excluded case text, cookie and CSRF canaries.
- After a discarded successful PATCH response, reloading returned the actual new title and version. Old edit ETag returned 412. Replayed archive returned 409 with terminal storage and no duplicate success audit. Native S1 regression preserved accepted login/import/replay, evidence, attachment, authorization and restart checks. The companion case retained archived version 4, edited title and permitted reference across that same restart.

## Assigned scenarios

| Scenario | WP-07 result | Expected and observed evidence |
|---|---|---|
| DB-11 | PASS | In test_case_lifecycle_concurrency.py, one same-ETag edit commits and the other is stale. One version advance and matching audit observed. |
| API-05 | PASS | In test_case_lifecycle.py, missing and stale If-Match produced 428 and 412, and successful PATCH carried the committed ETag. |
| OPS-10 | PASS | SQL-barrier concurrency and discarded-response reconciliation proved no duplicate edit or archive. |
| API-10 | PASS | test_case_eligibility.py verified denied current rights, hidden-reference equivalence, mixed scope and rights changes across the real read snapshot. |
| API-23 | PASS | test_capabilities.py verified real-data, genomic, alerts, export and ML boundaries. Eligibility retained the shared synthetic capability state. |
| OPS-18 | PASS | The same capability and native checkpoint paths returned explicit disabled/unavailable states, no fabricated optional results, and working Core health. |

These are WP-07 assertions. Future comparison, membership, notes, disputes, reporting, disclosure, analytics and ML orchestration retain their assigned verification. RG-02 is preserved. RG-03 and M3 still require WP-08 through WP-11 and their cross-package checkpoint.

## Commands and results

| Check | Actual result |
|---|---|
| Full accepted predecessor suite | Exit 0, 263 passed, zero failed, zero skipped. |
| Isolated guarded migration chain | Exit 0, exact grants compared before and after the new migration; markers preserved. |
| Focused lifecycle, eligibility and native suite | Exit 0, 23 passed. Final targeted order, session and eligibility checks exited 0 with 3 passed. |
| Final full pytest on 763dbb66d6552db5418e72fd0d823d525ee53a80 | Exit 0, 286 passed, 0 failed, 0 skipped in 283.09 seconds. One inherited TestClient deprecation warning. |
| Canonical and generated OpenAPI | Semantic validation and comparison passed. 21 P0 and three conditional disabled P1. Both canonical blobs unchanged. |
| Package consistency and advisories | pip check and pip_audit exited 0. No broken requirements or known locked-dependency advisories. |
| Dedicated profiles and original service | Both profiles finished at 0005_case_lifecycle with 18 domain tables and 150 columns. Guarded probes found unchanged development counts and zero synthetic fixture rows after the test suite. The test profile retained its existing nine audit entries. The original postgresql-x64-18 service stayed Running at PID 6272 on both port-5432 listeners. The dedicated listener finished at PID 21252 on 127.0.0.1:5434. |
| Restricted backup and development migration | Restricted wp07-pre-mcg7jlpf/resistmap-dev.dump outside Git, source revision 0004_identity and candidate 763dbb66d6552db5418e72fd0d823d525ee53a80. Archive inventory and independent Get-FileHash matched SHA-256 1cfe84b0dad6c3a8c3950c02accc4c412d58a1780c32dc85eaa3e1639504dc11. Guarded development migration, readiness and exact runtime grant verification exited 0. Restore rehearsal remains open. |
| PowerShell examples in backend/README.md | All 22 parsed. |

The full suite command from backend is .\.venv\Scripts\python.exe -B -m pytest -q -s --tb=short -p no:cacheprovider. No production performance, scientific suitability or owner acceptance is asserted.
