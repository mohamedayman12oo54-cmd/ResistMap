# WP-08 verification

## Base and environment

The canonical private repository's PR #8 reported merged with base `main`, accepted head `6b9c72a7a08d37403fe18348dcc99496989d2e1b`, and merge `226500fc5fb66c5b1b87e7bd1438e162045328a9`. Authenticated fetch and an independent `git ls-remote origin refs/heads/main` returned the same main SHA. That merge's parents were `2ec63af4db3ac09c9041f3422781dd16e527f527` and the accepted head. The accepted head passed `git merge-base --is-ancestor`, and its tree had no diff against the merge. Work began on a clean checkout at that verified merge.

The pre-edit full suite at `0005_case_lifecycle` returned 285 passed and one failure, exit 1. The native identity checkpoint timed out waiting for startup health. Re-running `tests/integration/test_identity_checkpoint.py` on the unchanged checkout returned one passed, exit 0, including a successful native restart and persisted diagnostic. No predecessor test assertions were relaxed.

Windows x64, CPython 3.13.2, existing hash-locked environment, PostgreSQL 18.4 in the dedicated native cluster at `127.0.0.1:5434`, SCRAM. Test database `resistmap_test`. Development database `resistmap_dev`. Paths and database roles are resolved through the guarded controller. Dedicated system identifier `7717734856410800736` and final listener PID `21764`. PostgreSQL at port 5432 was observed through SCM and listener inspection only. Its service remained running (SCM PID `3592`, TCP listener PID `6272`).

## Work-package tasks

| Subtask | Result |
|---|---|
| T-08.01.1 Review schema and same-case scope | Two tables and 13 columns. Same-case composite FKs and matching ORM verified against the physical dictionary. |
| T-08.01.2 Immutable history and author/type | Runtime reads and the fixed append function. Same-case predecessor and author/type triggers. Partial unique successor index. Rejected self-edge, fork and multi-row cycle. |
| T-08.01.3 Required evidence | Deferred constraint trigger for comparability, interpretation and discordance, tested at commit. |
| T-08.02.1 Bounded comparison | One snapshot, complete active selection, source AST order and fidelity, authorized note filter and explicit truncation. |
| T-08.02.2 Optional read port | Composition-root disabled implementation. Empty predictions and absent optional schema verified. |
| T-08.02.3 Attributed notes | Strict DTOs, current authorization, retained original and dissent, versioned append, atomic audit and ETag. |
| T-08.03.1 Negative, cap, concurrency and rollback checks | HTTP and direct SQL checks, authorization and version races, capped queries, four independent injected database failures, lost-response reconciliation. |
| T-08.03.2 Optional storage and archive protection | Review and comparison operate without optional tables. Archived reads work and archived writes fail. |
| T-08.03.3 Predecessor regression | Full suite includes native S1, lifecycle, evidence replay and identity history. |

## Persistence and implementation decisions

`0006_reviews` follows `0005_case_lifecycle`. The migrated catalog has 20 domain tables and 163 columns plus Alembic metadata. The isolated migration-chain rehearsal verified lifecycle grant boundaries and preserved identifiable source, case, attachment, identity and audit markers. The restricted tests verified `23503` for wrong-case references and unavailable predecessors, `23505` for duplicate evidence and forks, `23514` for self-reference, author/type violations and a required-reference failure at commit, and `42501` for unauthorized DML, DDL, truncation and append execution. The test owner also attempted a cyclic multi-row insert. Both composite review-evidence FKs reject mismatched case IDs, and failed writes leave no note or reference rows.

The database validates typed and bounded fields, case/author existence, composite keys, same author/type, existing predecessor, one successor, and required evidence at commit. The runtime's fixed-search-path definer function can append one complete reference set and returns the database timestamp. Direct runtime writes to either table are denied, including late evidence additions. The runtime and backup roles may read the tables, only the runtime can execute the append routine, and the importer has neither permission. The migration owner retains DDL authority for controlled migration and test-fixture work.

The service authenticates the actor, verifies current case membership and role, enforces draft state and active new references, checks current publication and source rights, and binds the request to a strong case version. It uses READ COMMITTED with account advisory lock, sorted release locks, then the case row lock. It rereads the dependency footprint and aborts on change without requesting another release lock. The increment, note, references and thin success audit commit together. The case version and ETag advance once. The success audit records action, actor, note ID, outcome, and request correlation with empty metadata. Independent bounded rejection auditing preserves the original error when the audit write itself fails.

Comparison preserves the request order for selected AST observations. Every requested attachment must be active, same-case and currently viewable and analyzable before any AST payload read. Non-AST selections produce modality limitations. Note visibility starts from currently permitted publications, propagates hidden dependencies through the revision chain, and applies ordering and the query limit after filtering. Comparison accepts evidence-scoped notes whose direct references and complete predecessor dependency set are inside the selection. Case-level reference-free notes appear through Notes. Notes retains authorized detached history, sorts by ascending creation time and UUID, and uses `LIMIT limit+1`. Comparison uses `LIMIT 101` to distinguish 100 from more than 100 authorized versions. The serializer loads the complete reference sets for just the returned page in one batched query. This is the adopted interpretation of comparison relevance and detached dependency history.

The comparison does not adjudicate identity, discordance or scientific comparability. It carries exact synthetic AST values and provenance and reports unavailable genomic findings, disabled predictions and `not_determined` comparability. Reviewer capacity remains an author assertion. Historical or dissenting notes do not change source observations, establish authority or create institutional signoff.

## Acceptance evidence

The integration files below live under `backend/tests/integration`. The observations apply to WP-08.

| Scenario | Executed evidence and expectation | Observed |
|---|---|---|
| DB-08 | `test_reviews.py::test_live_identity_candidates_do_not_establish_comparability` creates both candidate and ambiguous diagnostics before comparison. | Stored suggested links were unchanged and system comparability stayed `not_determined`. Review SQL did not read Identity storage. |
| DB-10 | `test_review_schema.py::test_review_sqlstate_composite_history_and_required_evidence` rejects cross-case note, predecessor and attachment references. | PostgreSQL returned the expected SQLSTATE and constraint name. Failed appends left zero orphan rows. |
| DB-12 | `test_reviews.py::test_attribution_history_scope_relevance_and_rights` preserves originals, revisions and competing notes. | Original contents and complete historical references survived revision, revocation and restoration. Author attribution and archive reads stayed intact. |
| API-04 | The scope, attribution and transaction tests exercise foreign case, attachment and note IDs and current membership. | Generic 404 for hidden scope. Protected AST SQL was skipped for any denied selection. A technical admin gained no case access. |
| API-05 | `test_reviews.py::test_note_transport_version_and_lost_response` and `test_review_transactions.py::test_real_review_races_preserve_version_and_tip` verify preconditions and response loss. | Missing 428, malformed 422, stale 412, committed 201 ETag. Reading the case and note recovered the discarded result and the old retry failed. |
| API-11 | `test_review_transactions.py::test_review_real_failures_roll_back_and_protect_canaries` injects faults at note, reference, version and success-audit writes. | All four faults rolled back the mutation and preserved the predecessor. Real lock timeout produced sanitized 503. Failed denial auditing preserved 403. Positive PostgreSQL log markers bounded an interval with zero canary matches. |
| API-12 | The attribution and revision-race tests cover owner attempts at another author's note, same-type revision, and conflicting originals. | Unauthorized and mismatched revisions failed. Exactly one concurrent successor persisted. Fresh ETag did not allow a fork. |
| API-24 | The comparison, truncation and 100-reference tests exercise 0/1/20/21 selections, 99/100/101 authorized notes and hidden dependencies. | Cardinalities enforced. Correct truncation and stable pagination. Complete 100-reference note round trip and 101-reference rejection. Filtering and limit were observed in real SQL. |
| OPS-03 | The attribution and identity tests exercise contrary claims and exact source values. | Dissent and original evidence survived. No system adjudication, verified identity, clinical conclusion, or signoff. |
| OPS-22 | `test_review_workload.py::test_ops22_review_workload` runs the one-client and five-concurrent-client phases. | 180 successful reads, ten successful writes, two expected version conflicts, zero unexpected errors. |

Separate real SQL barriers exercised two same-version creates, concurrent same-author revisions, archive-first and rights-first denial, release-lock-first writer contention (`55P03`), session and membership invalidation, changed release dependencies, and repeatable read snapshots across revocation. The lock observer saw the account lock, UUID-sorted release locks, then the case lock. Successful historical reads made no review, evidence, case version or success audit changes.

## OPS-22 measurements

Each client made 15 comparison reads and 15 notes reads over one shared FastAPI instance and five-connection SQLAlchemy pool, using a separate account, session and case. Each phase submitted five valid appends and one intentional stale append, including a revision chain in the single-client phase. Client time was measured using `perf_counter` around the TestClient request. The pool timings measure the actual `pool.connect` duration including checkout and pre-ping. CPU is Python harness process time, encompassing driver and application work. Windows `WorkingSet64` gives before/after snapshots of the harness process. These timings are local observations, without a production SLA or separate PostgreSQL CPU/RAM measurement. The authorized note sets, ETags, persisted version/ref/audit counts, and SQL inventory were checked in both phases.

| Clients | Reads | Read p50 / p95 / max, ms | Write attempts | Write p50 / p95 / max, ms | Pool acquisitions | Pool p50 / p95 / max, ms | Wall / CPU, s | Working set, MiB |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 30 | 19.837 / 25.567 / 31.417 | 6 | 33.215 / 36.927 / 36.927 | 72 | 0.232 / 0.324 / 0.520 | 0.798 / 0.672 | 194.00 → 194.04 |
| 5 | 150 | 86.238 / 111.564 / 241.597 | 6 | 81.310 / 120.869 / 120.869 | 312 | 2.570 / 7.856 / 164.734 | 2.799 / 3.438 | 194.04 → 194.44 |

Each phase recorded five accepted writes, one expected 412 and zero unexpected errors.

## Reproduction and provenance

| Check | Command and result |
|---|---|
| Initial and final full suite | From `backend`, `\.venv\Scripts\python.exe -B -m pytest -q -s --tb=short -p no:cacheprovider`. Baseline 285 passed and 1 failed, exit 1. Focused untouched checkpoint retry 1 passed, exit 0. Final candidate 320 passed, zero failed and zero skipped in 346.43 seconds, exit 0. The existing TestClient dependency emitted one deprecation warning. |
| Focused bundle | Contract, evidence schema, ORM metadata, and the four review integration files. 61 passed, exit 0. |
| OpenAPI | `python -I -B -m openapi_spec_validator contracts/BE-06_OpenAPI_Baseline.json`, exit 0. Generated contract test checks operations, headers, schemas, authorization metadata and explicit form/explode. Canonical copies share Git blob `3ceb549a86a8ed477aee6ca96c2df7b94fa79cd8`. Those and all five predecessor migrations retain their original blobs. |
| Python packages | `python -I -B -m pip check` and `python -I -B -m pip_audit --strict --no-deps --disable-pip -r requirements.lock --progress-spinner off`, exit 0. No broken requirements or known advisories. |
| Dedicated guards and test migration | `python -B -m app.cli.cluster verify` then `python -B -m app.cli.cluster migrate --profile test`, exit 0. |
| Development backup and preservation | `python -B -m app.cli.evidence_backup --revision 0005_case_lifecycle --candidate f1a4a599c96f83cc98ff2e68384a2fb67468de74`, followed by independent `Get-FileHash`, `pg_restore --list` and `python -B -m app.cli.cluster migrate --profile dev`. The initial verifier opened a Windows PowerShell executable without `Get-FileHash` and stopped before migration. The active PowerShell executable verified the same archive, and the gated retry exited 0. The archive at `wp08-pre-jitsrz5d/resistmap-dev.dump` has 19 table-data entries and SHA-256 `abdc2afb1409f2817368b9cc19154bcacba1767dfa34f13fbfc759e792d948a6`. All 18 predecessor development tables were empty both before and after, with identical count and row digest for each. Nonempty preservation was demonstrated in the isolated marker rehearsal. Both runtime profiles reported readiness HTTP 200 with `0006_reviews`, the expected inventory and restricted role grants. |
| Source control | Branch `resistmap/wp-08`, runtime commit `ab0e757ec229338868662ffd92ca45bf649a062f`, final tested implementation `f1a4a599c96f83cc98ff2e68384a2fb67468de74`, tested tree `44514db2d6f83b7059f2616e6fe24db59d85edff`. This verification record is the sole evidence-only addition after that test. |

Raw local logs are under `%TEMP%` in `resistmap-wp08-baseline-226500f.log`, `resistmap-wp08-focused.log`, `resistmap-wp08-final-f1a4a59.log`, and `resistmap-wp08-development.log`. Operator procedures live in [the backend README](../../backend/README.md). Backup inventory verification covers the archive catalog. A separate authorized restore rehearsal remains assigned to release verification.

## Cross-package obligations

RG-02 stays within its accepted synthetic scope. RG-03 and M3 still require WP-09 through WP-11 and their cross-package checkpoint. Disputes, reporting, disclosure, membership mutation, and analytics retain their assigned acceptance checks. A future authorized predictions implementation must enforce the 100-item cap and report its own truncation. Real data, scientific approval, surveillance, genomic findings, external disclosure, and genuine ML remain outside the current capability boundary.
