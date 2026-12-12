# WP-15 Track B closure plan

**Full Core NO-GO.** The owner merged [PR #17](https://github.com/mohamedayman12oo54-cmd/ResistMap/pull/17) at `de864c4504e74826e9cb0b1ec8bb36a9faef9070`. [The coordinator's acceptance](../WP-15-A1-acceptance.md) closes A1 and integration review. The final decision remains open. B0 records the work required for a decision. It authorizes no later work.

## Recommended next assignment

**B1-01, ordinary evidence reconciliation.** After coordinator authorization, one backend QA reviewer should compare the existing dashboard and search records, the synthetic fixture scope and the original workload evidence for DB-18, API-07, API-14 and OPS-22. Return one four-row crosswalk showing the tested revision, observed assertion, reference and remaining gap. Stop there. Pass that record to the independent reviewers for B2-04 through B2-07. Do not rerun recovery, change application behavior or issue an acceptance verdict under this assignment.

## Reading the registers

[Work items](track_b_work_items.csv) assign ownership and specify inputs, dependencies, outputs, approvals and completion criteria. [Traceability](track_b_traceability.json) maps each [IP-04 scenario](../../resistmap/05_backend_implementation_plan/IP-04_Acceptance_Execution_Matrix.csv) to its original tasks, [merged evidence](../acceptance_status.csv) and decision. Paths to evidence files are relative to docs/evidence unless prefixed with backend. Semicolons separate identifiers. Dependencies name prior work items. Authorization and external prerequisites also appear in the approval and traceability fields. A dependency being complete does not grant authority.

Count only primary rows when measuring scenario coverage. Each of the 27 mandatory gaps and seven conditional records has one primary assignment. Support and decision rows may reference the same IDs. The 39 PASS records retain their original evidence for B5 review. D-012 covers all 73 at decision time. D-006 links on OPS-22 and OPS-27 refer to accepted evidence only. A work item's execution state does not change the scenario status.

| Stream | Items | Responsibility and exit |
|---|---:|---|
| B0 | 1 | Release planner submits the reconciliation and acceptance record for review. |
| B1 | 3 | QA consolidates ordinary evidence and records the remaining mandatory transport gap. |
| B2 | 20 | Separately authorized independent reviewers issue scoped decisions. No specialist action is assigned to ordinary QA. |
| B3 | 7 | One prerequisite decision and six integrated synthetic boundary evidence records require separate authorization. |
| B4 | 7 | Actual consumer, study and future extension owners retain their independent gates. |
| B5 | 3 | Coordinator and owner record successive RG-03, RG-04 and RG-05 decisions. |

The 41 items subdivide [WP-15](../../resistmap/05_backend_implementation_plan/IP-03_Work_Packages/WP-15.md) for planning. The original tasks, execution dependencies, pass criteria and [gate register](../../resistmap/05_backend_implementation_plan/IP-04_Release_Gate_Register.csv) govern. The item graph describes evidence handoffs. It cannot waive normative prerequisites or authorize [WP-16](../../resistmap/05_backend_implementation_plan/IP-03_Work_Packages/WP-16.md).

## Thirteen obligation groups

| Group | Disposition and handoff |
|---|---|
| D-001 | T-10.02, [F-WP10-001](https://github.com/mohamedayman12oo54-cmd/ResistMap/pull/11#issuecomment-7633146600) remains OPEN_DEFERRED_TO_WP15. Independent finding disposition and affected acceptance required before RG-03. |
| D-002 | T-11.02.3 dashboard implementation accepted. Consolidate ordinary evidence and obtain independent assessment and formal S2/M3 acceptance. |
| D-003 | T-12.03.1–3 membership and detachment review remains with authorized reviewers. Preserve existing concurrency and rollback evidence. |
| D-004 | T-13.03 search and analytics require consolidated coverage and independent approval. |
| D-005 | T-14.01/02 audit portions remain outstanding. B1-03 consolidates ordinary OPS-25 evidence for B2-15. |
| D-006 | Recovery and reproducibility accepted in original scope. Retain [recovery](../recovery.md) and [timings](../performance.json). No repeat assignment. |
| D-007 | Shared boundary engineering and independent verification blocked pending B3-00 authority and prerequisites. |
| D-008 | Locked installation remains supported. A current authorized advisory and repository assurance decision is missing. |
| D-009 | Mandatory transport evidence remains partial. Two independent consumer scenarios need a real frontend. |
| D-010 | Research studies and independent scientific decisions remain outside technical acceptance. |
| D-011 | Cross-module rights, correction authority and configuration reviews remain pending. |
| D-012 | Integration review accepted. B5 retains the final coordinator and owner decision. |
| D-013 | Genuine ML extension disabled. No approval to begin WP-16. |

## Mandatory closure inventory

The following lists align in item order. The [register](../outstanding_obligations.json) retains overlapping obligations, including API-10 across D-001 to D-004. No additional finding is asserted.

| Primary assignments | Scenario IDs | Current status |
|---|---|---|
| B1-02 | OPS-11 | PARTIAL |
| B2-01–03 | DB-14, API-10, OPS-04 | PARTIAL |
| B2-04–07 | DB-18, API-07, API-14, OPS-22 | PARTIAL |
| B2-08–11 | API-03, API-04, API-05, OPS-09 | PARTIAL |
| B2-12–16 | DB-19, API-21, OPS-15, OPS-25, OPS-26 | PARTIAL |
| B2-17 | OPS-27 | PARTIAL |
| B2-18–20 | DB-09, OPS-03, OPS-24 | PARTIAL |
| B3-01–06 | DB-16, API-16, API-17, API-18, OPS-19, OPS-20 | BLOCKED |

[Current ML evidence](../ml_boundary_results.md) covers an empty model page, disabled prediction responses, normal readiness, no optional tables, DTO checks and isolated single-child lifecycle probes. Integrated evidence still requires authorized shared orchestration, trusted synthetic component execution, a separately approved isolated SQL persistence fixture, application outcomes, lifecycle and concurrent-state evidence, and independent review. No genuine model is required to satisfy these six Core obligations. No optional migration belongs in delivered Core. References to T-16 in the original mappings do not defer the mandatory six to the extension.

## Conditional scope and gate decisions

* **RG-06** keeps API-22 and OPS-23 BLOCKED until an authorized consumer revision and real browser evidence exist. [The transport record](../consumer_reconciliation.md) distinguishes application JSON from potentially non-JSON ingress responses. OPS-11 stays mandatory and PARTIAL until its remaining envelope and handling assertions have evidence and independent acceptance. Frontend unavailability cannot waive it.
* **RG-08** keeps OPS-28 and OPS-29 NOT_RUN. Authorized matched studies, cost evidence, researcher comprehension and qualified acceptance remain necessary. Preserve [all twelve authority decisions](../../resistmap/05_backend_implementation_plan/IP-04_Authority_Gates_Unchanged.csv).
* **RG-07** keeps DB-17, API-19 and OPS-21 NOT_APPLICABLE_TO_DECLARED_PROFILE. A future extension requires accepted WP-15, separate authorization and independent provenance, rights, compatibility, runtime and scientific approvals. The existence of contributed files supplies none of those decisions.

At B5, retain 39 PASS, 21 PARTIAL and six BLOCKED among the 66 mandatory records until independently reviewed evidence supports a change. Preserve the seven conditional records separately. For any future implementation change, identify the exact candidate and affected evidence and repeat required verification before acceptance. A full Core GO needs all applicable mandatory assertions, original gate evidence and an explicit decision. A negative disposition may be recorded at any time. Conditional labels require their own approvals. Any narrower demonstration requires owner approval and reevaluation of its gates. The API-only synthetic profile confers no clinical, institutional, public or scientific authorization.
