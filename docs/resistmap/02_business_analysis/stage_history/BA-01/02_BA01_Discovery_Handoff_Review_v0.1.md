# ResistMap — BA-01 Discovery Handoff & Intake Review

**Record ID:** `RM-BA01-HR-001` | **Version:** 0.1 | **Date:** 2026-11-05 (Africa/Cairo)  
**Status:** Evidence-aware **draft for owner review**. BA-01 has started; BA-02 not started.  
**Source hierarchy:** explicit owner approvals in conversation → final approved documentary Discovery baseline (`v1.0-RC1`) → historical PD-01…PD-08 and documentary controls → cited science/tools within their proper scope. Historical `owner review pending` language in the frozen RC1 ZIP was superseded by the owner's later explicit final-baseline approval; the ZIP was **not** retroactively modified.

## 1. What the Product Owner actually authorized

- The 8-step Discovery documentary baseline is approved **with exceptions**; this does not validate uptake, AI performance, scientific claims or implementation feasibility.
- Today, the Product Owner explicitly authorized **starting the Business Analysis phase** and asked to maintain the detailed, one-gate-at-a-time working agreement.
- **Current working gate BA-01:** intake, source and context review, authority boundary, investigation charter; BA-02 requires another explicit instruction.
- No System Design, backend/frontend implementation, model selection, data ingestion of restricted material, institution outreach, clinical workflows, or outreach/validation execution is authorized by this step.

## 2. Exactly what was inspected

- Full uploaded Business Analysis Skill v1.0.0 (sections 1–27, including adaptive map, requirements quality, traceability, authority and handoff).
- Approved Discovery RC1 ZIP and its master baseline, README, decision/authority module, risks, roles/workflow, source/evidence and BA-facing handoff modules.
- Archived original proposal and stage files are present within the baseline ZIP; in this BA-01 review the full content of each of the eight reports is **not re-audited**, and their prior approved findings are used through the official synthesis. Original scientific experiments were not re-executed.
- CSV registers: `APPROVALS`, `DECISIONS`, `ASSUMPTIONS_RISKS` (from frozen RC1). These show historical RC1 pending status; present approval is established by later owner instruction, not by editing archived CSVs.
- See `SOURCE_INDEX.csv` for exact file/member location and the claim supported.

## 3. Handoff findings — what is defensible

| ID | Finding | Evidence class | Consequence for BA |
|---|---|---|---|
| `BA01-F01` | Antimicrobial resistance interpretation/heterogeneous genome–AST evidence is a documented scientific problem class. | Literature-grounded *problem* evidence, PD-02 | A reasonable context for analysis, not proof of demand for ResistMap. |
| `BA01-F02` | A candidate AMR genomics researcher/bioinformatics analyst may need isolate-level provenance, comparability and qualified review. | Desk-derived role/JTBD hypothesis, PD-03 | Investigate actual workflow; do not create a confirmed persona or institution-specific SOP. |
| `BA01-F03` | NCBI, Pathogenwatch/Kleborate, BV-BRC, WHONET and notebooks already perform significant adjacent tasks. | Official/desk capability research, PD-04 | O0 is a serious non-build option; no generic AI/dashboard novelty claim. |
| `BA01-F04` | Previous E. coli notebook saved outputs have linking/count/AST-standard uncertainties; no independent rerun is evidenced in baseline. | Saved-output audit summary, PD-01/05 | Cannot specify species, drug, labels, model or sample thresholds as approved. |
| `BA01-F05` | Original proposal treats prediction as core; owner accepted M1 provisionally for research, preserving M2 only as a blocked alternative. | Documented decision `DISC-DCR-001` + owner instruction | BA scope is conditional evidence review; not approved product implementation requirements. |
| `BA01-F06` | M1 vs O0, actual users, rights, costs and expert endorsement have not been validated. | Open dependencies PD-07/08 | BA can structure questions/models, but cannot falsely validate them. |
| `BA01-F07` | Track B trend/early-warning requires distinct evidence/authority and is not part of approved initial MVP. | Discovery scoped decision | Separate adjacent/out-of-scope branch unless independently authorized. |
| `BA01-F08` | External scientific, rights, privacy, regulatory and institutional authority were not granted through owner Discovery approvals. | Authority/risk controls | Enforce separate decision owners and explicit blocked statuses. |

## 4. Problem framing transferred, NOT assumed requirements

**P-A (primary investigation hypothesis):** A qualified researcher reviewing a single isolate's genomic and laboratory susceptibility evidence may need to establish sample identity, methodology, interpretation comparability, source provenance and unresolved conflict before making an appropriately bounded *research* conclusion. Existing tools and institutional practices may already accomplish this adequately; that possibility must be tested.

**P-B (separate deferred hypothesis):** A surveillance analyst investigating a change in resistance/MIC across time must assess denominators, collection context, methods and alternative explanations. Neither a simple chart nor a model-detected change constitutes validated early warning.

**Provisional M1 response** (not requirements): organize permitted isolate evidence; reveal uncertainty, missingness and non-comparability; allow appropriately authorized review and an independently reconstructable research record. Its value is **unvalidated**. The original project's prediction-core scope remains a historical documented contrast.

## 5. Authority and actor distinctions — candidate map only

| Role type | Candidate responsibility | What is not yet confirmed |
|---|---|---|
| Researcher / bioinformatician | Performs case investigation and evidence reconstruction | Real observed workflow; use permissions; time burden |
| Qualified microbiologist / AMR specialist | Reviews biological meaning and unresolved discordance | Named reviewer, scope of sign-off, availability |
| Lab/source AST scientist | Provides laboratory observation context and methods | Access, source authority, corrections process |
| Principal Investigator / Lab lead | May own study/task policy or approve research process | Actual mandate, budget/purchase authority |
| Data steward / dataset rights holder | Determines allowed access/sharing and provenance | Rights granted for exact cases and outputs |
| Institutional privacy/legal/quality reviewer | Determines applicable governance controls | Jurisdiction/use-specific assessment and approval |
| AI/Data engineer | Evaluates data linkage, label semantics, model/evaluation feasibility | Technical signoff still absent |
| Product Owner | Approves scope, research prioritization and BA phase gates | Cannot replace external scientific, institutional, rights or legal approvals |
| Surveillance analyst | Potential Track B trend-review user | Outside current BA first-slice commitment |

No real-person approval or stakeholder interview has been recorded in this BA-01 review. Role names are not identities, assigned org positions, or automatic permissions.

## 6. Current-state question, not invented As-Is

Discovery `PD03-W-A` is explicitly **hypothetical**. A future BA current-state model must reconstruct a real or documentary case: selection → sample/AST/genome linkage → method/standard check → genomic feature interpretation → qualified review → permitted output, including missing/accession ambiguity, multiple runs, data quality, reviewer disagreement and rights denied. Until we observe/confirm real institutional practice, do not call that sequence an approved As-Is process, BPMN workflow, rule, or entitlement.

For the first interview/walkthrough (after separate authorization), compare **O0** before discussing M1. Capture actual duration/cost only from evidence, not assumed savings. If field access is unavailable, maintain a desk-derived scenario and reflect the blocker in requirements status.

## 7. Critical contrasts preserved from the Discovery record

| Topic | Incorrect shortcut to avoid | Safe BA-01 disposition |
|---|---|---|
| `M1` | 'Approved MVP ready to build' | Provisional research option; value to compare against O0. |
| `M2` | 'AI prediction part of accepted first release' | Scientifically/technically blocked and separate. |
| `E. coli` / `K. pneumoniae` | 'Final species chosen by dataset availability' | No final species/antibiotic choice approved. |
| `S/I/R` and `MIC` | 'One universal binary conversion' | Interpretative policy pending qualified scientific authority. |
| Scientific dataset | 'Public download means permission to host and redistribute' | File-specific and upstream rights clearance pending. |
| Review | 'Research user approves biological significance' | Separate user action, scientific reviewer and authority. |
| Clinical relevance | 'Research-only is a universal exemption' | Intended-use/legal review remains open for actual operation. |
| Product success | 'Documentation accepted means validation passed' | Validation protocol exists; tests not executed. |
| Business model | 'Institutional subscription agreed' | No verified buyer, price or cost baseline. |
| Competition | 'Video shows implemented performance' | Promotional demonstration, claim audit open. |

## 8. BA-01 entry and readiness verdict

| Criterion | Assessment |
|---|---|
| Approved input/source identification | **Met**: owner-approved documentary baseline and skill inspected; manifest anchored. |
| BA scope vs Discovery boundaries | **Met as preliminary framing**, to refine using real stakeholders. |
| Option status and decision authority | **Met** for current known decisions; formal external authorities remain unknown and registered. |
| Problem, candidate task and alternative understood | **Met as desk-grounded hypotheses**, not demonstrated customer processes. |
| Critical blockers and unknowns visible | **Met** in issue/decision register. |
| User-specific As-Is behavior confirmed | **No — deliberately not claimed; BA-02/03 inquiry.** |
| Business rules or approved functional requirements extracted | **No — not BA-01 deliverables.** |
| Owner approves this BA-01 handoff/analysis framing | **Pending.** |

**Analyst recommendation:** BA-01 is sufficiently prepared for **owner review and authorization to investigate BA-02** (stakeholder roles, authority and elicitation), without asserting readiness to baseline requirements, commit implementation, or use restricted data. If the owner rejects/changes the scope, revise BA-01 and log change before proceeding.

## 9. Explicit open questions forwarded (no owner re-asking needed now)

1. Which actual participating research group can provide a permitted recent isolate-review example?
2. Is the task frequent/significant enough, and what does O0 currently accomplish?
3. Who owns scientific review authority, study governance, case eligibility and data sharing?
4. Which rules are universal scientific semantics versus institution-specific policies versus unknown values?
5. What outcomes are meaningful without sacrificing scientific caution or accurate uncertainty?
6. Which legal and dataset terms permit a proposed future research pilot?
7. Which AI/Data work is a dependency rather than a BA decision? Does any inability to obtain it limit scope?

Owner must separately approve outreach, restricted data transfer, any material budget/commitments, technical policy and eventual implementation.

## 10. References inside the frozen Discovery package

- `documents/01_MASTER_DISCOVERY_BASELINE.md` §§1–15, especially the scope and remaining issues.
- `documents/03_USERS_WORKFLOWS_AND_JTBD.md` §§1–6; archived `PD-03` for more detailed desk-derived scenarios.
- `documents/04_COMPETITIVE_ALTERNATIVES.md` and `documents/06_PRODUCT_VISION_AND_MVP_OPTIONS.md` for O0/M1/M2/Track B.
- `documents/05_DATA_AND_SCIENTIFIC_FEASIBILITY.md` for saved-output limitations.
- `documents/08_VALIDATION_AND_DECISION_PLAN.md` and `documents/10_RISKS_AND_OPEN_DECISIONS.md` for blockers and tests.
- `documents/09_DECISIONS_APPROVALS_AND_AUTHORITY.md` for historical signoff/scope control.
- `documents/11_HANDOFF_READINESS_NO_BA_STARTED.md` is a **preauthorization historical handoff assessment**, and remains unedited.
- `registers/APPROVALS.csv`, `DECISIONS.csv`, `ASSUMPTIONS_RISKS.csv` as snapshots. Owner approvals after archive publication supersede their historical pending state.
