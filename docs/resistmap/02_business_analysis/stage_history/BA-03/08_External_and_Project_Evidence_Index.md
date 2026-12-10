# BA-03 | Evidence Register — Exact Scope and Reuse Rules

**Record:** RM-BA03-SRC-008 | **Checked:** 2026-11-05 | **Purpose:** documentary/procedural source trace, not a new dataset audit or system validation.

## Source-use rules

- **Provider page → provider capability** only; its online availability does **not** establish its adoption or precise usage at a target institution.
- **Scientific/standards guidance → meaning/role boundary** only; no approval of our pipeline, sample, output semantics, clinical deployment or local policy.
- **Prior ResistMap discovery → approved documentary interpretation**, but role/process hypotheses remain unvalidated by actual users.
- **No independent source input** from the named AI/Data engineers, laboratory, research PI, microbiology reviewer, institution, patients or procurement stakeholder was obtained in this BA-03 session.
- A source-link appearing here does not grant redistribution, commercial reuse, uploading to third-party servers or use of sensitive material.

## External primary references

| ID | Primary source | Documented capability / concern supported | Explicitly does NOT prove |
|---|---|---|---|
| `E01` | [NCBI AST Browser Documentation](https://www.ncbi.nlm.nih.gov/pathogens/docs/ast/) | Submitted AST rows, multiple rows per isolate, MIC/zone/sign/standard metadata, CSV/TSV, cross-browser selection, source-verification caveat, collection vs create dates | Any particular researcher uses this; submitted test methods independently validated; rights granted |
| `E02` | [NCBI AST Browser](https://www.ncbi.nlm.nih.gov/pathogens/ast) | Submitted AST may disagree with genomic evidence, methods not comprehensively verified | A genomic result is authoritative lab AST |
| `E03` | [NCBI AMR Resources](https://www.ncbi.nlm.nih.gov/pathogens/antimicrobial-resistance/resources/) | AMRFinderPlus suitable sequences, curated acquired resistance genes and known mutations | Resistance phenotype prediction valid for all species/drugs |
| `E04` | [CARD/RGI](https://card.mcmaster.ca/analyze/rgi) | Resistome analyses from supported sequence forms, homology/SNP model logic | Clinical AST test or global drug interpretation rule |
| `E05` | [Pathogenwatch](https://pathogen.watch/) | Upload or inspect genomes; analysis, AMR predictions, MLST, comparisons and reports | User demand; that it fails or solves every research workflow |
| `E06` | [EUCAST 2026 breakpoint tables](https://www.eucast.org/bacteria/clinical-breakpoints-and-interpretation/clinical-breakpoint-tables/) | Current tables and versioned changes; applicable category/organism/agent scope | Retrospective lab standards chosen for a historic source row |
| `E07` | [EUCAST definition of S/I/R](https://www.eucast.org/bacteria/clinical-breakpoints-and-interpretation/definition-of-s-i-and-r/) | Since 2019 `I` signifies susceptible with increased exposure | Automatically binary R label or valid patient therapy choice by us |
| `E08` | [PHA4GE AMR resources](https://pha4ge.org/projects/amr/) | Standards/harmonization work for AMR output across tools | New platform novelty of simply combining reports |
| `E09` | [WHONET software and Automation](https://whonet.org/software.html) | WHONET 2026, breakpoint support and optional automation/monitoring/analysis | ResistMap alert readiness, historical false-positive rates |
| `E10` | [WHONET Training Center](https://whonet.org/training.html) + [WHONET Features](https://whonet.org/features.html) | BacLink import/mapping, source formats, export, breakpoint support | Any particular hospital actually runs WHONET |
| `E11` | [NCBI AST/Isolates at GCP](https://www.ncbi.nlm.nih.gov/pathogens/docs/ast_gcp/) | Documented table-specific `target_acc` join suggestion; alpha/mismatch caveat | Universal genomic-run/AST join contract, frozen database snapshot |
| `E12` | [NCBI Pathogen Detection Help](https://www.ncbi.nlm.nih.gov/pathogens/pathogens_help/) | AMRFinderPlus gene hierarchy and restraint against over-specific allele calls | Phenotypic drug susceptibility determination |
| `E13` | [Pathogenwatch FAQ](https://cgps.gitbook.io/pathogenwatch/faq) | Public genomes have varied assembly workflows; accessible quality indicators and analysis versions | That uploaded genomes are fit for the project by default |
| `E14` | [PHA4GE hAMRonization GitHub](https://github.com/pha4ge/hAMRonization) | Format harmonization of supported tools; version/field limitations | Identity verification, clinical lab interpretation, authorized export |
| `E15` | [EUCAST method and QC guidance](https://www.eucast.org/bacteria/methodology-and-instructions/disk-diffusion-and-quality-control/) | Standardized AST methods, QC, clinical lab responsible for final susceptibility report | Local lab's verified procedure or ResistMap signing authority |
| `E16` | [WHO GLASS NRL guidance](https://www.who.int/publications/i/item/9789240010581) | Distinct reference lab roles and quality/surveillance functions | That a national institution is a ResistMap partner |
| `E17` | [ASM minireview on genotype–phenotype discordance](https://pubmed.ncbi.nlm.nih.gov/33441396/) | Expert-reviewed field discussion of genuine genotype/phenotype discordance | Particular project's disagreement frequency or adjudicated case |

## Project source register

| ID | Source file / section | Use in BA-03 | Status limitation |
|---|---|---|---|
| `P0` | `/mnt/data/ResistMap_Proposal.pdf`, October 2026, 7 pp. | Original project Track A and Track B, proposed roles | Proposal, not clinical/field observation |
| `PD03` | `ResistMap_PD03_Target_Users_Research_Workflows_v0.1.md` §§6–10 | Candidate JTBD-A1–A5 and W-A, W-L, W-B | Approved as desk-derived hypotheses, *not* verified site As-Is |
| `PD04` | `ResistMap_PD04_Existing_Solutions_Competitive_Landscape_v0.1.md` §§2–5 | O0 comparative environment, capability and no-build counterfactuals | Comparison of capabilities; no live user task testing |
| `PD05` | `ResistMap_PD05_Data_Scientific_AI_Feasibility_v0.1.md` | Dataset saved-output and QC/AST identity limitations | No independent rerun in BA-03; no technical approval |
| `PD06` | `ResistMap_PD06_Product_Vision_Value_MVP_Discovery_v0.1.md`; `DISC-DCR-001` | Owner accepted provisional M1 vs blocked M2 | No implementation approval |
| `PD08` | `ResistMap_PD08_Validation_Strategy_Discovery_Decision_v0.1.md` | Designed scientific/user tests and conditional go-to-validation | Protocols unexecuted |
| `BA01` | `ResistMap_Business_Analysis_Kickoff_v0.1/02_BA01_Discovery_Handoff_Review_v0.1.md`, `OPEN_ISSUES_AND_DEPENDENCIES.csv` | 12 inherited unresolved dependencies; analysis scope | BA-01 owner approved, unrelated external approvals open |
| `BA02` | `ResistMap_BA02_Stakeholders_Authority_Elicitation_v0.1/01_BA02_...`, `02_...`, `03_...`, `BA02_OPEN_ISSUES.csv` | Candidate actor/authority split and field protocol | BA-02 conditionally approved, **no** participant contact |
| `SKILL` | `Business-Analysis-Skill.md`, sections 3, 8–11, 23–25 | Evidence-status control; current-state boundary, exceptions, valid modeling; handoff gates | Methodology guide, not ResistMap data |

## Process-to-evidence trace

- `D1-01..D1-05` → `E01/E02/E11`
- `D2-01..D2-04` → `E03/E12`
- `D3-01..D3-03` → `E04`
- `D4-01..D4-04` → `E05/E13`
- `D5-01..D5-03` → `E08/E14`
- `D6-01..D6-04` → `E06/E07/E15`
- `D7-01..D7-04` → `E09/E10/E16`
- `A01..A10` → `PD03`, `PD04`, `PD05`, `BA01`, `BA02`, *with provider links where available*, classified `S/H/U`.
- `X01..X24` → `E01..E17` as identified per exception in `04_*` (scenarios NOT observed).
- `MET-01..MET-10` → `PD08` validation design and field hypotheses; values **not measured**.

## Retrieval/quality note

Pages were consulted as publicly available sources on 5 November 2026. Provider documentation is mutable; no contractual or data-license verification was performed. Where a process step is composed from several sources, the document explicitly labels it **desk synthesis**. The original project notebook and raw data were **not executed or independently reaudited** during BA-03.
