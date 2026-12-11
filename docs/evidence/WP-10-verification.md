# WP-10 verification

## Accepted base and environment

GitHub reported PR #10 merged to main with accepted head `7f4ab3b39bec6e5dff624150afcaf59317439828` and merge `35954c13c1dfdd39e7a728955205638a81c21125`. Authenticated fetch and an independent remote check returned that merge SHA. The accepted commit was a parent and ancestor with an identical tree. The implementation branch started clean at the merge.

The unchanged WP-09 suite ran before source edits and passed 356 tests with zero failures and skips, exit 0. The runtime reused CPython 3.13.2 and the hash-locked Windows x64 environment. The dedicated native PostgreSQL 18.4 instance served only `127.0.0.1:5434` and used SCRAM.

## Subtasks

| Subtask | Observed WP-10 result |
|---|---|
| T-10.01.1 | Two Output tables and exact physical constraints. Same-case report identity and restrictive decision-to-report relationship. |
| T-10.01.2 | Reference-only manifest with canonical bytes and digest. No source payload, note text, dispute reason, or ML material. |
| T-10.01.3 | Append-only reports and distinct disclosure policy receipts. |
| T-10.02.1 | Bodyless case-writer capture with current rights, ordered locks, strong If-Match, and unchanged case revision/time. |
| T-10.02.2 | List/detail reauthorize the complete manifest and compute stale from case revision and permitted correction impact. |
| T-10.02.3 | Exact historical attachments, notes, disputes, original source/correction IDs and applicable private identity IDs retained. |
| T-10.03.1 | Owner-only assessment, with no If-Match and unchanged case revision/time. |
| T-10.03.2 | Current draft and snapshot rights rechecked under locks. Authorized assessment returns 201 denied and records a real internal rights basis. |
| T-10.03.3 | Disabled external disclosure. No export, share, download, or network-delivery workflow. |
| T-10.04.1 | One coherent synthetic research journey from offline replay through persisted denied assessment. |
| T-10.04.2 | Rights revocation/restoration, correction, archive, injected audit failure, and absence of predictions in reports verified. |
| T-10.04.3 | Critical research journey and controlled native restart recorded. WP-11 remains required for S2. |

## Persistence and privilege decisions

`0008_output` follows `0007_disputes`. It adds `research_reports` and `disclosure_decisions`, with eighteen columns. Core has 24 domain tables and 190 columns. The physical dictionary and Alembic ORM comparison passed. Report keys include `UNIQUE(case_id,id)`, with supporting indexes `(case_id,created_at DESC,id)` and `(report_id,created_at DESC,id)`. Decisions reference a report without a duplicate case ID.

PostgreSQL enforces restrictive FKs, positive case versions, lowercase digest shape, JSON object keys and array shapes, bounded policy fields, and the status vocabulary. It returned `23503` for a foreign report FK, `23514` for invalid versions, shapes, digests, and decision fields, and `42501` for denied history updates, deletes, truncation, DDL, timestamp inserts, and disallowed reads. Column-level INSERT keeps both tables append-only for the runtime without a new privileged function. Runtime reads reports and can retrieve the generated timestamp from a decision insert. The importer has no Output access and backup can read both tables. The migration role owns DDL.

Application checks authenticate the actor, enforce same-case resource ownership, resolve JSON references and current rights, and verify the digest. JSONB-contained IDs are service-validated. The SHA-256 recorded over equivalent key and reference order verified after PostgreSQL JSONB round-trip. Controlled corrupt shape, version, digest and source-closure cases returned sanitized failure without a protected payload.

## Manifest and read policy

The only fields are `attachment_ids`, `source_record_ids`, `release_ids`, `note_ids`, `dispute_ids`, `identity_link_ids`, `correction_ids`, and `limitations`. The version 1.0.0 codec normalizes UUIDs to lowercase hyphenated form, rejects duplicates, sorts IDs, limitations and object keys, and encodes compact UTF-8 JSON with no non-finite values. The digest excludes case/version and read-time fields. No raw records, note or dispute text, case text, prediction values, artifacts, authority claims, or URLs are copied.

The current authorized scope covers active attachments, authorized historical notes and disputes, their exact predecessor and historical attachment dependencies, and justified source/release identities. A candidate correction touching an attached source can contribute both exact permitted endpoints. Correction capture and impact are one hop from case attachment sources. Unrelated candidates and hidden counterparts cannot change the stale flag. New authorized correction IDs can make an older report stale. A first capture after correction includes that candidate and remains current. Neither correction nor any case mutation rewrites an older manifest.

Identity is creator-only. Eligible links have both exact attached claim endpoints, an authorized investigation scope and intact predecessor relationships. Report readers who cannot reauthorize a private link receive a generic 404 for that report. Report authorization uses batched reference metadata, the existing recursive hidden-note and dispute policies, and precise case, attachment, record and release relationships. Only fully authorized IDs advance to ordered SQL pagination and full DTO projection. Hidden rows contribute no page count or has_more. Local guards are 128 manifest references, 16 KiB canonical encoding, 128 candidate manifests per case list authorization pass, and 32,768 relationship rows per batched verification query. Scope overflow yields a generic 422 and no truncated successful page or manifest.

## Disclosure and reliability

An authorized owner receives 201 with `denied` for a recorded assessment. The current policy records `EXTERNAL_DISCLOSURE_DISABLED` and `EXPORT_NOT_AUTHORIZED`, adding unsupported purpose and audience codes when they apply. The private basis contains exactly the current internal view/analyze decision UUIDs for the report's releases and an empty authority-ref array. Empty or user-chosen values confer no rights. Hidden reports yield generic 404 and no assessment. Draft guards reject archived writes. Existing historical status vocabulary confers no authority. Every report DTO continues to show `not_authorized`.

Transactions take the account lock, sorted release locks, then the case row lock. Real SQL barriers showed two same-version report captures and two assessments can commit without advancing the case. A case mutation first yielded a stale-version conflict. A report first preserved its capture and later became stale. Both archive orderings worked for both output operations. Revocation-first denied protected access. Protected-first held release locks and a competing rights writer encountered bounded `55P03`. Subsequent reads withheld the unchanged report. Reference changes requiring new release locks returned 409, with no lock acquisition after the case lock. Account/session and membership invalidation denied writes. A repeatable-read snapshot spanning revocation stayed coherent and the next list/detail hid the draft. The existing correction writer already serializes on both endpoint release locks.

Four injected PostgreSQL failures at report insert, report audit, decision insert, and decision audit rolled back entirely. Case metadata and all predecessor records remained intact. A real lock timeout returned sanitized 503. A failed rejection audit preserved its original 403 and request correlation. PostgreSQL, app diagnostics, errors and audit metadata exposed no synthetic disclosure-text canary. The lost-response test reconciled identical digest and distinct IDs with current ETag and audit. A same-version retry can produce a new draft. An uncertain assessment has no authority implication and authorized operator evidence is the reconciliation path.

## Acceptance results

Test files below are relative to `backend/tests/integration`. PASS applies to the WP-10 portion.

| Scenario | Executed evidence and observed result |
|---|---|
| DB-13 | `test_reports.py` correction and staleness tests. Original source and prior hash stayed fixed, and only authorized applicable correction IDs changed stale. PASS. |
| DB-14 | Report rights and visibility tests plus the critical and native journeys. Revoked dependencies withheld the whole report and assessment. Restoration recovered authorized history. PASS. |
| API-10 | Report pagination and current rights tests. Denied, ambiguous, expired, unknown and unverified rights exposed no report content, digest, count or has_more. PASS. |
| API-11 | `test_output_recovery.py` and journey failure injection. Failed business persistence or success audit left no partial report or assessment. PASS. |
| API-12 | `test_research_journey.py` and native S1 extension. Original, revised, dissenting and disputed note IDs remained reconstructable. PASS. |
| API-13 | `test_disclosure.py` and the critical journey. Internal draft succeeded, assessment returned 201 denied, and case version and timestamp stayed unchanged. PASS. |
| OPS-04 | Disclosure tests and the journey. Revoked report and assessment rejected, and no outbound route or artifacts. PASS. |
| OPS-25 | Recovery test. Success audit failure rolled back Output writes. Failed rejection audit preserved a sanitized correlated denial. PASS. |

The critical journey used guarded offline fixture registration/import and exact replay, real session authentication, browse, eligibility, exact and ambiguous identity, scoped comparison, note revision and independent dissent, dispute, report, denied assessment, revoked/restored rights, correction staleness, terminal archive and real rollback. The extended native HTTP checkpoint preserved exact report ID, digest, references and separate decision through a dedicated PostgreSQL restart and withheld the retained draft after revocation.

## Verification and provenance

| Check | Evidence |
|---|---|
| Full suites | In `backend`, `\.venv\Scripts\python.exe -B -m pytest -q -s --tb=short -p no:cacheprovider`. Baseline 356 passed, 0 failed/skipped, exit 0. Final 402 passed, zero failed and zero skipped in 510.41 seconds, exit 0. The existing TestClient emitted one deprecation warning. The inherited OPS-22 workload passed. |
| Focused suites | Initial bundle passed 72 checks and failed one assertion that expected 422 for malformed JSON. The inherited ingress rejected it with 400 before the new route. The corrected test distinguishes malformed ingress from valid nonempty JSON, which the route rejects with 422. All ten report tests passed on the targeted rerun, exit 0, including the corrected assertion and added case-version staleness checks. |
| OpenAPI | Canonical semantic validation and exact generated subset passed. 30 P0 operations and three disabled P1 operations. Canonical Git blob is `3ceb549a86a8ed477aee6ca96c2df7b94fa79cd8`. Seven historical migration blobs and historical documentation stayed unchanged. |
| Isolated rehearsal | Upgraded each revision through `0008_output` on an independently verified disposable target, preserving nonempty source, case, attachment, identity, audit, note, review-reference, dispute and dispute-reference markers. |
| Dependencies | `pip check` and locked `pip_audit --strict --no-deps --disable-pip` exited 0. No broken requirements or known advisories. |
| Database profiles and backup | `python -B -m app.cli.evidence_backup --revision 0007_disputes --candidate 3b01cf126ad1040484a3405c0f138918967837e8`, independent `Get-FileHash`, `pg_restore --list` and the guarded development migration exited 0. The restricted archive `wp10-pre-xs67n9yr/resistmap-dev.dump` contained 23 table-data entries and matched SHA-256 `958f0d9861d63fc46db8d6e6b216216f6b731bb02b5bdc06f9be7c1bc2c88f64`. All 22 predecessor development tables were empty before and after with identical counts and row digests. Both dedicated profiles reported `0008_output`, 24 tables and 190 columns, exact restricted grants and HTTP 200 readiness. Dedicated system identifier `7717734856410800736`, final PID `7312`. The original service stayed running with SCM PID `3592` and TCP port-5432 listener PID `6272`. Restore across a new disposable destination remains unexecuted. |
| Git | Branch `resistmap/wp-10`, accepted base `35954c13c1dfdd39e7a728955205638a81c21125`. Runtime `8b6509854ff8918be70f9ea93b88763cab2e9c8b`. Tested implementation `3b01cf126ad1040484a3405c0f138918967837e8`, tree `17c2b07bd389464b4f13a103d1dc1bddfb39fbf1`. This file is the only evidence addition after the final suite. |

Logs are under `%TEMP%` as `resistmap-wp10-baseline-35954c1.log`, `resistmap-wp10-rehearsal.log`, `resistmap-wp10-focused.log`, `resistmap-wp10-focused-retry.log`, `resistmap-wp10-final.log`, and `resistmap-wp10-development.log`. [Backend operator workflow](../../backend/README.md)

RG-02 is preserved. WP-11 dashboard verification remains required for RG-03, S2, and M3. Later scope retains disclosure, membership, detach, analytics, genuine ML, restore, and release verification obligations. Scientific approval, real data, genomic findings, surveillance and external transmission remain outside this local synthetic checkpoint.
