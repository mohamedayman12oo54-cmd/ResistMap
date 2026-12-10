# ResistMap — Final Consolidated System Design

**Edition:** v2.0 · **As-of:** 9 November 2026 · **Source baseline:** SD v1.0 (SD-01…SD-09) · **Audience:** FE, BE, AI/Data, QA, Tech Lead


**Document status:** Final consolidated **documentary reference** for discussion and downstream *conditional* architecture preparation. This edition supersedes neither source scientific observations nor source rights decisions, and is **not** an executable SRS, an institutional sign-off, or an implementation approval. The Product Owner approved documentary progression through Discovery, BA, SD and EIRA. No external legal/scientific sign-offs are inferred.

**Read this correctly:** *Documented evidence* = reproduced source-frame observations or historical records. *Design guardrail* = conservative engineering rule adopted for safe planning, not an institution-approved medical rule. *Candidate* = scenario / capability awaiting verification. *Blocked* = must not be claimed or implemented in current scope. We group unresolved questions for clarity without changing the original status of any of the 66 requirements or 12 authority gates.


## 1. Architecture outcome in one page

ResistMap has a documented **conditional logical design** for non-clinical AMR research evidence handling. The design preserves source fidelity, scientific uncertainty, reviewer/rights independence and an option-neutral decision. It is **not an implementation-ready architecture**: neither O0, I1 nor M1 has been formally selected, and no physical DB, API protocol, deployment topology, AI model or institutional policy has been approved.

**Architecture principle:** the smallest approach that solves a real permitted research workflow is preferred. O0 should remain a fully capable no-build baseline; I1 should remain a small, reversible change; if M1 earns implementation, a lightweight **modular single application** is a conditional complexity preference — **not** a decision to use microservices.

## 2. Options and context boundaries

| Option | Logical execution | Application architecture commitment |
|---|---|---|
| O0 | Existing scientific tools, documented SOP, reproducible notebook, attributable evidence ledger and qualified human review. | No new FE/BE application required. |
| I1 | One bounded observed O0 problem resolved through a template, small helper or selected integration. | Determine the minimum only after benchmark. |
| M1 | Optional evidence-first case research workbench with original-source references, uncertainty and human review. | Single lightweight modular design if selected; do **not** preselect stack, database or deployment. |
| M2 | Genome-based resistance prediction. | **BLOCKED**: no qualified cohort/genomic feature data, signed target or validation. |
| Track B | Temporal research-level surveillance / signal detection. | **DEFERRED**, no alerts in selected scope. |

**External context:** researcher / PI; qualified microbiologist; source lab / source curator; AI/Data and bioinformatician; data steward / rights authority; independent evaluator; Product Owner and maintainer. BV-BRC, NCBI, CARD/RGI, AMRFinderPlus, Pathogenwatch and other tools are **ecosystem possibilities**, not proven live integrations. A candidate arrow in a context drawing is not an authorized data exchange.

## 3. System context and core separations

The critical boundaries are: **original provider record** != **candidate identity claim** != **scientific interpretation** != **review decision** != **permission to disclose**. Each has independent meaning, provenance and authority. A source observation is not overwritten by reviewer annotation; a saved research note is not automatically a scientific signoff; a completed report is not necessarily a shareable report.

![System Context (candidate M1, from original SD-02)](../Visuals/SD02_Candidate_Context.png)

The figure illustrates possible relationships; all interfaces and roles are conditional. No validated one-to-one source cardinality is implied.

## 4. Conceptual data/information model — not a physical ERD

The candidate information objects are source dataset/release, source record, opaque identifier claim, candidate identity linkage and its uncertainty, AST observation (raw MIC / SIR / method / standard / time), genome/assembly/sequence accessions where actually known, evidence context, researcher interpretation, review note, dispute, correction reference, allowed-use context and report disclosure result. Linkages must support **unknown/ambiguous/no match** and avoid asserted biological cardinality until source owners confirm them.

![Conceptual scientific information boundaries (SD-03)](../Visuals/SD03_Candidate_Conceptual_Information_Map.png)

**Defensive design invariants for further drafting** (not a formal lab policy):

- Source Genome IDs and source keys stored/transported as opaque strings, never floats; preserve literal trailing zeroes.
- No fuzzy, zero-stripping or numeric-cast “repair” of authoritative linkage.
- Original AST value, inequality, compound unit, phenotype, method, standard/year and source release kept distinct from normalized candidates.
- Evidence absence, source unavailability, permission denial, not-comparable and identity uncertainty are **different outcomes**.
- The same genome–drug grouping does not establish one independent biological test or isolate.
- Source record corrections require original source authority; review annotations use a separate provenance trail.

## 5. Conditional M1 logical building blocks

| Logical block | Single clear responsibility | Key dependency / boundary |
|---|---|---|
| **M1-L01 Research Case** | Define research question, scope and context. | No clinical interpretation or implied source validity. |
| **M1-L02 Source Evidence & Provenance** | Reference original source record/release, retrieval and evidence modalities. | Provider remains source-of-truth, rights must permit access. |
| **M1-L03 Identity Investigation** | Represent candidate links and evidence for/against them. | Cannot silently certify isolate/AST linkage. |
| **M1-L04 Scientific Evidence Presentation** | Present AST/MIC/genomic evidence faithfully with uncertainty. | Does not auto-transform unsupported phenotypes. |
| **M1-L05 Review Notes & Dispute Trail** | Keep human review, non-conclusions, disagreement and rationale. | Note != authorized scientific correction/signoff. |
| **M1-L06 Research Output & Disclosure** | Assemble research-only presentation and check permitted distribution. | Rendered report != permission to export. |

These are **logical responsibilities**, not six network services or six database schemas. A future implementation may combine them inside one process. O0 may satisfy corresponding responsibilities through existing tools, SOPs and reproducible files.

![Conditional M1 logical composition (SD-04)](../Visuals/SD04_M1_Logical_View.png)

## 6. Runtime scenarios and review lifecycle

The original SD-05 includes 13 candidate walkthroughs and 5 sequence diagrams plus activity/state views. Key user-observable examples are: permitted evidence lookup; ambiguous ID preventing verified comparison; source AST correction without rewriting prior releases; review disagreement and explicit non-conclusion; rights-denied export; source-version drift; unavailable provider and missing testing method.

**Do not collapse to one Approved/Rejected flag.** Separate: source availability, identity status, AST comparability, interpretation disposition, reviewer scope, rights eligibility, disclosure decision and evidence/release currency. States should be labeled candidate until an approved owner and workflow exist. No workflow engine, queue technology or state table is authorized by this diagram.

## 7. Interface and semantic contract boundaries

The original SD-06 defines **10 candidate semantic contract families**, covering research context, source references, candidate identity claims, AST evidence, interpretation/review, correction history, disclosure and uncertainty, as well as option-evaluation/scoping interfaces. They map 18 earlier candidate logical interactions. The word *contract* means **meaning and failure behavior** here, not signed HTTP/OpenAPI or a promise of live APIs.

| Conceptual contract topic | Contract must distinguish | Fail-safe behavior |
|---|---|---|
| Original evidence and release | Provider, record URI/release, observed field values. | Source missing != scientific negative. |
| Identity claim | Raw IDs, supporting source claims, uncertainty/conflict. | Candidate match != verified isolate. |
| AST observation | Phenotype vs measurement, raw MIC, unit, comparator, standard/year. | Unknown method/standard != reliable reclassification. |
| Human interpretation | Reviewer identity/authority and specific attributed note. | Note != source correction / signed scientific conclusion. |
| Disclosure | Purpose-specific rights and permitted audience. | Generated content != approved export. |
| Corrections/version change | Original record, new release, audit trail and date types. | No silent replacement of prior observations. |
| Failure outcome | Not found in inspected source vs unavailable vs denied vs unresolved. | Never return forced success / forced resistance label. |

**No protocol binding:** transport mechanism, endpoint shapes, identity/auth implementation, persistence and retries are part of the later selected-option FE/BE architecture, and cannot be guessed from a conceptual contract.

## 8. Security, reliability and operational quality

Security is not only account login. The system must avoid unauthorized data use/disclosure; preserve scientific evidence integrity; track who asserted each interpretation and with which authority; and protect host/patient-related metadata. Candidate SD-07 coverage includes privacy/data minimization, access boundaries, auditability, source-version drift, recovery, error reporting, sustainability, accessibility and research report clarity.

**Conservative possible engineering choices** (not decisions): local-first/synthetic-only demo, no unnecessary cloud replication, configurable retention only after rights signoff, role-scoped drafts, audit-friendly source references, and a small deployment footprint. **Do not** invent p95 latency, SLA %, throughput, audit-retention period, storage provider or risk score. Establish measurable quality-attribute scenarios when real users, data and scope are known.

## 9. AI Architecture boundary — high priority before any prediction

AI/Data can presently design the *scientific feasibility and provenance process* rather than a production ML service:

1. Confirm specific permitted source releases and full-text opaque original IDs (source hashes and lineage).
2. Independently resolve/reject identity links across genome/BioSample/SRA/assembly/AST; record ambiguity and cardinality.
3. Define AST raw value, testing standard/method/year, phenotype and comparability semantics with a qualified microbiologist.
4. Inspect what true genomic inputs actually exist: sequences, resistance-gene or variant features, QC and related release/version information.
5. Define a prospective research target, leakage-aware sampling and time/lineage splits **only after** eligible data and qualified authority exist.
6. Compare against credible tools and baselines; report uncertainty and negative results.

**Not allowed to claim today:** a trained resistance model, validated model accuracy, calibrated patient-level prediction, evidence behind a predicted alert, independent isolate training sample counts or active surveillance. M2 remains blocked, Track B deferred.

## 10. Handoff to Frontend / Backend / AI / QA / Delivery

### Frontend documentation: candidate contents

Researcher persona/task flows (observed vs hypothetical); accessible evidence-source and release views; raw AST/MIC presentation; identity ambiguity, not-comparable and denied/unavailable states; review/dispute UI; research-only wording; comprehension tests and prohibition of falsely confident labels. A synthetic mockup is safe as an *exploration*, not as validated UI.

### Backend documentation: candidate contents

Data-source eligibility and permission ledger; original-vs-derived evidence and correction-history contracts; source identifier handling; candidate identity and review semantic models; denied/unknown/failure outcomes; version/reference integrity; traceability tests; incident handling and deployment boundaries. **Do not settle actual ERD, DB primary keys, provider API endpoints, IAM or retention policy until authorized.**

### AI/Data architecture documentation: candidate contents

Dataset manifest, source ID audit, research/label eligibility, provenance lineage, genome-feature inventory, comparable AST rubric with reviewer, reproducible research baseline and data leakage risk plan. Model serving, retraining, calibration and drift monitoring are later optional layers **only if M2 gains scientific and product approval**.

### Integrated implementation planning

After a selected option is authorized, map a small user-visible vertical slice to testable contracts, resource limits, FE/BE/AI responsibilities, negative tests and rollback; confirm cost, maintenance, data permissions and scientific review obligations. **Implementation GO is a separate signed release**, not a consequence of this document.

## 11. Architecture assurance and known gaps

The source SD-08 review documented 20 cross-stage findings, 13 architectural drivers, 16 SD-07 quality scenarios and a direct coverage gap **AD-10 / AF-12**: real researcher workflow/comprehension lacks a directly linked executed quality scenario. EIRA-04 prepared eight researcher task scenarios but executed **zero real sessions**. The gap remains open.

The 66 source requirements, 32 acceptance scenarios, 12 authority gates and 39+21 separate change queues are not converted into passed tests. The SD package is consistent **as a documentary exploratory design**, not scientifically validated or implementation ready.

## 12. Decision bundles and implementation release conditions

| Decision bundle | Single review question | Accountable reviewer (to be confirmed) | Evidence for closure | Preserved gate links |
|---|---|---|---|---|
| **D1 — Intended research setting and permitted use** | Who is the actual research sponsor and what purpose, data rights, privacy and sharing permissions apply? | Data steward / institution / rights holder | Signed purpose-and-rights record; restricted dataset inventory | GATE-01; GATE-02 |
| **D2 — Data identity and scientific interpretation** | Can the source identify Genome / BioSample / SRA / AST observations faithfully, and how are MIC/SIR conflicts reviewed? | Source curator + AI/Data + qualified microbiologist | Original full-string re-export, join audit and approved scientific rubric | GATE-03; GATE-04; GATE-05 |
| **D3 — Real researcher need and O0 benchmark** | Which real recurring research tasks are poorly handled by competent existing tools + SOP? | Research participants / independent reviewer / Product Owner | Permitted user sessions, same-case benchmark, comprehension and cost evidence | GATE-07; related scientific gates |
| **D4 — Product option and bounded build scope** | Should we use O0, narrowly improve to I1 or build evidence-first M1? | Product Owner with affected user/science advisers | Fair comparison decision and minimal in/out scope, including a no-build result | GATE-07; GATE-08; GATE-09 |
| **D5 — Executable requirements and delivery decision** | Which requirements, acceptance criteria, owners, budget and risk controls are actually signed for a selected option? | Product Owner / BA / QA / engineering / institutional approvers | Versioned selected-option SRS, acceptance thresholds, rights and release approvals | GATE-06; GATE-10; GATE-11; GATE-12 |


**Gate A:** select evidenced software scope, obtain selected-option requirement subset and rights/science/user evidence, then authorize detailed FE/BE/AI documentation. **Gates B/C:** independently review FE/BE architectures and reconcile shared contracts. **Gate D:** approve implementation after integrated tests/risks/operations and Product Owner + required external approvals. At EIRA-07 all eight Gate A prerequisites remain `NOT_CLEARED`, and Gate D is `NO-GO`.


## Controlled references and traceability

The historical source archive remains authoritative for detailed identifiers and unresolved statuses. This consolidated document is a **navigation and planning layer**, not a silent edit to the source registers.

- `ResistMap_Final_Product_Discovery_v1.2_Documentary_Baseline.zip` — final Discovery source; particularly `final_documents/01`, `02`, `03`, `04`, `05`, `06` and `09`.
- `ResistMap_Final_Business_Analysis_v1.0_Documentary_Handoff.zip` — final BA source; especially `final_documents/01`, `03`, `04`, `07`, `09`, `10`, `11`, `12` and the original CSV registers.
- `ResistMap_Final_System_Design_v1.0.zip` — final SD source; `01_final_reference/01_FINAL_SYSTEM_DESIGN_REFERENCE.md`, original SD-01 through SD-08 and SD09 controlled registers.
- `ResistMap_EIRA_07_Final_Readiness_and_FE_BE_Handoff_v0.1.zip` — separate evidence-readiness closure context; Gate A / D remain uncleared.

The original proposal was authored in October 2026; the documented source audit and later baselines were dated November 9, 2026. Statements in the proposal about working predictive/early-warning capabilities are **original vision**, not verified built capability.

