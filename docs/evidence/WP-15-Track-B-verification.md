# WP-15 Track B · consolidated engineering disposition

**READY_FOR_COORDINATOR_REVIEW · Full Core NO-GO.** The coordinator accepted B0-01 and the owner merged [PR 18](https://github.com/mohamedayman12oo54-cmd/ResistMap/pull/18). Verified main `59ca90b3a5fbc83c8686a22140ff30ffa8ee61b1` and accepted head `8c495d87dfc385702f221820a9217cbbb5ff73e8` share tree `89f5b060b1b6ecdd8abf6c8dad2c8d7f49171767`. A1 remains accepted and closed. D-006 is accepted within original engineering scope. D-012 integration review is accepted, with final decision outstanding.

[B3 follow-up](track_b/B3-engineering-verification.md) updates the execution summaries and D-007 below. The prior results remain historical.

## Evidence basis and new checks

Git comparison from `d713105d0f222a062d8aa818293e8389b12ca9e0` to the B0 merge found no backend differences. The original 446 A1 tests passed with zero failures or skips. This cycle compared the published suites and inspected the source assertions. It reused the producer comparison, inventory of 39 P0 and three disabled P1 operations, 24 Core tables and 190 columns, ten migrations to 0010_audit_read, recovery, offline installation and performance. Their code, lock, fixtures and runtime did not change. No full suite, workload, installation or restoration was repeated.

The new [B1-02 observation](track_b/B1-02-transport-evidence.md) confirmed JSON media and envelope fields on five application rejections. No SQL statement or new cookie was observed. Subsequent live returned 200. This addresses a specific gap in the existing header assertions without creating a proxy or consumer. Specialist work, external studies, integrated boundary execution and genuine model activation remain unexecuted. No new implementation defect was established.

CSV and JSON checks covered unique IDs, dependencies and cycles, canonical scope and task mappings, current versus historical counts, source and deliverable links and SHA-256 values. The [B0 register](track_b/track_b_work_items.csv), [traceability](track_b/track_b_traceability.json), [original acceptance ledger](acceptance_status.csv) and [A1 results](WP-15-A1-test_results.xml) retain their original attribution. Current execution is recorded separately.

## All 41 work items

| Execution disposition | Count | Items |
| --- | --- | --- |
| ACCEPTED_AND_CLOSED | 1 | B0-01 |
| EVIDENCE_CONSOLIDATED | 2 | B1-01, B1-03 |
| PARTIAL_EXTERNAL_DEPENDENCY | 1 | B1-02 |
| AWAITING_INDEPENDENT_REVIEW | 20 | B2-01, B2-02, B2-03, B2-04, B2-05, B2-06, B2-07, B2-08, B2-09, B2-10, B2-11, B2-12, B2-13, B2-14, B2-15, B2-16, B2-17, B2-18, B2-19, B2-20 |
| BLOCKED | 9 | B3-00, B3-01, B3-02, B3-03, B3-04, B3-05, B3-06, B4-01, B4-02 |
| NOT_RUN | 2 | B4-03, B4-04 |
| NOT_APPLICABLE_TO_DECLARED_PROFILE | 3 | B4-05, B4-06, B4-07 |
| AWAITING_OWNER_DECISION | 3 | B5-01, B5-02, B5-03 |

B1-01 and B1-03 complete ordinary evidence support. B1-02 requires external input. Every B2 handoff is ready, with assessment pending. B3-00 and all integrated rows remain blocked. B4 records dependencies only. The three B5 recommendations require independent decisions.

## Thirteen obligation groups

| Group | Completed this cycle | Remaining disposition |
| --- | --- | --- |
| D-001 | B2-01 to 03 linked to the existing finding | F-WP10-001 stays open until independently accepted |
| D-002 | B1-01 totals and paging consolidated | Formal S2/M3 decision |
| D-003 | B1-03 rollback evidence consolidated | RG-04 predecessor acceptance |
| D-004 | B1-01 search and analytics consolidated | Accept or return combined scope |
| D-005 | B1-03 supplied to B2-15 | RG-04 and RG-05 acceptance |
| D-006 | Original acceptance retained | ACCEPTED_ORIGINAL_ENGINEERING_SCOPE |
| D-007 | Ordinary B3 components verified | Six mandatory scenarios remain blocked |
| D-008 | Lock evidence distinguished from assurance | Review results before RG-05 |
| D-009 | B1-02 measured application headers and B4 checked availability | OPS-11 mandatory, RG-06 conditional |
| D-010 | Study availability checked | Retain authority gates and RG-08 |
| D-011 | B2-18 to 20 prepared | RG-05 outstanding |
| D-012 | B5 dispositions prepared | Integration accepted, final decision outstanding |
| D-013 | B4 metadata inventoried only | RG-07 disabled outside profile |

Twelve groups retain work or conditional decisions. [The remaining requirements](track_b/remaining_obligations.md) distinguish engineering, independent assessment, external inputs and authority. F-WP10-001 remains open. RG-03 and RG-04 remain on hold. RG-05 remains uncleared.

## Unchanged scenario inventory

| Applicability | Status | Count | Canonical IDs |
| --- | --- | --- | --- |
| ACTUAL_FRONTEND | BLOCKED | 2 | API-22, OPS-23 |
| CORE | PARTIAL | 21 | DB-09, DB-14, DB-18, DB-19, API-03, API-04, API-05, API-07, API-10, API-14, API-21, OPS-03, OPS-04, OPS-09, OPS-11, OPS-15, OPS-22, OPS-24, OPS-25, OPS-26, OPS-27 |
| CORE | PASS | 39 | DB-01, DB-02, DB-03, DB-04, DB-05, DB-06, DB-07, DB-08, DB-10, DB-11, DB-12, DB-13, DB-15, DB-20, API-01, API-02, API-06, API-08, API-09, API-11, API-12, API-13, API-15, API-20, API-23, API-24, OPS-01, OPS-02, OPS-05, OPS-06, OPS-07, OPS-08, OPS-10, OPS-12, OPS-13, OPS-14, OPS-16, OPS-17, OPS-18 |
| CORE_ML_BOUNDARY | BLOCKED | 6 | DB-16, API-16, API-17, API-18, OPS-19, OPS-20 |
| GENUINE_ML | NOT_APPLICABLE_TO_DECLARED_PROFILE | 3 | DB-17, API-19, OPS-21 |
| GOVERNANCE | NOT_RUN | 2 | OPS-28, OPS-29 |

Mandatory Core retains 39 PASS, 21 PARTIAL and six BLOCKED of 66. OPS-11 remains mandatory. Seven conditional records comprise two blocked, two not run and three outside the profile. Across 73 records there are no new promotions. No integrated, scientific, clinical, institutional or production approval is implied.

## Evidence index

SHA-256 of Git content with LF line endings. The JSON summary hashes its ten companion files. This index also covers the summary.

| Deliverable | SHA-256 |
| --- | --- |
| [B1-01-search-dashboard-evidence.md](track_b/B1-01-search-dashboard-evidence.md) | `db178572cde4217cc7bf12d0f56664564294fc4cebe5dac748cd904ec3b4e201` |
| [B1-02-transport-evidence.md](track_b/B1-02-transport-evidence.md) | `115fcd097baf42fd941ff22ed09260f79befb9f8bfb8c603f5909a5b6e00e0c2` |
| [B1-03-failure-evidence.md](track_b/B1-03-failure-evidence.md) | `1a7a13200d3dd7673183302ca100ddb0889c8ccc01aa029afe1d813ab98bfc2a` |
| [B2-independent-review-handoff.md](track_b/B2-independent-review-handoff.md) | `aeeaab828604fa35c749e35765820dc7a005e71ec822bad67004b8e1032dddc5` |
| [B3-ml-boundary-readiness.md](track_b/B3-ml-boundary-readiness.md) | `3f79e1127698a2651bef2a40da59a0c29bf23177f6c13b0825e6dd05c565bda7` |
| [B4-external-dependencies.md](track_b/B4-external-dependencies.md) | `fcd9dba32e4c483efe829472580e383aa7efa8974deaa8d4d0060a1e1a8569c2` |
| [B5-release-disposition.md](track_b/B5-release-disposition.md) | `6806b605b792736382b0d95cf5de953ac2afc66f5411f8865c983d19d7c2b7b3` |
| [track_b_execution_status.csv](track_b/track_b_execution_status.csv) | `3b7f7d96dfb0db5d012692cacb7315baa5240b6e4cd89383d1d3bdc04ab13879` |
| [track_b_execution_summary.json](track_b/track_b_execution_summary.json) | `4bc6c3c9a9d79822f50df2071b0d1c254469c7fd9537061efd572c43628b4e3f` |
| [remaining_obligations.md](track_b/remaining_obligations.md) | `b137981c7e1e4296760208f7b938e3125d0a07ffb635711d3d87e9f4e290782b` |
| [B3-engineering-verification.md](track_b/B3-engineering-verification.md) | `664797c6c831e1675ed463d7a0068c897f1dc725d637c85eda2a7bdece4ca161` |
