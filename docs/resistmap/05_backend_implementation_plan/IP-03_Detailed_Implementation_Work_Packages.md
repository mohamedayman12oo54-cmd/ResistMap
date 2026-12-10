# IP-03 — Detailed Implementation Work Packages
**Date:** 2026-12-09 | **Status:** Accepted IP-DEC-003 A; IP-DEC-004 amendments applied in IP-05 | **Execution:** NOT AUTHORIZED

## Authority and baseline
IP-DEC-002 A explicitly accepted on 2026-12-09. Preserve architecture SHA-256 `c33feccb74e7075072c3fbd0977bd50a55b2868e71ba9cc296fd169cd885e441`, OpenAPI 0.5.0, 17 WP nodes and approved package dependencies. Planning only. No execution agents, installations, repository edits, database migrations or model loads. Original 66 requirements/12 authority gates unchanged. Previous Dec 7 cutoff has elapsed; obtain revised cutoff and capacity in WP00. No estimated completion guarantee.

## Task contract
54 tasks, 163 ordered subtasks and 106 acceptance checklist entries. Each task has predecessor IDs, target files, exact scope, acceptance criteria and test evidence. File targets are proposed relative to the approved backend root, not existing paths. `<revision>` means actual Alembic revision chosen after inspecting current chain. Evidence docs may be held outside target repo before write authorization. Do not create every optional file if compatible existing file serves purpose. Do not edit outside authorized scope. The work package documents under `IP-03_Work_Packages/` are the human-readable instructions; CSV and JSON provide machine-readable allocations. All statuses are NOT_STARTED/BLOCKED_GATED. WP00 is read-only only after permission. IP-DEC-003 accepts the task plan, not execution permission.

## Package inventory
| WP | Tasks | Operations | Tables | Dependencies |
|---|---:|---:|---:|---|
| WP-00 Repository and execution preflight | 3 | 0 | 0 | external gates |
| WP-01 Runtime scaffold and migration foundation | 4 | 2 | 3 | WP-00 |
| WP-02 Access, authorization and capability guards | 4 | 4 | 0 | WP-01 |
| WP-03 Evidence foundation and offline import | 4 | 0 | 10 | WP-02 |
| WP-04 Permitted evidence explorer | 3 | 5 | 0 | WP-03 |
| WP-05 Research case and evidence attachments | 4 | 5 | 3 | WP-04 |
| WP-06 Genome and identity investigation | 3 | 3 | 2 | WP-05 |
| WP-07 Case lifecycle and eligibility | 2 | 2 | 0 | WP-05 |
| WP-08 Comparison and attributed reviews | 3 | 3 | 2 | WP-06;WP-07 |
| WP-09 Dispute trail | 2 | 2 | 2 | WP-08 |
| WP-10 Report drafts and disclosure assessment | 4 | 4 | 2 | WP-09 |
| WP-11 Authorized dashboard overview | 2 | 1 | 0 | WP-05 |
| WP-12 Case membership lifecycle and detach | 3 | 4 | 0 | WP-10;WP-11 |
| WP-13 Identifier search and remaining analytics | 3 | 3 | 0 | WP-10;WP-11 |
| WP-14 Restricted audit retrieval | 2 | 1 | 0 | WP-10;WP-11 |
| WP-15 Release verification and evidence pack | 4 | 0 | 0 | WP-12;WP-13;WP-14 |
| WP-16 Conditional genuine ML extension | 4 | 3 | 2 | WP-15 |

## Execution and acceptance
One lane by default; implementation/reviewer roles and exact agent orchestration are deferred until final plan acceptance. Package dependencies from IP02 retained. WP11 implementation may start after WP05, but final S2 verification joins WP10; task dependency is a gate refinement. Formal M0 readiness, M1 foundation, M2 S1, M3 S2, M4 S3, M5 verified release. S4 is separate. At every WP record actual elapsed effort, readiness, remaining tasks, diff and evidence; feature freeze no later than start of final protected 25% verification window, earlier if verification needs more time. Full P0 target retained; if capacity insufficient, seek explicit reduced scope with actual coverage and applicable gates. No release if critical security/integrity failure. No partial scope approved here.

## Shared task rules
- Use normative BE06 annex + BE03 dictionary + BE06 OpenAPI and BE05 defaults; historical 0.4.0 is not the wire contract. Never silently rewrite contract/schema or authority decisions. Stop affected work on conflict.
- Every mutation respects current resource/source rights, lock order, audit/transaction boundaries; never use administrator status as source authority. Source identifiers opaque, preserve duplicates and missingness; no unsupported scientific claims.
- Only approved synthetic fixtures; no real dataset, real ML, external disclosure, genomic/surveillance or public deployment. Core does not query optional tables. Test doubles only under tests. P1 disabled guards in WP02 do not count as P1 complete.
- Evidence per task: exact commit, file diff, commands and exit codes, test IDs and actual assertions, pass/fail/not-run/blocked, artifacts and review outcome. Do not expose secret values or raw source payload. Acceptance is explicit, not inferred from agent statement. All 73 inherited scenario IDs mapped, not executed; classification in CSV is planning, not a change to source priorities. WP15 consolidates them; IP04 applicability, test execution order and release labels are accepted by IP-DEC-004. Governance studies remain unexecuted; consumer-dependent tests need actual frontend.

## Open treatment before execution/release
See IP-03_Planning_Findings.csv. Important: OPS-19/20 require failure-path evidence while genuine ML is excluded from core. IP-DEC-004 resolves the planning conflict: implement and verify actual reusable boundary in T-15.02, no fake pass; all six shared-boundary checks remain mandatory. Genuine runner remains WP16 after WP15, no circular dependency. Exact host/repo/versions/FE remain unknown. Current deadline not established. No full OpenAPI semantic validation or runtime tests performed by IP03.

## Decision accepted
IP-DEC-003 A accepted 2026-12-09. IP-DEC-004 approved the two planning deltas and IP-05 applies them to the final task records. No execution GO.
