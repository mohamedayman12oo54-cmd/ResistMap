# ResistMap — Unified Final System Design Reference

**ID:** RM-SD-FINAL-001 · **Version:** 1.0 · **Date:** 2026-11-09  
**Status:** FINAL DOCUMENTARY CANDIDATE / SD-09 awaiting Product Owner acceptance  
**Upstream:** Product Discovery v1.2; Business Analysis v1.0; original SD-01 through SD-08 documents.  
**Use:** architecture review and conditional handoff only; **not** an approved software specification or build authorization.

> **Readiness verdict:** The architecture is documented and reviewable for its stated exploratory scope. It is **not implementation-ready** or scientifically/legally/operationally validated. No product option has been selected. No actual acceptance or quality test has been run; no API, ERD, model or deployment is released.

## 1. Purpose and unambiguous scope

ResistMap examines an opportunity for a **non-clinical research support** process/tool to make source AST and possible genomic evidence traceable, interpretable as evidence with explicit limitations, and reviewable by qualified people. The broad October 2026 proposal included genomic prediction and surveillance/early warning; subsequent Discovery/BA evidence constrained that ambition. The current final documentary context is **not** a signed predictive surveillance product plan.

**In bounds for this documentary design:** understand the research task; compare existing-tool/no-build O0, limited I1 and provisional evidence-first M1; map information identities and provenance; model human review, qualified non-conclusions, rights checks, semantic exchange, failure categories and operational risk; establish what evidence would justify a later design release.

**Not approved:** patient management or treatment advice; clinical interpretation/diagnosis; approved AI resistance predictions (M2); public-health signals/alerts (Track B); live source integrations; institution-specific workflows or named approvers; physical isolate cardinality; canonical database/ERD; numeric targets or vendor stack; external report distribution.

A reviewer should start with the [Business Analysis baseline](../07_upstream_source_archives/ResistMap_Final_Business_Analysis_v1.0_Documentary_Handoff.zip), especially its `final_documents/01`, `03`, `07`, `10`, `11`, and `12`. The **original** stage documents linked below are the technical decision lineage.

## 2. Evidence precedence and documentary decisions

1. Reproducible audited uploaded CSV evidence supports counts and structural anomalies **only**, not confirmed specimen identity or source rights. Counts below come from prior audits; SD-09 has *not reprocessed the raw AST/genome exports*.
2. Product Owner authorizations in conversation approve **SD-01 to SD-08 documentary stages**, one stage at a time, and authorize preparation of SD-09. They are not biological, legal, institutional, priority or funding decisions.
3. Preserved Product Discovery/BA canonical registers govern upstream requirement ID, status, proposal and gate state.
4. SD-01..08 provide additive **candidate** architecture reasoning: they cannot upgrade draft requirements or external signatures.
5. This SD-09 summary does not resolve conflicts by substituting its own interpretation. Any future resolution is a formally versioned decision/change.

### Stage review trail

| Stage | Direct original main document | Full unchanged ZIP | Documentary status |
|---|---|---|---|
| SD-01 | [Original Main Document](../05_stage_documents/SD-01_Original_Main_Document.md) | [`ResistMap_SD01_Architecture_Intake_v1.0.zip`](../06_original_stage_archives/ResistMap_SD01_Architecture_Intake_v1.0.zip) | Documentary approved for progression |
| SD-02 | [Original Main Document](../05_stage_documents/SD-02_Original_Main_Document.md) | [`ResistMap_SD02_Context_and_Options_v1.0.zip`](../06_original_stage_archives/ResistMap_SD02_Context_and_Options_v1.0.zip) | Documentary approved for progression |
| SD-03 | [Original Main Document](../05_stage_documents/SD-03_Original_Main_Document.md) | [`ResistMap_SD03_Scientific_Information_and_Provenance_v1.0.zip`](../06_original_stage_archives/ResistMap_SD03_Scientific_Information_and_Provenance_v1.0.zip) | Documentary approved for progression |
| SD-04 | [Original Main Document](../05_stage_documents/SD-04_Original_Main_Document.md) | [`ResistMap_SD04_Logical_Architecture_v1.0.zip`](../06_original_stage_archives/ResistMap_SD04_Logical_Architecture_v1.0.zip) | Documentary approved for progression |
| SD-05 | [Original Main Document](../05_stage_documents/SD-05_Original_Main_Document.md) | [`ResistMap_SD05_Runtime_Scenarios_and_Review_Lifecycle_v1.0.zip`](../06_original_stage_archives/ResistMap_SD05_Runtime_Scenarios_and_Review_Lifecycle_v1.0.zip) | Documentary approved for progression |
| SD-06 | [Original Main Document](../05_stage_documents/SD-06_Original_Main_Document.md) | [`ResistMap_SD06_Interfaces_and_Contracts_v1.0.zip`](../06_original_stage_archives/ResistMap_SD06_Interfaces_and_Contracts_v1.0.zip) | Documentary approved for progression |
| SD-07 | [Original Main Document](../05_stage_documents/SD-07_Original_Main_Document.md) | [`ResistMap_SD07_Security_Quality_and_Operations_v1.0.zip`](../06_original_stage_archives/ResistMap_SD07_Security_Quality_and_Operations_v1.0.zip) | Documentary approved for progression |
| SD-08 | [Original Main Document](../05_stage_documents/SD-08_Original_Main_Document.md) | [`ResistMap_SD08_Architecture_Validation_and_Readiness_v1.0.zip`](../06_original_stage_archives/ResistMap_SD08_Architecture_Validation_and_Readiness_v1.0.zip) | Documentary approved for progression |

## 3. The architecture decision still to be made: O0, I1 or M1

| Candidate | Minimal form | Potential value under test | What remains unknown | Current decision |
|---|---|---|---|---|
| **O0** | Competent existing tools + written research SOP + reproducible notebook/evidence ledger | May already solve the task without product cost | Actual user performance, reconstruction effort, failure rate and permitted data | Retain as independent possible no-build winner |
| **I1** | Narrow improvement to a specifically observed residual O0 gap | Could remove friction while limiting support overhead | Real gap size and ongoing cost, authority to change work practice | No predefined feature or backlog |
| **M1** | Conditional evidence-first workbench; single lightweight logical application **if** justifiable | Possible improvement in multi-source provenance, ambiguous evidence presentation and reviewer accountability | Users, rights, value over O0, institutional roles, support, quality and source semantics | Candidate only; NOT selected/build-authorized |
| **M2** | Genomic resistance prediction | Out of present design scope | Qualified sequences/features, target, labels, validation and special approvals absent | **BLOCKED** |
| **Track B** | Surveillance and early-warning signals | Out of present design scope | Comparable longitudinal data, true baselines, false alert/risk governance absent | **DEFERRED** |

**No disguised preference:** documenting more M1 boxes does not make M1 the winner. Evaluate on the **same lawfully usable representative cases** with qualified reviewers, meaningful non-conclusion, task comprehension, error/reconstruction, labor and operating cost. If O0 suffices, do not build. See [SD-02](../05_stage_documents/SD-02_Original_Main_Document.md), [SD-04](../05_stage_documents/SD-04_Original_Main_Document.md) and [SD-08](../05_stage_documents/SD-08_Original_Main_Document.md).

## 4. Environment and authority boundaries

**Human and institutional actors are candidate roles, not appointed accounts:** researcher/PI; qualified microbiologist; bioinformatician/AI-Data specialist; original lab/source curator; data steward/rights holder/institution; Product Owner and QA/evaluation; operations/maintainer if a product is eventually chosen. One role observing/commenting does not grant scientific correction authority or external disclosure permission.

**The source system remains authoritative** for its original observations and corrections. ResistMap (or a notebook) may preserve a reference and independent review interpretation; it does not convert lab results into new source truth. A data provider name in a diagram is an ecosystem reference, not proof of contracted API connectivity. See [candidate context](../04_architecture_views/SD02_Candidate_Context.svg).

## 5. Data semantics are architecture constraints, not downstream cleanup

Prior reported dataset audit: **62,385** metadata rows, **195,795** AMR rows, **6,983** SRA crosswalk rows; **1,370** metadata ID collision groups; **1,282** unmatched AMR IDs accounting for **21,991** rows under exact metadata text matching. These are structural findings from a particular CSV snapshot, **not verified biological isolate counts**. Trimming zeros, casting source IDs to numbers, and automatically 'repairing' joins are explicitly prohibited without source evidence.

- **Preserve original evidence:** original text IDs; source URI/release; observed field values; method/standard/year if known; original AST phenotypes; original MIC comparator, unit and compound text; source sampling/test/release dates distinguished; source corrections and researcher notes separated.
- **Represent candidate linkage as candidate:** source name or crosswalk match may be helpful to investigate, but not prove isolate, specimen, genome, AST or physical sample identity. Never hard-code unsupported 1:1 relations.
- **Retain uncertainty:** `unresolved`, `not comparable`, `not located within inspected source`, `provider unavailable`, `permission denied` and `source correction pending` convey different meanings. None is automatically a negative scientific result.
- **Do not flatten AST:** category definitions, missing test standards and `<=8/4`-like compound MICs require specialist interpretation. A scientific review note is not a source laboratory correction.
- **No invented predictive input/target:** supplied CSV archive lacks source sequence/gene/variant features sufficient in itself to train or validate a genomic predictor.

The [SD-03 original conceptual map](../04_architecture_views/SD03_Candidate_Conceptual_Information_Map.svg) is **not** a physical ERD or approved cardinality. A future selected build would require a fresh, authority-backed logical and physical data design.

## 6. Logical responsibilities, not deployable services

Conditional M1 contains six **conceptual** concerns, as described in SD-04:

| Candidate logical concern | Responsibility, not independent service |
|---|---|
| M1-L01 Research Case | Research question, permitted context and scope of consideration |
| M1-L02 Source Evidence & Provenance | Source references, versions and reconstruction lineage |
| M1-L03 Identity Investigation | Identity claims, ambiguity and potential linkage review |
| M1-L04 Scientific Evidence Presentation | Raw AST/MIC display with qualifying context and non-conclusion |
| M1-L05 Review Notes & Dispute Trail | Reviewer interpretations/disagreements separate from source truth |
| M1-L06 Research Output & Disclosure | Proposed report and independently assessed dissemination permission |

These do not imply six databases, services, microservices, APIs or teams. A single modular application **could** implement relevant responsibilities if M1 is justified. O0 or I1 may satisfy the same needs with files, a notebook, and a SOP. No cache, queue, workflow engine, events bus, managed identity provider, cloud vendor, ML serving platform or production topology is justified here. See [logical architectures](../04_architecture_views/SD04_M1_Logical_View.svg).

## 7. Runtime scenarios and orthogonal state concerns

SD-05 documented **13 candidate runtime walkthroughs** and illustration diagrams, covering authorized research, denied use, ambiguous genome IDs, compound/missing AST, reviewer disagreement, source correction, disclosure stops, repeated actions, source outages, option comparison and release/time drift. All are analytical walkthroughs, not executed application traces.

A single `case_status = approved/rejected` would misrepresent reality. Distinguish at least: (1) rights/permit for use, (2) source availability and provenance, (3) linkage confidence and resolution, (4) AST/phenotype interpretability, (5) review finding/authority, (6) independent disclosure permission. Any future exact state machine, queue, deadline, concurrency behavior or user roles requires policy evidence, interaction tests and institutional approval.

**Failure invariants:** a timeout does not mean a remote correction failed; an unavailable source is not a source that contains no matching record; a low-confidence candidate link is not a confirmed match; a researcher comment is not a lab result; a generated draft is not authorized for publication. See [SD-05](../05_stage_documents/SD-05_Original_Main_Document.md) and [state-concern diagram](../04_architecture_views/SD05_State_Concerns_Not_One_Workflow.svg).

## 8. Semantic interfaces and external integration boundaries

SD-06 defined **10 candidate semantic contract families** to articulate what information means between responsibilities. Eighteen SD-05 interactions were mapped; no executable REST endpoints or message topics were created. The design safeguards the difference between source assertion, candidate identifier linkage, raw AST observation, review interpretation, source correction and disclosure authority. Its 13 failure/uncertainty categories are *meaning* distinctions, not HTTP status codes.

**Possible implementation forms depend on the selected option:** O0 can use a written file contract/SOP and workbook/notebook manifest; I1 may amend one artifact; M1 might use in-process boundaries before deciding whether any remote API is needed. API field names, versioning protocol, reliability budget and idempotency keys remain unselected. See [SD-06](../05_stage_documents/SD-06_Original_Main_Document.md) and [interface view](../04_architecture_views/SD06_Candidate_Interface_Boundaries.svg).

## 9. Security, quality and operations: safeguard research meaning

SD-07 produced **16 candidate quality scenarios**, **10 threat/abuse cases** and **12 candidate operational controls**. Trust boundaries require more than login: rights for purpose-specific intake and sharing, evidence lineage/integrity, correct separation of scientific interpretation and authority, stop behavior on uncertain joins or denial, and recovery without unsupported scientific conclusions.

**Not approved or measured:** SLO/SLAs, workload size, threat likelihood, data retention/deletion periods, approved backup/RTO/RPO, unit economics, cloud architecture, tenant plan, support ownership, service accounts or security control certification. Numeric targets are TBD with owners; no security, functional, resilience or user test has been executed. The option-specific security burden must be compared as part of future O0/I1/M1 study.

## 10. Architecture assessment and non-conclusions

SD-08 contains **20 cross-stage findings**, **20 unexecuted scenario-review intents**, **12 open risk/assurance items** and an explicit split between documentary quality and real-world readiness.

| Readiness dimension | Current disposition |
|---|---|
| Source-controlled, reviewable architecture documents | **Yes, documentary scope only**, open issues exposed |
| SD-09 compilation | Authorized for this documentation task; **acceptance of final handoff pending** |
| 66 requirements implementation baseline | **No**, original statuses unchanged |
| Scientific identity and AST interpretation | **No**, qualified verification unresolved |
| Data rights, institutional roles, disclosure | **No**, genuine authority unresolved |
| O0/I1/M1 selected, value benchmarked | **No**, fair real-user study absent |
| Software/AI model implemented and tested | **No** |
| Production/clinical/alerting release | **No**; M2 blocked / Track B deferred |

**Known cross-stage coverage gap:** `AF-12` — `AD-10` (real researcher workflow and comprehension) has **no direct link** to any SD-07 `QS-01..16`. `AR-14` provides a candidate architecture-review intent, not a completed quality scenario or researcher study. [Separate candidate closure proposal](../03_controlled_registers/SD09_PROPOSED_COVERAGE_ADDENDUM_NOT_APPLIED.csv) is provided **without modifying SD-07**. True closure requires a versioned scenario, real permitted user task evaluation and approval.

## 11. Source control, traceability and preserved queues

- **66** original requirements: original titles, source status, option scope, approval and no implementation authorization preserved in [exact source register](../03_controlled_registers/BA_REQUIREMENTS_66_SOURCE_STATUS_UNCHANGED.csv) and [SD-09 cross-stage candidate mapping](../03_controlled_registers/SD09_REQUIREMENT_TO_ARCHITECTURE_TRACE_66.csv).
- **12** authority gates: preserve exact BA statuses and implementation `NO`; see [original register](../03_controlled_registers/BA_AUTHORITY_GATES_12_UNCHANGED.csv) and [proposed closure evidence worklist](../03_controlled_registers/SD09_AUTHORITY_GATE_ESCALATION_12.csv).
- **32** BA acceptance scenarios: *not executed*; [exact preserved source](../03_controlled_registers/BA_ACCEPTANCE_32_UNEXECUTED.csv).
- **39** BA09 change proposals: unapplied. The **21** post-audit requirement candidates are **distinct** and also unapplied.
- **151** inherited issue entries: original mixed statuses retained. **22** new audit issue candidates are separate and unmerged.
- The **Formal Final BA Cross-Stage Audit** is a separate owner-controlled activity not undertaken in SD-09.

All original stage archives and upstream source archives are retained byte-identical. Stage/BA original register hashes are verifiable in [archive lineage](../08_quality_and_verification/ARCHIVE_LINEAGE_AND_HASHES.csv). `66/66` and `12/12` are evidence of document preservation, **not** business approval.

## 12. Conditional future decision sequence — not an implementation backlog

1. **Purpose, rights and scope:** actual rights holder/institution confirms lawful sources, purposes, retention and disclosure; Product Owner confirms nonclinical intended use.
2. **Scientific semantics:** original provider/source curator and qualified microbiologist/bioinformatician verify full-string ID lineage, source corrections, AST/MIC standards, clinical/privacy restrictions and feasible evidence pairing. These checks may run in parallel when permitted.
3. **Actual research tasks/O0 baseline:** a real qualified user performs representative permitted cases with SOP/tools; observe misunderstanding, time, reconstruction, missingness and legitimate non-conclusions. This is also the **AD-10** evidence dependency.
4. **Fair option selection:** compare same-case O0, narrow I1 and M1 if justified, accounting for maintenance and user value; owner records actual decision or no-build.
5. **Formal business baseline and tests:** adjudicate 39 BA proposals and separate 21/22 candidate queues by authorized change; approve real scope, priorities, QA scenarios and acceptance targets; preserve audit history.
6. **Only if a build is warranted:** architecture release for selected scope, then decide data model, technology, external integration, deployment and measurable operational controls. Conduct authorized functional, scientific, security, resilience and user validation before any distribution.

Stages may overlap where evidence and permission allow, but must not be declared complete from documents alone. **Do not build M1 before demonstrating its value over O0.**

## 13. Explicit SD-09 verdict and handoff conditions

**DOCUMENTARY INTEGRATION COMPLETE FOR REVIEW; PENDING PRODUCT OWNER SIGNOFF OF SD-09.** This release contains linked summaries, preserved original design archives, controlled BA/PD baselines, role-specific reading guides, exact-status registers, an `AF-12` follow-up and reproducible integrity controls. It is intended to end the **nine-step design-documentation exercise** once accepted, **not** to open implementation.

The only immediate release decision requested from the Product Owner is: **accept or request corrections to SD-09 documentary compilation**. Choosing O0/I1/M1, assigning institutional signatories, modifying scientific criteria and authorizing implementation are distinct future gates.
