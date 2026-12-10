# ResistMap Business Analysis — BA-03 Documentation Package v0.1

**Stage:** BA-03 Current-State Processes & Existing Workflows  
**Prepared:** 5 November 2026 — Africa/Cairo  
**State:** Complete desk-research **draft for Product Owner approval**; BA-02 explicitly conditionally approved, **BA-04 NOT STARTED**.

## Central warning

**None of the research-current-state workflows in this package were observed at a ResistMap user laboratory or institution.** Official tools' documented capabilities are marked `D`; the composite research process is `S` (synthesis), exception scenarios `H` (hypotheses), source/site policy `U` (unknown), and actual target-site observations `O` (**none**). Every source, assumed authority and uncertain branch is identified. Do not promote the diagrams to approved SOPs, requirements, software process models or science policy.

## Navigation / intended audience

| File | Purpose | Readers |
|---|---|---|
| `01_BA03_Current_State_Assessment_v0.1.md` | Executive finding, scope, status, workflow A01–A10, risk boundaries, source map | Product Owner, BA, researchers |
| `02_Documented_Provider_Processes_v0.1.md` | NCBI, AMRFinderPlus, CARD, Pathogenwatch, hAMRonization, EUCAST, WHONET processes / tool limitations | BA, AI/Data, domain expert |
| `03_Research_Reference_Process_Models_v0.1.md` | Five illustrative Mermaid process/handoff/state diagrams | BA, future System Analyst (not implementation) |
| `04_Exception_and_Handoff_Catalogue_v0.1.md` | X01–X24 scientific/data/rights exceptions, H01–H07 proposed handoffs, future challenges | QA, domain expert, BA |
| `05_Process_Boundary_Gaps_and_Baselines_v0.1.md` | G01–G07 candidate frictions and no-build falsifiers, MET-01–10 prospective measurements | Product, BA, validation lead |
| `06_Field_Confirmation_Protocol_v0.1.md` | Actual permitted As-Is walkthrough and confirmation; ethics/rights stop conditions | Research lead, data governance |
| `07_BA03_Quality_Gate_and_Owner_Review_v0.1.md` | Quality audit, blockers and stage gate | Product Owner |
| `08_External_and_Project_Evidence_Index.md` | 17 source refs and input document trace | Reviewers, audit |
| `09_Real_Case_Walkthrough_Template.md` | EMPTY capture form for future authorized field research | Elicitation staff |
| `10_BA03_Owner_Decision_Packet_v0.1.md` | BA-03 approval choices and nondecisions | Product Owner |
| `11_ARABIC_EXECUTIVE_OVERVIEW.md` | Arabic summary with explicit evidence labels and scope limitations | Product Owner, Arabic readers |
| `PROCESS_STEP_REGISTER.csv` | Machine-readable D/A steps and sources/status | BA, traceability |
| `EXCEPTION_CASE_REGISTER.csv` | Scenario-level question catalogue, not occurrence log | QA, scientific reviewers |
| `BA03_OPEN_ISSUES.csv` | BA01+BA02 20 unresolved issues plus BA03-specific issues | Owner, decision owners |
| `MEASUREMENT_PLAN.csv` | Proposed metrics, no actual numeric results | Product research |
| `BA_APPROVAL_PROGRESS.csv` | Latest gate states; no historical file retroactively edited | Audit |
| `SOURCE_INDEX.csv` | Source IDs, locations, scope/limitations | Audit |
| `SHA256_MANIFEST.csv`, `PACKAGE_QA.json` | Integrity attestations, not domain validation | All recipients |
| `RELEASE_NOTES.md` | Version and scope changes | All |

### Reading order

`01` → `02` → `03` → `04` → `05` → `06` → `07/10`, with `08` as evidentiary key. The CSV files support structured review. Mermaid is editable Markdown and may need a Mermaid-compatible viewer to render; the diagrams remain readable as source.

### Approved direction (not reapproved by BA-03)

- **O0** existing provider tools + notebook/SOP = mandatory serious comparator.
- **M1** Evidence-First = provisional research MVP direction, not build approval.
- **M2** Prediction-Inclusive = blocked pending appropriate AI/Data and qualified biological review.
- **Track B** surveillance / early warning = independent deferred research hypothesis.
- **No treatment recommendations, clinical AST replacement, official lab reporting or automated outbreak declaration.**

### Provenance and restrictions

Inputs are the actual mounted proposal, BA Skill, historical Discovery/BA-01/BA-02 documents and **official public sources** listed in `08`. Original feasibility datasets/notebook code were not rerun, and no scientific, legal, rights or participant signoff was obtained. All external outreach and real record access require independent permissions. **BA-04 must not start before Product Owner approval of BA-03 and explicit instruction to begin BA-04.**
