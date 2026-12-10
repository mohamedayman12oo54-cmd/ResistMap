# ResistMap — SD-05 Critical Runtime Scenarios & Review Lifecycle

**Document ID:** RM-SD-05-001  
**Version:** 1.0 | **Date:** 2026-11-09 (Africa/Cairo)  
**Stage:** SD-05 of 09 — documentary-complete for Product Owner review, **not implementation-ready**  
**Authority:** Product Owner explicitly approved SD-04 and initiated SD-05. That approval authorizes **bounded design work**, not product selection, institutional policies, data processing, clinical claims, or implementation.  
**Decision status:** `NO_OPTION_SELECTED` / `NO_RUNTIME_TECHNOLOGY_COMMITTED` / `SCIENTIFIC_AND_RIGHTS_GATES_OPEN`.

> **Executive finding:** A useful ResistMap research path must distinguish scientific **non-conclusion** from failure, preserve independent source and human authorities, and prevent apparent convenience from becoming an unverified link, AST reclassification, signed finding, or unauthorized export. These are **candidate runtime semantics across O0, I1 and M1**. No genuine institutional workflow has been observed; no test has been run. SD-05 is not a specification for a new M1 workflow engine.

## 1. Scope and source precedence

This stage challenges the SD-04 logical blocks with normal and adverse use cases, explains responsibility handoffs, and separates potential information states from institutional workflow states. It **does not** finalize REST APIs, endpoints, a database or ERD, transport semantics, session state, queue/retry policies, review delegation, lifecycle deadlines, hosting, scientific transformations, numeric quality targets or chosen product option. That work is either deferred to SD-06/07/08 **or explicitly blocked pending outside authority**.

**Authoritative order for business meaning:** controlled Product Discovery v1.2 and BA v1.0 documents plus their original registers [S01–S10] > approved **documentary** upstream SD-01/02/03/04 candidate design [S11–S15] > System Design Skill as a method [S16]. The historical October proposal is a vision, not proof that M2 prediction or Track B surveillance is authorized.

The BA controlled release reports **66 unapproved requirements**, **32 unexecuted acceptance scenarios**, **39 unapplied proposed BA changes**, **151 inherited issue records whose original statuses remain**, **22 additional data-issue candidates**, **21 additional requirement-change candidates**, and **12 unresolved authority gates**. The 14 negative-design examples from SD-04 are similarly unexecuted. No BA item, issue, source field, test or approval status is changed by this stage. The underlying current export audit recorded **1,370 collided metadata Genome ID groups** and **1,282 unmatched exact-text AMR identifiers spanning 21,991 AMR rows**, making automatic linkage unsound [S02,S04,S10,S13].

**Source-evidence labels used below:** `SOURCE-DOCUMENTED` = exists in controlled source; `AUDIT-REPORTED` = computed in prior source-file audit, not measured anew; `CANDIDATE-DESIGN` = this phase's proposed interaction; `CONDITIONAL` = possible only after named owner clears external holds; `UNRESOLVED` = no source/authority; `BLOCKED` = prohibited or not in current scope; `NOT-EXECUTED` = illustration, not test result.

## 2. Runtime framing: three genuine options, no automatic promotion to M1

| Option | Candidate behavioral form | What remains external | What SD-05 refuses to infer |
|---|---|---|---|
| **O0** existing permitted tools + SOP/notebook | A researcher follows qualified case boundaries, records exact references, performs permitted analysis in existing tools, asks qualified humans to review, and records limitations | Rights, source lab corrections, reviewer authority, institutional communication | There is **no new software lifecycle** or O0 feature gap without actual observation |
| **I1** smallest proven residual fix | Retain O0, add one narrow helper *only when the O0 study shows a specific gap*; compare effect and regression | Same authorities, original source meaning, original O0 review | No persistence engine, task queue, platform, reviewer role model or new pipeline by default |
| **M1** conditional evidence-first workbench | Candidate semantic collaboration of SD-04 `M1-L01` scope, `L02` provenance, `L03` identity, `L04` evidence view, `L05` review notes, `L06` research output | Original lab and data owner, bioinformatician, microbiologist, PI/institution, rights holder | Not selected/authorized; **module labels are not processes, APIs or deployment units** |

**Cross-option scenario principle:** The identical rights, evidence-integrity, uncertainty and non-clinical limits apply to all three. An option cannot appear more effective by using unsafe joins or displaying forced answers. No trade-off study is a substitute for `GATE-06/07/08` approval and real expert evaluation [S06,S07].

## 3. Non-negotiable information and behavior invariants

These are **conservative proposed design constraints** rooted in documented risks, **not an invented institutional SOP or signed scientific interpretation policy**. Specialist owners must still approve the business/science rules before implementation.

1. **Research, not clinical treatment.** No diagnostic conclusion, official laboratory result, treatment recommendation or live public-health alert is generated. M2 prediction remains blocked and Track B deferred (`GATE-01`, `GATE-09`).
2. **Access is not presumed.** A source being public or previously viewed does not authorize particular processing, hosting, retention, or a later export to an intended recipient (`GATE-02`).
3. **Evidence cannot silently replace source facts.** Original lab observations, original identifiers, source release and locator are retained semantically; a proposed research annotation is not a lab correction (`GATE-03/04/10`).
4. **Biological identity requires evidence.** No numeric parsing, zero trimming, fuzzy matching, cardinality assumption, implied isolate denominator or equal treatment of Genome/SRA/BioSample/Assembly IDs (`GATE-03`).
5. **Unknown is meaningful.** Missing phenotype is not negative; a source `I` is not retrospectively reassigned without standard/year context; a compound MIC `<=8/4` cannot be changed into one scalar (`GATE-04`).
6. **Conflict and non-comparability are legitimate outputs.** Retain competing AST observations and human interpretations; do not default to rejecting either as incorrect (`GATE-04/05`).
7. **Review note and signoff are separate.** Only a real delegated authority can establish scientific/institutional approval; a user role, UI action or report button cannot create authority (`GATE-05`).
8. **Source changes remain reconstructable.** A corrected source release does not silently erase the older reference or rewrite a prior research communication (`GATE-10`).
9. **Sharing is a new decision.** Each disclosure needs actual source/purpose/recipient and institutional authorization; no rights evidence means no claim of release (`GATE-02/05`).
10. **No unmeasured implementation promises.** Retry, idempotency, availability, latency, notification deadlines, state transition enforcement, queueing and cost choices remain TBD until validated drivers warrant them (`GATE-06/07/11`).

## 4. Scenario catalogue — 13 candidate critical walkthroughs

The complete traceable records, explicit preconditions, stop paths, authority requirements and validation evidence are in `SD05_Runtime_Walkthroughs_13_CANDIDATE.csv`. This table summarizes them, and **every row remains unexecuted**.

| Runtime ID | Trigger | Correct conservative handling | Primary hold |
|---|---|---|---|
| RT-01 | A bounded research question with apparently permitted sources | Trace source and evidence, separate comments, qualified non-conclusion allowed | Rights + domain/institution |
| RT-02 | Rights or recipient permission unknown/denied | **Stop** unpermitted use/disclosure, log gap | `GATE-02` |
| RT-03 | Colliding/unmatched IDs or run multiplicity | Preserve opaque IDs, quarantine candidate link, avoid isolate count | `GATE-03` |
| RT-04 | Missing, historical, censored, compound AST/MIC | Preserve original measurement, mark comparability unknown when warranted | `GATE-04` |
| RT-05 | Genotype/phenotype or reviewer disagreement | Keep evidence, two interpretations and unresolved dissent distinct | `GATE-04/05` |
| RT-06 | Authoritative source release or lab record corrected | Preserve old/new provenance; request actual scientific impact review | `GATE-04/10` |
| RT-07 | Proposed report to unapproved recipient | **Withhold** and communicate absent authorization | `GATE-02/05` |
| RT-08 | Review actor exists but is not delegated | Note may exist, **no** implied signed conclusion | `GATE-05` |
| RT-09 | Repeated/interrupted study action | Avoid scientific double counting; no invented exactly-once guarantee | `GATE-03/10/11` |
| RT-10 | Source unavailable / timeout | Mark unavailable/unknown; do not fabricate current authoritative response | `GATE-02/10/11` |
| RT-11 | Option comparison on real cases | Same lawful cases, qualified reviewers, measures; O0/no-build may win | `GATE-06/07/08` |
| RT-12 | Request for prediction, treatment or alerts | Remain outside M1 candidate scope | `GATE-01/09` |
| RT-13 | Wrong assumption about sample/test/publication dates | Retain event types and versions, no trend inference from conflation | `GATE-04/09/10` |

### 4.1 RT-01/02 — conditionally permitted study vs rights stop

- **Entry:** Researcher/PI specifies a bounded scientific purpose. This *does not* establish authorization; the rightsholder, institution and source-specific permissions must be real and documented. The BA journey is a reference hypothesis, **not an observed SOP** [S03].
- **Candidate sequence:** articulate question → obtain permitted-use basis → locate authorized source/release/row → inspect identity and AST context → record scientific reviewer note or explicit non-conclusion → independently check disclosure, where a report is even in scope. See `SD05_Sequence_01_Qualified_Evidence` and `SD05_Activity_01_Option_Neutral_Research`.
- **Negative path:** source rights unknown or absent ⇒ **no unsupported claim of operational access/processing**. Viewing local permitted artifacts never proves rights to rehost or distribute. Do not include an automatically sent request or notification as a design commitment.
- **Open:** Who grants access to each source for this research purpose? What processing or exports are actually permitted? No positive answer was assumed.

### 4.2 RT-03 — ambiguous source identity before a biological claim

- **Precondition:** an already authorized case contains exact-text Genome IDs, BioSample/Assembly/SRA references or AST observations from different source files.
- **Stimulus:** a user asks for a genome–AST pair or unique isolate count.
- **Evidence problem:** collided source-string IDs, missing metadata matches and sequencing-run multiplicity mean a syntactic equality is not proof of the same biological isolate [S02,S04].
- **Candidate response:** inspect original values with source+release context, show **ambiguous** vs **unmatched** separately, request authoritative full-text re-export/curator and qualified bioinformatician review. Do not infer verification, deduplicate or count independently sampled isolates based only on these IDs.
- **User-visible outcome:** source conflict and the reason a conclusion is withheld, rather than a fabricated joined record. See `SD05_Sequence_02_Identity_Collision`.
- **Open:** source-specific cardinality and repair policy, verified cohort, approval to process; `GATE-03` remains `NOT_EXECUTED`.

### 4.3 RT-04/05/08 — raw AST, non-conclusion, reviewer disagreement

- **Example input concepts, not reprocessed dataset:** `>32 mg/L`, `<0.25 mg/L`, `<=8/4`, `==6`, missing testing method or year, absent phenotype label, conflicting source phenotype observations. Never normalize a comparison by guesswork.
- **Candidate evidence view:** show raw source value, sign/operator, units, method, standard and edition/year if present, provenance and missingness. `Unknown`, `Not scientifically comparable`, and `Non-conclusion` are **different** review concepts from negative, `Susceptible` or lab-error.
- **Distinct human facts:** research note; reviewer identity; reviewer delegation; disagreement; source-lab correction; institutional signoff. These cannot be collapsed into a single `approved` boolean by system designers.
- **Dispute case:** Reviewer A records interpretation A; Reviewer B differs. Preserve both with their supporting references. There is **no default auto-arbitration**, required deadline or prescribed reviewer hierarchy. A source lab correction, if later legitimately issued, is recorded as a different authoritative source event. See `SD05_Sequence_03_Review_and_Correction`.
- **Open:** specialist comparability rubric, delegation, and dispute process; `GATE-04/05` open.

### 4.4 RT-06/10/13 — corrections, unavailability and time meanings

- **Authoritative correction:** retain original and superseding source identifiers/version timestamps and record what changed, without rewriting the historical scientific review. A reported possible error from a researcher is **not** a lab-issued correction.
- **Old review and new data:** prior interpretation may need reassessment, but notification schedule, reassessment authority and report-withdrawal rules are **not determined**. A user-visible 'possibly outdated' notion can be considered, but not signed as a rule here. See `SD05_Sequence_05_Release_Drift`.
- **Unavailable provider:** distinguish *definitively absent* records from *temporarily unreachable* sources and *unknown outcomes*; a timeout never proves that a provider did not act. Operational strategies belong to SD-06/07.
- **Dates:** sample collection, AST measurement/test, source release, record update and research review are distinct event types. Do not derive time-based surveillance from a conveniently available date.

### 4.5 RT-07 — disclosure as an independent gate

- **Trigger:** a researcher requests a draft for a specific recipient. Having permission to inspect evidence does not imply redistribution permission.
- **Candidate handling:** identify original source rights and recipient/purpose permission; separately verify domain and institutional authority for the actual wording and release; if any critical decision is denied or unknown, **do not disclose**.
- **Output distinction:** a permissible local draft, when actually permitted, may exist without becoming a released document. No automated communication, public-facing research report, laboratory certificate or clinical recommendation has been authorized.
- **Diagram signal:** `SD05_Sequence_04_Disclosure_Denied` deliberately has **no outbound message to the intended recipient**.

### 4.6 RT-09/11/12 — repeated actions, fair product choice and exclusions

- **Repeated attempts:** distinguish potential duplicate research reference, two legitimate tests, rerun of notebook analysis, and repeated reviewer comment. What counts as the *same* business action has no signed rule yet. This phase asserts no database transaction, exactly-once side effect or technical idempotency design.
- **Option comparison:** use the **same eligible, lawful cases and reviewers** for O0, I1 and M1, pre-registered measures of scientific correctness, justified non-conclusions, provenance reconstruction, effort, usability and ongoing burden. An option cannot claim speed via incorrect joins. O0/no-build may win. See `SD05_Activity_02_Fair_Option_Evaluation`.
- **Out-of-scope:** no M2 genomic prediction inputs/model/targets, and no Track B early-warning alerts, without their distinct science, rights, validation and scope gates.

## 5. Illustrative diagrams — review artifacts, not implementation instructions

**Sequence views** are **semantic handoffs**. Messages should not be read as HTTP calls, service calls, asynchronous events, lab API availability, automated approval or guaranteed timing.

| Diagram | Why it matters |
|---|---|
| `SD05_Sequence_01_Qualified_Evidence` | Rights-conditional bounded evidence assessment; scientific note not signoff |
| `SD05_Sequence_02_Identity_Collision` | Unmatched/collided IDs safely produce unresolved linkage |
| `SD05_Sequence_03_Review_and_Correction` | Parallel reviewer comments and lab-origin source correction are different |
| `SD05_Sequence_04_Disclosure_Denied` | Recipient does not receive an unauthorized report |
| `SD05_Sequence_05_Release_Drift` | Versioned source truth can change without erasing history |
| `SD05_Activity_01_Option_Neutral_Research` | Conditional research handling with non-conclusion and stop branches |
| `SD05_Activity_02_Fair_Option_Evaluation` | Study/no-build decision without pre-choosing M1 |
| `SD05_State_Concerns_Not_One_Workflow` | Independent scientific/governance status axes, not a monolithic state machine |

![Conditional evidence sequence](SD05_Sequence_01_Qualified_Evidence.png)

![Scientific evidence and rights handling activity](SD05_Activity_01_Option_Neutral_Research.png)

![Separate semantic states, not a workflow state machine](SD05_State_Concerns_Not_One_Workflow.png)

All diagrams are provided in scalable SVG form, and flow diagrams additionally in editable DOT. The five sequences include editable Mermaid `.mmd` source files; the generated PNG/SVG visualizations represent the same candidate interactions. There is no approved executable workflow specification.

## 6. Lifecycle: why one giant `case_status` would misrepresent the research

There are **at least six orthogonal questions** whose answers may change independently: (1) source-use rights, (2) identity/biological linkage, (3) AST comparability and interpretation, (4) qualified scientific review, (5) source release/correction state and (6) recipient-specific disclosure. For example, `IDENTITY_UNRESOLVED` can coexist with `SOURCE_VERSION_KNOWN` and `DISCLOSURE_DENIED`. A reviewer can record a note even when identity remains ambiguous, if the institution permits discussing that ambiguity. A rights denial is not a “failed prediction.”

`SD05_Orthogonal_Status_Distinctions_17_CANDIDATE.csv` preserves 17 **proposed vocabulary examples** for review. It is **not** a schema, enum, canonical status catalogue or machine-enforced transition set. **No authoritative statuses, irreversible transitions, assignee changes, exception escalation, SLA, cancellation, expiration or timer policy have been established.** No Workflow Engine is justified by the current evidence. If a later observed institutional workflow contains consequential persistent states, explicit authority and recovery needs, redesign then rather than retroactively treating these as implemented states.

### 6.1 Separate state, decision, evidence and action

| Concept | Example (candidate) | Why it must remain separate |
|---|---|---|
| Raw evidence | source MIC `<=8/4` or original Genome ID | Cannot be rewritten by system interpretation |
| Candidate observation | exact-string ID collided with another source row | A data anomaly, not verified biological equivalence |
| Interpretation | “no defensible resistance conclusion” | Scientific outcome, not a software processing error |
| Review note | Expert A disagrees with Expert B | A comment does not automatically enact a policy or change the lab source |
| Rights status | use permitted for specific purpose/operation | Does not grant generic export/host/share permission |
| Source update | new version of a reference dataset | Historical version remains auditable |
| Technical failure | source endpoint unreachable | Unknown external outcome is not proof the source data do not exist |
| Business product choice | O0 adequate / I1 gap solved / M1 considered | Requires an actual benchmark and Product Owner decision |

## 7. Responsibility and trust boundaries under stress

For **all options**, the research user/PI may articulate a study intent; the original source holder or laboratory owns its source data and correction trail; the bioinformatician/source curator investigates linkage; a qualified microbiologist validates scientific comparability; institution/PI determines delegation and approved workflow; data steward/legal/rights holder determine allowed use and disclosure. These actors and rights are **not appointed or contracted by the existence of a candidate diagram** [S03,S09,S10].

For **conditional M1**, align candidate runtime responsibilities to SD-04 modules as follows:

| SD-04 module | Semantic interactions modeled here | What it does not own |
|---|---|---|
| `M1-L01` Research Case | RT-01/02; study question and purported eligibility context | Permission or lab scientific determination |
| `M1-L02` Source Evidence & Provenance | RT-01/03/06/10/13; exact locators, versions, originals and correction references | Source-lab measurements or rights to host |
| `M1-L03` Identity Investigation | RT-03; candidate links, missingness and ambiguity | Verified isolate identity without source corroboration |
| `M1-L04` Scientific Evidence Presentation | RT-04/05/12; raw AST/MIC and separate genomic evidence where actually available | Approved breakpoints, phenotype mapping or predictive model |
| `M1-L05` Review Notes & Dispute Trail | RT-05/06/08/09; human observations, dissent and reported corrections | Institutional review appointment or original source correction |
| `M1-L06` Research Output & Disclosure | RT-07; candidate report view and explicit rights boundary | Permission to distribute or signed scientific/clinical claims |

**Implementation neutrality:** No interface class, database, queue, use-case handler, audit event store, scheduler, workflow engine, service boundary, authentication schema, email sender or deployment is implied. SD-06 may refine conceptual interaction contracts only once context warrants them.

## 8. Failure categories and correct stop behavior

| Distinction | Correct treatment to validate with owner | Avoid |
|---|---|---|
| Scientific non-conclusion | Preserve raw data/uncertainty and mark conclusion withheld | Fabricated `Susceptible`, gene-negative or clinical conclusion |
| Biological identity unverified | Record collision/unmatched/multiplicity and request qualified source corroboration | Numeric/fuzzy join, independent isolate count |
| Rights unknown or denied | Stop unauthorized processing/disclosure; record needed authority | “Public” interpreted as general reuse or sharing rights |
| Scientific reviewer not appointed | Keep notes as unapproved, no institutional signed outcome | UI role mistaken for credential/delegation |
| Different reviewers disagree | Preserve multiple views, no invented final arbiter | Latest note auto-wins |
| Original source corrected | Preserve both versions, track necessary reassessment | Overwrite history, treat researcher claim as lab correction |
| External source unreachable | Distinguish absent vs unavailable vs unknown outcome | Assume source deletion or request success/failure without evidence |
| Duplicate/interrupted attempt | Identify business-side duplicate risk; study actual effects | Assert exactly-once processing without a defined boundary |
| Unauthorized output recipient | No external disclosure | Display or review automatically enables export |
| Out-of-scope model or alert request | Reject current-scope commitment | M2 or Track B silently added to M1 |
| Unreliable baseline study | Postpone option choice until fair cases and measures exist | Mistake faster invalid analysis for successful M1 |

The table is **not** an error-code catalogue or retry rule. Failures with external side effects and uncertain outcomes need SD-06 design validation, while security/operations ownership belongs to SD-07.

## 9. Cross-document traceability and preservation checks

The package contains these **derived coverage registers**, each preserving upstream source identifiers/statuses rather than rewriting them:

- `SD05_BA_Acceptance_Coverage_32_NO_EXECUTION.csv`: all **32/32** BA acceptance scenario IDs mapped to one or more design walkthroughs; retains BA original `NOT_EXECUTED` and threshold states. Coverage means only **mentioned and reasoned about**, not verified, validated or executed.
- `SD05_SD04_Negative_Case_Coverage_14.csv`: all **14/14** original SD-04 LS cases mapped to one or more candidate RT scenarios; none tested.
- `SD05_Requirements_Traceability_66_UNCHANGED.csv`: all **66/66** original BA requirement IDs with original title, option scope, status and design-authorization fields carried through. Links derived through BA acceptance scenarios only where available; `NO_DIRECT_RUNTIME_SCENARIO_SOURCE_MAPPED` means no fabricated behavioral coverage. Original requirements remain unapproved.
- `SD05_Architecture_Driver_Coverage_13.csv`: all **13/13** SD-01 architecture driver IDs have at least one candidate scenario for impact review; not 13 satisfied drivers.
- `SD05_Authority_Gates_12_UNCHANGED.csv`: original **12/12** BA10 gates and their statuses/implementation authorizations preserved with an *additional* scenario-impact note; no gate closed.
- `SD05_Interaction_Semantics_18_PROPOSED.csv`: 18 proposed semantic collaborations, all `NOT_SELECTED_SD06` for implementation transport/endpoints.
- `SD05_Orthogonal_Status_Distinctions_17_CANDIDATE.csv`: 17 independent descriptive statuses, all `UNAPPROVED_SEMANTIC_VOCABULARY`.

**Authority statuses carried from source:** `GATE-01 NOT_SIGNED; 02 NOT_CONFIRMED; 03 NOT_EXECUTED; 04 NOT_APPROVED; 05 NOT_CONFIRMED; 06 NOT_SET; 07 NOT_EXECUTED; 08 NOT_EXECUTED; 09 EXCLUDED_PENDING_APPROVAL; 10 NOT_CONFIRMED; 11 NOT_CONFIRMED; 12 PENDING_39_PROPOSALS`. The 39 BA change proposals and 21 additional candidate requirement changes are **not merged or applied**. Nor have 22 potential data issues been approved into the inherited 151-record issue ledger.

## 10. Design alternatives: when simpler is the right answer

**O0 can work without a new persisted process state**: an authorized notebook file with explicit original locators and qualified external review may be sufficient. **I1** can address a narrow observed gap with a small checklist or notebook helper, if separately validated. **M1** is a candidate coordination view if and only if its benefits outweigh cost and safety burden under a real expert study. Even then, a modular single process is an initial hypothesis rather than a microservices, event-driven or multi-database decision. The absence of a workflow engine is a **deliberate deferral**, not a limitation automatically requiring one.

Proposed engineering evidence that would justify increasing complexity later: repeated documented manual state loss, material concurrent editing conflicts, a signed long-running review workflow with deadlines/escalation, distinct organization security boundaries, volume requiring independently scaled components, external integration needing recoverable delivery, or actual report-governance evidence. None is established by the current documentary baseline. The comparison is **unscored** because effort, cost and safety measurements have not been gathered.

## 11. Validation strategy and acceptance gate for SD-05

**Documentary checks that can pass now:** readable normal/failure paths; explicit external authorities; no silently inferred clinical/identity/AST/rights results; scenario IDs linked to sources; no implementation commitments; diagram/source integrity; correct carryover of 66 requirement/32 acceptance/14 LS/13 driver/12 gate IDs; no modification to inherited governance registers.

**Checks that cannot pass now:** scientific correctness with competent reviewer, actual source re-export identity reconciliation, permitted access and export, authentic institutional role/delegation, representative user case observation, fair O0/I1/M1 experiment, performance measurement, installed/deployed runtime behavior, security operations, independent acceptance execution and final build authorization. These remain **OPEN / NOT EXECUTED**.

**Proposed expert walkthrough protocol for SD-08 (not executed):** sample lawful real cases chosen and de-identified/permissioned by appropriate owners, include negative identity/AST/missingness and adverse disclosure examples, compare all eligible options on same expert-judged evidence, document non-conclusion and disagreements, independently reconstruct old/new source releases, and obtain actual rights/institution signatures before any live usage. Quantitative thresholds are `TBD` rather than invented. See BA original 32 cases for the intended acceptance language [S07,S08].

## 12. SD-06 handoff — permitted next work after explicit Product Owner approval

SD-06 may refine **conceptual interaction contracts and evidence-exchange boundaries** for demonstrated case flows, without assuming an HTTP endpoint or new source ingestion permission. The strongest candidates to resolve first are:

1. **Source reference semantics:** what exact source ID string, release locator, version, event date, provenance and raw observation must pass between case context, evidence view and reviewer?
2. **Identity-uncertainty representation:** how to distinguish unverified, unmatched, collided and corroborated claims without encoding biological truth by shortcut?
3. **Review comment vs correction:** minimum attribution, time, source version and authority needed; who can record a *note* vs modify a source record?
4. **Disclosure request vs release:** what evidence of source rights, named recipient and scientific/institutional authority must be present; how is “unknown” distinct from “denied”?
5. **Version refresh and failure:** how to distinguish old valid references from unavailable/changed sources; transport, timeouts and retry semantics only if actual integration is chosen.
6. **Repeated interaction and concurrency:** what is legitimately identical or separate scientific observation; what needs idempotency vs no duplicate suppression?
7. **Option gate:** has the real O0/I1/M1 comparison been authorized/performed? If not, keep contracts as candidate, avoiding premature M1-only APIs.

SD-06 must not invent endpoint names, payloads that imply verified isolate keys, signed reviewer roles, source rights, message or event protocols, numeric SLOs, provider APIs or data schemas absent authority. SD-07 examines quality/security/operations; SD-08 assesses architecture through external specialist-reviewed and actually executed tests where permitted. The separate formal Final BA Cross-Stage Audit, if requested, remains an independent gate.

## 13. Completion and release determination

| SD-05 documentary exit check | Result | Limitation |
|---|---|---|
| Normal and critical adverse paths described across all options | **PASS (documentary)** | No real user workflow validated |
| Runtime semantics traceable to actual BA cases | **PASS (structural)** | 32/32, none executed |
| SD-04 negative design prompts represented | **PASS (structural)** | 14/14, none tested |
| SD-01 drivers have candidate scenario coverage | **PASS (structural)** | 13/13, not driver satisfaction |
| Requirement history and draft authority preserved | **PASS (structural)** | 66/66 source IDs; 0 newly approved |
| 12 authority gates preserved without closure | **PASS (structural)** | All implementation authorizations still NO |
| Correct use of candidate diagrams | **PASS (documentary)** | No invented API/workflow/DB |
| Actual domain, legal, institutional validation | **NOT MET** | Named external authority needed |
| Evidence-backed option selection and implementation ready | **NOT AUTHORIZED** | O0/I1/M1 undecided |

**SD-05 result:** `DOCUMENTARY_COMPLETE_PENDING_PRODUCT_OWNER_ACCEPTANCE`, **not** `INSTITUTIONAL_POLICY_APPROVED`, **not** `TEST_EXECUTED`, and **not** `IMPLEMENTATION_READY`. The next step is SD-06 **only after explicit separate Product Owner approval**.

## Appendix — deliverables

- Main design assessment: `SD-05_Runtime_Scenarios_and_Review_Lifecycle.md`.
- 5 candidate sequence diagrams: `SD05_Sequence_01..05_*.{png,svg,mmd}`.
- 2 activity diagrams plus 1 status-boundary view: `SD05_Activity_01..02_*.{dot,png,svg}` and `SD05_State_Concerns_Not_One_Workflow.{dot,png,svg}`.
- Candidate runtime scenarios 13; BA acceptance coverage 32; SD-04 LS coverage 14; requirement traceability 66; driver coverage 13; authority gate preservation 12; 18 interactions; 17 status distinctions: CSV files as named above.
- Explanatory `SD05_Candidate_Runtime_Notes.md`, `SD05_Holds_and_Non_Decisions.md`, source index, QA summary, SHA-256 manifest and README.

**End of SD-05: awaiting Product Owner review and explicit SD-06 authorization.**
