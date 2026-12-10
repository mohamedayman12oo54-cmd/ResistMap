# ResistMap — SD-04 Architectural Alternatives & Logical Building Blocks

**Document ID:** RM-SD-04-001  
**Version:** 1.0 | **Date:** 2026-11-09 (Africa/Cairo)  
**Stage:** SD-04 of 09 — complete for documentary review; **NOT implementation-ready**  
**Authority:** Product Owner accepted SD-03 and separately instructed SD-04. This authorizes bounded architectural analysis only.  
**Architecture decision:** **No product option selected.** O0, I1 and M1 retain their original BA selection and authorization statuses.  
**Stage scope:** Logical responsibility boundaries, three conditional option structures, design trade-offs, source/driver traceability, candidate decision records, and an SD-05 handoff. No implementation, external data ingestion, lab rule-setting or source change.

> **Primary conclusion:** Preserve the strong **O0/no-build path**; allow **I1 only if O0 demonstrates a specific residual gap**; if **M1 is independently selected**, initially evaluate **one lightweight logical application with cohesive internal modules**. This is a conditional engineering hypothesis, **not** a decision to build M1, use any specific stack, database, cloud environment, or even develop an application.

## 1. Scope, evidence precedence and decision posture

The original October 2026 proposal describes genomic resistance prediction and a surveillance/early-warning vision. The controlled Discovery and BA releases revised the active evaluation posture: **O0** existing tools/SOP/reproducible notebook is a legitimate comparator that may win; **I1** is a narrow improvement candidate; **M1** is a provisional evidence-first research workbench not selected for implementation; **M2 prediction remains blocked** and **Track B deferred** [S01, S03, S04, S06, S14].

At source level, the BA documentation contains **66 draft, non-implementation-authorized requirements**, 32 unexecuted acceptance scenarios, 39 unapplied BA09 changes, 151 original issue ledger entries with their various original statuses, 22 separate proposed data issue candidates, 21 separate requirement delta candidates and 12 unresolved authority gates. No validation study, rights clearance, full biological identity reconciliation or scientific AST interpretation policy was completed. The SD-01/SD-02/SD-03 stages are previously accepted *as documentary design analysis*, not as scientific/legal/implementation authorizations [S03, S05, S07, S10–S12].

**Source precedence:** controlled PD v1.2 + BA v1.0 source documents and original registers for business facts/authority; accepted SD-01/02/03 for downstream candidate interpretations; System Design Skill for method; proposal only for historical context. The `SD04_Source_Index.csv` gives exact archive-internal paths. Nothing herein edits PD/BA or changes a gate.

**Evidence vocabulary:** `SOURCE_DOCUMENTED` = explicitly in controlled PD/BA; `SOURCE_AUDIT_OBSERVED` = earlier file audit measurement, not repeated by SD-04; `CANDIDATE_ARCHITECTURE` = new analyst-proposed responsibility; `UNRESOLVED` = missing source/authority/evidence; `BLOCKED` = not authorized; `NOT_EXECUTED` = no validation performed. All diagram boxes are **candidate logical concerns**.

## 2. Decision drivers, invariants and what is *not* designed

The 13 source-aligned driver IDs `AD-01`–`AD-13` from SD-01 are retained and mapped to candidate logical responsibilities, without reprioritizing them. See `SD04_Drivers_to_Logical_Responsibilities_13.csv` and the **complete 66/66 requirement mapping** in `SD04_Requirements_to_Logical_Responsibilities_66.csv`. Those mappings do not amend source wording or change draft status.

**Conditions a safe alternative must preserve, subject to specialized validation:**

1. Non-clinical research purpose and careful communication; no diagnosis, treatment, lab-result replacement, official AST certificate or real-time public-health alert (`AD-01`, `GATE-01`, `GATE-09`).
2. Original genome/AST identifiers as exact opaque source strings; source file/release context must remain distinct from verified biological identity. **1,370 collided metadata Genome ID groups** and **1,282 distinct unmatched AMR ID strings spanning 21,991 AMR rows** remain unreconciled in the prior file audit. No automatic zero trim/numeric cast/fuzzy join and no confident isolate counts (`AD-03`, `GATE-03`).
3. AST phenotype, MIC text, comparator/units/method/standard/year and test time must not be invented or overwritten. Compound examples such as `<=8/4` are **not safe scalar values**; missing or contradictory information permits non-conclusion (`AD-04`, `GATE-04`).
4. Original lab/provider retains source truth; research comments, candidate linkage, source correction and qualified interpretation are different categories (`AD-06`, `AD-07`, `AD-11`, `AD-13`).
5. No operational processing, hosting, distribution, user-role assignment or research report release without purpose-, source- and institution-specific authority (`AD-05`, `GATE-02`, `GATE-05`).
6. O0 competes fairly against I1/M1 on the **same eligible lawful cases**, expert interpretation and measures including correctness, appropriately withheld conclusions, reconstruction, effort and sustainability. O0/no-build may win (`AD-02`, `AD-09`, `AD-12`).

**Explicitly NOT created in SD-04:** a physical ERD or biological cardinalities; persisted canonical isolate ID; endpoint/API; broker or event protocol; BPMN/state machine; runtime retry/transaction semantics; security role policy; approved scientific rubric; predictive model/features/targets; surveillance/alerting service; approved report language, hosting, license use, numeric SLO, costing, design-build authorization or source AST corrections. Detailed runtime (SD-05), contracts (SD-06), security/deployment quality (SD-07), validation (SD-08) are separate.

## 3. O0 — qualified existing-tools/SOP/no-build candidate

![O0 logical view](SD04_O0_Logical_View.png)

**O0 is a full option, not a deliberately weak strawman**. It uses existing permitted tools and qualified manual practices, not a new ResistMap runtime. The diagram's arrows represent study tasks and evidence handoffs, **not software integration**. Reference responsibilities:

| ID | Cohesive responsibility | What remains outside the document/tool |
|---|---|---|
| `O0-01` | Written bounded-question and eligibility SOP with research-only intent | PI/research authority determines actual protocol; no invented user workflow |
| `O0-02` | Notebook/file evidence ledger: exact source references, versions, uncertainties | Lab/provider remains source of truth and correction owner |
| `O0-03` | Reproducible notebook / available specialist tools, with raw AST semantics and no false linkage | Qualified microbiologist decides comparability; no M2 model or silent normalized labels |
| `O0-04` | Human specialist review handoff, conflicts, questions and lab corrections recorded separately | Delegated signoff and original source correction authority |
| `O0-05` | Independent matched-case quality/effort/total-cost observation | Product Owner chooses option after lawful prespecified benchmark |

**Candidate exit outcome:** if O0 is sufficient in expert accuracy, non-conclusion, traceability, user comprehension and total burden, it can be selected **without software**. No new application is an entirely defensible result. A reliable file or notebook procedure is not by definition inferior to an integrated dashboard. `GATE-07/08` remain unexecuted.

## 4. I1 — minimum justified change, no scope creep

![I1 logical view](SD04_I1_Logical_View.png)

**Entry condition:** an observed, lawful, measurable O0 gap must be identified before defining I1. Until then, I1 is a placeholder design option **without a feature backlog**. The possible helper may be a *single template, checklist, notebook check or file handoff improvement*; these are alternatives, not chosen product features. I1 retains the O0 scientific, source, rights and human-governance boundaries.

| ID | Candidate responsibility | Boundary/stop condition |
|---|---|---|
| `I1-01` | Fix exactly one measured residual problem with the smallest tested helper | No new case engine, review platform, persistent user directory or source rehosting unless separately justified |
| `I1-02` | Confirm no worse source fidelity, permissions, scientific conclusions, reviewer burden or maintenance | Revert to O0/no-build if the intervention has no net demonstrable value |

**The I1 option is NOT a small M1 by default**. A narrow improvement has to remain narrow. No schema, service boundary or integration contract is implied until a real gap and real selected solution prove one necessary.

## 5. M1 — conditional lightweight logical application only

![M1 conditional logical view](SD04_M1_Logical_View.png)

**Design hypothesis (not selected):** If a correctly authorized, representative study confirms an evidence-first research workbench is materially better than a strong O0 and tested I1, evaluate a **single application boundary with six cohesive logical responsibilities**. Each concern can initially be an internal module or function. The diagram shows *semantic coordination*, **not runtime calls, transaction boundaries, network APIs, microservices, physical databases or approval flow**. The blocks are candidate and may be merged or dropped after real task data.

| ID | Candidate logical block | Responsibility, useful boundary | Does **not** own / unverified |
|---|---|---|---|
| `M1-L01` | Bounded Research Case | Case question, candidate evidence eligibility and scope context; coordinate research view | Does not authorize access, decide scientific eligibility or establish lifecycle policy |
| `M1-L02` | Source Evidence & Provenance | Refer to source release, original locator and opaque IDs; separate source, derived, corrected and annotated references | Does not mutate source lab/provider facts, assume allowed data copying or choose physical schema |
| `M1-L03` | Identity Investigation & Ambiguity | Represent candidate links, unmatched cases, collisions and unresolved biological relationships; stop confident joins | Does not confer biological isolate identity; no automatic zero-trim fix |
| `M1-L04` | Scientific Evidence Presentation | Faithful AST/MIC evidence presentation, missing/contradictory science, genomic finding only when actually available and authorized | No diagnosis, categorical remapping, genomics prediction, M2 service or surveillance |
| `M1-L05` | Reviewer Notes & Dispute Trail | Separate draft annotations, conflicts, non-conclusions and source-correction references | No delegated scientific verdict, source-lab edits or institutional signoff state without approval |
| `M1-L06` | Research Output & Disclosure Boundary | Assemble provisional bounded research summaries with provenance and limitations, subject to external rights/release approval | No automatic publication, clinical certificate, consent grant or public health alert |

**Cross-cutting, not separately deployable:** `X-01` purpose/rights/access constraint; `X-02` raw-vs-derived/lineage and version fidelity. These are evaluation criteria and logic constraints across any option, **not a security microservice and not a provenance blockchain**. `EVAL-01` is an **independent study method** outside a candidate M1 runtime, not an application module introduced to make the product seem complete.

**Cohesion:** these six blocks change for distinguishable reasons (case question, source record, identity, scientific display, human review, output sharing). **Coupling:** they all require coherent evidence and source references; avoiding artificial network separation keeps cross-cutting correctness reviewable. **State ownership:** actual source of AST/genome facts is external. Candidate internal research-case annotations may have different authorship/version histories, but no storage technology or authoritative lifecycle is selected. **Trust:** permissions and specialist authority are external; UI status cannot grant them. **Independent scale/failure:** no observed load or availability requirement presently warrants splitting deployables.

### 5.1 Minimal candidate responsibility collaboration (NOT sequence or contracts)

`Research question (M1-L01) → evidence references (L02) → candidate identity ambiguity (L03) → faithful evidence display (L04) → optional qualified notes (L05) → only conditionally approved output (L06)`. This is a *conceptual reading order*, not fixed activity flow. No case may be silently deemed valid merely for arriving at the next block. Data permission and evidence constraints cut across every step. SD-05 will challenge this view with exceptions and proper human-review cases.

### 5.2 Trace, boundaries and ownership questions

- `M1-L02` is an **internal candidate reference organizer**, not a new authoritative source. Source provider/AST lab are authoritative for original record and correction.
- `M1-L03` records the distinction between **identifier claim, candidate link and verified isolate**; cannot create a verified isolate from export text.
- `M1-L04` has **presentation responsibility, not scientific standard-setting**; qualified microbiologist/lab validates meaningful comparability and conflicting test observations.
- `M1-L05` can hold review notes only with authorized identity and institutional rules. Research note ≠ lab result ≠ institutional approval.
- `M1-L06` is a **proposed disclosure check**, not evidence that a report may be shared. Real rights holder/institution controls actual release.
- No module is assigned source data ownership, maintenance sponsorship, approved personal-data retention or performance budget because those are still unknown.

## 6. Architecture alternative assessment — no fake scores

The companion `SD04_Options_and_Tradeoffs.csv` compares all three options across **15 architectural concerns**, each tied to evidence required. Summary:

| Concern | O0 | I1 | M1 (conditional) |
|---|---|---|---|
| Additional deployables | None | Zero or one minimal helper | Initially **consider** one logical application; not adopted |
| Integration complexity | Existing permitted tools | Narrow change if proven | Potential source/reviewer/report boundaries; exact integrations not verified |
| Scientific integrity | Expert SOP + original evidence | Must preserve O0 rigor | Explicit evidence/identity/review separation helps only if correctly validated |
| Data copies / rights risk | Existing licensed path only | Possibly slightly expanded | Potentially highest new processing/sharing burden |
| Maintenance | SOP + notebook stewardship | Small extra artifact | Software release, support and governance burden; owner unconfirmed |
| Reversibility | High, no-build | Usually high if truly narrow | May be less reversible if it centralizes unapproved processes/data |
| User value | **Not yet tested** | **Not yet measured** | **Not yet demonstrated** |

**Do not translate these qualitative differences into ranking or a percentage score.** A modular monolith is a *provisional containment strategy* for an M1 build, **not evidence that software is necessary**. Reconsider physical service separation only after real demands show independently scaling workloads, distinct failure/identity or security isolation, independent deployment teams/cadence or incompatible operational dependencies. Do not infer these from four named team members or the future possibility of ML. O0/I1 may already be enough.

### 6.1 Rejected-by-default technical complexity (not a permanent ban)

| Proposed complexity | Why no present driver | Revisit only if... |
|---|---|---|
| Microservices / distributed persistence | No validated multi-team deployment, workload or independent failure isolation | Measured scaling, team autonomy, separate trust or deployment boundary makes distribution worth operational cost |
| Event broker / job orchestration | No established long-running automated workflow or throughput | Real asynchronous volume/retry/recovery requirements emerge |
| Event sourcing / CQRS | Provenance needs do not by themselves require an event-sourced whole platform | Audited lifecycle with proven replay/history complexity and tested cost-benefit |
| Rule engine | AST/MIC comparability policy not approved | Qualified domain changes/variability demand configurable rules and owner governance |
| ML serving / vector DB / AI agents | No M2 features in delivered CSVs; no semantic retrieval user requirement validated | Separate scope change + feature data + approved evaluation + valid workflow justify them |
| Complex IAM / multi-tenancy platform | No institutional organization/role or tenancy model approved | Real institution/rights architecture and justified threat model require it |

**Important nuance:** a simple internal data model, access checks and audit-friendly records *might later be needed* for an approved M1. SD-04 merely avoids choosing their implementation prematurely; it does not waive correctness, privacy, record management or permission duties.

## 7. Decision candidates (not accepted ADRs)

`SD04_Decision_Notes_PROPOSED.md` documents candidate decisions and reversal criteria rather than falsifying architecture selection:

- `ADN-04-01` **study O0 first / retain no-build** — appropriate immediate design-method commitment; option-selection pending GATE-08.
- `ADN-04-02` **prefer minimal I1 over unproven platform** — activated only after a measured residual issue.
- `ADN-04-03` **initially evaluate modular single-app M1** — strictly conditional; no deployable chosen.
- `ADN-04-04` **leave physical technology and data mechanisms unresolved** — decision deferral while GATE-02/03/04/05/08/11 remain open.

No accepted ADR is added to the implementation baseline. Product Owner's SD-04 approval, if given, approves *documentary analysis and progression*, not the unresolved architectural option.

## 8. Adversarial design review — negative cases

The fourteen candidate walkthrough cases in `SD04_Architecture_Review_Scenarios.csv` include: colliding ID; unmatched AMR record; compound MIC; missing testing standard; contradictory phenotypes; absent genomic features; unknown usage rights; unappointed reviewer; source correction; event-date confusion; misleading M1 speed advantage; unavailable provider; duplicate action; unapproved report recipient.

For every option the evaluation must allow correct **stop, ambiguity, non-comparability, and non-conclusion** without artificially rewarding a false definitive answer. These cases are **design review prompts**, not newly executed acceptance tests. The original **32 BA acceptance scenarios and 15 data revalidation tests** remain unexecuted. No signed threshold is asserted.

## 9. Authority holds — no changes to original gates

The attachment `SD04_Authority_Gates_12_Unchanged.csv` reproduces the original **12 gate rows exactly for core fields**, appending only analyst notes. Original status/implementation permissions remain unchanged: `GATE-01 NOT_SIGNED`, `02 NOT_CONFIRMED`, `03 NOT_EXECUTED`, `04 NOT_APPROVED`, `05 NOT_CONFIRMED`, `06 NOT_SET`, `07 NOT_EXECUTED`, `08 NOT_EXECUTED`, `09 EXCLUDED_PENDING_APPROVAL`, `10 NOT_CONFIRMED`, `11 NOT_CONFIRMED`, `12 PENDING_39_PROPOSALS`. Separate formal Final BA Cross-Stage Audit remains unexecuted; SD-04 does not waive it.

**Critical stop points:** do not operationally import/host/export before rights clearance; do not declare verified cohort before source-ID reconciliation; do not declare AST scientific interpretations before qualified protocol; do not issue signed institutional report or role permissions; do not choose O0/I1/M1 before the fair study. Engineering authors may record provisional diagrams and review questions but not close these authorities.

## 10. QA and stage exit

| Roadmap gate | SD-04 result | Limitation |
|---|---|---|
| Compare O0, I1, M1 as genuine alternatives | **PASS — documentary** | No option selected or evaluated with real cases |
| Simplest feasible candidate logical structures shown | **PASS — conditional** | O0 no-build, I1 narrow, M1 six logical blocks; no deployment chosen |
| All named blocks have driver/source and owner boundary | **PASS — documentary** | 16 entries including cross-cutting and study method; all candidate |
| Requirement mapping complete, original status untouched | **PASS — structural** | 66/66 draft source IDs with candidate links, not 66 approved implementations |
| Driver trace and authority hold preservation | **PASS — structural** | 13/13 AD and 12/12 gates; unchanged source statuses |
| Negative cases and failure review are acknowledged | **PASS — preparatory** | 14 design scenarios; none executed, SD-05 next |
| Source/legal/scientific/actual user gates closed | **NOT MET** | External qualified authority/action still needed |
| Ready to implement M1 / choose stack or ERD | **NOT AUTHORIZED** | Gate-02/03/04/05/07/08/12 and others remain unresolved |

**Completion status:** SD-04 is **DOCUMENTARY-COMPLETE** for review, and **NOT IMPLEMENTATION-READY**. Structural QA verifies counts and link integrity only; it does **not** prove scientific correctness, actual consent, valid integrations, performance, or value.

## 11. SD-05 bounded handoff (after explicit next-stage approval)

SD-05 must **challenge** this logical view with real and adversarial candidate runtime scenarios, not treat the illustrated left-to-right reading order as an approved process. Suggested candidate walkthroughs:

1. Research case scope and source access **denied** due to insufficient rights (affects O0/I1/M1).
2. Source selection with mismatched/duplicated opaque `Genome ID` and unresolved biological cardinality.
3. AST raw observation + compound/missing MIC/method/standard, leading to **non-conclusion**.
4. Genomic findings *when separately available and authorized* vs measured AST, never a prediction.
5. Scientific reviewer annotation vs approved interpretation vs source lab correction; dispute without presumed arbitration.
6. Source release amendment and correct visibility of original vs revised record.
7. Attempt to export a research summary without delegated/rights permission, resulting in **no disclosure**.
8. Option evaluation case with unequal or invalid identity/AST cases — reject unfair comparison and allow O0/no-build.

**Do not pre-select a state machine, workflow engine, message queue, request/response API or error code in SD-05.** First establish scenario semantics, original source authority, business roles and meaningful state ownership. SD-06 will later examine contracts; SD-07 security; SD-08 evidence-backed validation.

## 12. Artifact guide and source lineage

- This document: `SD-04_Logical_Architecture.md`.
- Diagrams: `SD04_O0_Logical_View.{dot,svg,png}`, `SD04_I1_Logical_View.{dot,svg,png}`, `SD04_M1_Logical_View.{dot,svg,png}`. All intentionally labelled candidate.
- `SD04_Logical_Responsibility_Catalogue.csv` — 16 candidate logical blocks/concerns, not deployable service inventory.
- `SD04_Options_and_Tradeoffs.csv` — 15 qualitative comparison rows, no rankings.
- `SD04_Drivers_to_Logical_Responsibilities_13.csv` — source-aligned 13-driver coverage.
- `SD04_Requirements_to_Logical_Responsibilities_66.csv` — all original 66 requirements with IDs, scopes, statuses and approval fields preserved, plus candidate mapping.
- `SD04_Authority_Gates_12_Unchanged.csv` — source 12-gate statuses plus analyst impact notes.
- `SD04_Architecture_Review_Scenarios.csv` — 14 unexecuted reasoning cases for SD-05/08.
- `SD04_Decision_Notes_PROPOSED.md` — non-committal ADR-style notes.
- `SD04_Source_Index.csv`, `README.md`, `PACKAGE_QA.json`, `SHA256_MANIFEST.csv` — controlled package and integrity checks.

**End of SD-04. Await explicit Product Owner approval before SD-05.**
