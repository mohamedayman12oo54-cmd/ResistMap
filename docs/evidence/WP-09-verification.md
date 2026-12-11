# WP-09 verification

## Accepted predecessor and environment

GitHub reported PR #9 merged to `main`, with accepted head `9f93417d759ff4198bc67593b91afa894f0139fe` and merge `c3de81e0836179793a54dc3ac722fe07f319a8fc`. A separately authenticated fetch and `git ls-remote` produced that main SHA. The accepted head appeared as the second merge parent and passed the ancestor check. Its tree had no differences from the merge. Implementation began on the clean `resistmap/wp-09` branch from that merge.

The unchanged predecessor suite completed before source edits with 320 passed, zero failed and zero skipped, exit 0. The earlier WP-08 identity startup timeout did not recur in this run. CPython 3.13.2 and the existing hash-locked environment ran on Windows x64. PostgreSQL 18.4 used the guarded dedicated cluster at `127.0.0.1:5434` with SCRAM and separate test and development databases.

## Task completion

| Subtask | Verified assertion |
|---|---|
| T-09.01.1 | `disputes` and `dispute_notes` add nine columns with composite same-case foreign keys, named constraints and supporting indexes. |
| T-09.01.2 | The runtime append accepts 2–100 distinct note versions and persists complete immutable references. The minimum is enforced again by a deferred database constraint. |
| T-09.01.3 | The canonical surface contains creation and list only. Disputes remain open and preserve the submitted disagreement. |
| T-09.02.1 | Current case and transitive source rights govern both operations. The protected write rechecks the dependency footprint and version after the ordered locks. |
| T-09.02.2 | Exact note versions, attributed dissent, case version, case timestamp and success audit commit consistently. |
| T-09.02.3 | Hidden references, archive, stale versions, five rollback points and historical reconstruction all passed against native PostgreSQL. |

## Persistence and authorization decisions

The forward-only `0007_disputes` migration follows `0006_reviews`. Core now has 22 domain tables and 172 columns, excluding Alembic metadata. The physical-dictionary check and Alembic ORM comparison passed. The supporting indexes order disputes by `(case_id,opened_at,id)` and locate disputes by reference via `(note_id,dispute_id)`. The direct case FK and the two same-case composite FKs preserve referential history. `dispute_notes` has primary key `(dispute_id,note_id)`.

The migration owner owns the narrowly scoped `public.rm_append_dispute(uuid,uuid,uuid,text,uuid[])` function and deferred `dispute_required_notes` trigger. The function fixes its search path to `pg_catalog`, uses explicit schema-qualified static SQL, and hands back the server timestamp. It validates a single-dimensional, one-based array of 2–100 distinct non-null keys before inserting parent and links. The deferred trigger checks for at least two distinct links at commit. The runtime has table reads and append execution. Backup has table reads. Import and PUBLIC have no append access. The runtime's direct INSERT, late-link insertion, updates, deletes, truncation and DDL all failed under actual credentials.

PostgreSQL returned `23503` for foreign or missing note references and wrong-case dispute references, with the named composite FK. It returned `23505` for a duplicate link, `23514` for invalid arrays, text or state and for zero or one reference at commit, and `42501` for denied grants. Independent connections verified no partial rows after failure. The service authenticates the actor and derives the opener. It checks the case, contributor role, current approved publication rights, archive state and strong case version before using the append routine.

## Exact historical references and current rights

Creation reads only selected note identities, predecessor IDs and publication metadata for every selected chain. Any missing, foreign, or unauthorized note withholds the complete mutation with the same generic 404. View plus analyze rights are required. Expired decisions, unknown and competing heads, unverified authority, and a fixture-digest mismatch all failed closed. Same-author and same-type note versions are valid distinct references. A later revision leaves every prior dispute link unchanged. Note IDs serialize sorted by UUID. The reason is preserved as attributed text and the only state is `open`. The workflow provides no scientific resolution or signoff.

Listing reuses Review's recursive hidden-note CTE and excludes any affected dispute before projecting the reason and applying `ORDER BY opened_at,id` and `LIMIT limit+1`. A second SQL statement retrieves complete note-ID arrays for the returned page. The interleaved hidden/visible case verified correct `has_more` and retained history. Rights restoration recovered the precise prior rows. The read policy retains references to historical attachments while their current publication rights permit access. The transaction-local `authorized_disputes(case_id, permitted)` selectable is available within the Review module for future integration with an already authorized case snapshot. Output integration remains assigned to WP-10.

## Concurrency and failure evidence

| Scenario | Observed PostgreSQL and HTTP result |
|---|---|
| Same-version dispute creates | Independent writers overlapped at SQL locks. One returned 201, one 412. One complete link set, one version advance and one success audit persisted. |
| Dispute versus note revision | The stale revision returned 412. A fresh revision succeeded and retained the older ID in both prior and later authorized disputes. |
| Archive | Archive-first denied the in-flight dispute with 409 and left no dispute rows. Dispute-first made the competing archive stale. A fresh archive succeeded and retained the committed dispute. |
| Rights revocation | Revocation-first denied the write with generic 404. Dispute-first held release locks and caused the competing operator's bounded `55P03`. Subsequent revocation hid the committed trail without deleting it. |
| Membership and principal invalidation | Membership revoked before the protected check gave 404. Account/session invalidation before the account lock gave 401. |
| Multi-release dependency set | Reversed note inputs took the same ascending release locks before the case lock. A controlled dependency change returned 409 and acquired no additional release lock. |
| Read snapshot | A list spanning revocation returned a coherent earlier authorized DTO. The next list withheld it. |

Actual faults at dispute insertion, link insertion, deferred commit, case version/time update and success-audit insertion rolled back together. The deferred fault was injected after writing the business audit. Independent reads matched the previous dispute, note, source, version and timestamp state. Recovery after removing the faults succeeded. A real lock timeout returned 503. Rejection-audit persistence failure preserved the original 403 and a correlated sanitized fallback. Positive PostgreSQL log markers bounded an interval with zero reason-canary matches. Successful audit metadata is empty. The lost-response test retrieved the committed version and exact history, and replaying the old ETag returned 412.

## Acceptance scenarios

The following paths are relative to `backend/tests/integration`. Each PASS applies only to WP-09.

| Scenario | Executed evidence and observed result | Remaining obligation |
|---|---|---|
| DB-10 | `test_dispute_schema.py::test_dispute_composite_foreign_keys_arrays_and_commit_guard`. Both same-case FKs rejected mismatches with `23503` and failures left no partial state. **PASS** | Consolidate release evidence in WP-15. |
| DB-12 | `test_disputes.py::test_historical_dispute_visibility_and_pagination`. Original, revised, conflicting and specifically disputed note versions remained reconstructable. **PASS** | Final lifecycle evidence consolidation. |
| API-04 | `test_disputes.py::test_dispute_contract_attribution_reconciliation_and_terminal_archive` and rights admission tests. Foreign and missing resources returned generic 404, with no protected note-body query or partial append. **PASS** | Membership and detach verification in their package. |
| API-05 | Dispute contract and `test_dispute_transactions.py::test_dispute_first_serializes_case_mutations`. Missing If-Match returned 428, stale returned 412, and exactly one same-version append committed. **PASS** | Future report, prediction and other mutation checks. |
| API-11 | `test_dispute_transactions.py::test_dispute_atomic_write_failures_and_canary_protection`. Five actual failures preserved dispute, links, version, timestamp, source, notes and business audit. **PASS** | Report-side rollback and later mutation checks. |
| API-12 | Historical dispute and note-revision race tests. Competing and superseded viewpoints persisted and exact referenced versions remained readable under rights. **PASS** | Report-side dissent and snapshot reconstruction in WP-10. |
| OPS-03 | Historical dispute and native checkpoint. Conflicting claims remained attributed, evidence stayed intact, and comparison stayed `not_determined`. **PASS** | Future release assurance and scientific authority gates. |

## Reproduction and operational verification

| Check | Executed command and result |
|---|---|
| Baseline and complete suite | In `backend`, `\.venv\Scripts\python.exe -B -m pytest -q -s --tb=short -p no:cacheprovider`. Baseline 320 passed, zero failed/skipped, exit 0. Final 356 passed, zero failed and zero skipped in 499.73 seconds, exit 0. The existing TestClient dependency emitted one deprecation warning. The inherited OPS-22 check passed again. |
| Focused checks | Ran the dispute schema, HTTP and concurrency files, cumulative evidence/catalog and ORM checks, predecessor review and native case checkpoint. 84 passed, exit 0. |
| Isolated migration chain | `tests/integration/test_evidence_schema.py::test_empty_dedicated_rehearsal_and_forward_upgrade` ran each revision to `0007_disputes`, including a fresh disposable upgrade from `0006_reviews`. Preserved nonempty source, case, attachment, identity, audit, review note and review evidence markers. |
| Canonical and generated OpenAPI | `python -I -B -m openapi_spec_validator contracts/BE-06_OpenAPI_Baseline.json` and `tests/contract/test_baseline.py`, exit 0. 26 P0 operations, three conditional disabled P1 operations, exact canonical producer schemas and metadata. Canonical copies retain Git blob `3ceb549a86a8ed477aee6ca96c2df7b94fa79cd8`. The six historical migration blobs also remain identical to the base. |
| Native checkpoints | Existing S1 case and attachment, lifecycle, identity and evidence restart checks passed. The extended S1 native HTTP test preserved the dispute, original and revised notes and case ETag through a controlled dedicated restart. Rights revocation then hid the unchanged trail. |
| Dependencies | `python -I -B -m pip check` and `python -I -B -m pip_audit --strict --no-deps --disable-pip -r requirements.lock --progress-spinner off`, exit 0, no broken requirements or known vulnerabilities. |
| Dedicated test migration | `python -B -m app.cli.cluster verify` and `python -B -m app.cli.cluster migrate --profile test`, exit 0. |
| Development backup and preservation | `python -B -m app.cli.evidence_backup --revision 0006_reviews --candidate 744ca4c5d5bcbdbee29ef27f4da946b3159b0b3d`, independent `Get-FileHash`, `pg_restore --list`, and `python -B -m app.cli.cluster migrate --profile dev` exited 0. The restricted `wp09-pre-8qaxclsy/resistmap-dev.dump` has 21 table-data entries and SHA-256 `b01189797859eec607196b98cc67acf7c88ae600929328c5aa77f474d37fb8f3`. All 20 predecessor development tables were empty before and after, with matching row counts and digests. The isolated rehearsal demonstrated nonempty marker preservation. Both dedicated profiles passed exact catalog and restricted grant checks and returned HTTP 200 for readiness. Guarded system identifier `7717734856410800736`, final dedicated PID `22980`. The unrelated original service remained running (SCM PID `3592`, TCP port-5432 listener PID `6272`). Full archive restore remains unexecuted. |
| Implementation provenance | Accepted base `c3de81e0836179793a54dc3ac722fe07f319a8fc`. Runtime `8ed372be210e2c5b0c9396714336e5044b6f6d7b`. Final tested implementation `744ca4c5d5bcbdbee29ef27f4da946b3159b0b3d` at tree `dc4a21bdd703e71807d414a8a6b466fa59eeb527`. This evidence record is the only addition after the final test run. |

Logs are under `%TEMP%` as `resistmap-wp09-baseline-c3de81e.log`, `resistmap-wp09-rehearsal.log`, `resistmap-wp09-focused.log`, `resistmap-wp09-final.log` and `resistmap-wp09-development.log`. The [backend operator workflow](../../backend/README.md) covers safe authentication, notes, disputes, migration, and reconciliation. Structured fixture data remained in the disposable test target.

## Remaining scope

RG-02 is preserved. RG-03 and M3 require WP-10 and WP-11 and their cross-package verification. Report reconstruction, disclosure, membership, detach, analytics, restore verification, and conditional genuine ML retain their own obligations. The application records historical disagreements under the local synthetic rights policy. Scientific approval, automatic winner selection, genomic findings, surveillance, and external disclosure remain outside that capability.
