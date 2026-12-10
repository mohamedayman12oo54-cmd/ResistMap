# BA-04 — Business Information Glossary and Semantic Controls

**Status:** controlled *candidate vocabulary*, not a signed data contract. Source terms are preserved exactly; standard-specific interpretations must cite their edition and jurisdictional/temporal scope.

| Term | Working scientific/business meaning | False equivalence to avoid | Evidence/owner |
|---|---|---|---|
| AMR | Antimicrobial resistance subject of research | A product demand metric | Proposal / PD02 |
| Isolate | Bacterium cultured/separated in a specific source context | BioProject, generic strain label or SRA file count | Source lab / D05 |
| Specimen | Biological sample from which one/more isolates may be derived | Isolate automatically | W12, BA02 |
| BioProject | Project/study grouping in NCBI | Isolate | W15 |
| BioSample | Submitted metadata for a biological sample | Every SRA Run or lab specimen universally 1:1 | W03/W04 |
| SRA Study/Sample/Experiment/Run | Separate accessions for sequencing submission and runs | Four aliases of one organism | W03 |
| Assembly | Genome sequence assembly product and version | Raw SRA read run | W03; D05 |
| Phenotype | Measured laboratory characteristic, e.g. AST observation | Resistance determinant annotation | W01/W02 |
| AST | Antimicrobial susceptibility testing at lab | Genomic predictor | W01 |
| MIC | Minimum inhibitory concentration measurement | Category R or model probability | W01/W05 |
| MIC censor sign | Text operator indicating concentration outside measured dilution range or bound | A numeric equality when reported `>`, `<` | D05 |
| MIC unit | Concentration unit; source may report mg/L or other expression | Any numeric unit-free value | W01 |
| Disk diffusion | Zone diameter measurement, usually mm | MIC concentration | W01/W14 |
| S | Susceptible category *with specific standard context* | Universal zero label | W05/W07 |
| I (EUCAST since 2019) | Susceptible, increased exposure | Resistant or historical 'Intermediate' across standards | W05 |
| R | Resistant category under a particular standard/edition | A universal clinical claim without assay/source | W05/W07 |
| SDD | CLSI susceptible dose-dependent in applicable contexts | EUCAST I automatically | W07/domain TBD |
| Breakpoint | Interpretive threshold for specific organism/drug/method/standard and version | A universal threshold to apply to old records | W06/W07 |
| ECOFF | Epidemiological cut-off distinguishing wild type vs non-wild type, distinct from clinical breakpoint | A clinical treatment breakpoint | W05 |
| Genomic determinant | Sequence-supported resistance-associated gene/variant | Clinically confirmed resistance for every drug | W10/W11 |
| Genomic finding | Computational result, with caller/reference/version and evidence quality | Physical AST measurement | W09–W11 |
| Gene call cutoff | Tool-specific detection model/tier (e.g., RGI Perfect/Strict/Loose) | Model-predicted resistance probability | W11 |
| Reported category | Original source text of susceptibility interpretation | New reinterpreted target | W01/D05 |
| Derived category | A separately documented reclassification if ever approved | Original laboratory assertion | Expert decision TBD |
| Research opinion | Attributed qualified interpretation of evidence with uncertainty | Source correction, clinical AST report | BA02 |
| Case comparability | Whether records are scientifically comparable for an explicit question | Presence of columns alone | BA03 / reviewer TBD |
| Unresolved | Evidence insufficient to close a question | False or susceptible | D08 / reviewer TBD |
| Provenance | What source/version/record/tool/transform produced information | A citation to dataset home page alone | D05/W09 |
| Data lineage | Versioned transformations and association evidence connecting source and output | Invisible join inferred from similar names | D05 |
| Licence/right | Scope of allowed access, processing, sharing, attribution | Dataset being downloadable publicly | PD07/BA02 |
| Source of truth | Authority for *a particular type of assertion* within a context | One universal database that overrides all evidence | BA02 |
| Denominator | Defined population from which eligible surveillance counts arise | Count of deposited genomes | W12 |
| Incidence / prevalence | Epidemiological measure requiring design-specific denominator/sampling frame | Percent R of convenience database automatically | W12 |
| M1 | Candidate evidence-first research review workflow | Approved product spec / clinical workflow | D00 |
| O0 | Existing software + SOP/Notebook comparator | Proven worse than M1 | PD04/PD08 |
| M2 | Conditional prediction-inclusive research option | Validated model currently available | D05/D00 |

## Unknown / missingness vocabulary — PROPOSED

`MISSING_FROM_SOURCE` (field absent), `UNKNOWN` (supplied but meaning unavailable), `NOT_APPLICABLE` (field logically irrelevant), `WITHHELD` (permission restriction), `AMBIGUOUS_LINK` (multiple possible identity mappings), `CONFLICTING_SOURCE_VALUES` (incompatible values from sources), and `UNVERIFIED` (not rechecked) **should not be collapsed** for reasoning. This is an information-analysis proposal, **not a new system status enum or policy**.

## Observational value vs mapping candidate (example)

Original AST: `mic = ">32"`, `unit = "mg/L"`, `category_original = "R"`, `standard/version = unknown`. A parser *might* extract operator `>` and magnitude `32`; it **must not** assert a true MIC of exactly 32 or conclude that today's EUCAST category applies. This is **synthetic illustrative text**, not a real row, a mapping rule or a clearance to display clinical results.

See **57 candidate field-level definitions** in `FIELD_SEMANTICS_DICTIONARY.csv`, each with evidence, uncertainty and status.
