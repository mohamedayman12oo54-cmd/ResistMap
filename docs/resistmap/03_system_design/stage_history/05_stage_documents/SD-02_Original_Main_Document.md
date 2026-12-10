# ResistMap — SD-02 System Context, Responsibility Boundaries & Option Framing

**Document ID:** RM-SD-02-001  
**Version:** 1.0 | **Date:** 2026-11-09 (Africa/Cairo)  
**Status:** DOCUMENTARY ANALYSIS COMPLETE — submitted for Product Owner review; not a signed system specification, option selection, institutional authorization or implementation release.  
**Stage authorization:** Product Owner explicitly approved the SD-01 documentation and requested SD-02. This authorizes SD-02 **design analysis**, not an M1 build, external data processing, legal/scientific decisions, or SD-03.  
**Source baseline:** Product Discovery v1.2 documentary release; Business Analysis v1.0 documentary handoff; SD-01 v1.0 accepted for progression; nine-step roadmap v0.1; `system-design-skill/SKILL.md`.

## 1. Executive assessment — the system boundary is conditional

**What ResistMap might be** depends on what a valid, properly authorized real research case demonstrates:

- **O0 (no product to construct):** a competent existing-tools, documented SOP and reproducible notebook workflow, evaluated as a full-strength baseline. Its work remains outside a new ResistMap application; a study may be performed with permitted tools and human scientific judgment.
- **I1 (minimal change):** a narrow **candidate** template, handoff, report organization or limited integration to address a demonstrated residual shortcoming in O0. Its exact implementation boundary is not yet known.
- **M1 (provisional evidence-first research workbench):** an optional **candidate system-of-interest** that could assist in assembling, displaying, tracing and reviewing bounded research evidence while retaining human scientific authority and source truth outside the product. It is **not approved for construction**, and its interfaces, workflow, data storage, deployment and permissions are not fixed.

**Excluded:** M2 genomic prediction is blocked, and Track B surveillance/early warning is deferred. Neither is an internal box or implied output of the M1 context. No diagnosis, therapy recommendations, clinical AST replacement, automatic laboratory correction or operational surveillance alert is inside any candidate.

**SD-02 conclusion:** A single context view can explain the *conditional M1 boundary*; an option comparison and boundary ledger must preserve O0 and I1 as genuine alternatives. No implementable architecture can be selected until the science, rights, user-value and option gates close. This is a decision to **document boundaries honestly**, not a decision to build.

## 2. Evidence, precedence and status language

This document uses a short provenance key. The archive titles below are exact package names; internal paths are relative to each package root.

| Ref | Controlled source | Role in SD-02 |
|---|---|---|
| `SD01` | `ResistMap_SD01_Architecture_Intake_v1.0/SD-01_Architecture_Intake_and_Drivers.md`; `SD01_Driver_Register.csv`; `SD01_Authority_Holds_12.csv` | 13 architecture drivers AD-01–AD-13; 12 unchanged authority gates; explicit non-decisions. |
| `PD02` | `ResistMap_Final_Product_Discovery_v1.2_Documentary_Baseline/final_documents/02_PROBLEM_USERS_VALUE_AND_EXISTING_ALTERNATIVES.md` | Intended users and alternatives are not observed user behavior. |
| `PD03` | `.../final_documents/03_DATA_FEASIBILITY_AND_CRITICAL_CORRECTIONS.md` | Source-frame facts and identity/AST limitations. |
| `PD04` | `.../final_documents/04_PRODUCT_OPTIONS_AND_BOUNDARIES.md` | Option definitions; excludes premature M2/Track B. |
| `PD05` | `.../final_documents/05_VALIDATION_PLAN_AND_SUCCESS_CRITERIA.md` | V1–V10 proposed study gates, none executed. |
| `BA01` | `ResistMap_Final_Business_Analysis_v1.0_Documentary_Handoff/final_documents/01_BA_FINAL_EXECUTIVE_BASELINE.md` | Documentary-only release; 66 draft requirements; no actual workflow validated. |
| `BA02` | `.../final_documents/02_STAKEHOLDERS_AND_AS_IS_BOUNDARIES.md` | Candidate actors and hypothetical reference research journey. |
| `BA03` | `.../final_documents/03_INFORMATION_AND_DATA_CONTEXT.md` | Candidate information *objects*, unresolved identity semantics/cardinality. |
| `BA04` | `.../final_documents/04_BUSINESS_RULES_AND_DECISION_GATES.md` | External scientific statements vs candidate rules vs institutional policy. |
| `BA06` | `.../final_documents/06_FUTURE_STATE_AND_OPTION_COMPARISON.md` | Fair comparison and no-build decision. |
| `BA07` | `.../final_documents/07_REQUIREMENTS_BASELINE_STATUS_AND_MODELS.md` | 66 DRAFT: 31 cross-option + 25 M1 + 4 evaluation + 6 transition. |
| `BA11` | `.../final_documents/11_ROLE_SPECIFIC_SYSTEM_DESIGN_HANDOFF.md` | Proposed roles, not appointed authorities. |
| `BA12` | `.../final_documents/12_AUTHORITY_HOLD_POINTS_AND_NO_GO.md` | Hard limits and qualified evidence gates. |
| `BA_OPT` | `.../canonical_and_overlay_registers/BA10_OPTION_DECISION_MATRIX.csv` | Original 5 option statuses and no implementation authorization. |
| `BA_REQ` | `.../canonical_and_overlay_registers/BA_REQUIREMENTS_ORIGINAL_SOURCE_66.csv` | Exact requirement IDs, scope, wording and status. |
| `BA_GATE` | `.../canonical_and_overlay_registers/BA10_AUTHORITY_GATES_12.csv` | Original gate IDs and exact statuses. |
| `SKILL` | `system-design-skill/SKILL.md`, primarily §5E, §5O and review checklist | Context and alternative reasoning method, not project policy. |

**Evidence rule:** `Documented` means the source says it; `Observed-source` means the original *prior* file audit measured it (not a re-audit in SD-02); `Candidate` is a proposed boundary or responsibility; `Unverified` is a real world fact not established; `Blocked` means the prior baseline forbids a commitment. No file manifest checks or diagram renders can transform a candidate into approved institutional fact. The October 2026 `ResistMap_Proposal.pdf` is **historical ambition** and does not supersede controlled PD/BA scope.

### 2.1 Facts that change the boundary

- Snapshot: **62,385** metadata rows, **195,795** AMR rows and **6,983** SRA crosswalk rows; **1,370** collided metadata `Genome ID` groups; **1,282** unmatched AMR ID strings across **21,991** AMR rows. These are **file-level measurements**, not numbers of unique biological isolates. [PD03, BA01, BA03]
- An original `Genome ID` is an opaque text identifier; automatic numeric casts, fuzzy joins or trimming a trailing zero are not authorized. Existing crosswalk name matches do not prove a specimen–AST linkage. [BA03, BA12]
- The supplied CSV archive does not contain genomic sequence, resistance-gene or variant features sufficient by itself to establish model input feasibility. Source AST categories and MIC form/standards are not qualified labels. [PD03, BA03]
- No provider-specific processing/export license, target institution's real As-Is, named qualified reviewer authority, valid scientific interpretation rubric, user study or fair O0/I1/M1 trial has been confirmed. [BA01, BA02, BA11, BA12]
- All **66** requirements are drafts, **32** acceptance scenarios are unexecuted, **39** BA09 change proposals are unapplied; the additional **21** data requirement candidates and **22** issue candidates remain separate from the inherited **151** issue records. No threshold is approved. [BA01, BA07]

## 3. Define the system-of-interest, not a fictitious application

The conceptual **system-of-interest (SOI)** varies with the outcome of the option experiment:

| Option | SOI for SD-02 | Explicit *inside* | Explicit *outside* | Evidence needed to choose |
|---|---|---|---|---|
| O0 | Existing research practice, not a new ResistMap executable | Authorized SOP, selected existing tools/notebook and reviewer work **as a comparator**; their owners remain independent | Product-run processing service, M1 UI, new database, prediction/alerts | Actual task observation, source rights, expert-reviewed eligible cases and baseline quality/effort/cost |
| I1 | The smallest verified residual-gap change | Only the proven missing artifact or handoff—for example a controlled worksheet **if** studies justify it | All unrelated workflow steps, source AST custody, institutions' policy, ML and monitoring | O0 baseline plus narrowly isolated gap, measured I1 effect and approval |
| M1 | Candidate research evidence *support* boundary, not a clinical/lab system | Potential bounded case organization, origin references, visibility of ambiguity, reviewer annotations and a permission-checked research communication path **if authorized** | Creation/correction of lab AST, official isolate IDs, authorizing institutional policy, genomic prediction, surveillance claims | Same-case benefit over O0/I1, rights, identity, scientific rubric, roles, operating ownership and implementation approval |

**Work before choice:** diagram context, catalog actor/provider responsibilities, examine rights and failure edges, generate review questions. **Do not build or claim:** production ingestion, verified crosswalk resolution, clinical AST classifier, automated decision state, signed reports, live API integrations or deployment.

## 4. Candidate M1 context diagram (C4-style Level 1, not implementation architecture)

![SD-02 candidate context view](SD02_Candidate_Context.png)

Editable sources: `SD02_Candidate_Context.dot` and `SD02_Candidate_Context.mmd`. This intentionally shows **one candidate** SOI with all external authorities remaining external, and uses labelled conditional interactions. The diagram is *not* evidence of live integration, signed reviewer permissions or an approved application.

### 4.1 Reading the diagram

- **Dashed/conditional center = candidate M1 only.** O0 has no corresponding ResistMap software box; I1 may have only a small artifact. All options retain the source and human authority boundaries.
- **Researcher ≠ qualified microbiologist ≠ institutional approver.** User interest, specialist interpretation and delegated institution approval are distinct, none verified for a real deployment.
- **Data-provider export/reference ≠ original lab result authority.** An AST value appearing in a public export does not give ResistMap or the public repository authority to amend the source lab's observation.
- **Existing research tools stay external** (NCBI Pathogen Detection, CARD/RGI, AMRFinderPlus, WHONET/BacLink, Pathogenwatch and PHA4GE hAMRonization are *examples documented as alternatives/capabilities*, not an endorsed mandatory pipeline or known connected integration). [BA02]
- **Right-holder approval is not a software feature.** Proposed checks are a control concern, not proof of lawful access, permitted hosting or sharing.
- **Report recipients remain external to the research process.** Any sharing is conditional on purpose, rights, institutional policy and reader comprehension, and must not imply clinical certification.

### 4.2 Example interaction / ownership constraints

| Edge | Initiator → recipient | Purpose | Status now | Failure / boundary rule | Related concerns |
|---|---|---|---|---|---|
| E01 | Researcher → candidate M1 | State bounded research question, inspect permitted evidence | Candidate; no observed users | No clinical intention inferred; do not create verified isolate from user-entered ID | AD-01, AD-10; BR-01, SR-01 |
| E02 | Provider/source holder → candidate M1 | Offer cited source extract/reference for permitted study | **Unverified**, no live connection asserted | Missing rights, source metadata or ambiguous strings → no authorized import or trustworthy pairing | AD-03, AD-05, AD-13; QR-03/05/12 |
| E03 | Candidate M1 → existing external tools | Optional reference/look-up or independent inspection | **Exploratory**, not a planned API integration | Tool may be unavailable, change version, use different semantics, or prohibit automated use; no guessed API contract | AD-06, AD-13; QR-02/12 |
| E04 | Candidate M1 → qualified scientific reviewer | Display raw evidence, ambiguity and proposed interpretation for review | Reviewer appointment and policy unverified | Reviewer annotation cannot overwrite original lab AST or become official scientific signoff by default | AD-04, AD-07; SR-04/05 |
| E05 | PI/institution/data steward ↔ candidate M1 | Define permitted purpose, access and report-release authority | **Approval unconfirmed** | Missing approval prevents assumed operation/sharing; no invented role-based permissions | AD-05, AD-07; BR-05/07 |
| E06 | Source lab / curator ↔ institutional process | Validate/correct its original test/identity record through its own authority | External dependency; channel unconfirmed | ResistMap may retain a provenance-linked reference to a correction **if authorized**, not alter lab truth | AD-03, AD-11; SR-10 |
| E07 | Candidate M1 → permitted research recipient | Supply bounded research output with source/limitations | **Unapproved** use and report form | No delivery if rights or signoff missing; no clinical/diagnostic language | AD-01, AD-05; BR-07, QR-09 |
| E08 | Study evaluators ↔ O0/I1/M1 methods | Compare valid same-case outcomes/effort | Protocol not executed | Same eligible cohort; no option gets invalid shortcuts or different scientific scoring rules | AD-02, AD-09, AD-12; FR-25–28 |

**Interpretation:** E01–E08 are **context interactions for questioning**. They are not implemented transactions, API endpoints, scheduled jobs, or finalized organizational roles. Detailed flows belong to SD-05 and contracts to SD-06 only if justified.

## 5. Actor and authority catalogue (no appointments invented)

| Candidate actor / external party | Interest or possible work | Real source of authority | ResistMap boundary / must not assume | Proof needed |
|---|---|---|---|---|
| AMR researcher / intended user | Defines research questions, inspects evidence, describes real pain points | Actual user's task, authorized study sponsor | Not assumed to have signoff or patient-data access | Observed lawful use case and task study |
| Bioinformatician | Investigates genome–sample–run/assembly identity, source validity | Qualified specialist and source lineage evidence | May assess but not decide institutional consent or AST interpretation alone | Source IDs/re-export, independent crosswalk audit |
| Qualified microbiologist | Interprets AST/MIC comparability and qualified scientific uncertainty | Actual appointment, source-specific test context, scientific standards | Not presumed source lab correction agent; no fabricated signature | Appointment, rubric, standard/version evidence |
| Source AST laboratory | Originated AST measurements / source test corrections | Laboratory record and its own corrections policy | Remains outside any software boundary | Named lab provenance and correction route |
| Source curator / provider | Supplies datasets, releases, crosswalk info and amendments | Its own source record, provider terms and release manifest | Export is not automatically canonical isolate linkage; no assumed API | Exact release and full-string ID provenance |
| PI / institution | Governs permitted research roles and institutional signoff | Real institutional policies and approvals | A UI status cannot confer scientific authority | Documented delegation/escalation and sponsor |
| Data steward / rights holder / privacy/legal | Defines use, access, copies, hosting, disclosure, retention | Source-specific permission and governing law/policy | No implied public-data = unrestricted-data shortcut | Purpose/release/recipient-specific clearance |
| Research communication recipient | Reads permitted research output | Institution and rights holder allow receiving it | Not a clinician decision support recipient by default | Communication/rights and comprehension test |
| Study evaluator / QA | Compares approaches using approved cases and measures | Prespecified qualified study protocol | Not allowed to certify science without proper adjudication | Independent reviewers and negative test protocol |
| Product Owner / sponsor | Decides product direction, budget, stage approval | Explicit product/project authority | Cannot reclassify AST or grant institutional data rights | Recorded option comparison, capacity/support owner |
| Software/AI/Data engineers | Explore technical feasibility, reproducibility and risk | Technical accountability assigned by project | Cannot invent scientific labels, treatment, source lab facts or access grants | Versioned evidence and approved implementation scope |

The BA11 register separately records 12 **candidate recipient roles**, not 12 enrolled staff or a real authorization hierarchy. Some rows above combine equivalent external parties only for context readability. Actor mapping is a **proposal**, not a validated operating model. [BA02, BA11]

## 6. Source-of-truth and trust boundary matrix

| Information / decision domain | Authority that stays **outside** a candidate M1 | What M1 may *conditionally* do | Explicit prohibited inference |
|---|---|---|---|
| Original AST result, MIC, method, test event | Original AST lab and authoritative source record | Reference original values and provenance without mutating source | Re-score MIC; replace S/I/R; make clinical reporting |
| Original genome, BioSample, SRA/run, assembly accessions | Provider/source archive and qualified identity curator | Preserve exact source text and ambiguity, show candidate relation and version | Count independent isolates from matched strings; trim or numeric-cast IDs |
| Genomic determinants and analysis results | Tool release/database and analyst pipeline provenance; verified source inputs | When provided and authorized, distinguish *genomic finding* from AST | Assume genes available in supplied CSVs; promote to M2 prediction |
| Scientific comparability & case interpretation | Qualified microbiologist and approved research rubric | Surface conflict and non-conclusion for expert review | Claim that algorithmic normalization is scientifically final |
| Reviewer assignment and signoff | PI/institution and delegated qualified role | Record candidate review annotation, if authorized | Convert reviewed into institutionally signed status |
| Access/hosting/export/retention permissions | Rights holder, legal/data steward, institution | Reflect approved constraints, possibly gate operations | Invent license grants or retention times |
| Source corrections and identity repair | Original source lab/curator | Link later corrected **external** source version with provenance | Rewrite original external record without source authority |
| Research output / publication or sharing | Authorized PI/institution plus rights constraints | Candidate research report with limitations if permitted | Clinical certificate, official lab report, public-health alert |
| Scope, funding and option selection | Product Owner with qualified evidence and sponsor | Support fair evaluation with comparable evidence | Auto-select M1 or impose feature priority |

**Trust boundaries to validate**: (TB-1) researchers → intended research process; (TB-2) third-party data/release → internal analysis environment, rights and data integrity; (TB-3) interpretation → qualified human review; (TB-4) institutional authorization → sharing; (TB-5) source record correction → replayed evidence. These are logical boundary concerns, not an adopted deployment/network segmentation design. Security and access specifics are deferred to SD-07 after rights/purpose evidence.

## 7. External capabilities: document an ecosystem, not fictitious integrations

The Discovery/BA evidence discusses public providers and analysis tools including BV-BRC; NCBI Pathogen Detection/AST; CARD/RGI; NCBI AMRFinderPlus; WHONET/BacLink; Pathogenwatch; PHA4GE hAMRonization. [BA02, PD02] Their existence or documented capability **does not imply** exact source release terms, observed laboratory use, compatible data schema, live APIs, uptime, credentials, host permissions or deployment commitments. WHO GLASS may be high-level trend context in the historical proposal; Track B is **deferred**. Vivli AMR Register access in the original proposal was *request-dependent*, not cleared. Neither is an active SD-02 integration.

The only defensible integration statement today is: **candidate information sources or existing baseline tools may be evaluated on authorized and reproducible evidence**, with exact identifiers, release versions, scientific meanings, rights, and error behavior verified later. A source can be useful to O0 without ever being imported into a product.

See `SD02_Boundary_Catalogue.csv` for each party's responsibility, proposed boundary class, trust concern and required confirmation. **Do not treat these rows as deployment scope or API backlog.**

## 8. O0 / I1 / M1 capability and burden comparison

| Research need / consequence | O0 — strong existing practice | I1 — smallest targeted change | M1 — optional workbench | Evidence/test before choosing |
|---|---|---|---|---|
| Define a bounded research question | SOP/notebook or documented case notes | Reuse O0; add minimum template only if needed | Candidate case organization | Same-case task walkthrough; actual user need |
| Source provenance and reconstruction | Original references, versioned notebooks, source artifacts | Narrow reproducible report/checklist enhancement | Candidate integrated evidence references | Independent reconstruction on lawful cases |
| Ambiguous genome–AST identity | Qualified analyst records ambiguous/missing join; no forced pair | Add narrow flag/verification handoff if O0 genuinely weak | Candidate ambiguity display/workflow | Re-export and source/biological review, not automation score |
| Missing/mixed MIC, standards, phenotypes | Preserve raw source with qualified rubric; non-conclusion | Clearer representation for a measured problem | Candidate evidence/method context visibility | Qualified specialist approves rubric/negative cases |
| Scientific disagreement | Written notes and source citations reviewed by experts | Only necessary structured issue record | Candidate review annotation linked to raw evidence | Compare appropriate non-conclusions and dispute handling |
| Source version/correction tracking | Reproducible snapshot and manual correction log | Controlled minimal version note | Candidate revision lineage view | Source owner correction policy and replay test |
| Research-only, rights-bounded sharing | Manual institution-approved distribution | Controlled export template if a need exists | Candidate permission-evaluated research output | Rights, recipient policy and comprehension evaluation |
| Reviewer authority | Actual appointment and SOP | No new authority inferred | May reflect delegated policy, not create it | Institution/PI signs real delegation |
| Data protection and operation | Existing environment controls and qualified permissions | Depends on actual new artifact/hosting | May create larger handling and support surface | Purpose/rights review and measured total cost |
| Maintenance and support | Existing tools plus SOP/notebook updates | Smallest added maintenance load if justified | More versioning, user support and security responsibility | Sponsor, cost and ongoing owner evidence |
| Prediction and surveillance | Not falsely claimed | Not added | **Excluded: M2 blocked; Track B deferred** | Separate future scope authorization |

`SD02_Option_Comparison.csv` contains a fuller, machine-readable comparison with evaluation questions and gate linkages. **No scores or weights** are assigned, because no actual study, baselines, targets, accepted costs or product priorities exist. “M1 may” is not “M1 shall”.

### 8.1 Decision rules for a future fair study (candidate protocol; not executed)

1. Pre-register a **lawfully available, independently source-checked case set** and exclusions; do not count collided IDs as unique isolates.
2. Observe a **competent** O0 procedure, not an artificially weakened notebook baseline.
3. Define same task, scientific ground rules, valid data, domain-adjudicated negative cases and equivalent reviewer support for all applicable options.
4. Compare scientifically defensible disposition (including **insufficient evidence**, **not comparable** and unresolved conflict), reconstruction, correct access/disclosure, actual time/rework and ongoing cost—not speed or number of pretty dashboards alone.
5. Explore I1 only against a demonstrable O0 residual problem; the chosen I1 boundary must not silently balloon into full M1.
6. Report risks, lawfulness, actual participant comprehension and confidence limits; do not approve numeric thresholds retroactively from experiment results.
7. Permit **O0/no-build** to win, or stop the study when permission and identity prerequisites are absent.
8. Only the properly authorized product and science/data/rights owners can close the corresponding gates; SD-02 produces no selection recommendation based on imaginary scores.

### 8.2 Options decision state

The original BA10 option matrix records **`NOT_SELECTED_NOT_RANKED` for O0, I1, M1, M2, Track B** and **`NO_IMPLEMENTATION_AUTHORIZED` for each**. Its descriptions differ: O0 is an approved *comparator* but not validated; I1 a new candidate; M1 an investigation preference but not implementation approved; M2 is `BLOCKED_AI_DATA_BIOLOGY`; Track B is `DEFERRED_SEPARATE_TRACK`. SD-02 has **not changed any of those original statuses**. [BA_OPT]

## 9. Boundary failure cases worth carrying into SD-03–SD-08

| Scenario | Incorrect behavior to prevent | Safe documentation/analysis posture | Future validation owner |
|---|---|---|---|
| Same exported Genome ID points to different metadata rows | Count unique isolates or merge AST records silently | Preserve original IDs, ambiguity and source records; do not assert biological join | AI/Data, bioinformatician, source curator; GATE-03 |
| AMR row's original Genome ID absent from metadata | Invent matched entity using trimmed or numeric version | Retain unmatched status; seek authoritative re-export | AI/Data/source owner; GATE-03 |
| MIC is compound (`<=8/4`) or comparator/unit missing | Cast to scalar and derive category | Preserve raw content and scientific uncertainty | Lab/microbiologist; GATE-04 |
| Phenotype source label missing or standards differ | Manufacture a single canonical resistance label | Keep source labels/standard/year only when evidenced; no auto-remap | Microbiologist/source lab; GATE-04 |
| Provider licenses/release details unknown | Fetch/host/export source data by assumption | Stop operational data movement; evaluate rights on paper | Rights holder/data steward/legal; GATE-02 |
| User is researcher but not authorized reviewer | Display a signed scientific verdict | Keep note distinct from delegated specialist review/signoff | Institution/PI; GATE-05 |
| Source lab issues corrected record | Overwrite original case without version lineage | Reference both releases and authorized change explanation | Source lab/curator + QA; GATE-10 |
| Public report reader assumes clinical use | Present output as medical recommendation | Define research-only intended-use and comprehension gate | Domain/legal/actual user; GATE-01 |
| Tools fail or source format changes | Substitute a successful scientific conclusion | Preserve failure/unavailability and independent evidence reference | Data owner, QA; GATE-03/06 |
| M1 is faster but invalid join created result | Report M1 as better based on speed alone | Invalid cases fail scientific integrity criteria regardless of time | Study lead, qualified reviewers; GATE-08 |

These are **candidate test intents**, not executed acceptance cases or approved automatic workflow logic. Detailed state/timeout/retry semantics are deliberately not fixed in SD-02.

## 10. Decision/authority holds and next evidence actions

| Held domain | Original BA gate(s) | SD-02 allowed analysis | Must be resolved before |
|---|---|---|---|
| Intended-use boundary, clinical confusion | GATE-01 `NOT_SIGNED` | Describe nonclinical context and risk | Product claims, recipient-facing research output |
| Rights and allowed movement of data | GATE-02 `NOT_CONFIRMED` | Map trust edges and responsible parties | Operational importing, hosting, exporting |
| Identity/eligible cohort | GATE-03 `NOT_EXECUTED` | Model ambiguous linkage as issue and questions | Verified joins, cohort counts, physical schema |
| Scientific AST/MIC comparability | GATE-04 `NOT_APPROVED` | Preserve raw semantics and negative examples | Categories, auto-interpretation, confident science claims |
| Review and institutional signoff | GATE-05 `NOT_CONFIRMED` | Separate reviewer from institution and lab | Role grants, signoff workflow, release |
| Quality and acceptance thresholds | GATE-06 `NOT_SET` | Define scenario/measurement candidates | Declaring verified fitness or passing tests |
| Real user workflow | GATE-07 `NOT_EXECUTED` | Candidate actor descriptions and questions | Real-life interaction and UI/workflow signoff |
| Selection of O0/I1/M1 | GATE-08 `NOT_EXECUTED` | Fair option matrix, no-build path | Product architecture lock or implementation backlog |
| Future prediction/surveillance | GATE-09 `EXCLUDED_PENDING_APPROVAL` | Show as excluded | Reintroducing M2/Track B as features |
| Change ownership/corrections | GATE-10 `NOT_CONFIRMED` | Separate source correction from interpretation | Binding review, case revision/signoff state |
| Sponsor, support, transition | GATE-11 `NOT_CONFIRMED` | Compare likely burden qualitatively | Deployment, operating SLAs or budget commitments |
| BA requirements changes | GATE-12 `PENDING_39_PROPOSALS` | Map existing IDs with draft status | Executable baseline or silent requirement edits |

**Separate governance dependency:** Formal Final BA Cross-Stage Audit was not executed by compiling the BA documentation; SD-02 does not silently do or waive it. If governance requires that audit before implementation baseline, the proper owner must explicitly authorize its timing and acceptance. [SD01, BA01]

### 10.1 Design decisions deliberately made versus deliberately withheld

**Made (limited to SD work method):** keep single conditional M1 context diagram and an independent option matrix; preserve external authority, no-build and raw evidence distinctions; use a compact boundary ledger; record identity and rights as trust/correctness blockers; defer speculative integrations and internals.

**Not made:** O0/I1/M1 product choice, functional priorities, verified cohort, source/license clearance, authenticated user roles, scientific rubric, automatic metadata correction, report-signature policy, organizational topology, API contracts, persistence schema/cardinalities, stack, cloud, model feature/target, data retention and performance numbers.

## 11. SD-02 exit assessment and SD-03 handoff

| Roadmap SD-02 exit check | Result | Evidence and remaining limitation |
|---|---|---|
| Inside/outside responsibility for every candidate option is readable | **PASS — documentary** | §3 and §8 plus `SD02_Option_Comparison.csv`; no option selected |
| Human/authority and source-system boundaries clear | **PASS — candidate** | §4–§7 and `SD02_Boundary_Catalogue.csv`; appointments/unverified integrations explicit |
| One accurate C4-style system context view | **PASS — candidate** | `SD02_Candidate_Context.png` and editable `.dot`/`.mmd`; conditional semantics verified by code review |
| No invented institutional SOP, source authority or live integration | **PASS — documentary** | §4–§10; 12 unchanged BA gate statuses |
| Scientific/legal/user gates closed | **NOT MET — separate external authorities** | GATE-01–12 remain original states; none silently closed |
| Selected solution, implementable API/ERD/stack | **NOT AUTHORIZED / NOT A SD-02 DELIVERABLE** | Design remains explicitly option-neutral or conditional |

**Recommended progression after Product Owner accepts SD-02:** authorize **SD-03 — Scientific Information, Identity & Provenance Design** strictly for a *candidate conceptual* information model and lineage questions. SD-03 must investigate exact `Genome ID` text and crosswalk semantics, source release and AST observation/standard/version, identifiers versus biological entities, data rights and evidence correction classes. It must **not** create an approved physical ERD, mandatory database, automatic join, trained M2 model, or implementation contract.

**Next owner actions, not assigned appointments:** source curator and AI/Data obtain a source-authenticated full-text identity export; qualified microbiologist/lab define a case-specific AST interpretation protocol; data steward/legal review exact use and sharing; real researchers and sponsor authorize O0 benchmarking. These are external dependencies, not work falsely claimed completed in SD-02.

## 12. QA and change-control notes

- Original BA/PD files, original gate states and canonical requirements have **not been edited**.
- SD-01 is accepted *for progression* by the Product Owner in this conversation. That is not a retroactive endorsement of source science or any unresolved institution/license decision.
- This document contains source-derived facts, explicitly marked candidate context and analyst-recommended study questions. The table rows/diagram are authored architecture hypotheses, **not observed organizational integrations**.
- The included `SD02_Gates_Status_Preserved.csv` reproduces all 12 source gate IDs and status values with read-only SD-02 boundary impact. `PACKAGE_QA.json` records reproducibility and cross-file checks; passing checks cannot certify external approvals.
- Future revisions must preserve source identifiers and explicitly log decisions and affected BA requirements. If new evidence changes a boundary, issue a new version rather than silently changing the BA documentary baseline.

**End of SD-02. Await explicit Product Owner approval before SD-03.**
