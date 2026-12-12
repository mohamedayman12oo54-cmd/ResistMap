# WP-14 verification — Restricted audit retrieval and Core API coverage

## Scope and provenance

Local synthetic API implementation for coordinator review. GitHub confirmed [PR 14](https://github.com/mohamedayman12oo54-cmd/ResistMap/pull/14) merged. Fetched origin/main was `f0095b9cb4a66f9bf7a21c6ca40e3db9ef1bb5b4` with accepted second parent `735551ec53eb1542378e4f6b7f544f50f25f0113` and an empty file diff against it. The clean checkout was branched as `resistmap/wp-14`.

- Runtime and migration — `47a691fff01875d448fd8470abf54cfc6db96d62`
- Tested implementation with tests and generator — `40c3aeedbccafb131963ca19bca51d64ac8ec25d`
- Only this document, backend/README.md and [p0_coverage.json](p0_coverage.json) are committed after the final run.

Requirements follow [WP-14](../resistmap/05_backend_implementation_plan/IP-03_Work_Packages/WP-14.md), IP-03 task register, IP-04 scenario and gate registers, BE-03 physical dictionary, BE-04 endpoint register, BE-05 operational policy, BE-06 OpenAPI 0.5.0 and predecessor evidence. Implementation paths below are relative to backend.

## Tasks

| Subtask | Result and evidence |
| --- | --- |
| T-14.01.1 | PASS. Technical admin 200, researcher 403 before projection SQL, unauthenticated 401. Explicit fields and masked references in tests/integration/test_audit.py. |
| T-14.01.2 | PASS. Exact DTOs, three outcomes, nullable fields, original timestamps, repeated tied pages and limit-plus-one behavior. Canonical and generated contract comparison in tests/contract/test_baseline.py. |
| T-14.01.3 | PASS. Read-only transaction, unchanged stored events, no recursive audit. Existing transaction and rejection handling preserved. |
| T-14.02.1 | PASS for permitted functional verification. Role, correlation, audit insert failure, business regression and journey. Specialized normative portions remain separate. |
| T-14.02.2 | PASS. Generated API and live schema reconciled by tools/p0_coverage.py and tests/integration/test_evidence_schema.py. |
| T-14.02.3 | Local evidence prepared. Independent M4 and RG-04 acceptance pending coordinator review. |

## Architecture and presentation

GET /api/v1/audit-events, operation ID audit, has no request body or additional filters. Operations router.py uses CurrentPrincipal, strict limit and offset transport, validate_query, in-snapshot session revalidation and require_role(admin). The shared read_snapshot helper moved unchanged from app/modules/evidence/queries.py into app/core/database.py and remains imported by Evidence. It establishes a REPEATABLE READ, READ ONLY transaction. app/core/logging.py registers the route template.

In app/modules/operations, queries.py binds the page arguments and service.py explicitly constructs the DTOs in schemas.py. models.py documents the existing append behavior. A technical administrator receives the original event UUID, nullable actor UUID, action, resource_type, always-null resource_id, outcome, nullable request_id and created_at. Actor UUIDs are opaque technical attribution. No profile lookup is performed. Only UUID-shaped request correlation strings are shown. The conservative resource policy withholds every resource ID, even for accounts or sessions. Administrative access alone carries no scientific or case authority. Metadata and raw resource IDs never enter the result projection.

Registered action/type pairs from Operations plus offline Evidence import and correction are selected before paging. Unknown pairs are omitted. Future vocabulary additions require explicit review and a migration to extend this function. Each response has items, limit (default 50, 1–100), offset (default 0, 0–1000000) and has_more. Order is created_at DESC, id DESC, compatible with backward traversal of ix_audit_time_id. The database returns at most limit plus one, with no total count. New rows can shift offsets between snapshots.

The test uses 107 tied synthetic rows including one unregistered pair. An independent ordered backup-role read and Python selection produce expected slices. Tests compare sizes 1, 50 and 100, final and empty pages, timestamps, IDs, nulls, all three outcomes and exact field sets. Stored rows including metadata compare equal across reads. The extended test_research_journey.py correlates member addition, detachment, revocation, disclosure assessment and archival using original request IDs. The assessment's business result remains denied even though recording the decision succeeded.

## Database integration

Foundation grants runtime INSERT on audit_events. No suitable scoped read existed. alembic/versions/0010_audit_read.py adds only public.rm_audit_page(integer,integer), a stable, fixed-search-path, owner-executed SQL function over the qualified existing table. PUBLIC execution is revoked and only the corresponding profile runtime is granted execution. The application checks the technical role. No new table privileges, views, domain objects, update or delete operations. Historical migrations 0001–0009 unchanged. app/cli/evidence_backup.py recognizes the 0009 predecessor. Readiness expects 0010_audit_read.

The controller started the initially stopped PostgreSQL 18.4 cluster at 127.0.0.1:5434, system identifier 7717734856410800736. No action targeted 5432. Both profiles initially reported 0009_case_actions, 24 domain tables and 190 columns excluding alembic_version. Read-only verified migration connections counted rows per domain table and compared an ordered checksum of all audit rows (MD5 of comma-joined row JSON ordered by id, used only for equality). All nine existing test audit events matched before and after migration and regression, checksum `996df9900b90a35e37b10be75d8df4b6`. The isolated upgrade rehearsal also retrieved the earlier case_attach marker through the new function.

After test migration and focused verification, the restricted development backup receipt matched the predecessor and tested candidate. The archive listing was verified and independent Get-FileHash SHA-256 matched `ee1fc2f1855bad44831e2e261f67473a8c25d74787ae938838d39062a54b5131`. This is not restoration evidence. Development migrated through the controller. Both profiles returned HTTP 200 at /api/v1/health/ready and retained 24 tables and 190 columns. Development domain rows remained zero. Test rows returned to nine. The controller restored the initial stopped state.

## Reproduction and actual results

From backend using the existing CPython 3.13.2 environment. See [operator instructions](../../backend/README.md#wp-14-restricted-audit-retrieval) for the complete receipt, archive and checksum checks required before development migration.

```powershell
$run = '.\.venv\Scripts\python.exe'
& $run -B -m app.cli.cluster start
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider
& $run -B -m app.cli.cluster migrate --profile test
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider tests/integration/test_audit.py tests/contract/test_baseline.py tests/integration/test_research_journey.py tests/integration/test_evidence_schema.py tests/integration/test_foundation.py tests/integration/test_orm_metadata.py tests/integration/test_membership.py tests/integration/test_detach.py tests/integration/test_output_recovery.py
& $run -I -B -m pip --isolated check
& $run -I -B -m openapi_spec_validator contracts/BE-06_OpenAPI_Baseline.json
& $run -B -m tools.p0_coverage
& $run -B -m app.cli.evidence_backup --revision 0009_case_actions --candidate 40c3aeedbccafb131963ca19bca51d64ac8ec25d
# Verify the receipt and archive before the development upgrade.
& $run -B -m app.cli.cluster migrate --profile dev
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider
& $run -B -m tools.p0_coverage --check
& $run -B -m app.cli.cluster stop
```

| Run | Passed | Failed | Skipped | Seconds | Exit |
| --- | ---: | ---: | ---: | ---: | ---: |
| Accepted base | 438 | 0 | 0 | 603.08 | 0 |
| Focused audit, contract, journey, migration, foundation, ORM, membership, detachment and Output recovery | 58 | 0 | 0 | 67.84 | 0 |
| Final complete | 441 | 0 | 0 | 619.73 | 0 |

Pytest reported the inherited Starlette TestClient deprecation warning. No dependency changes. Dependency consistency and standalone OpenAPI validation succeeded, exit 0. Administrative commands succeeded without separate timing. The first generator run exited 1 on Windows CRLF in the documentation checkout. Git reported LF for both canonical blobs. The corrected tool validates exact Git blob equality against the backend contract and separately checks the documentation checkout after CRLF normalization. Generation and --check then exited 0. Neither source file changed.

The full regression includes existing authentication, case creation/update, attachments, membership, reviews, disputes, report and disclosure recording, transaction rollback and error handling. No change to audit writer, session policy, report behavior or source access. The tests exercise real PostgreSQL and synthetic application fixtures. Inherited tests do not confer specialized assessment sign-off.

## Core reconciliation

[Machine-readable coverage](p0_coverage.json) records each operation ID, method, canonical full path, module, gate, implementation, contract status and evidence. The generator compares the generated FastAPI document, canonical contract and BE-04 register. Canonical version 0.5.0, SHA-256 `5a589c81d7ccb9d8dcdcb4b74763d3cb4b53e939326c4ace8958e09c6aad49ad`. Contract checks include access metadata, parameters, required fields, nullable references, headers, request and response bodies. All 39 P0 match. No missing, unexpected or duplicate IDs.

| Module | Implemented P0 |
| --- | ---: |
| Access | 3 |
| Analytics | 3 |
| Evidence | 7 |
| Identity | 2 |
| Operations | 4 |
| Output | 4 |
| Research | 11 |
| Review | 5 |

The three conditional P1 declarations (models, predictions, infer) remain disabled. The physical inventory compares live base-table and column names with BE-03 P0. The cumulative schema regression additionally compares types, nullability and exact collation. No optional ML tables were added.

## Acceptance mapping

Status applies to WP-14 evidence only. The specialized procedures listed in IP-04 are reserved for authorized review.

| ID | Ordinary evidence and observed result | Status and outstanding scope |
| --- | --- | --- |
| DB-19 | test_audit.py confirms only eight response fields, no metadata or resource values. | PARTIAL. Separate specialized log and payload verification outstanding. |
| API-21 | test_audit.py and test_research_journey.py check correlated errors and event request IDs. | PARTIAL. Specialized error-path assessment outstanding. |
| OPS-15 | BE-05 policy review and response-format checks in test_audit.py. | PARTIAL. No independent credential, raw-data or newline canary exercise performed. |
| OPS-25 | test_foundation.py, test_membership.py and test_output_recovery.py reran atomic rollback, unavailable connection and denial fallback checks. | PASS for ordinary regression. No new stopped-server denial exercise. Consolidate at WP-15. |
| OPS-26 | test_evidence_schema.py and test_foundation.py reran historical grant and forward-chain checks. Only scoped function execution added. | PARTIAL. Independent database privilege assessment outstanding. |

## Deferred Tasks & Outstanding Obligations

| Origin and ID | Implementation and reason | Outstanding verification, dependencies and impact |
| --- | --- | --- |
| D-001 WP-10 T-10.02 F-WP10-001 | OPEN_DEFERRED_TO_WP15. Conditional synthetic integration. Report authorization and cardinality correction deferred by [coordinator](https://github.com/mohamedayman12oo54-cmd/ResistMap/pull/11#issuecomment-7633146600). | WP-15 correction and independent DB-14, API-10, OPS-04 verification required for RG-05/M5. [WP-10](WP-10-verification.md), app/modules/output. |
| D-002 WP-11 T-11.02.3 | Functional work complete. Formal S2/M3 and specialized acceptance outside this assignment. | Coordinator and authorized verifier to evaluate [WP-11](WP-11-verification.md) and predecessor exception. RG-03 not fully cleared. |
| D-003 WP-12 T-12.03.1–3 | Local functional implementation and ordinary review accepted. Specialized assessment outside this assignment. | Authorized review of [WP-12](WP-12-verification.md) and Research workflows remains for RG-04/RG-05. |
| D-004 WP-13 T-13.03 | Local functional implementation and ordinary review accepted. Specialized and consolidated verification remains separate. | Authorized review and consolidation of [WP-13](WP-13-verification.md), Evidence and Analytics for RG-04/RG-05. |
| WP-14 T-14.01, T-14.02 | Ordinary implementation and evidence delivered. Independent review and specialized procedures excluded from the implementation assignment. | Coordinator reviews this document, migration, Operations and coverage with WP-12 and WP-13. Authorized verification of partial rows above and consolidation of OPS-25 remain. M4/RG-04 pending. |
| WP-15 full restore and reproducibility | Assigned by plan to final verification. Only backup listing, receipt and checksum verified here. | Restore a complete backup and verify reproducible operation under the approved final process. See [operator instructions](../../backend/README.md) and IP-04 gate register. All 66 mandatory scenarios and remaining obligations affect RG-05/M5. |

No independent specialized or Daybreak assessment was conducted. No release, deployment, real data, genomic findings, genuine ML, external disclosure, frontend integration or scientific approval is claimed. WP-15 has not started.
