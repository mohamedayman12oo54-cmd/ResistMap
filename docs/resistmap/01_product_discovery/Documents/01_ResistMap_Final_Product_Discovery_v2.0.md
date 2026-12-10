# ResistMap — Final Consolidated Product Discovery

**Edition:** v2.0 · **As-of:** 9 November 2026 · **Source baseline:** PD v1.2 · **Audience:** project discussion, Product, FE/BE/AI architects


**Document status:** Final consolidated **documentary reference** for discussion and downstream *conditional* architecture preparation. This edition supersedes neither source scientific observations nor source rights decisions, and is **not** an executable SRS, an institutional sign-off, or an implementation approval. The Product Owner approved documentary progression through Discovery, BA, SD and EIRA. No external legal/scientific sign-offs are inferred.

**Read this correctly:** *Documented evidence* = reproduced source-frame observations or historical records. *Design guardrail* = conservative engineering rule adopted for safe planning, not an institution-approved medical rule. *Candidate* = scenario / capability awaiting verification. *Blocked* = must not be claimed or implemented in current scope. We group unresolved questions for clarity without changing the original status of any of the 66 requirements or 12 authority gates.


## 1. Executive product thesis

**ResistMap is a proposed non-clinical AMR research-support approach** to help qualified researchers examine laboratory susceptibility (AST) observations and related genomic evidence with traceable sources, explicit identity uncertainty, faithfully represented MIC/phenotype information, qualified human interpretation and controlled research communication. It is **not** a diagnostic product, clinical decision-support tool, antibiotic treatment recommender or substitute for source-lab testing.

**Problem class supported:** public biomedical data can be distributed among genome records, AST measurements, sequencing accessions and specialist tools, with inconsistent identifiers and methodological context. **Demand still unproved:** no completed institution-specific researcher observation, measured time saved, willingness to pay, acquisition channel or validated product differentiation has been established.

The original proposal envisioned **explainable genomic resistance prediction and surveillance / early warning**. That remains the **long-term vision**. Current evidence supports only a narrower, *provisional* evidence-first research investigation; it does not support a production predictor or real-time surveillance.

### The single-sentence presentation version

> ResistMap explores how to make antimicrobial-resistance research evidence traceable, scientifically reviewable and honest about uncertainty; before building a platform, we will show that it improves a competent existing-tool workflow on real, authorized research tasks.

## 2. Research problem: what we know versus what we have not proved

| Area | Source-grounded finding | What must not be claimed |
|---|---|---|
| Fragmented information | Public AMR and genomic tooling cover different evidence types and identifiers. | All target laboratories work badly or have adopted these tools. |
| Evidence provenance | Source export rows and names may not support a stable case linkage. | Every genome record is one isolate with one AST result. |
| AST interpretation | Missing method/standard/year, compound values and discordant categories exist in the audited source frame. | All these observations are automatically convertible to R/S labels. |
| Research decision support | Evidence-first case reconstruction is a plausible need. | End users already requested, approved or pay for ResistMap. |
| Software need | O0 plus a qualified SOP is a viable baseline. | Building a dashboard is inherently better than existing tools. |
| AI feasibility | No raw sequence, variant or resistance-gene feature matrices in uploaded audited CSVs. | A genomic resistance prediction model can be trained and validated from these CSVs alone. |

## 3. Audience and accountable authority

The proposed primary user is an **AMR researcher**, supported by **bioinformatician / AI-Data engineer** for source identity, a **qualified microbiologist** for interpretation, the **originating laboratory** for original AST measurements and corrections, and a **PI / institution / data steward / rights authority** for review permissions and disclosure. The **Product Owner** controls product and documentary choices but cannot confer source-data rights, certify biological identity or sign laboratory corrections. These are **candidate roles**, not proof of recruited or appointed users.

### Candidate jobs-to-be-done

1. Frame a bounded, research-only organism–drug or evidence question.
2. Locate records from approved sources and preserve exact source versions, record IDs and retrieval history.
3. Check whether sequencing accessions, assemblies, isolates and AST records refer to a defensible source case — or explain why the link remains uncertain.
4. Inspect original AST observations, MIC signs, compound text, units, methods and testing standards without forced reclassification.
5. Compare evidence types without treating a genomic determinant as identical to a laboratory phenotype.
6. Record researcher interpretation, unresolved contradictions, reviewer comments and appropriately withheld conclusions.
7. Share only outputs permitted by source rights and relevant institutional approvals, with visible limits and provenance.

## 4. Data feasibility snapshot (audited source frame, not verified isolate cohort)

| File / measure | Audited value | Correct interpretation |
|---|---:|---|
| Genome metadata rows | 62,385 | Source metadata records; all E. coli in the supplied snapshot. |
| AMR rows | 195,795 | Source AST/AMR observation rows, not independent isolate labels. |
| SRA crosswalk rows | 6,983 | Name/SRA text crosswalk rows, not sequence-feature arrays. |
| Collided metadata Genome ID text groups | 1,370 | Identifier integrity hazard; do not assert 1:1 identity. |
| AMR IDs unmatched by exact metadata Genome ID | 1,282 | Observed source-key mismatch. |
| AMR rows represented by unmatched IDs | 21,991 | Must not be auto-matched by stripping zeros. |
| Compound MIC strings containing `/` | 10,166 | Preserve comparator and text as reported; do not coerce to scalar. |
| Missing AST testing-standard field | 37,494 | Interpretation may be non-comparable without further context. |
| Missing testing-standard year | 84,918 | No universal retrospective reinterpretation. |

Additional source findings: 100,617 measurement-only AMR rows lack a `Resistant Phenotype`; 73,533 phenotype-only rows lack a measurement; 21,645 contain both; 239 genome–drug pairs report differing nonempty phenotype categories; 6,689 exact duplicate AMR rows have no authorized deduplication rule. Reported historical notebook-derived 66,984 versus 67,060 label rows remain unresolved. **These counts are taken from the archived audit and were not recomputed for this new document**.

There is no validated target-isolate cohort yet. *E. coli* is an attribute of the supplied data snapshot, not formal choice of model organism; *K. pneumoniae* is not represented in these uploaded CSVs.

## 5. Honest solution alternatives and differentiation

| Option | Minimal shape | Decision today | What would justify moving forward |
|---|---|---|---|
| **O0** | Existing tools + scientific SOP + reproducible notebook and evidence ledger | Baseline retained, possible no-build | Adequate science/rights/comprehension and effort in real workflows. |
| **I1** | One narrowly scoped process, report or data-handling improvement | Candidate only | A measured O0 residual gap and proportionate cost. |
| **M1** | Evidence-first research workbench with visible source and review constraints | **Provisional hypothesis**, not build approved | Safe, reproducible additional value beyond competent O0/I1 on identical authorized tasks. |
| **M2** | Genomic prediction and explainability | **Blocked** | Features, labels, target, leakage-aware tests and independent approval. |
| **Track B** | Longitudinal surveillance and early-warning | **Deferred** | Source representativeness, comparable time/methods, validation and governance. |

ResistMap should **not** claim novelty from simply plotting resistance rates, discovering known resistance determinants or offering a search UI, because public and research tools may already provide related functionality. Its proposed differentiation is **reviewable evidence lineage, correct uncertainty and cross-source research case context**, pending user evidence.

## 6. Smallest credible demonstration for the discussion

A **synthetic-only research case walkthrough** may show: (1) identify a question; (2) open source references; (3) see a conflicting or ambiguous Genome ID; (4) inspect an original `<=8/4` MIC as raw text; (5) return **not sufficiently evidenced / non-comparable**, with an explanatory review note; (6) demonstrate that an unauthorized share/export is not represented as successful. This illustrates **desired behavior**, not a verified implementation or real scientific accuracy result.

Do not display real host/patient-related data or claim integration with BV-BRC, CARD or NCBI unless rights and connection have been verified.

## 7. Falsifiable validation and success measures

The validation unit is a **real, permitted research task**, with the same eligible source cases and comparable qualified reviewers for O0, I1 and M1. Candidate indicators: correct evidence interpretation and appropriate non-conclusion; source-release reconstruction; errors in proposed isolate links; reader comprehension; active reviewer time, rework, maintenance effort and total operating cost. Quantitative thresholds and sample-size plans must be prespecified by owners **before** a formal comparison, not chosen after seeing outcomes.

**No-build criterion:** if competent O0 is as safe, understandable and sustainable, resist unnecessary implementation. **I1 criterion:** only a measured, bounded O0 gap merits a small change. **M1 criterion:** a larger workbench must earn its ongoing operating cost and risk.

## 8. Product boundaries carried into every future artifact

- Research-only framing; no clinical diagnostic, patient-facing or antibiotic treatment recommendations.
- Original AST observations remain source-owned; researcher notes do not overwrite them.
- Raw string identifiers, MIC text/comparator, method, unit, release and provenance must not be silently repaired.
- Any missing or ambiguous identity must permit an explicit non-conclusion.
- No automatic numeric/zero-trim/fuzzy ID repair; no unapproved deduplication or universal `I` remapping.
- Rights to access, analyze, host, export and disclose are different decisions.
- M2/Track B do not appear as active MVP promises.

## 9. Five decision bundles — less conversational noise, same scientific truth

The historical record includes many unresolved items. For an efficient discussion and downstream preparation we **group**, rather than erase, them into five real decision bundles:

| Decision bundle | Single review question | Accountable reviewer (to be confirmed) | Evidence for closure | Preserved gate links |
|---|---|---|---|---|
| **D1 — Intended research setting and permitted use** | Who is the actual research sponsor and what purpose, data rights, privacy and sharing permissions apply? | Data steward / institution / rights holder | Signed purpose-and-rights record; restricted dataset inventory | GATE-01; GATE-02 |
| **D2 — Data identity and scientific interpretation** | Can the source identify Genome / BioSample / SRA / AST observations faithfully, and how are MIC/SIR conflicts reviewed? | Source curator + AI/Data + qualified microbiologist | Original full-string re-export, join audit and approved scientific rubric | GATE-03; GATE-04; GATE-05 |
| **D3 — Real researcher need and O0 benchmark** | Which real recurring research tasks are poorly handled by competent existing tools + SOP? | Research participants / independent reviewer / Product Owner | Permitted user sessions, same-case benchmark, comprehension and cost evidence | GATE-07; related scientific gates |
| **D4 — Product option and bounded build scope** | Should we use O0, narrowly improve to I1 or build evidence-first M1? | Product Owner with affected user/science advisers | Fair comparison decision and minimal in/out scope, including a no-build result | GATE-07; GATE-08; GATE-09 |
| **D5 — Executable requirements and delivery decision** | Which requirements, acceptance criteria, owners, budget and risk controls are actually signed for a selected option? | Product Owner / BA / QA / engineering / institutional approvers | Versioned selected-option SRS, acceptance thresholds, rights and release approvals | GATE-06; GATE-10; GATE-11; GATE-12 |


A decision bundle is **not** a substitute for the underlying 12 authority gates. No gate is closed by creating this table.

## 10. Handoff to the next disciplines

**Frontend:** research story, candidate actor journeys, uncertainty/non-conclusion examples, prohibitions on clinical-looking claims, synthetic task cards. **Backend:** original-source and identity limitations, research-case auditability, lawful data eligibility, distinctions between source truth and reviewer annotations. **AI/Data:** qualified source linkage, feature eligibility, AST comparability, historical notebook reconciliation; **no prediction model mandate**. **Implementation planning:** compare no-build, narrow I1 and M1; do not set development milestones for a selected option before a signed build decision.

### What can begin without waiting

A synthetic walkthrough, user-question guides, data-audit scripts, source-identity test fixtures, candidate UI states and architecture sketches may proceed as **exploration**. They must not be sold as user validation, real processing or an approved executable scope.


## Controlled references and traceability

The historical source archive remains authoritative for detailed identifiers and unresolved statuses. This consolidated document is a **navigation and planning layer**, not a silent edit to the source registers.

- `ResistMap_Final_Product_Discovery_v1.2_Documentary_Baseline.zip` — final Discovery source; particularly `final_documents/01`, `02`, `03`, `04`, `05`, `06` and `09`.
- `ResistMap_Final_Business_Analysis_v1.0_Documentary_Handoff.zip` — final BA source; especially `final_documents/01`, `03`, `04`, `07`, `09`, `10`, `11`, `12` and the original CSV registers.
- `ResistMap_Final_System_Design_v1.0.zip` — final SD source; `01_final_reference/01_FINAL_SYSTEM_DESIGN_REFERENCE.md`, original SD-01 through SD-08 and SD09 controlled registers.
- `ResistMap_EIRA_07_Final_Readiness_and_FE_BE_Handoff_v0.1.zip` — separate evidence-readiness closure context; Gate A / D remain uncleared.

The original proposal was authored in October 2026; the documented source audit and later baselines were dated November 9, 2026. Statements in the proposal about working predictive/early-warning capabilities are **original vision**, not verified built capability.

