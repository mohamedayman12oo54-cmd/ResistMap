# ResistMap — SD-03 Scientific Information, Identity & Provenance Design

**Document ID:** RM-SD-03-001  
**Version:** 1.0 | **Date:** 2026-11-09 (Africa/Cairo)  
**Stage:** SD-03 of 09 — COMPLETE FOR DOCUMENTARY REVIEW; NOT IMPLEMENTATION-READY  
**Authorization:** Product Owner expressly approved the SD-02 documentation and instructed SD-03. This authorizes **bounded conceptual system-design analysis** only.  
**Status of output:** Analyst-generated conceptual candidate, **not** a source-approved data model, a physical ERD, database schema, data pipeline, approved scientific rubric or permission to ingest/share data.

> **Core distinction:** (1) a *source row or assertion*, (2) a *possible linkage supported by some evidence*, and (3) a *qualified scientific interpretation* are different things. A textual match does not establish a unique biological isolate, and an ambiguous source observation cannot be converted into a definitive clinical/ML label by design convenience.

## 1. Executive decision and scope

**SD-03 documentary conclusion:** The safest defensible information architecture is an **evidence-oriented conceptual map** that preserves what each original source reported, makes uncertainty and missing context explicit, and leaves biological linkage, AST comparability, data-use rights and reviewer authority **open until separately adjudicated**. This is a recommended *modeling discipline*, not a decision to build M1.

**In-scope now:** Define semantic information concepts; distinguish file-row provenance from verified organisms/tests; clarify likely original-identifier handling; show why source joins are not certified; state fidelity expectations for raw AST and MIC; map uncertainty/corrections; supply negative-case designs, cross-option applicability, evidence/authority blockers and explicit SD-04 handoff.

**Not authorized:** No ingestion of additional provider data; no private data transfer; no canonical unique biological key, one-to-one relation, physical ERD, normalized table design, API/DTO specification, specific parser implementation, model feature/target, S/I/R remapping, clinical judgment, actual reviewer role/signoff, source correction, institution workflow, alert, deployment or selected O0/I1/M1 product. M2 prediction is **BLOCKED**; Track B surveillance is **DEFERRED**. A Source Rights hold is not cured by creating a beautiful data diagram.

**Decision separation:** Product Owner stage permission does not close `GATE-02/03/04/05/06/07/08/10/12`. The separate Formal Final BA Cross-Stage Audit remains unexecuted; this document does not perform or waive it.

## 2. Source precedence, evidence classification and source inventory

**Authoritative documentary order for this design:** Latest controlled PD v1.2 and BA v1.0 final documents and canonical/overlay registers; accepted SD-01/SD-02 as downstream interpretations; original October proposal as historical vision, not active requirement authority. See `SD03_Source_Index.csv` for exact paths and `HANDOFF_ONE_PAGE.md` for the cross-phase warnings. The System Design Skill v1.0 guides design method, not biological policy.

**Status key used here:** `SOURCE_OBSERVED` means the prior AI/Data audit of supplied files measured a file property; it does not certify biology. `DOCUMENTED` = prior source assertion. `CANDIDATE` = an analyst-proposed conceptual structure or handling practice, not an accepted requirement. `UNRESOLVED` = independent evidence/authority missing. `BLOCKED` = no authorized implementation/claim. `NOT_EXECUTED` = test not run. Qualifiers remain attached even when a diagram has arrows.

### 2.1 Recorded source-file findings — **source-audit evidence, not new SD-03 measurements** [PD03, BA03, BA10]

| Original export | Rows | Columns | Meaning; explicit non-meaning |
|---|---:|---:|---|
| `BVBRC_genome_May31.csv` | **62,385** | 87 | Genome **metadata records**, all E. coli in this specific snapshot; not a verified count of distinct biological isolates. |
| `BVBRC_genome_amr_May31.csv` | **195,795** | 21 | AMR **export records**, not certified separate AST test events or valid supervised labels. |
| `SRA_to_genome_name.csv` | **6,983** | 3 | SRA/name crosswalk rows, not genomic sequences and not verified isolate relationships. |

Audit examples that shape the model (different units must **not** be added or conflated):

- **1,370** collided metadata *text Genome ID groups*; **1,282** unmatched AMR text ID values accounting for **21,991** AMR rows on an **exact string** metadata lookup. Suspected prior numeric conversion has **not** been causally proven; auto-trim/float/numeric repair is prohibited as an authority-backed link. Eight distinct AMR IDs can collapse under diagnostic trailing-zero trimming. [PD03]
- **913** flagged crosswalk cases (685 differing metadata-vs-AMR text IDs; 228 multiple source IDs for one name). **6,983** textual SRA–name alignments are not physical specimen/genome–AST confirmations. [PD03]
- **100,617** measurement-only AMR rows lack `Resistant Phenotype`; **73,533** phenotype-only AMR rows have no raw measurement; **21,645** have both. These are mutually exclusive audit partitions of exported rows, **not biological groups**. [PD03]
- **10,166** `Measurement Value` strings contain `/` (example `<=8/4`); **1,370** begin `==`; **37,494** records lack `Testing Standard`, and **84,918** lack a standard year. [PD03]
- **239** genome–drug pairs exhibit differing nonempty source phenotype categories (**136** include both Resistant and Susceptible); **6,689** exact duplicate AMR rows. These do not prove lab errors, test independence or permission to deduplicate. [PD03, BA04]
- **143** Egypt-labeled metadata records have no *exact* AMR name/ID match **in these three exports**; it does not mean no Egyptian AMR data exists. Historical notebook counts **66,984** vs **67,060** remain discrepant by **76** records; reproduced upstream source-frame numbers do not validate biological joins. [PD03]
- Current uploaded CSV archive includes **no genome sequences, resistance-gene features or variant feature tables**. Missing AST test dates/denominators prevent source-supported temporal surveillance design; `Collection Year` is not AST event time. [PD03, BA10]
- Potential host/clinical fields exist in original metadata. **Do not copy original rows** into this design package; rights to host/process/share/retain this particular export remain unknown. [PD03, BA03]

These counts come from the prior archived audit. **SD-03 did not re-run the raw-data audit or resolve identifiers; it checked documentary consistency and source-register status.**

## 3. Conceptual information model — NOT an ERD

See `SD03_Candidate_Conceptual_Information_Map.png` (also SVG, editable DOT and Mermaid) and `SD03_Conceptual_Information_Catalogue.csv` for 20 semantic concepts and their evidence status. The map intentionally has **no crow's-foot relationships, primary keys, foreign keys, normalized tables or multiplicity numbers**.

### 3.1 Four semantic layers

1. **Observed source representations:** an export snapshot, its metadata rows, AMR rows and SRA crosswalk rows. The **file-row** is the defensible unit of observation; it is not automatically the natural unit of biology.
2. **Reported identifier/biological concepts:** original source field and text claims (`Genome ID`, `Genome Name`, `BioSample`, SRA, assembly) and the scientific terms genome/isolate/AST event. Linkage is an **assertion under examination**, not an FK relationship.
3. **AST measurement and interpretation:** original reported phenotype, raw MIC/expression, drug, method/standard/edition and scientific review remain **separate**. A laboratory observation cannot be replaced by a researcher note.
4. **Provenance, rights and research accountability:** source release and permission; code/transform versions if derived; issues, uncertainty and revision references; optional case/report packaging **only if a justified option and role policy are later approved**.

### 3.2 Cardinality and identity: deliberately withheld

| Candidate relation / concept | What is established | What is *not* established |
|---|---|---|
| Source export → its file rows | Each of the three audited files has a measured number of rows. | Original provider release/refresh history or whether any row represents a unique specimen. |
| Metadata row → `Genome ID`/name/BioSample/assembly | A row may carry values in reported source fields. | Whether distinct rows, IDs, assemblies, specimens or genomes are 1:1. |
| AMR export row → `Genome ID`, drug, result context | Source observations can report Genome ID text, drug and result-related values. | Whether the row identifies a unique lab AST test/event or verified genome–drug–isolate unit. |
| Crosswalk row → Genome Name and SRA | Textual references can be compared in the export. | A verified biological identity link to the isolate, sample, AST test or sequence file. |
| Metadata ↔ AMR | Exact-text equality is available as a **diagnostic** operation on original export values. | That a matching string proves a biological join, or that unmatched rows can be repaired by numeric casting or truncation. |
| MIC expression ↔ source phenotype | Both may appear on one source AMR row, one or neither can be blank. | That MIC is a scalar or category can be inferred without method/standard-specific scientific review. |
| Genomic findings ↔ AST observations | Two different modalities may eventually be compared by qualified researchers. | Genomic feature availability, one-to-one linkage or prediction accuracy from uploaded CSVs. |
| Reviewed research case ↔ source evidence | A candidate grouping of **references** could aid reconstruction. | An approved workflow, report format, role permissions, signed finding or mandate to build M1. |

**Anti-pattern prohibited:** `metadata.GenomeID -> Genome PK -> AMR FK` as if it were a verified 1:many biological relationship. In these files the original text Genome ID is not a proven stable unique identifier. A real database physical key, if any, would be a separate design decision after source identities and option selection.

## 4. Candidate identity and linking contracts (15 explicit review topics)

`SD03_Identity_and_Semantics_Contract_Candidates.csv` contains `IC-01`–`IC-15` with source-data issues, proposed test IDs and gates. These are engineering **review constraints and questions**, not approved validation/ingestion logic.

**Four essential rules of safe reasoning now:**

- **Opaque IDs:** `Genome ID` is **original text**. Keep trailing zeroes and decimal-looking characters without interpretation. A value such as `562.100540` must not silently become `562.10054`, `562.10054` as float, or a supposedly equivalent numeric ID. The example is from the existing DQ test plan, not an independently verified biological ID.
- **Source-row reference ≠ biological ID:** An immutable file digest plus row position and original content, **if later lawfully stored**, can distinguish exact duplicate source records for audit/replay; it **does not** assert anything about one isolate or independent lab tests. A row position is stable **only in a specified immutable file version**, not across provider re-exports.
- **Match assertion ≠ confirmed relation:** Text matches are recorded, if needed, as *candidate observations* with exact operands, source rows, method, conflict/missingness and adjudication owner. `MATCHED_TEXT_UNVERIFIED` is an **illustrative analyst label**, not an approved software state or confidence value; the underlying source claim remains accessible.
- **Unknown cardinalities stay unknown:** Genome Name, BioSample, SRA and Assembly may be related in multiple ways. No data structure, diagram arrow or visualization should imply one isolate per name/run/assembly/AST row without original source verification and bioinformatics/laboratory review.

### 4.1 Diagnostic linkage outcomes — examples of documentation categories, not automated policy

| Input shape in provided evidence / test plans | Honest proposed analytical disposition | Disallowed inference |
|---|---|---|
| A metadata ID string collides across different metadata rows | Retain all source rows and explicitly describe ambiguous identity. | Merge, count a unique isolate or force a single AST partner. |
| AMR `Genome ID` has no exact metadata text counterpart | Record `unmatched in this snapshot` and preserve the AMR record. | Source record invalid/nonexistent; trimmed/float auto-repair. |
| SRA–name crosswalk text aligns | Call it a crosswalk *text reference* and document source evidence. | Source-verified specimen or AST event identity. |
| Exact AMR row appears multiple times | Distinguish original source row occurrences before adjudicating reason. | Delete “duplicate” or assert separate lab measurements. |
| A source correction becomes available later | Point to original and corrected **authoritative** releases as separate evidence. | Rewrite original source or silently replace lab truth. |

**Unblock `GATE-03`:** Obtain original provider/export full-length identifiers as strings with release manifest and independent source-level reference checks; establish provider semantics and biological cardinalities; reconcile mismatches, duplicates and the historical 76-record difference; obtain qualified review on a lawful sample before a verified cohort or join is declared. Document any irreparable gaps as unresolved, not successful matches.

## 5. AST / MIC fidelity and non-conclusion

The BA-03/BA-04 information context requires keeping raw source values distinct from scientific interpretation. The supplied AMR file exposes measurements and phenotype labels with material missingness and incompatible-looking forms. **The actual semantics of a field depend on its originating provider/lab, tested drug, method and standards edition; no blanket clinical rule can be introduced here.**

**Candidate preservation envelope for future evaluation:** original source field/value (including exact `Resistant Phenotype`, `Measurement Value`, method, `Testing Standard`, standard year/version, drug name, evidence and units *where present*), source file/release, source record locator and missingness. Proposed parsing into comparator/unit/components may be **separate derived annotations**, with uncertainty and raw text still available and a qualified rule. This is a suggested minimal evidence set, **not** a final database attribute list.

| Source shape | Evidence-preserving statement | What must NOT be done |
|---|---|---|
| `<=8/4` | Slash-containing *original measurement expression*, possibly compound/ratio-like; provenance needed. | Cast to floating-point `8`, take the first operand or assert a numeric MIC. |
| `==6` | Original unvalidated expression beginning double equals; needs source semantics. | Quietly rewrite to `=6` or valid MIC scalar. |
| Blank `Resistant Phenotype` with measurement | Measurement is reported; classification absent in source. | Assign Susceptible/Resistant/Intermediate from an assumed threshold. |
| Label present, measurement blank | Source label is reported; quantitative measurement is unavailable in this row. | Fabricate MIC or imply a standard supporting the label. |
| Nonempty `Intermediate`, `Nonsusceptible` or `Susceptible-dose dependent` | Keep exact source label and edition/year when available. | Uniformly collapse to S, I or R across mixed/unknown standards. |
| Two source reports disagree on genome–drug label | Preserve both reports and all known methods/dates/source references. | Vote, overwrite, label as lab error or choose a model target. |
| Missing `Testing Standard` / year | State that comparability is **unknown**. | Implicitly insert current year/version or assert comparability. |

No susceptibility or treatment recommendations; no prediction feature or target schema; no MIC-shift/surveillance outputs. An honest scientific outcome can be **insufficient evidence** or **not comparable**; those are *proposed research dispositions*, not a lab correction or policy-approved auto-classification.

## 6. Provenance and accountability: source → candidate link → review

The nine-layer record is in `SD03_Provenance_Layers.csv`. Its purpose is independent evidence reconstruction; it is **not** a request for event sourcing, append-only infrastructure, a provenance microservice or a workflow engine.

**Trace outline, conditional on permission:**

1. **Rights and purpose:** identify rights holder, permitted source, intended research question/processing purpose, allowed recipients and retention/disclosure conditions. `GATE-02` is still unconfirmed; do not operationally acquire/host/export before authority.
2. **Source snapshot:** capture verified URI, source publisher/release/manifest, file digest and acquisition context. Today source release URI/version and export chronology remain unverified; the local filename is not proof of publisher release date.
3. **Row/field origin:** when lawfully handled, identify exact immutable source-file version and row occurrence, preserve raw values and missingness. A record-level locator is a **technical audit handle only**.
4. **Derived association:** document the exact proposed matching evidence, assumptions, source-row set, competing interpretations, unresolved collisions and who checked the link. An analyst-generated link must never masquerade as provider attestation.
5. **Any analysis view:** note code revision, environment/tool/database version, parameters and inclusion/exclusion rules; store/refer to checks sufficient for independent replay. No specific software, metadata service or database is mandated.
6. **Scientific review annotation:** if independently appointed reviewers and rubric exist, show separate interpretation and its authority basis; preserve original AST and the possibility of unresolved conflict.
7. **Revision/correction:** preserve old and new authoritative source references and the correction channel; do not edit source laboratory truth via a research annotation.
8. **Research communication:** only within approved rights and nonclinical purpose, show uncertainty, provenance and reviewer limits. No default export/report/signature capability is authorized.

### 6.1 Temporal semantics must not collapse

`Collection Year` in metadata ≠ lab AST test-event time ≠ provider `Date Modified` ≠ retrieved-export timestamp ≠ reviewer annotation time. These are separate information meanings. In particular the current AMR export lacks an asserted per-test timestamp and representative surveillance denominators. Any chronological “trend”, temporal train/test split or public-health early warning based on those proxies would be unsupported. [PD03, BA10]

### 6.2 Source corrections versus researcher comments

A **source provider/lab** may make an authoritative correction under its own processes (unconfirmed here). A **researcher** may document a discrepancy or candidate interpretation if authorized. Those actions have different owners and cannot be represented by the same unspecified `corrected` flag. The project's version/notification policy is not yet confirmed (`GATE-10`); state-transition rules are therefore deferred to SD-05.

## 7. Data rights, privacy, and disclosure boundary

The original metadata may contain Host Age/Gender/Health/other clinical details. Presence of these fields is **not** a license to process or redistribute them. The package intentionally includes no original row-level clinical data, no direct identifiers, no source fetch instructions or embedded complete CSVs.

**Before any real processing or diagram-to-implementation step:** obtain release/purpose-specific rights, institutional privacy/ethics clearance as applicable, approved processing location, user access/delegation, allowed de-identification and retention/disclosure policy. Source-specific rights remain `NOT_CONFIRMED`. This applies to O0/I1 as well as M1 whenever their proposed operations access sensitive/restricted material; no-build does not waive compliance.

## 8. Implications of O0 / I1 / M1 (no selected architecture)

| Option | How evidence discipline can be expressed | Additional responsibility only if justified | Current stop |
|---|---|---|---|
| **O0** — existing tools + SOP + notebook | Reference immutable permitted exports; written source-ID caveats; original AST display; analyst-reproducible findings. | Existing process owners, scientific reviewers; no new ResistMap database. | Rights/source qualification and a competent real-user comparator still required. |
| **I1** — narrowly scoped improvement | Add only the actually observed missing context, e.g. a source-link note/template if measured O0 gap warrants it. | New component/report only for that residual need, owned by actual sponsor. | Cannot preselect feature or infer cost/benefit without fair O0 trial. |
| **M1** — candidate evidence-first workbench | May group references, display raw vs interpretation, unresolved ambiguity, reviewer context and version provenance. | Would add access, persistence, retention, correction propagation, report comprehension and security obligations. | Not authorized: `GATE-02/03/04/05/07/08/10/12` unresolved, no M1 build decision. |

**Guidance for SD-04:** Compare logical building blocks for all viable options. A source-row/evidence concept does not imply a storage service, an API or even a new application; a paper/SOP or notebook solution may satisfy a particular evidence requirement. Do not let the data conceptual model force M1 adoption.

## 9. Negative cases and validation intent

The source BA data revalidation register contains **15 tests**, all marked **`Executed=NO`** and **`Approved_By_Science=NO`**. This package retains the original condition, expectation and these two statuses **verbatim** and adds only `SD03_...` reference coverage in `SD03_Negative_Cases_15_Source_Aligned.csv`.

- **Identity / cardinality:** `DQ-T01`, `DQ-T02`, `DQ-T03`, `DQ-T11`, `DQ-T12` — opaque ID fidelity, collisions, crosswalk ambiguity and inadmissible isolate/regional cohort conclusions.
- **Measurement / conflicting result:** `DQ-T04`–`DQ-T08` — compound, double equals, contradictory phenotype, measurement-only and label-only.
- **Feasibility / time / rights / fairness:** `DQ-T09`, `DQ-T10`, `DQ-T13`, `DQ-T14`, `DQ-T15` — absent model features, missing test dates, sensitive metadata, release uncertainty and unbiased options.

**Design review ≠ test execution.** Source requirement scenarios (32) remain unexecuted, scientific test authority remains unappointed, and acceptance thresholds are not assigned. QA must later develop authorized fixtures, legitimate use permissions, expected outcomes adjudicated by specialists and trace links to approved requirements. The design intentionally declares no data-quality percentage threshold or accepted rule.

### 9.1 Walkthroughs (non-operational examples; no real source data processed)

- **Case A — Two metadata row instances share a `Genome ID` string.** A diagram must keep them as separate file-row evidence and *avoid claiming that they share a physical isolate or valid AST result*. `GATE-03` is needed to qualify any link.
- **Case B — AMR source row reports `<=8/4` and no phenotype category.** A research view may quote the original string, missingness and source context; it must not display a fabricated scalar MIC, S/I/R, or prediction. `GATE-04` needed for interpretation.
- **Case C — R/S source labels disagree for a genome–drug text grouping.** Both source records and their metadata remain visible. A qualified reviewer may later investigate whether they refer to distinct tests, changed standards, identity errors or other causes; **do not diagnose a lab error from the text pair**.
- **Case D — An analysis report cannot establish allowed disclosure.** `GATE-02` remains unresolved; the system design may describe the uncertainty but not presume publishing, emailing, API exporting or sharing underlying sensitive fields.

## 10. Architectural concerns, decision register and critical holds

`SD03_Unresolved_Information_Decisions.csv` has **10 evidence requests with owners expressed as *roles to be appointed*, not authorized people**. Highest-impact holds:

| Hold | Evidence that changes design | Downstream design currently forbidden |
|---|---|---|
| `HD-01/02` — source identity and biological cardinality | Re-export full source strings + provider namespace contracts + independent bioinformatics/AST-linked audit. | Verified cross-source joins; database ERD cardinalities; distinct-isolate counts. |
| `HD-03/04` — AST event and MIC policy | Source lab event/method/correction details; microbiologist standard/edition rubric. | Test-event dedup; auto category mapping; scalar MIC normalization. |
| `HD-05` — rights and sensitive fields | Rightsholder/institution/legal determination for intended processing, retention and recipients. | Processing/exporting source records or production storage. |
| `HD-06/07` — delegated review and time meanings | Real PI/lab delegation, source-correction policy and authentic test dates. | Reviewer signoff workflow, correction state and surveillance temporal logic. |
| `HD-08/09` — evaluation and options | Prespecified expert-approved tests; competent O0/I1/M1 matched-case comparison. | Declaring implementation fitness or selecting M1 architecture. |
| `HD-10` — requirements and audit control | Formal approvals of change proposals and BA audit policy as applicable. | Executable SRS and retroactive edits to original BA. |

**Original authority statuses remain unchanged:** `GATE-01=NOT_SIGNED`, `GATE-02=NOT_CONFIRMED`, `GATE-03=NOT_EXECUTED`, `GATE-04=NOT_APPROVED`, `GATE-05=NOT_CONFIRMED`, `GATE-06=NOT_SET`, `GATE-07=NOT_EXECUTED`, `GATE-08=NOT_EXECUTED`, `GATE-09=EXCLUDED_PENDING_APPROVAL`, `GATE-10=NOT_CONFIRMED`, `GATE-11=NOT_CONFIRMED`, `GATE-12=PENDING_39_PROPOSALS`. Full preserve+impact matrix in `SD03_Authority_Gates_12_Unchanged.csv`.

**Risk considerations for SD-04–08:** source-identity misassociation; AST semantics false certainty; source-rights breach; provenance gaps; implied laboratory reviewer authority; source correction overwriting; date conflation; overbuilding M1 despite unproven value. No unsupported numerical risk probability, severity score, SLA or business-impact number is supplied.

## 11. Traceability and change-control consistency

- Design-driver links: `AD-03` (opaque identity), `AD-04` (AST fidelity), `AD-05` (rights/privacy), `AD-06` (reproducibility), `AD-07` (authority), `AD-08` (blocked M2/Track B), `AD-11` (correction and dates), `AD-13` (provider contract) from accepted SD-01. This document does **not** modify those drivers.
- Existing requirement examples: `BR-02` reconstructable evidence, `BR-04` eligible case, `SR-02` source linkage, `SR-03` AST fidelity, `QR-01` evidence accuracy, `QR-03` identity transparency, `QR-05` rights/safe sharing. **All 66 original BA requirements remain drafts and unapproved**; source file and SD01 66-row mapping retain authoritative IDs/wording.
- All **22** Data Issues appear **unchanged** in `SD03_Data_Issue_Coverage_22_Unchanged.csv`, with added coverage notes only; none moved into the inherited **151** BA issues or marked resolved. The **21** Data Requirement Deltas and **39** BA09 proposals remain **separate, unapplied** candidate change queues. The 32 acceptance scenarios and 15 revalidation tests are **unexecuted**.
- No formal ADR selecting a physical data pattern is appropriate before option/identity/rights gates. The proposed reasoning rules in this step are not project-scoped new business policy. Changes to scientific classifications or original requirements must go through the relevant named governance owners and source-level evidence, not silent SD editing.

## 12. SD-03 exit checks and SD-04 handoff

| Criterion | Assessment | Basis / limitation |
|---|---|---|
| Candidate conceptual concepts separate source evidence, identity and interpretation | **PASS — documentary** | One annotated view; 20 semantic concepts; no ERD or multiplicities. |
| Opaque ID collisions and unmatched cases represented without false joins | **PASS — analysis discipline** | 15 candidate identity/semantics contracts; no authoritative joins performed. |
| MIC, phenotype, standard/version, conflict, missingness and time distinctions captured | **PASS — documentary** | §§4–6 plus source-aligned 15 negative cases; no new domain-science rule. |
| Rights, source changes and reviewer/lab authority remain distinct | **PASS — documentary, authorities OPEN** | Provenance layers, holds and unchanged gate status register. |
| Source/data issue and test coverage preserved | **PASS — structural QA only** | 22/22 data issue rows, 15/15 revalidation tests, 12/12 BA authority gates; all original statuses unchanged. |
| Approved scientific data model / ingest contract / source identity | **BLOCKED** | `GATE-02/03/04/05/10` and provider evidence missing. |
| Select M1 and authorize implementation | **BLOCKED / NOT DECIDED** | `GATE-07/08/12`, real O0 comparison and approved requirements missing. |

**SD-03 is complete as a bounded design-analysis deliverable for Product Owner review.** It is **not** an approved ERD, data schema, scientific cohort, legal permission or implementation baseline.

### SD-04 entry brief — only after separate Product Owner stage approval

1. Compare logical responsibilities for **O0** and **I1** before considering conditional **M1** modules; no new platform required by default.
2. If exploring M1, distinguish **source evidence reference**, **candidate association**, **review annotation** and **rights enforcement** as logical *concerns*, not automatically separate services or databases.
3. Trace each candidate block to actual SD-01 drivers and SD-03 contract questions; explicitly consider whether an existing notebook, file-based practice or narrow controlled artifact could suffice.
4. Keep all authority holds visible. Defer physical ERD, named API, hosting, complex event architecture, real permission role model and ML serving until source-level and stakeholder authorization supports them.
5. Preserve no-build as a valid outcome. SD-04 document quality **must not** be mistaken for project selection or permission to implement.

## Appendix — Package guide

- Main analysis: `SD-03_Scientific_Data_and_Provenance.md` (this document).
- Conceptual model: `SD03_Candidate_Conceptual_Information_Map.{png,svg,dot,mmd}`.
- Source-index and controlled cross-references: `SD03_Source_Index.csv`.
- Semantic reference: `SD03_Conceptual_Information_Catalogue.csv` (20), `SD03_Identity_and_Semantics_Contract_Candidates.csv` (15), `SD03_Provenance_Layers.csv` (9).
- Negative cases and unresolved evidence: `SD03_Negative_Cases_15_Source_Aligned.csv` (15), `SD03_Unresolved_Information_Decisions.csv` (10).
- Evidence continuity: `SD03_Data_Issue_Coverage_22_Unchanged.csv` (22), `SD03_Authority_Gates_12_Unchanged.csv` (12), plus README / QA and checksum manifest.

**No raw patient/host/AST source export rows are shipped in this package.** This is a conceptual research design review, not evidence that source data can legally be ingested, shared or used clinically.
