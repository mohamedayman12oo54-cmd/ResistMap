# ResistMap — Final Consolidated Business Analysis

**Edition:** v2.0 · **As-of:** 9 November 2026 · **Source baseline:** BA v1.0 · **Audience:** Product, researchers, FE/BE/AI, QA and delivery planning


**Document status:** Final consolidated **documentary reference** for discussion and downstream *conditional* architecture preparation. This edition supersedes neither source scientific observations nor source rights decisions, and is **not** an executable SRS, an institutional sign-off, or an implementation approval. The Product Owner approved documentary progression through Discovery, BA, SD and EIRA. No external legal/scientific sign-offs are inferred.

**Read this correctly:** *Documented evidence* = reproduced source-frame observations or historical records. *Design guardrail* = conservative engineering rule adopted for safe planning, not an institution-approved medical rule. *Candidate* = scenario / capability awaiting verification. *Blocked* = must not be claimed or implemented in current scope. We group unresolved questions for clarity without changing the original status of any of the 66 requirements or 12 authority gates.


## 1. Business analysis decision summary

ResistMap addresses a **research-evidence accountability problem**, not an authorized clinical process. The possible business change is a better way for qualified researchers to link, inspect, review and communicate AST/genomic evidence while preserving original records, uncertainty, privacy and decision authority. The current BA documentation is complete as an analysis package; a selected build and binding stakeholder requirement set have **not** been approved.

**Canonical controlled inventory:** 20 candidate needs; 20 gaps; 14 desired outcomes; 15 proposed measures; 66 draft requirements; 32 unexecuted acceptance scenarios; 39 unapplied change proposals; 151 inherited BA issues with individually preserved statuses; 12 unsigned authority gates; 22 candidate data issues and 21 candidate requirement deltas held separately. W0–W3 are investigative review waves **not** implementation priority.

This v2.0 consolidates descriptions for downstream readers but **does not alter** any of those source IDs, counts, statuses or approvals. The CSV source registers are included unchanged in the accompanying package.

## 2. Problem, business value and constraints

**Need hypothesis:** current qualified research may incur effort reconstructing the lineage between disparate AST, genome, sequencing and analysis outputs. The provided CSV audit does establish actual source-integrity and scientific-context defects. However, that **does not** establish a measured institutional workflow bottleneck, product demand, a business sponsor or willingness to pay.

**Desired outcome:** a permitted research question can be investigated with record-level source lineage, exact original observations, visible linkage uncertainty, accurate scientific-method context, attributable review, defensible non-conclusions and controlled communication. This outcome is **option-neutral**: O0 may satisfy it with existing tooling and human processes.

## 3. Stakeholders, responsibility and authority

| Role (not formally appointed) | Candidate responsibility | Must not be assumed |
|---|---|---|
| AMR researcher / PI | Frame case, study task, interpret within competence, review research output. | Institutional delegation or scientific approval merely from job title. |
| Bioinformatician / AI-Data | Track assemblies/BioSamples/SRA, audit IDs, QC, reproducibility. | Unilateral authority to reclassify lab AST or change source rights. |
| Qualified microbiologist | Evaluate test comparability, MIC/SIR limits and bounded interpretation. | Ability to overwrite source-lab test reports. |
| Original laboratory/source curator | Authentic original AST records, test metadata and formal correction chain. | Product roadmap / implementation authorization. |
| Data steward / rights holder / legal | Purpose-specific access, host metadata privacy, retention and sharing. | ML model validity or clinical science certification. |
| Product Owner / BA | Scope choices, evidence-based prioritization, change/release decisions. | Scientific, source-data or legal permissions by declaration. |
| QA / independent evaluator | Test design, reproducibility, adverse examples and evidence recording. | Unexecuted scenarios being equivalent to test passes. |

## 4. Current-state reference journey and target outcome

**As-Is status: hypothetical reference, not an observed institutional workflow.** A researcher frames a question, checks legitimate sources, locates records, verifies candidate identity links, inspects AST method and standards, considers available genomic findings, records uncertainty, seeks human review and communicates within permitted limits. No target institution was observed performing those exact steps.

**To-Be objective:** allow the same process to be evidence-traceable, correctable and reviewable, whether fulfilled by O0, a narrow I1 improvement or a justified M1 workbench. Critical exceptions: missing source, source provider unavailable, ambiguous Genome ID, missing AST phenotype, compound MIC, conflicting results, absent reviewer, denied sharing rights and revised source release.

## 5. Information semantics and business rules

| Condition | Candidate safe disposition; **not a validated lab policy** | Decision authority to confirm |
|---|---|---|
| Source rights unknown/denied | No unpermitted processing, hosting or external disclosure. | Rights owner / institution / legal. |
| Genome ID ambiguous/collided | Preserve all original strings; do not create verified isolate/AST linkage. | Source curator / Bioinformatics / Science. |
| `<=8/4` or `==6` MIC text | Preserve raw value, comparator, compound form and units. | Source lab + microbiologist for interpretation. |
| Standard/year absent | Report missing provenance; no universal S/I/R remap. | Qualified microbiologist. |
| Contradictory AST categories | Preserve competing observations; represent non-comparability / review pending. | Lab/source curator + scientific reviewer. |
| No qualified reviewer | Note may remain researcher commentary; no scientific signoff claim. | PI/institution delegated reviewer. |
| Data release changed | Keep prior reference and correction history distinguishable. | Source curator, reviewer and rights authority. |
| Report export not permitted | Return blocked/denied outcome; do not silently publish. | Rights holder/institution. |
| M2 features / target absent | No model training/prediction feasibility claim. | AI/Data + scientific authority. |

**Scientific distinctions to retain in FE/BE/AI:** reported AST observation vs interpreted phenotype; source ID vs candidate linkage; genome determinant vs phenotype; retrieval date vs sampling or test date; reviewer note vs laboratory correction; internal research evidence vs externally distributable report.

## 6. Requirements: explicit source status and design-filtering

The **66 original requirement records remain unapproved for implementation**, including their original titles, statuses and owners. We reduce reading complexity by keeping three **views**, not changing the underlying source register:

1. **31 option-neutral outcome/quality/stakeholder requirements:** planning constraints and evaluation goals that apply even under O0.
2. **25 M1-only functional candidate requirements:** relevant only if M1 becomes a selected software build.
3. **4 option-comparison process candidates + 6 conditional transition requirements:** governance and study work; not automatically frontend/backend product features.

### Full canonical requirement index — scope mapping, not an approval record

| ID | Category | Source scope | Source title |
|---|---|---|---|
| `BR-01` | BUSINESS | OPTION_NEUTRAL | Research-only, bounded intended use |
| `BR-02` | BUSINESS | OPTION_NEUTRAL | Reconstructable evidence |
| `BR-03` | BUSINESS | OPTION_NEUTRAL | No forced conclusion |
| `BR-04` | BUSINESS | OPTION_NEUTRAL | Defensible case eligibility |
| `BR-05` | BUSINESS | OPTION_NEUTRAL | Accountable expert research review |
| `BR-06` | BUSINESS | OPTION_NEUTRAL | Evidence-based option selection |
| `BR-07` | BUSINESS | OPTION_NEUTRAL | Responsible sharing |
| `BR-08` | BUSINESS | OPTION_NEUTRAL | Correctable scientific lineage |
| `SR-01` | STAKEHOLDER | OPTION_NEUTRAL | Researcher evidence context |
| `SR-02` | STAKEHOLDER | OPTION_NEUTRAL | Bioinformatician linkage clarity |
| `SR-03` | STAKEHOLDER | OPTION_NEUTRAL | Laboratory method fidelity |
| `SR-04` | STAKEHOLDER | OPTION_NEUTRAL | Scientist non-conclusion |
| `SR-05` | STAKEHOLDER | OPTION_NEUTRAL | Review authority clarity |
| `SR-06` | STAKEHOLDER | OPTION_NEUTRAL | Rights holder control |
| `SR-07` | STAKEHOLDER | OPTION_NEUTRAL | Independent reproducibility |
| `SR-08` | STAKEHOLDER | OPTION_NEUTRAL | Workload transparency |
| `SR-09` | STAKEHOLDER | OPTION_NEUTRAL | Research communication comprehension |
| `SR-10` | STAKEHOLDER | OPTION_NEUTRAL | Source correction channel |
| `SR-11` | STAKEHOLDER | OPTION_NEUTRAL | Meaningful comparison decision |
| `FR-01` | FUNCTIONAL | M1_ONLY_CANDIDATE | Define bounded research case |
| `FR-02` | FUNCTIONAL | M1_ONLY_CANDIDATE | Expose case eligibility decision |
| `FR-03` | FUNCTIONAL | M1_ONLY_CANDIDATE | Retain data provenance references |
| `FR-04` | FUNCTIONAL | M1_ONLY_CANDIDATE | Differentiate evidence modality |
| `FR-05` | FUNCTIONAL | M1_ONLY_CANDIDATE | Display candidate isolate crosswalk |
| `FR-06` | FUNCTIONAL | M1_ONLY_CANDIDATE | Represent linkage uncertainty |
| `FR-07` | FUNCTIONAL | M1_ONLY_CANDIDATE | Preserve AST observations |
| `FR-08` | FUNCTIONAL | M1_ONLY_CANDIDATE | Preserve MIC precision |
| `FR-09` | FUNCTIONAL | M1_ONLY_CANDIDATE | Represent test context |
| `FR-10` | FUNCTIONAL | M1_ONLY_CANDIDATE | Avoid unapproved reinterpretation |
| `FR-11` | FUNCTIONAL | M1_ONLY_CANDIDATE | Present genomic findings separately |
| `FR-12` | FUNCTIONAL | M1_ONLY_CANDIDATE | Declare missing evidence |
| `FR-13` | FUNCTIONAL | M1_ONLY_CANDIDATE | Present comparability review |
| `FR-14` | FUNCTIONAL | M1_ONLY_CANDIDATE | Capture discordance without diagnosis |
| `FR-15` | FUNCTIONAL | M1_ONLY_CANDIDATE | Capture bounded research interpretation |
| `FR-16` | FUNCTIONAL | M1_ONLY_CANDIDATE | Represent unresolved review dispute |
| `FR-17` | FUNCTIONAL | M1_ONLY_CANDIDATE | Separate review from signoff |
| `FR-18` | FUNCTIONAL | M1_ONLY_CANDIDATE | Support independent case reconstruction |
| `FR-19` | FUNCTIONAL | M1_ONLY_CANDIDATE | Assess export eligibility |
| `FR-20` | FUNCTIONAL | M1_ONLY_CANDIDATE | Label research-only reports |
| `FR-21` | FUNCTIONAL | M1_ONLY_CANDIDATE | Capture corrections as distinct records |
| `FR-22` | FUNCTIONAL | M1_ONLY_CANDIDATE | Show reference release context |
| `FR-23` | FUNCTIONAL | M1_ONLY_CANDIDATE | Capture unresolved critical metadata |
| `FR-24` | FUNCTIONAL | M1_ONLY_CANDIDATE | Preserve measured versus claimed dates |
| `FR-25` | FUNCTIONAL | EVALUATION_PROCESS_CANDIDATE | Keep option-comparison observations |
| `FR-26` | FUNCTIONAL | EVALUATION_PROCESS_CANDIDATE | Preserve case inclusion/exclusion reasons |
| `FR-27` | FUNCTIONAL | EVALUATION_PROCESS_CANDIDATE | Compare alternatives on shared cases |
| `FR-28` | FUNCTIONAL | EVALUATION_PROCESS_CANDIDATE | Record non-build conclusion |
| `FR-29` | FUNCTIONAL | M1_ONLY_CANDIDATE | Control lifecycle of candidate interpretation |
| `QR-01` | QUALITY | OPTION_NEUTRAL | Scientific faithfulness |
| `QR-02` | QUALITY | OPTION_NEUTRAL | Provenance completeness |
| `QR-03` | QUALITY | OPTION_NEUTRAL | Identity integrity |
| `QR-04` | QUALITY | OPTION_NEUTRAL | Scientific uncertainty safety |
| `QR-05` | QUALITY | OPTION_NEUTRAL | Authorization and rights control |
| `QR-06` | QUALITY | OPTION_NEUTRAL | Independent review accountability |
| `QR-07` | QUALITY | OPTION_NEUTRAL | Review effort and latency |
| `QR-08` | QUALITY | OPTION_NEUTRAL | Operating sustainability |
| `QR-09` | QUALITY | OPTION_NEUTRAL | Research report clarity |
| `QR-10` | QUALITY | OPTION_NEUTRAL | Correction auditability |
| `QR-11` | QUALITY | OPTION_NEUTRAL | Usability and accessibility |
| `QR-12` | QUALITY | OPTION_NEUTRAL | Source interoperability without assumed accuracy |
| `TR-01` | TRANSITION | CHANGE_CONDITIONAL | Scientific review SOP handover |
| `TR-02` | TRANSITION | CHANGE_CONDITIONAL | Permitted data onboarding |
| `TR-03` | TRANSITION | CHANGE_CONDITIONAL | Baseline study preparation |
| `TR-04` | TRANSITION | CHANGE_CONDITIONAL | Researcher training and labeling |
| `TR-05` | TRANSITION | CHANGE_CONDITIONAL | Version change and correction handling |
| `TR-06` | TRANSITION | CHANGE_CONDITIONAL | Deployment/no-build decision handover |


**Implementation approval granted by this reorganization: zero.** The original requirements register is the source of complete statements, evidence level, dependencies and authority fields. No v2.0 text supersedes it.

## 7. Acceptance and test readiness

The **32 BA08 Given/When/Then scenarios are unexecuted**; other proposed checks for business, quality and transition requirements also have no executed evidence. A concise preimplementation assurance set should include:

1. Colliding Genome ID strings cannot create authoritative one-to-one biological relationships.
2. Opaque IDs round-trip as original strings, including trailing zeros.
3. Absent phenotype remains absent; observation count is not an isolate count.
4. Compound/inequality MIC and units display exactly as sourced.
5. Contradictory AST observations stay distinct without unsupported “lab error” labels.
6. Missing standard/year is visibly not-comparable or review-needed.
7. Genomic findings are not merged with measured phenotype as if interchangeable.
8. Research reviewer notes do not mutate source-lab observations.
9. Unapproved export/rights yields a denied outcome.
10. Scientific uncertainty may produce defensible non-conclusion.
11. O0 can win against I1/M1 on equivalent authorized tasks.
12. M2 and Track B do not appear as active predictions or public-health alerts.

All numerical acceptance thresholds and scientific dispositions require qualified authorization before formal execution. A synthetic UI or unit test can validate software handling only, not the underlying science.

## 8. Change control without false reduction in unresolved work

**39** BA09 proposed changes remain unapplied; **21** separate data-driven requirement deltas remain candidates; **22** data issue candidates remain separate from **151** original BA issues. The two change queues overlap in 13 requirement IDs according to the EIRA-06 review, **not** proof of duplicate change content. Each later accepted change requires evidence, an owner, impact on source requirement/diagram/acceptance test, and a versioned release. Never add 39+21 changes to get “60 approved changes,” or 66+21 to get an authorized “87 requirements.”

For an eventual selected option, create a **subset baseline** from the 66 (plus individually adjudicated changes) and explicitly record what is **not applicable**, **deferred**, **candidate**, or **approved by authorized stakeholders**. Do not relabel the original register.

## 9. Twelve preserved authority gates

| Gate | Decision question | Original status | Approval basis still required |
|---|---|---|---|
| `GATE-01` | Research-only vs clinical misuse boundary | `NOT_SIGNED` | Qualified interpretation and non-clinical communication policy |
| `GATE-02` | Rights for access, processing, hosting and export | `NOT_CONFIRMED` | Source- and purpose-specific documented permissions |
| `GATE-03` | Isolate–genome–AST linkage and usable cohort | `NOT_EXECUTED` | Independent join and source provenance audit |
| `GATE-04` | AST/MIC/SIR and evidence comparability rules | `NOT_APPROVED` | Standard/version-specific reviewed interpretation rubric |
| `GATE-05` | Scientific review and institutional signoff | `NOT_CONFIRMED` | Actual role delegation, permissions and dispute policy |
| `GATE-06` | Quality and acceptance thresholds | `NOT_SET` | Pre-registered scientifically credible measures; baseline and negative tests |
| `GATE-07` | Real representative researcher workflow | `NOT_EXECUTED` | Observed permitted use cases and confirmed current state |
| `GATE-08` | Fair option choice O0/I1/M1 | `NOT_EXECUTED` | Matched case evaluation + total resource view |
| `GATE-09` | Scope and exclusion M2 and Track B | `EXCLUDED_PENDING_APPROVAL` | Separate formal change decision and gate evidence |
| `GATE-10` | Versioning, change approval and notification ownership | `NOT_CONFIRMED` | Governance agreement and concrete signoff routes |
| `GATE-11` | Transition readiness, sponsor and support burden | `NOT_CONFIRMED` | Validated transition and maintenance accountabilities |
| `GATE-12` | BA09 wording corrections and classification | `PENDING_39_PROPOSALS` | Approve/reject each change and issue versioned downstream updates |


The authority table is copied in concept from the original `BA10_AUTHORITY_GATES_12.csv`; role assignments and signatures remain unconfirmed. The Product Owner may approve these documents **as discussion references** without signing biological, rights or executable-design gates.

## 10. Five answerable decision bundles instead of 66 conversational questions

| Decision bundle | Single review question | Accountable reviewer (to be confirmed) | Evidence for closure | Preserved gate links |
|---|---|---|---|---|
| **D1 — Intended research setting and permitted use** | Who is the actual research sponsor and what purpose, data rights, privacy and sharing permissions apply? | Data steward / institution / rights holder | Signed purpose-and-rights record; restricted dataset inventory | GATE-01; GATE-02 |
| **D2 — Data identity and scientific interpretation** | Can the source identify Genome / BioSample / SRA / AST observations faithfully, and how are MIC/SIR conflicts reviewed? | Source curator + AI/Data + qualified microbiologist | Original full-string re-export, join audit and approved scientific rubric | GATE-03; GATE-04; GATE-05 |
| **D3 — Real researcher need and O0 benchmark** | Which real recurring research tasks are poorly handled by competent existing tools + SOP? | Research participants / independent reviewer / Product Owner | Permitted user sessions, same-case benchmark, comprehension and cost evidence | GATE-07; related scientific gates |
| **D4 — Product option and bounded build scope** | Should we use O0, narrowly improve to I1 or build evidence-first M1? | Product Owner with affected user/science advisers | Fair comparison decision and minimal in/out scope, including a no-build result | GATE-07; GATE-08; GATE-09 |
| **D5 — Executable requirements and delivery decision** | Which requirements, acceptance criteria, owners, budget and risk controls are actually signed for a selected option? | Product Owner / BA / QA / engineering / institutional approvers | Versioned selected-option SRS, acceptance thresholds, rights and release approvals | GATE-06; GATE-10; GATE-11; GATE-12 |


**Do not interpret “five bundles” as five remaining authority gates.** Every unapproved source item survives in the canonical registers. These are the smallest useful, accountable **conversations** needed to approach a selected-option baseline.

## 11. Downstream handoff obligations

| Consumer | Start now (synthetic / exploratory only) | Must wait for binding selected-option documentation |
|---|---|---|
| Frontend | Draft researcher task flow, accessible uncertainty/no-conclusion states, report comprehension task cards. | Final screen inventory, role permissions, claims text, approved acceptance criteria. |
| Backend | Candidate contract fields, original evidence versioning ideas, identity ambiguity fixtures, rights-denied outcomes. | Physical schema/cardinalities, live ingestion, API contracts, auth policy and operational targets. |
| AI / Bioinformatics | Original source audit plan, exact-ID source re-export, MIC/source-standards rubric proposal, genome feature gap documentation. | Model target/features, training pipeline, validated labels, production predictions. |
| QA / Research | Synthetic negative tests, user evaluation protocol and requirement traceability. | Numeric thresholds, official test execution, validation conclusions. |
| Implementation | Team planning and comparative effort estimates only. | Build choice, executable scope/SRS, rights and scientific permissions, integrated FE/BE/AI review and GO. |

### The release sequence

Evidence-backed option choice → explicit minimum scope → versioned approved selected-option subset + tests → Gate A authorization → coordinated FE/BE/AI detailed documentation → Gate B/C integrated review → Gate D Implementation GO. **No automatic jump** from an approved PDF to deployable software.


## Controlled references and traceability

The historical source archive remains authoritative for detailed identifiers and unresolved statuses. This consolidated document is a **navigation and planning layer**, not a silent edit to the source registers.

- `ResistMap_Final_Product_Discovery_v1.2_Documentary_Baseline.zip` — final Discovery source; particularly `final_documents/01`, `02`, `03`, `04`, `05`, `06` and `09`.
- `ResistMap_Final_Business_Analysis_v1.0_Documentary_Handoff.zip` — final BA source; especially `final_documents/01`, `03`, `04`, `07`, `09`, `10`, `11`, `12` and the original CSV registers.
- `ResistMap_Final_System_Design_v1.0.zip` — final SD source; `01_final_reference/01_FINAL_SYSTEM_DESIGN_REFERENCE.md`, original SD-01 through SD-08 and SD09 controlled registers.
- `ResistMap_EIRA_07_Final_Readiness_and_FE_BE_Handoff_v0.1.zip` — separate evidence-readiness closure context; Gate A / D remain uncleared.

The original proposal was authored in October 2026; the documented source audit and later baselines were dated November 9, 2026. Statements in the proposal about working predictive/early-warning capabilities are **original vision**, not verified built capability.

