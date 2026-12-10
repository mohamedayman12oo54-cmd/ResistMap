# ResistMap — SD-08 Architecture Validation & Readiness Assessment

**ID:** RM-SD-08-001  
**Version:** 1.0 | **Date:** 2026-11-09 (Africa/Cairo)  
**Stage:** SD-08 of 09; fully documented for Product Owner review, not authorized to proceed to SD-09 until owner acceptance  
**Review mode:** Evidence-based **documentary** architecture evaluation; **no** software execution, lab verification, user study or institutional signoff  
**Status:** `COMPLETE_FOR_DOCUMENTARY_REVIEW` / `IMPLEMENTATION_NOT_READY`

> **Finding:** The reviewed SD-01..07 candidate architecture is internally consistent at its **documentary boundary** on the most consequential identity, AST/MIC, provenance, rights, review, option, error and nonclinical safeguards. However, this consistency neither validates real biology nor licenses real processing, and the design is **not ready for implementation**. An explicit quality-trace gap exists for `AD-10` (researcher workflow/comprehension). O0/no-build is still a valid winning outcome.

## 1. Review decision and meaning of "validated"

SD-08 asks whether the **architecture proposals** from SD-01..07 (a) preserve controlled BA/Discovery meaning, (b) remain coherent across views, (c) expose dangerous failure modes and authority boundaries, and (d) give the right next team a testable plan without disguising missing evidence. It is **not** an empirical demonstration that the system performs correctly.

The Product Owner authorized SD-08 after accepting SD-07. Those approvals authorize documentary progress, not implementation, product choice, scientific interpretation, lab correction or source rights. Historical BA's statement that System Design was not authorized described the **BA compilation date**, before the later explicit Product Owner authorizations in this conversation; preserve source history rather than silently rewriting it.

The two separate conclusions are:

1. **`DOCUMENTARY_STAGE_COMPLETE_FOR_REVIEW`** — defensible architecture design hypotheses, state distinctions, constraints, risks, review evidence gaps and handoff plan are captured; conditions for SD-09 are available.
2. **`NO_GO_FOR_IMPLEMENTATION / NO_PRODUCT_OPTION_SELECTED`** — all 66 BA requirements remain unapproved; 32 acceptance scenarios remain unexecuted; original authority holds, data/biology/rights and real-user option evidence remain unresolved. No signed executable SRS, technology, environment, model, ingestion, or deployment path exists.

SD-08 does **not** subsume the separate Formal Final BA Cross-Stage Audit. See original BA documentary limitations [SRC-BA-01, SRC-BA-13] and the source index.

## 2. Scope, sources and evidence discipline

**Primary controlling sources:** PD v1.2 compiled final docs and its critical data corrections; BA v1.0 final docs and canonical registers (especially original requirement status, original 12 gates and 32 acceptance scenarios). **Secondary design sources:** SD-01 (drivers), SD-02 (option boundaries), SD-03 (identity/provenance), SD-04 (option-specific logical responsibilities), SD-05 (runtime/status), SD-06 (contract semantics), SD-07 (threat, quality and operations). The System Design Skill supplies method, not factual claims. The October 2026 proposal describes historical vision but does not override current baselines.

`SD08_Source_Index.csv` records exact source paths and hashes. `SD08_Cross_Stage_Findings_20.csv` records each assessed claim with precise stage/doc locators. Source counters from the prior AI/Data audit are **inherited**, not recomputed from the original biological CSVs here.

**What was actually checked in SD-08:** read source documents; compared source/copy status fields and unique IDs for 66 requirements across SD-01/04/05/06/07, 12 authority gates across SD-02/04/05/06/07, and 32 acceptance scenarios across BA/SD-05/SD-07; checked 13 driver-to-quality-scenario links; reviewed 10 candidate semantic contracts, 16 candidate quality scenarios, three candidate option architectures, separate authority/failure classifications; created a scenario review and traceable worklist.

**What was not checked:** running any system, original live provider APIs, source CSV lab linkage, AST comparability, scientific identity, authorized reuse, security vulnerabilities, performance, adoption, acceptance tests, incident recovery, external provider behavior, or actual institutional permissions.

## 3. Source baseline and constraints — no silent status changes

| Control object | Source-controlled quantity/status | SD-08 interpretation |
|---|---|---|
| Requirements | **66** unique; implementation authorization `NO` | All remain unapproved, including candidate conditional statuses |
| Acceptance scenarios | **32** unique; all `NOT_EXECUTED` | Documentation trace only; no result passed |
| Authority gates | **12** with original individual statuses | All unchanged; no signature or owner authority inferred |
| BA09 changes | **39**, proposed-only/unapplied | No requirement text retroactively edited |
| Inherited issue ledger | **151**, diverse statuses | Not 151 newly discovered or all open issues |
| Data issue candidates | **22**, separate/unmerged | No automatic canonical issue merger |
| Data requirement deltas | **21**, separate/unapplied | No new approved requirements generated |
| Architecture drivers | **13** in SD-01 | All have SD-08 assurance review; only 12 have direct SD-07 QS links |
| SD-06 contract families | **10** candidate semantic families | Not APIs, services or network agreements |
| SD-07 quality scenarios | **16** proposed and not executed | No numeric quality targets approved |

From the inherited source-file audit: 62,385 metadata rows; 195,795 AMR rows; 6,983 crosswalk rows; 1,370 collided metadata text-ID groups; 1,282 unmatched AMR ID strings (21,991 AMR rows). These are *current snapshot audit findings*, not physical-isolate counts or permission to repair by trimming/numeric cast. There are no genomic sequences/gene features in the inspected CSV archive sufficient for M2. Compound MIC strings and phenotype categories still demand specialist interpretation [SRC-BA-01, SRC-BA-03, SRC-BA-10].

## 4. Architecture review method

Five complementary methods were applied, each with a different meaning:

- **Controlled-status preservation:** exact ID/key and status checks against BA original registers; *machine-supported file consistency* only.
- **Cross-view invariant review:** compare context, data, logical, runtime, contracts and trust boundaries to see whether any design silently invents authority, identity, model output or a deployable architecture.
- **Risk-based scenario walkthrough:** 20 hypothetical/adversarial cases with expected safe candidate behavior, evidence owner and actual test status `NOT_EXECUTED`.
- **Option-neutral evaluation:** compare O0/no-build, I1 and conditional M1 without rank, cost guesses or a product decision.
- **Handoff-readiness separation:** allow SD-09 source integration with holds intact but block specification of implementation-ready interfaces, persistence, roles, source ingestion, deployment and M2 until external evidence is gathered.

`SD08_Architecture_Scenario_Evaluation_20_UNEXECUTED.csv` is a **review-intent catalogue**, not actual experiment/test results. Cases use earlier BA/SD-04/05/06/07 risks and not an invented institution-specific workflow.

## 5. Most important consistency findings

**(A) Identity/source integrity — boundary preserved, scientific evidence missing.** The design separates raw source rows and identifier claims from candidate joins and expert interpretations; no claimed Genome ID uniqueness, source correction rights or one-isolate-one-genome cardinality. Status: `PASS_DOCUMENTARY_BOUNDARY`, `NOT_VALIDATED_BIOLOGICALLY`. Evidence [SRC-BA-03, SRC-SD-03, SRC-SD-04].

**(B) AST/MIC correctness — representation safe in theory, interpretation blocked.** Compound values such as `<=8/4`, comparators, units, methods and standards are preserved when present. A missing or contradictory observation must not become a predicted resistant/susceptible label or silently overwrite source AST. Status: `PASS_DOCUMENTARY_BOUNDARY`, `UNAPPROVED_SCIENCE_POLICY`. Evidence [SRC-BA-03, SRC-SD-03, SRC-SD-06].

**(C) Separate authority planes — preserved.** Rights eligibility, source/lab authority, link confidence, specialist research comment, scientific signoff and report recipient-specific permission are distinct. Preparing a report is not authorization to export it. Status: `PASS_DOCUMENTARY_BOUNDARY`, `UNCONFIRMED_LEGAL_INSTITUTIONAL_AUTHORITY`. Evidence [SRC-BA-11, SRC-SD-05, SRC-SD-07].

**(D) Option neutrality/complexity — preserved.** O0 stays genuinely eligible; I1 is constrained by observed O0 gap; M1 is a hypothetical workbench with six logical responsibilities, not six deployable services. No framework, broker, physical ERD, cloud or queue is justified. Status: `PASS_DOCUMENTARY_BOUNDARY`, `NO_PRODUCT_CHOICE`. Evidence [SRC-SD-02, SRC-SD-04, SRC-SD-07].

**(E) Failure meaning — preserved, actual behavior untested.** Not found within a known release differs from unavailable source, unverified association and denied permission. Timeouts may have unknown effects and should not generate blind retries. Status: `PASS_DOCUMENTARY_BOUNDARY`, `NO_INTEGRATION_FAULT_TESTS`. Evidence [SRC-SD-05, SRC-SD-06, SRC-SD-07].

**(F) Cross-stage status and origin — structurally preserved.** Source status rows carry consistently through the checked registers; 32 acceptance scenarios remain unexecuted, 12 original gates retain statuses, and separate BA change/data finding queues are not silently promoted. Status: `PASS_MACHINE_STRUCTURAL`, `NOT_ACCEPTANCE_VALIDATION`.

### 5.1 A real SD-07 direct quality-scenario coverage gap: AD-10

`AD-10` = **Real researcher workflow and user comprehension**. It is a source-aligned architecture driver (SD-01), recognized in the option/UX literature of SD-02 and SD-04; however, **none of SD-07's 16 quality scenarios directly references `AD-10`**. This is an actual traceability coverage gap, not evidence that the underlying business requirement is false. **Proposed corrective action, not a retroactive edit:** document a targeted user-research/comprehension quality scenario in a future approved delta; observe representative permitted research tasks; measure whether users correctly understand provenance, unresolved evidence and research-only limits. Keep any numeric acceptance threshold with legitimate owners. `AR-14` in the proposed review plan flags this. SD-09 must carry this gap explicitly, without silently editing SD-07 or changing business requirements.

### 5.2 Further nonconclusions

A row marked “traceable” does **not** prove a scientific claim, satisfied requirement, acceptable performance or executed test. O0/I1/M1 cannot be ranked from documentary evidence alone. The absence of technological choices (hosting, protocol, database, auth tooling) is **appropriate restraint**, not an inconsistency, while the option and rights are unknown.

## 6. Option-by-option readiness analysis

| Option | Architecture fit, conditionally | Risk/effort and evidence gaps | Decision |
|---|---|---|---|
| **O0** | Reproducible notebook + SOP + existing tools, with qualified source/rights review; a legitimate stand-alone research approach | Manual drift, reconstruction/quality burden, actual human accuracy and labor unobserved | **Not selected; no-build may win** |
| **I1** | Minimal local repair of a proven O0 residual gap (possibly no custom software) | Gap, size and maintenance burden unproven | **Not selected; no preapproved backlog** |
| **M1** | Conditional evidence-first workbench: source/provenance, identity, science display, review and disclosure boundaries, not prediction or alert service | Real adoption, rights, institutional roles, support cost, acceptance thresholds and data semantics unknown | **Not selected; not build-authorized** |

Keep all options in the same **lawfully usable** representative cases with qualified reviewers, count appropriate non-conclusions, observe time/error/reconstruction and continuing support burden, and permit O0 as valid end-state. See `SD08_Option_Readiness_Comparison.csv`. There is **no overall winner, fabricated numeric score or budget**.

## 7. Risk assessment and no-go boundaries

The 12 proposed risk/assurance worklist items use **qualitative consequence language only**, not invented probabilities or priority values. The highest-consequence boundary risks concern wrong biological linkage, invalid AST interpretations, unauthorized data use or disclosure, and misleading clinical/surveillance claims. Human workflow/adoption and ongoing operations are major uncertainties. Risks are open and linked to owners **as candidates, not appointed authorities**.

**Stop / NO-GO for implementation:** any unapproved product option, unresolved source rights or original data release, unreliable genome/isolate/AST identity, missing AST testing-standard interpretation, unconfirmed reviewer/institution roles, unexecuted acceptance scenarios/targets, or absent sponsor/maintenance responsibility. Do not process or share real source data merely to “complete a test” before rights are settled.

**Stop / NO-GO for M2 and Track B:** no genomic feature/target/model; no operational surveillance or public-health alert outputs; no clinical decision or treatment recommendations. Explicit fresh authorization and scientific evidence would be necessary for any future change.

**Permissible now:** maintain candidate diagrams and English documents, prepare permitted offline test protocols, collect owner questions, reconcile source IDs only using lawfully obtained/source-authorized evidence, and plan expert reviews. SD-09 may integrate documents **after PO approval of SD-08**, but may not convert conditional contracts into API requirements or change BA source statuses.

## 8. Traceability audit — exactly what the 66/32/12 counts establish

The audit compares the exact original **source status** and distinct IDs. It checks 66 requirements against SD-01, SD-04, SD-05, SD-06, SD-07 carrying fields; 32 acceptance scenario IDs and original execution status in BA/SD-05/SD-07; and 12 source gate status/authorization against SD-02 and SD-04..07. SD-03 is a scientific data narrative; SD-08 does not claim SD-03 contained a matching 66-row source register. *Cross-stage coverage is not proof that every candidate system behavior is implementable.*

- Status match: 5/5 checked stage requirement registers, with 66 matched per register.
- Gate-source comparison: 5/5 checked stage gate registers; **zero** mismatches in the verified original gate fields.
- BA acceptance scenario preservation: **32** source scenarios and `NOT_EXECUTED` status carried in inspected copies; actual executed tests: **zero**.
- Direct `SD-07` scenario references: **12 of 13** SD-01 architecture drivers; **`AD-10`** lacks a direct QS link and is explicitly carried as a finding.

`SD08_Requirement_Traceability_66.csv` preserves BA status/title/scope/authorization and displays analyst candidate links. `SD08_BA_Acceptance_32_UNEXECUTED.csv` retains BA status and scenario references. `SD08_Authority_Gates_12_UNCHANGED.csv` is an exact original-record copy for review (not an approval edit). Original upstream files are not changed.

## 9. Readiness decision, split by purpose

| Readiness dimension | Verdict | Rationale |
|---|---|---|
| **Architecture documents reviewable** | **YES — documentary** | Candidate design, risks, invariants, trace and gaps available; AD-10 gap documented |
| **Next stage SD-09 documentation integration** | **CONDITIONAL YES after Product Owner approval** | Merge/reconcile documents preserving status/hold provenance; no new executable blueprint claim |
| **Requirements accepted for implementation** | **NO** | 66 source drafts; change reviews pending |
| **Source data and biological science** | **NO** | Critical IDs, AST standards, scientific cohorts and authorizations unsettled |
| **Rights/roles/disclosure** | **NO** | No source-specific legal/institutional signatures |
| **Product option selection / economic value** | **NO** | O0 benchmark, I1 gap, M1 user value untested |
| **Executable system / production operations** | **NO** | No implemented runtime or operational performance/security evidence |
| **M2/Track B/clinical alerts** | **BLOCKED / DEFERRED** | Outside agreed current design scope |

This is a stage-specific architecture evaluation result, **not** an external professional design certification or statutory review. It preserves all upstream uncertainty.

## 10. Proposed next test evidence sequence (not started)

See `SD08_Evidence_and_Test_Plan.md` for all actions, owner candidates and preconditions. A minimal, non-overengineered ordering is: (1) confirm permitted purposes and original release provenance; (2) qualified biological/AST linkage and scientific rubric; (3) real tasks with users and O0 baseline; (4) option choice by actual authority; (5) edit/approve requirements and testing thresholds through BA control; (6) only then select practical implementation/deployment and run acceptance, security and recovery tests. Specialized reviews can be parallel where rights and data availability allow.

**Do not implement a production-grade M1 platform first and call the resulting demo a validation study.** A research SOP and small reproducible notebook may be all that is justified.

## 11. SD-09 conditional handoff instructions

1. Package SD-01..08 **as candidate design lineage** alongside controlled BA/PD archives; retain exact source file paths/hashes and document approval history.
2. Create a single reviewer navigation/architecture index, not eight duplicated analyses. Retain separate artifacts only for distinct decision consumers (AI/Data, domain lab, Product, QA/security, engineering).
3. Carry `AF-12/AD-10` and all 12 unresolved gates visibly in the first-page readiness notice. Preserve 39 unapplied changes, 22 data issues, 21 candidate requirements and the original 151 issue states in distinct queues.
4. Preserve O0's genuine no-build path and option-independent scientific/rights controls; do not convert conditional M1 boxes into assigned implementation tasks.
5. Keep explicit **NOT IMPLEMENTATION READY**, **NOT APPROVED FOR CLINICAL USE**, **NOT TESTED** notices on the final package until qualified authorities actually change those facts in a controlled revision.
6. No formal BA Cross-Stage Audit, user interview, licensed data validation, institutional approval, engineering implementation or testing may be claimed from SD-08.

## 12. Audit limitations and criteria for closing SD-08

**Completion criteria used for documentary evaluation:** baseline preserved; critical invariants and vulnerabilities assessed; option-neutral comparison sustained; selected risk/scenario claims reviewed with evidence needs; at least one actual coverage gap reported; downstream SD-09 instructions and no-go decisions explicit; source and package integrity verified.

**Not SD-08 completion criteria:** conducting scientific research, model evaluation, user study, source rights clearance, infrastructure purchase or selecting a final product. Those remain future authorized activities and may block implementation well after SD-09.

**Decision requested from Product Owner:** Approve **SD-08 as documentary Architecture Validation & Readiness Assessment only**, acknowledging `AF-12` (direct AD-10 QS trace gap), retained gate holds, and the conditional SD-09 handoff. Do **not** read approval as selecting O0/I1/M1 or allowing deployment.
