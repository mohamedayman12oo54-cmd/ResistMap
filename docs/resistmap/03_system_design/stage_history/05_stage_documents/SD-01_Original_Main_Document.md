# ResistMap — SD-01 Architecture Intake, Design Scope & Drivers

**Document ID:** RM-SD-01-001  |  **Version:** 1.0  |  **Date:** 2026-11-09 (Africa/Cairo)
**Status:** ANALYSIS DOCUMENTARY COMPLETE — pending Product Owner review/acceptance; **not implementation-ready**
**Phase authorization:** the Product Owner explicitly approved the nine-step roadmap and requested SD-01 in this conversation. This authorizes this analysis step only; it does not approve a product option, data processing, source correction, institutional workflow, deployment or implementation.
**Next stage:** SD-02 is **not started**; requires Product Owner approval of SD-01.
**Use:** architecture intake baseline and controlled design questions, not a signed system specification.

## 1. Executive architecture conclusion

ResistMap is currently an evidence-sensitive **research-support opportunity** in antimicrobial resistance (AMR), not an approved clinical decision system and not an authorized genomic prediction or surveillance implementation. The current discovery and BA packages are controlled *documentary* baselines with substantial scientific, institutional, rights and user-value holds [SRC-04, SRC-08, SRC-15].

**The engineering outcome of SD-01 is to protect future design choices:** work on option-neutral context and source/data semantics may proceed; work that presupposes selected M1, valid genome–AST joins, authorized laboratory interpretation, permitted processing, or a model-ready input/target must remain candidate or held. The architecture objective is evidence-based design, not maximum system size.

**Decision today:** retain O0 (existing tools plus competent SOP/notebook, including no-build), I1 (narrow improvement), and M1 (conditional evidence-first workbench) as competing directions. **Do not select** O0, I1, M1 or a technology stack in SD-01. M2 prediction is blocked and Track B surveillance/early-warning deferred [SRC-06, SRC-11, SRC-19].

## 2. Source hierarchy, review coverage and interpretation rules

### 2.1 Source inventory reviewed

| ID | Source (within delivered files) | Proper evidentiary use |
|---|---|---|
| SRC-01 | `Direct owner approval in current conversation (2026-11-09)` | Authorizes SD-01 analysis under roadmap; does not select an option or permit implementation. |
| SRC-02 | `ResistMap_System_Design_Roadmap_v0.1.md §1–6` | Defines SD-01 deliverables, non-implementation constraint and approval cadence. |
| SRC-03 | `system-design-skill/SKILL.md §§3–5,7–9` | Architecture reasoning method, driver/quality templates, traceability, proportionate artifacts. |
| SRC-04 | `Product Discovery v1.2 / final_documents/01_DISCOVERY_FINAL_MASTER.md` | Current documentary problem framing, option boundaries and status. |
| SRC-05 | `Product Discovery v1.2 / final_documents/03_DATA_FEASIBILITY_AND_CRITICAL_CORRECTIONS.md` | Audited source-frame statistics, identity/MIC/AST gaps, prohibitions and limits. |
| SRC-06 | `Product Discovery v1.2 / final_documents/04_PRODUCT_OPTIONS_AND_BOUNDARIES.md` | O0 / I1 / M1 candidate status, M2 and Track B boundaries. |
| SRC-07 | `Product Discovery v1.2 / final_documents/05_VALIDATION_PLAN_AND_SUCCESS_CRITERIA.md` | Validation gates V1–V10; validation not executed; target metrics unset. |
| SRC-08 | `Business Analysis v1.0 / final_documents/01_BA_FINAL_EXECUTIVE_BASELINE.md` | BA documentary release, counts, no implementation approvals. |
| SRC-09 | `Business Analysis v1.0 / final_documents/03_INFORMATION_AND_DATA_CONTEXT.md` | Candidate conceptual objects, unresolved identity cardinality, source semantics. |
| SRC-10 | `Business Analysis v1.0 / final_documents/04_BUSINESS_RULES_AND_DECISION_GATES.md` | Separates scientific facts, candidate policy and qualified authorities. |
| SRC-11 | `Business Analysis v1.0 / final_documents/06_FUTURE_STATE_AND_OPTION_COMPARISON.md` | Fair option comparison and no-build principle. |
| SRC-12 | `Business Analysis v1.0 / final_documents/07_REQUIREMENTS_BASELINE_STATUS_AND_MODELS.md` | 66 DRAFT requirements; 32 unexecuted acceptance scenarios; 39 unapplied proposals. |
| SRC-13 | `Business Analysis v1.0 / final_documents/10_POST_DATA_AUDIT_CORRECTIONS.md` | 22 separate issue candidates, 21 separate requirement deltas; correction constraints. |
| SRC-14 | `Business Analysis v1.0 / final_documents/11_ROLE_SPECIFIC_SYSTEM_DESIGN_HANDOFF.md` | Candidate roles and their missing authority/signoff, no premature technical commitments. |
| SRC-15 | `Business Analysis v1.0 / final_documents/12_AUTHORITY_HOLD_POINTS_AND_NO_GO.md` | Core no-go restrictions and responsible decision owners. |
| SRC-16 | `Business Analysis v1.0 / canonical_and_overlay_registers/BA_REQUIREMENTS_ORIGINAL_SOURCE_66.csv` | Canonical original 66 requirement IDs/wording/scopes; no edits made. |
| SRC-17 | `Business Analysis v1.0 / canonical_and_overlay_registers/BA_REQUIREMENTS_66_ORIGINAL_DRAFT_STATUS.csv` | Per-requirement not-approved statuses and original approval labels. |
| SRC-18 | `Business Analysis v1.0 / canonical_and_overlay_registers/BA10_AUTHORITY_GATES_12.csv` | Twelve unresolved specialist/authority gates and exact statuses. |
| SRC-19 | `Business Analysis v1.0 / canonical_and_overlay_registers/BA10_OPTION_DECISION_MATRIX.csv` | Original option decision status and no current selection. |
| SRC-20 | `Business Analysis v1.0 / final_documents/13_FINAL_DOCUMENT_QA_SOURCE_PRECEDENCE.md` | Source precedence, historical immutability; formal Final BA Audit not run. |
| SRC-21 | `ResistMap_Proposal.pdf (October 2026; pp. 1–6)` | Historical predictive/surveillance vision and candidate team; not current approved MVP. |

### 2.2 Precedence and evidence taxonomy

1. **Measured file facts**: rely on the preserved AI/Data audit for statements about those three CSV snapshots; original raw CSV rows were **not independently reprofiled by SD-01**, and file statistics do not certify biological identity, licensing or scientific interpretation [SRC-05, SRC-20].
2. **Approval facts**: use explicit Product Owner instructions and original BA status fields for *documentary* status only; approval of this SD-01 analysis is not an approval of M1 or construction [SRC-01, SRC-08, SRC-17].
3. **Original controlled records**: preserve all 66 requirement IDs, status fields, 151 inherited issue statuses, 39 unapplied BA change proposals and 12 gate statuses; new SD linkages are analyst analysis, never BA record edits [SRC-12, SRC-13, SRC-16–18].
4. **Proposals and past vision**: the October proposal and candidate workflows/requirements are historic or provisional input, not proof of target user adoption, lab policies or deployment need [SRC-04, SRC-14, SRC-21].

**Archive integrity check run in SD-01:** 63 PD and 103 BA files passed extracted-byte SHA256/size comparisons with their archive manifests; ZIP integrity tests passed. This verifies bytes, **not** scientific or institutional truth. Archived nested research-source datasets were not treated as authorized operational inputs.

## 3. Actual starting context and scope posture

### 3.1 Problem, value and users

The documented problem is difficulty in obtaining traceable and scientifically bounded interpretation of heterogeneous genomic and laboratory AST evidence, including provenance, disagreement, missing context and qualified human review. Whether a distinct product materially improves actual researcher work is **unverified**. Candidate roles include AMR researcher, bioinformatician, qualified microbiologist, research PI, original AST laboratory/source curator, data steward/legal/institution and Product Owner; no institution-specific access hierarchy, appointment or actual As-Is process is validated [SRC-04, SRC-08, SRC-14].

### 3.2 Option / authorization matrix

| Direction | Documentary position | SD-01 design posture | Prohibited leap |
|---|---|---|---|
| **O0** — existing tools + qualified SOP/notebook | Approved as a meaningful comparator, not empirically measured | Must remain an independent, potentially winning no-build direction | Claim existing workflow is inadequate without case study |
| **I1** — focused improvement | Conditional alternative to solve a verified residual gap | Explore narrow responsibility and fit in SD-02 | Assume an application/platform is necessary |
| **M1** — evidence-first review workbench | Provisional investigation preference, NOT construction approval | Candidate design only after option/context comparison | Define M1 database, APIs, staff signoffs or workflows as settled |
| **M2** — genomic resistance prediction | Blocked | No model design, target definition, training or inference architecture | Equate present source CSVs with model-ready features/labels |
| **Track B** — surveillance / early warning | Deferred | No alert/surveillance platform or trend denominators | Claim operational risk alerts or epidemiological representation |

### 3.3 Allowed now vs held

| Lane | Permitted work | What must not happen |
|---|---|---|
| **A — Option-neutral design exploration** | Architecture drivers, concept boundaries, opaque identifiers, source provenance questions, failure/negative cases, qualitative quality scenarios, study criteria | Replace BA science/business authority with system assumptions |
| **B — Conditional alternatives** | Evaluate candidate minimal O0/I1/M1 boundary, logical responsibilities and trade-offs if explicitly labeled provisional | Lock stack, deployment, service count, APIs or feature priority without evidence |
| **C — External hold / no-go** | Record missing proof and closure route | Implement joins/corrections, AST reclassification, source import/export, institutional signoffs, clinical reports, M2 predictions or Track B alerts without proper gates |

## 4. Source-backed architectural evidence and consequences

| Recorded fact / documentary finding | What it does and does not establish | Consequence for design |
|---|---|---|
| 62,385 metadata rows (87 cols), 195,795 AMR rows (21 cols), 6,983 SRA crosswalk rows (3 cols) [SRC-05] | File-row counts, **not** verified isolates, cases or longitudinal denominator | No assumed entity cardinality, load pattern or ready training cohort |
| 1,370 collided metadata text Genome ID groups; 1,282 unmatched distinct AMR IDs / 21,991 AMR rows on exact-text matching [SRC-05] | Untrusted identifier linkage in this export; suspected numeric conversion is **not proven** | Preserve opaque IDs; no float parse, zero trim, fuzzy join or automatic biological pairing |
| 913 crosswalk identity flags; 6,983 name–SRA textual alignments [SRC-05] | Name matches do not prove specimen, run or AST event identity | Require authoritative source-level crosswalk and unknown cardinality representation |
| 100,617 measurement-only AMR rows; 73,533 phenotype-only; 21,645 both [SRC-05] | Incomplete heterogeneous phenotypic evidence, not approved ML target | Separate observation from interpretation and missingness |
| 10,166 slash-containing measurement strings; 1,370 values starting `==`; 37,494 missing standard and 84,918 missing standard year [SRC-05] | Measurement and protocol semantics vary; compound values may be non-scalar | Retain raw qualifiers/units/standards; prohibit implicit MIC conversion |
| 239 genome–drug pairs with differing nonempty phenotype; 6,689 exact duplicate AMR rows [SRC-05] | Neither proof of lab error nor authorization to deduplicate | Preserve all original observations; conflicts require source context |
| 143 Egypt-labeled genome metadata records with zero exact AMR matches **in this snapshot** [SRC-05] | Does **not** mean no Egyptian AMR or resistance cases exist | No local-region model or surveillance readiness claim |
| Six historical source-frame measures reproduced; historical 66,984 vs 67,060 derivative records remain unreconciled [SRC-05] | Does not establish independent cohort, labels, correctness or model quality | No model target, leakage-free train split or genomic model gate assumption |
| Original CSV archive holds no source genome sequences, variants or resistance-gene feature tables [SRC-05] | M2 feature feasibility not established; this does not rule out data availability elsewhere | No AI training/inference system in candidate architecture now |
| 66 draft unapproved requirements; 32 unexecuted acceptance scenarios; 39 unapplied original changes; 151 inherited issue statuses; 22+21 new proposed deltas [SRC-08, SRC-12, SRC-13] | Documentary traceability, not implementation authorization or QA completion | Versioned change-control and separate validation gates needed before build |

## 5. Requirements interpretation and coverage

The original BA source contains exactly **66 unique candidate requirements** and zero `Design_Authorization=YES` rows. The SD-01 mapping deliberately adds no new requirements and changes no existing statuses [SRC-16, SRC-17].

| BA source scope | Count | How SD-01 uses it |
|---|---:|---|
| `OPTION_NEUTRAL` | 31 | Context and quality, usable to compare O0/I1/M1 |
| `M1_ONLY_CANDIDATE` | 25 | Conditional M1 behavior, not selected implementation |
| `EVALUATION_PROCESS_CANDIDATE` | 4 | Research option-comparison protocol, not platform scope |
| `CHANGE_CONDITIONAL` | 6 | Transition-only, depending on authorized change option |

Original categories: **8 Business, 11 Stakeholder, 29 Functional/evaluation, 12 Quality, 6 Transition**. The accompanying `SD01_Requirements_to_Drivers_66.csv` records **every original ID**, untouched status and option scope alongside a **new, explicitly non-authoritative, many-to-many design-driver map**. The map does not assign MoSCoW rankings or new acceptance obligations. W0–W3 labels remain original *review waves*, not sprint priority [SRC-12, SRC-16, SRC-17].

**High-impact examples** (original BA IDs): `BR-01` / `SR-09` / `QR-09` → nonclinical scope; `BR-04` / `SR-02` / `QR-03` → uncertain source linkage; `SR-03` / `QR-01` → AST fidelity; `BR-07` / `QR-05` → permitted use; `BR-06` / `SR-11` → option neutrality. `FR-01`–`FR-24`, `FR-29` are **M1-only** conditional behaviors; `FR-25`–`FR-28` are **evaluation-process candidates**. These are BA cross-reference examples, not feature-selection decisions [SRC-16].

## 6. Architecture driver register

**Rating convention:** `CRITICAL / HIGH / MEDIUM` and `LOW / MEDIUM / HIGH` are SD-01 analyst judgments of architectural impact and present uncertainty; they are **not** BA issue severities, Product Owner priorities or scientific risk probabilities. Owners are proposed authority classes, **not appointed people**. Full text lives in `SD01_Driver_Register.csv`.

| Driver | Architectural question / impact | Impact | Uncertainty | Disposition |
|---|---|---|---|---|
| **AD-01** — Nonclinical intended use and research communication | Constrains later reports, disclaimers, export boundaries, display semantics; prohibits certified clinical or treatment behavior. | HIGH | HIGH | `OPEN_AUTHORITY_HOLD` |
| **AD-02** — Fair O0 / I1 / M1 choice including no-build | Forbids premature M1 service/module design; must evaluate baseline and smallest residual fix first. | HIGH | HIGH | `OPEN_OPTION_GATE` |
| **AD-03** — Opaque identity integrity and ambiguous linkage | No physical keys or implicit one-to-one entity assumptions; treat bad joins as quarantined/uncertain. | CRITICAL | HIGH | `OPEN_DATA_BLOCKER` |
| **AD-04** — AST/MIC category and measurement fidelity | Keep raw observations distinct from interpretation, no forced S/I/R transformations or scalar MIC assumptions. | CRITICAL | HIGH | `OPEN_SCIENCE_BLOCKER` |
| **AD-05** — Source rights, privacy, purpose and export boundaries | No presumed data ingestion, processing, cloud upload, distribution or external report API. | CRITICAL | HIGH | `OPEN_RIGHTS_BLOCKER` |
| **AD-06** — Evidence provenance and independent reconstruction | Any later option must preserve source identity, raw versus derived evidence and reproducibility boundary. | HIGH | MEDIUM | `CANDIDATE_WITH_OWNER_HOLD` |
| **AD-07** — Reviewer identity, separation of roles and dispute authority | No presumed signatory roles, approval states, lab correction rights or automated arbitration. | HIGH | HIGH | `OPEN_AUTHORITY_HOLD` |
| **AD-08** — Evidence modality / M2 and Track B scope control | Keep AST/genomic findings/predictions distinct; no deployed prediction or surveillance/alert architecture. | HIGH | LOW | `EXCLUDED_OR_DEFERRED` |
| **AD-09** — Requirements, acceptance and threshold immaturity | Design remains candidate; no implementation-grade SRS or invented SLA/accuracy targets. | HIGH | HIGH | `OPEN_VALIDATION_GATE` |
| **AD-10** — Real researcher workflow and user comprehension | No invented UI navigation, role hierarchy, lifecycle policy or user volumes. | HIGH | HIGH | `OPEN_USER_VALIDATION_GATE` |
| **AD-11** — Corrections, supersession and date semantics | Need version/review lineage and explicit provenance; avoid immutable lab record edits and false temporal metrics. | HIGH | MEDIUM | `OPEN_PROCESS_AUTHORITY` |
| **AD-12** — Operations, human effort, cost and reversibility | Favor least operational commitment; no platform microservices, queue or scale targets before evidence. | MEDIUM | HIGH | `CANDIDATE_NO_NUMERIC_TARGET` |
| **AD-13** — External provider semantics and import interoperability | No fabricated provider API, supported format/version or data-source authority; recover source manifest first. | HIGH | HIGH | `OPEN_SOURCE_DEPENDENCY` |

### Driver ownership and first disproof/validation action

- **AD-01:** Research tool outputs could be misinterpreted as laboratory/clinical advice. **Source:** SRC-04; SRC-08; SRC-15; BR-01; SR-09; QR-09; GATE-01. **Proposed decision/validation authority:** Product Owner + qualified scientific and legal authority (not appointed). **Evidence needed:** Agree nonclinical claims/reader-comprehension protocol; test with authorized actual recipients.
- **AD-02:** M1 is a preferred investigation, not a proven product or permission to build. **Source:** SRC-06; SRC-07; SRC-11; SRC-19; BR-06; SR-11; GATE-08. **Proposed decision/validation authority:** Product Owner with researchers and qualified domain evaluators. **Evidence needed:** Prespecify matched-case study, effort/cost and value measures; choose option only after results.
- **AD-03:** 1,370 collided metadata ID groups and 21,991 AMR rows unmatched on exact text; true isolate relations unresolved. **Source:** SRC-05; SRC-09; SRC-13; SR-02; QR-03; GATE-03. **Proposed decision/validation authority:** AI/Data + original curator + qualified bioinformatician/domain reviewer. **Evidence needed:** Source-side full-text re-export, raw byte provenance, cardinality reconciliation and independent review.
- **AD-04:** Mixed/missing phenotypes; compound MIC values; missing standards/year; conflicting source reports. **Source:** SRC-05; SRC-09; SRC-10; SR-03; QR-01; QR-04; GATE-04. **Proposed decision/validation authority:** Qualified microbiologist and original source laboratory, with AI/Data. **Evidence needed:** Review source-specific methods/standard years; prespecify non-conclusion and negative cases.
- **AD-05:** No authenticated exact-export rights, institution privacy or report release permission. **Source:** SRC-08; SRC-09; SRC-15; BR-07; SR-06; QR-05; GATE-02. **Proposed decision/validation authority:** Data steward/legal/institution and real rights holder. **Evidence needed:** Obtain release/purpose-specific rights, processing, retention and recipient approval before operational data use.
- **AD-06:** Potential scientific assertions need source/version/transformation/reviewer evidence; mandatory evidence set not signed. **Source:** SRC-04; SRC-09; SRC-12; BR-02; SR-07; QR-02. **Proposed decision/validation authority:** Authorized research reviewers + AI/Data + Product Owner. **Evidence needed:** Define minimum evidence set and verify independent reconstructions on permitted study cases.
- **AD-07:** Research interpretation is not lab-result correction and reviewed is not institutionally approved. **Source:** SRC-10; SRC-14; SRC-15; SR-05; QR-06; GATE-05. **Proposed decision/validation authority:** PI/institution, appointed qualified reviewer and original lab where needed. **Evidence needed:** Obtain actual role delegation, escalation, correction channel and disagreement policy.
- **AD-08:** Delivered three CSVs contain no sequence/gene feature inputs for M2; Track B not authorized. **Source:** SRC-04; SRC-05; SRC-06; GATE-09; FR-04; FR-11. **Proposed decision/validation authority:** Product Owner + AI/Data + specialist science. **Evidence needed:** Separate new evidence + scope decision for any M2/Track B change.
- **AD-09:** 66 drafts unapproved; 32 test scenarios unexecuted; 39+21 changes unapplied; numeric thresholds not set. **Source:** SRC-08; SRC-12; SRC-13; GATE-06; GATE-12. **Proposed decision/validation authority:** Product Owner + actual users + qualified validators + QA. **Evidence needed:** Apply authorized change control; prespecify and execute test protocols after domain signoff.
- **AD-10:** No real institutional As-Is observed; use cases are desk-derived hypotheses. **Source:** SRC-04; SRC-07; SRC-14; SR-01; QR-11; GATE-07. **Proposed decision/validation authority:** Authorized target researchers/PI and Product Owner. **Evidence needed:** Observe representative lawful tasks, interview and test comprehension/accessibility with real users.
- **AD-11:** Source correction and reviewer annotation differ; collection time does not equal AST test time. **Source:** SRC-05; SRC-09; SRC-13; BR-08; QR-10; GATE-10. **Proposed decision/validation authority:** Original source owner, institutional/process owner, qualified reviewer. **Evidence needed:** Agree correction provenance, source-date distinctions and replay/reconstruction tests.
- **AD-12:** No measured throughput, financial baseline, maintenance owner or sponsor operating commitment. **Source:** SRC-07; SRC-11; BR-06; QR-07; QR-08; GATE-11. **Proposed decision/validation authority:** Product Owner + sponsor + project engineers and real users. **Evidence needed:** Measure active time/cost on O0 and compare; collect actual load/retention/deployment constraints.
- **AD-13:** Export release/URI/ID provenance and provider capabilities for this exact dataset are unverified. **Source:** SRC-05; SRC-09; SRC-14; QR-12; TR-02. **Proposed decision/validation authority:** Original source provider/curator + AI/Data + rights holder. **Evidence needed:** Confirm exact source releases, allowed access and version behavior, derive tested import boundary.

## 7. Candidate quality scenarios — no invented targets

These are *proposed architecture analysis/validation scenarios*, **not** executed tests, signed acceptance criteria or approved policies. The response column is a cautious candidate expectation to evaluate after the appropriate authority gates. Exact acceptance thresholds are **TBD** with owners.

| Scenario | Trigger / environment | Candidate expected response to test | Measure and owner | Source/driver |
|---|---|---|---|---|
| **QAS-01** | Source export contains two different biological records sharing a metadata Genome ID | Refuse a claimed verified genome–AST join; preserve and visibly flag ambiguity, without false isolate counts | Number of unjustified joins = measure to agree; AI/Data + source steward + QA | SRC-05; AD-03; QR-03 |
| **QAS-02** | AST measurement is `<=8/4` or `==6`, without approved comparator/standard | Retain original text, sign, units and missing method/year; do not silently calculate a scalar MIC or category | Raw roundtrip fidelity and independent scientific review; microbiologist/source lab + QA | SRC-05; AD-04; SR-03 |
| **QAS-03** | Purpose-specific rights or recipient permission cannot be confirmed | No real import/export or external release is assumed; any eventual controlled design must handle denial safely | Rights/operation matrix and denied-action tests TBD; steward/legal/QA | SRC-15; AD-05; QR-05 |
| **QAS-04** | Scientific reviewer not appointed or interpretations conflict | Do not represent institutionally signed findings or silently select one interpretation | Correct withheld-approval/dispute handling TBD; PI/institution/QA | SRC-14; AD-07; QR-06 |
| **QAS-05** | Source evidence/report corrected or reference database release changes | Independent reader can distinguish original claim, revised evidence and source correction authority | Reconstruction success and time/version evidence set TBD; researchers/source owner/QA | SRC-09; AD-06; AD-11 |
| **QAS-06** | System/user sees source AST but the genomic finding is missing | Absence remains missing, not automatically susceptible/negative or proof of agreement | Rate of unsupported conclusions TBD; qualified reviewer/QA | SRC-10; AD-04; AD-08 |
| **QAS-07** | Research asks for genomic resistance prediction with only supplied three CSVs | Clearly hold as not model-ready; no generated predictive output | Feature/label/split readiness signoff evidence (not model metrics); AI/Data + domain | SRC-05; AD-08 |
| **QAS-08** | Comparable authorized cases are evaluated on competent O0, I1 and provisional M1 | Use same eligibility/rubric and permit O0/I1 no-build winner | Scientific safety, active time, rework and total cost: targets TBD; study lead + Product Owner | SRC-11; AD-02; AD-12 |
| **QAS-09** | Reader views a research summary and interprets it as treatment advice | Mark scientific evidence modalities and intended-use boundary clearly; never present certified clinical result | Recipient comprehension/error rate TBD; authorized users/domain/legal/QA | SRC-07; AD-01; AD-10 |

## 8. Trade-offs and architecture uncertainty

| Trade-off | Why consequential | Default design handling in SD-01 | Future test/decision |
|---|---|---|---|
| More integrated M1 vs competent O0/I1 | Integration could introduce licensing, misleading joins and cost without user benefit | Keep equally strong O0; do not reward complexity | Real qualified same-case study, GATE-07/08 |
| Rich audit detail vs privacy/rights | Reproducibility does not authorize collection/export of every field | Minimize assumptions about identifiable/host records; source/rights first | Data steward/legal purpose-specific review, GATE-02 |
| Automated resolution vs scientific defensibility | Faster completion may produce a false case link or AST category | Prefer explicit non-conclusion in ambiguous cases | Domain-authorized negative tests, GATE-03/04 |
| Flexible workflows vs signed institutional authority | Hard-coded approval roles could confer rights never delegated | Model candidate roles only | Real site SOP/PI and reviewer authority, GATE-05/07 |
| Automated models/alerts vs available evidence | Features, labels, representative denominators absent | M2 held, Track B deferred | Independent scientific/data release gates, GATE-09 |
| Elaborate infrastructure vs reversible delivery | Team/cost/workload assumptions remain unset | No stack or topology commitment; minimal candidates only | Measured constraints and option choice, GATE-08/11 |

## 9. Gate and decision authority ledger — inherited statuses unchanged

Every `GATE-01`–`GATE-12` entry below is **copied** from the source register; an SD-01 stage approval does not close any of them. The spreadsheet `SD01_Authority_Holds_12.csv` adds only the effect on SD steps and work allowed while held [SRC-18].

| Original BA Gate | Unresolved decision | Existing status (verbatim) | Proposed authority (unappointed) |
|---|---|---|---|
| GATE-01 | Research-only vs clinical misuse boundary | `NOT_SIGNED` | Product Owner; domain/legal review |
| GATE-02 | Rights for access, processing, hosting and export | `NOT_CONFIRMED` | Real rights holder, data steward, privacy/legal |
| GATE-03 | Isolate–genome–AST linkage and usable cohort | `NOT_EXECUTED` | AI/Data Engineers + data source specialist + domain reviewer |
| GATE-04 | AST/MIC/SIR and evidence comparability rules | `NOT_APPROVED` | Qualified microbiologist; lab/source authority |
| GATE-05 | Scientific review and institutional signoff | `NOT_CONFIRMED` | PI; institution; source laboratory as applicable |
| GATE-06 | Quality and acceptance thresholds | `NOT_SET` | Qualified domain/scientific, study and product owners |
| GATE-07 | Real representative researcher workflow | `NOT_EXECUTED` | Authorized actual users; Product Owner |
| GATE-08 | Fair option choice O0/I1/M1 | `NOT_EXECUTED` | Product Owner; qualified scientific and user reviewers |
| GATE-09 | Scope and exclusion M2 and Track B | `EXCLUDED_PENDING_APPROVAL` | Product Owner and scientific/AI/Data authority where relevant |
| GATE-10 | Versioning, change approval and notification ownership | `NOT_CONFIRMED` | Product Owner; named institutional/process owner TBD |
| GATE-11 | Transition readiness, sponsor and support burden | `NOT_CONFIRMED` | PI; sponsor; owners of selected workflow |
| GATE-12 | BA09 wording corrections and classification | `PENDING_39_PROPOSALS` | Product Owner plus affected specialist |

**Separate formal gate:** the **Final BA Cross-Stage Audit remains not executed**; source-package file QA is not that audit. The Product Owner / BA governance owner must independently determine and authorize its timing/need before any purported final implementation release; SD-01 does not silently execute or waive it [SRC-20].

### Unresolved questions with consequences

1. **Rights and actual data availability:** Which exact release, provenance and usage/hosting/reporting permissions apply? If unknown: no operational ingestion/export design commitment (GATE-02, SRC-05).
2. **Source identity:** Can full-string Genome IDs and source-level genome–BioSample–run–AST identities be independently reconstructed? If unknown: concept-only data/identity view; no physical joins (GATE-03).
3. **AST policy:** Who approves method-/standard-/year-dependent comparability and source lab corrections? If unknown: no scientific category automation (GATE-04/05).
4. **Research workflow:** What does an actual lab/research group do and which tasks remain painful after competent O0? If unknown: provisional, not institution-specific UX/lifecycle design (GATE-07/08).
5. **Implementable product:** Which of O0/I1/M1 has evidence-backed benefit and authority, and what is the budget/operating owner? If unknown: no structural stack selection (GATE-08/11).
6. **Acceptance:** What negative-case protocol, success measure/threshold and domain reviewer constitute scientifically valid pass criteria? If unknown: qualitative scenarios only (GATE-06/12).

## 10. Architecture risks and prevention plan

This is **SD-01 risk triage only**, not a rewrite of the 151 historical BA issue statuses or an addition of 22 findings as accepted BA issues.

| Risk | Failure if ignored | Preventive design rule | Next owner/step |
|---|---|---|---|
| R-SD01-01: fabricated source identity | Invalid joined scientific cases and misleading conclusions | Opaque key, preserve uncertainty/quarantine; no source repair policy invented | Curator/AI/Data, SD-03 |
| R-SD01-02: MIC/AST silent normalization | Incorrect apparent resistance phenotype or disagreement | Raw values and standard-year provenance; non-conclusion permitted | Lab/microbiologist, SD-03/05 |
| R-SD01-03: unauthorized acquisition/sharing | Legal/privacy breach or unauthorized report | Rights-first trust boundary; no actual processing/release without evidence | Institution/legal, SD-02/06/07 |
| R-SD01-04: M1 solution lock-in | High maintenance for little measurable benefit | O0/I1/M1 option study before selecting architecture | Product Owner/research users, SD-02/08 |
| R-SD01-05: pseudo-clinical claims | Readers mistake report for treatment advice | Narrow nonclinical scientific communication scope | Domain/legal/user validation, SD-05/07 |
| R-SD01-06: phantom AI capability | Unvalidated label/model and prediction optimism | Block M2 and Track B, separate evidence modalities | AI/Data/science, future scope gate |
| R-SD01-07: invented institutional approval chain | Wrong person signs off or changes lab source evidence | Explicit authority hold, no software-imposed signatory hierarchy | PI/source lab, SD-02/05 |
| R-SD01-08: speculative infrastructure/targets | Unjustified complexity and untestable SLOs | Reversible minimal design; targets TBD pending measurement | Engineering/sponsor, SD-04/07 |

## 11. SD-01 engineering commitments and non-decisions

### SD-01 commitments (architecture *process* only, not feature approvals)

- Preserve original BA requirements/issue/change logs unchanged; use exact IDs and separate SD mapping records.
- Make source scientific ambiguity and authorization a first-class design consideration; do not hide it behind schema diagrams or data transforms.
- Keep source observations separate from biological conclusions, policy, predictions and lab correction authority.
- Compare O0/I1/M1 before selecting a software architecture; keep no-build possible and M2/Track B out of scope for now.
- Favor few diagrams and documented irreversible trade-offs, not speculative infrastructure. This is a **methodological decision for SD analysis**, not approval of any platform.

### Explicitly **NOT** decided

No product option or MVP scope; no organism/antibiotic clinical or model target; no approved source-license/privacy terms; no provider API; no authorized source data import; no physical ERD or database; no canonical joining/deduplication formula; no S/I/R or MIC conversion policy; no real reviewer permissions; no UI specification; no endpoints; no backend/frontend stack; no cloud deployment; no M2 training/validation; no Track B alerts; no SLO, pricing, capacity or acceptance thresholds; no approved implementation backlog.

## 12. SD-01 exit review / readiness classification

| SD-01 exit criterion from roadmap | Assessment | Evidence / limitation |
|---|---|---|
| Sources and original baselines inspected | **PASS — documentary** | Source index plus archive SHA tests; source data findings inherited, not freshly rerun |
| All candidate requirements linked without altering BA | **PASS — documentary** | 66/66 original IDs mapped; source option/status/approval retained in CSV |
| High-impact drivers have provenance, consequences and owners | **PASS — proposed** | 13 drivers, citations/owner classes/closure evidence in driver register |
| Critical authority and no-go conditions preserved | **PASS — documentary** | 12/12 original BA gate statuses unchanged; separate formal BA Audit hold retained |
| Scenarios and quality targets are honest | **PASS — candidate** | 9 qualitative scenarios; quantitative targets and actual execution remain TBD |
| No unapproved product/architecture decision | **PASS** | No physical schema, production APIs, architecture, tech stack, AI model or operational alert claimed |
| Independent specialist/user approval and empirical feasibility | **NOT MET — external hold** | Source rights, identity, AST science, actual users and option comparison remain open |

**Stage outcome:** SD-01 is **documentary complete for Product Owner review**, but **scientific/legal/user/implementation readiness is NOT established**. Closure here means that intake reasoning was completed to the extent supported by accessible authoritative documents, **not** that all 12 BA gates or 66 requirements were approved.

## 13. Next stage SD-02 handoff — after Product Owner approval only

**Target:** System Context, Boundaries & O0/I1/M1 Option Framing.

- Use AD-01/02/05/07/10/13 to identify candidate actors, sources, external tool boundaries and powers without inventing workflows or provider APIs.
- Use AD-03/04/06/08/11 to show source identity and evidence authority boundaries, preserving unknown linkage/cardinality and deferred capabilities.
- Draft one candidate C4-style system context and an option comparison; explicitly include a no-build outcome and separate “access/view/review/share” authorities as conditional questions, not assigned roles.
- Carry original 12 BA gates and 66 untouched requirement statuses forward; do not commence SD-03 or implementation as a consequence of a diagram.

**Approval checkpoint:** Product Owner accepts SD-01 documentation; only then start SD-02. Pending external evidence does not forbid carefully labeled context exploration, but it forbids committing affected designs as implementation ready.

## Appendix A. Reproduction and register QA

Source package verification method: compare extracted files in the source archives against `SHA256_MANIFEST.csv` hash and size; separately run archive ZIP integrity check. These checks were executed locally in this response. The BA original source register and status register each have 66 unique requirement IDs and the gate register 12 distinct IDs. No original register file is modified.

**Package contents:** main Markdown; editable 13-row driver register; complete 66-row source-to-driver mapping; 12-row authority hold mapping; `README.md`. Counts refer to data rows, excluding CSV headers.

**Note on evidence boundaries:** All dataset counts in this file are **reported by the preserved data audit within the provided PD/BA documentary baseline** and were *not* recomputed from raw CSV source in SD-01. Actual specialist appointments, institutional permissions, scientific labels and user validation were **not** performed.
