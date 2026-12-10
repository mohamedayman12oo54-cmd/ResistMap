# ResistMap — BA-04 Business Information & Data Context Assessment

**Document ID:** RM-BA04-001  
**Edition:** v0.1, 2026-11-05 (Africa/Cairo)  
**Gate:** BA-04 **DRAFT — awaits Product Owner approval**; BA-05 has **not** started.  
**Authoring mode:** desk and source-document research; **no primary data extraction, genomic analysis, participant interviews, qualified microbiologist consultation, or AI/Data engineering sign-off** completed during BA-04.

## Executive decision / الحكم

BA-04 can establish a **candidate information model and vocabulary** required to investigate the M1 evidence-review research task without pretending the vocabulary is a signed business policy, completed dataset profile, physical database schema, API contract or validated clinical interpretation. The project must distinguish **source-supplied laboratory measurements**, **source-reported categorical interpretations**, **genomic analysis observations**, **human research opinions** and **future model-generated predictions**. Every value needs source/time/version context, and every proposed linkage needs falsifiable evidence.

**Proposed disposition: CONDITIONAL BA-04 DESK INFORMATION BASELINE FOR OWNER REVIEW.** Data contracts, joins, minimum fields, source-of-truth policy, retention, rights, AST interpretation, species/drug/model and M2/Track B specifics remain **OPEN/BLOCKED/DEFERRED**. Approval of this analysis only authorizes progression to BA-05 if separately instructed by the owner, and does not grant data processing, export or implementation permission.

## 1. Scope and non-scope

**Investigated:** what is a biological isolate vs a specimen or SRA run; original genome and AST object types; identifiers and source lineage; measurement semantics; versions/standards; provenance; data rights and stewardship; M1 case, review and output information hypotheses; M2 and Track B interface boundaries; source-to-information and information-to-case traceability.

**NOT done:** physical ERD, entity keys or indexes, DB table design, normalized SQL/NoSQL model, API payload, hospital/LIMS integration approval, retention or access role policy, prescriptive lab workflow, ML label transformation, clinical breakpoint reclassification, cohort re-audit or scientifically validated sample counts. **BA-05 Business Rules** is separate and not initiated here.

## 2. Actual evidence vs proposal

| Source layer | What this investigation can rely on | Limit of inference |
|---|---|---|
| Original Proposal (P00) | Intended genome/AST evidence, research review, predictive and surveillance vision | Not implementation, live customers or validated field semantics |
| Approved Discovery (D00/D05/D08) | Provisional M1 vs O0, M2 blocked, prior notebook output and unresolved scientific feasibility | Not independent rerun, model or data policy |
| BA-01..03 (BA01/02/03) | Approved/conditional analysis boundaries, hypothetical users and reconstructed As-Is | No observed institutional process or verified role authority |
| NCBI (W01–W04, W15) | BioSample/SRA run distinctions, submitted AST observations and partial link fields | Not submitted-method assurance or guaranteed 1:1 biological links |
| EUCAST/CLSI (W05–W07) | Standard-specific categories and versioned interpretation requirements | Not authorization to reclassify any historic original record |
| MIxS/hAMRonization/AMRFinder/CARD (W08–W11/W16) | Contextual metadata and genotype output conventions | Not proof of validity of a particular prediction or gene–phenotype equivalence |
| WHO GLASS/WHONET (W12/W14) | Relevant surveillance context fields and denominator concepts | Not Track B eligibility of the available Arcadia cohort |
| Arcadia catalog (W13) | A v1 published E. coli genotype–phenotype dataset with public file descriptions | Not a downloaded, inspected, licensed or quality-approved source copy |

## 3. Information domains and boundary hierarchy

1. **Source/permission domain:** publisher, exact release, permissions and intended use. Access rights belong to the actual rights holder/controller, not the BA team.
2. **Biological/sample domain:** sample, isolate, source taxon, specimen metadata where allowed. Biological isolate identity must not be inferred from sequencing-file count.
3. **Sequence/genome domain:** BioSample, SRA Study/Sample/Experiment/Run, assembly, variant and pipeline evidence. Run ≠ isolate ≠ study.
4. **AST/laboratory domain:** test event and method, organism and antimicrobial, MIC or zone measurement, original category, version/standard, lab provenance. Measured and interpretation layers distinct.
5. **Genomic-determinant domain:** analysis inputs, caller and reference DB versions, gene/variant hits, detection evidence and limitations. These are in-silico findings, not direct culture phenotypes.
6. **Research review domain (M1 candidate):** question, evidence bundle, missingness, comparability consideration, qualified review opinion, as-of source references and permission-controlled report.
7. **Prediction domain (M2 BLOCKED):** model/target/input/label/evaluation artefacts separate from measured AST, no permitted performance claims.
8. **Surveillance domain (Track B DEFERRED):** source population, eligibility, site, time window, repeat-isolate definitions, comparable test regimes, denominators and reference events, none justified by raw genomic record count alone.

**Key principle:** A joined row is *not* automatically a unique physical isolate, validated measurement, approved scientific interpretation, permitted report or surveillance event.

## 4. Conceptual unit of investigation: research case

**Candidate M1 research-case lens (not a committed system feature):** a researcher asks, for a named study/source sample and an organism–antimicrobial context, *what do the original AST results and original genomic findings actually establish and how reliable is the linkage and comparability?* A case may reference multiple original records; multiple sequencing runs and assays may exist; a reviewer may conclude that there is insufficient information. Distinct case conclusions cannot rewrite source lab AST.

**Hypothetical high-level candidate information flow:**

`Source release + use rights` → `original isolate/sample IDs + original AST` and `sequence asset + original genomic analysis` → `explicit association evidence` → `candidate evidence bundle` → `reviewed interpretation (if authorized)` → `bounded source-cited research report (only if permitted)`.

Each arrow above is a proposed investigation association, not an implemented ETL, API, integration or institutional SOP.

## 5. Identity semantics — primary source separation

- `BioProject`: study/project context; not a biological isolate.
- `BioSample`: metadata about the sample; may connect to AST results and sequence assets, but is not sufficient proof of all study-specific isolate identities.
- SRA `Study`, `Sample`, `Experiment`, `Run`: distinct accessioned layers; several experiments/runs can relate to a sample. [W03/W15]
- `Assembly`: assembled genome product and version, potentially different from a run and a biological isolate.
- `Strain name` or `Genome ID`: source-local identifier or constructed key, not automatically globally unique.
- `Antibiotic record` and `test event`: one isolate can contribute many organism–drug–time/assay observations.

**Use as an audit hypothesis, not database keys:** namespace + original value + accession version + source release + mapping evidence; keep multiple candidates, conflicts and missing links explicitly. One-to-one join assumptions and duplicate resolution decisions belong to source stewards, AI/Data and biological reviewers.

## 6. AST observation vs interpretation

The presence of `S`, `I` or `R` must not silently replace a raw MIC or disk-zone measurement; source tests and interpretations may be dated or incompatible. Preserve:

- raw drug name and drug combination; exact reported assay channel (MIC, disk, other);
- original numeric text and MIC comparator (e.g. `>`, `<`, `>=`, `<=`), unit (typically mg/L), or zone diameter in mm where actually supplied;
- source interpretation category **as supplied**, separate from a later researcher-derived interpretation;
- original method, lab platform/reagent where supplied, reference standard family and edition, test date vs collection date;
- `missing`, `unknown`, `not applicable`, and `conflicting` as different cases; never use empty to mean susceptible.

EUCAST changed `I` in 2019 to *Susceptible, increased exposure* [W05]; EUCAST tables are versioned (2026 v16.1 effective 24 June–31 December) [W06]; CLSI maintains its own breakpoints/terms [W07]. **Do not combine or reassign categories across standards without a case-scoped, expert-approved rule**, and never treat a current breakpoint as proof that a historical reporting method used that version. No interpretation rules are being adopted in BA-04.

## 7. Genotype, review and prediction must be distinct

- `Genomic finding`: caller-detected resistance gene, mutation or other signal with reference, method and database/version; may have identity/coverage and algorithm tier such as RGI Perfect/Strict/Loose. [W09–W11]
- `Reported phenotypic AST`: lab-supplied observation, not generated by the genomic tool. [W01/W02]
- `Research interpretation`: attributed analysis of the relationship or its limitations, open to `not comparable` or `insufficient evidence`; no person currently granted institutional report authority.
- `Prediction`: future M2 model output conditional on approved organism/drug, labels, methods, model and external validation. **Not** a source-lab observation or approved confidence metric.

## 8. Data issues inherited from PD-05 — no invented reconciliation

Earlier *saved notebook outputs* documented **6,980 accepted IDs**, **66,984 retained genome–antibiotic labels** across 48 drugs, and **67,060 source-matrix labels**. The **76-record difference** is unresolved. Another source inconsistency labels *21 SRA mismatches* in one narrative while an old code output counted *zero mismatches* and *21 names with multiple runs*. In the previous inspected dataset, **4,987/6,980 IDs** had a year; the old inspected **74,356 AST-row** frame had **33,035 missing testing-standard values** (about 44.4% of that row frame, **not of genomes**). Study and geography skew and absent site frame preclude population claims. These figures are **historical notebook saved outputs, not rerun in BA-04**. [D05]

**Technical decision still blocked:** whether any source produces reliable, independent, paired, per-drug labels under a defensible definition. Recalculate raw and filtered counts, joins, reasons for exclusion and all denominators from exact source bytes. See document `04_Identifier_Identity_Join_Audit_Brief_v0.1.md`.

## 9. Candidate source-of-truth / authority — not adopted policy

- Source lab/submitter is evidence source for original AST; researcher does not edit it.
- Sequence repository/submitter is source for published accession and metadata history; AI/Data must verify exact assets/versions.
- Tool/database publisher is source for particular gene call vocabulary and release; technical reviewer is responsible for research reproducibility, not presumed clinical signoff.
- PI/domain reviewer is *candidate* owner of research opinion within approved scientific and institutional scope.
- Rights holder/institutional controller decides eligible processing/sharing, subject to applicable law and institutional governance.
- Product Owner decides product scope/stage approval but does not grant third-party data rights or a lab reporting license.

These are **candidate responsibility types**, not a functioning institution-specific RACI or fixed access matrix. Refer to `INFORMATION_AUTHORITY_AND_USE.csv` and BA-02.

## 10. Data quality questions and acceptance boundaries

Evaluate missingness by **source × organism × drug × AST method × reported standard/edition × test period**, *with clearly declared units*. Check identity collision and multi-run links, raw censor signs and units, category-version compatibility, genome input validity/QC, transformation reversibility, release hashes and use rights.

At BA-04, no numeric quality threshold, matching policy, mandatory field set, overwrite strategy, retention period or export authorization can be approved without a source and owner. See `DATA_QUALITY_AND_PROVENANCE_CONTROLS.csv` and `SOURCE_TO_REPORT_INFORMATION_GATES.csv`.

## 11. Track B and privacy hard boundaries

Track B time-series analysis needs an eligible cohort, specimen/site mix, repeat test/isolate handling, method stability, period and denominator. WHO GLASS [W12] uses clinical specimens and epidemiological variables for surveillance; Arcadia's older sampled genome table does not demonstrate a representative site-level surveillance feed. **No operational alerts, outbreak detection or population incidence inference**.

Bacterial genomic data do not automatically identify a person; however paired human specimen, exact date, institution, location or clinical metadata may be sensitive or re-identifiable depending on context. Data classification, lawful basis, contract terms, access control, retention and cross-border transfer are **context-specific legal/controller decisions**, not BA-generated policy.

## 12. Trace to BA-05, without starting BA-05

`BA-04 Information catalogue` → supplies vocabulary and unresolved information questions to later **BA-05 business-rule discovery**, *if owner authorizes BA-05*. BA-05 must separately determine who may establish interpretive, correction, comparability, eligibility, release and approval policies. Unapproved fields do not become system requirements or universal rules merely by appearing in the dictionary.

## 13. Source-specific evidence-type finding

Official BV-BRC AMR material distinguishes original phenotype/panel evidence from **computational predictions** and comments [W17]. This makes it unsafe to assume a genomic-AMR category from that service is lab ground truth without its evidence type. Hu et al. benchmark v1 exposes curated binary tasks rather than source-level MIC metadata [W18]; K. pneumoniae remains an unselected study lead [W19]; Vivli requires study-specific access terms [W20]. See `12_Source_Specific_Data_Context_Comparison_v0.1.md`.

## 14. Evidence, authority and current quality gate

**Evidence reviewed:** 7-page project proposal, approved Discovery documentation and PD05 caveats, BA01-03 documents, publicly accessible NCBI/EUCAST/CLSI/MIxS/PHA4GE/WHO/Arcadia/WHONET materials indexed in `SOURCE_INDEX.csv` on 2026-11-05.

**No evidence of:** real participant interviews; lab- or institution-specific authorization; current paired raw-data audit; new scientific model; permission for uploads/export; qualified reviewer signature; a live patient dataset; measured data-quality results; a working ResistMap system.

**Proposed gate:** approve the *desk-derived information and context analysis* only; keep **49 issues open** (32 inherited and 17 new) with their original blocking statuses. BA-05 remains **NOT STARTED** unless a distinct owner instruction follows. See `09_BA04_Quality_Gate_and_Owner_Decision_v0.1.md`.
