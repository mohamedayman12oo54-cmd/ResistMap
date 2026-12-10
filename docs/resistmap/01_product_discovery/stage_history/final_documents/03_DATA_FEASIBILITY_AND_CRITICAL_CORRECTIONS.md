# Data Feasibility — Actual File Audit and Corrective Gates

**Evidence scope:** three CSV files contained in `dataFORanalysis.zip`, independently profiled in the archived Data Audit; exact input-file hashes and scripts are in the audit archive. No clinical or biological identities have been certified.

## Dataset shape — different denominators
| Supplied file | Records | Columns | Correct unit |
|---|---:|---:|---|
| BVBRC_genome_May31.csv | 62,385 | 87 | Genome metadata records (all E. coli in this snapshot) |
| BVBRC_genome_amr_May31.csv | 195,795 | 21 | AMR observation records, not model-ready labels |
| SRA_to_genome_name.csv | 6,983 | 3 | Crosswalk name–SRA rows, not sequence features |

## Critical identifier issue
- **1,370** duplicate metadata text Genome ID groups representing distinct names/BioSamples/assemblies.
- **1,282** distinct AMR IDs and **21,991** AMR observation rows lack an *exact textual* metadata Genome ID match.
- Metadata has zero Genome ID strings ending in character `0`, while the unmatched AMR IDs show characteristic trailing zeros; floating-point interpretation of opaque IDs is strongly suspected but the exact conversion step is unknown.
- Trimming trailing zeros can incidentally match some records but collapses **8** distinct AMR identifiers; this is a **diagnostic observation, not a valid repair rule**.
- **Never** use numeric ID parsing, cast to float, trim zeros or automatic fuzzy joining as the authoritative identity repair.

## Other scientific-interpretation boundaries
- **100,617** AMR rows lack `Resistant Phenotype` while having measurement; **73,533** have phenotype but no measurement; **21,645** have both.
- **10,166** measurement-value strings include `/` (e.g. `<=8/4`); **1,370** start `==`; preserve original text, sign, unit and method.
- **239** genome–drug pairs have differing nonempty phenotype categories; **136** contain both Resistant and Susceptible. This may reflect test contexts, time, identity or duplication, *not proof of laboratory error*.
- **6,689** exact duplicate AMR rows cannot be auto-deleted without per-observation identifiers and scientifically approved deduplication policy.
- **37,494** rows lack Testing Standard, **84,918** lack its year. `I` must not be treated as `R` or universally remapped without source and edition.
- **913** crosswalk cases need further ID review: 685 differing metadata-vs-AMR text IDs and 228 instances of multiple source IDs for a name. The 6,983 name+SRA alignments are useful text evidence but do **not** certify physical isolate identity.
- **143** Egypt-labeled metadata rows have zero exact AMR name or ID match *within these three files*. No claim about all Egyptian AMR data.

## Historical notebook reconciliation
| Historical source-frame measure | Audited reproduction | Status |
|---|---:|---|
| Crosswalk genome names | 6,983 | Numerically reproduced |
| Distinct name–AMR ID pairs before exclusion | 6,986 | Numerically reproduced |
| Retained unique names after excluding 3 ambiguous names | 6,980 | Numerically reproduced |
| Retained AMR source rows | 74,356 | Numerically reproduced |
| Missing standards in retained source rows | 33,035 | Numerically reproduced |
| Nonempty collection year in matched metadata | 4,987 | Numerically reproduced |

The previous notebook's **66,984 label rows** and competing **67,060 matrix rows** have *not* been reconciled. The 76-row difference requires the original notebook code, filters, key policy and rowwise reconciliation. Reproducing source-frame counts is not proof of independent isolates, correct joins or model feasibility.

## Blocked versus possible work
- **M1:** candidate evidence-first workflow remains plausible, but current exported ID integrity disallows relying on the joined case cohort as verified research cases.
- **M2:** no sequences, genome variant features or resistance-gene feature tables were delivered; prediction readiness from these files is **not established**.
- **Track B:** no reliable population denominator / representative longitudinal method context validated.

## Data-release and scientific gate (must be closed by responsible experts)
1. Obtain immutable original provider/export IDs as **strings**, dated source URLs/release manifest and source permissions.
2. Verify source-level identity separately across Genome ID, Genome Name, BioSample, SRA, assembly and AST tests; report collision cardinalities.
3. Obtain original per-test/method/standard/time where available and determine evidence-type semantics.
4. Authorize any parsing, missing-data, duplicate, label and drug-level rules with AI/Data and qualified microbiologist; original lab retains correction authority.
5. Identify permitted real tasks and compare with competent O0 before M1 commitment.
6. Obtain independent, documented legal/privacy review as appropriate for intended data use.

**Raw data:** not included in this final documentation package to avoid silently redistributing sensitive host/clinical fields. Use the separately supplied source ZIP under authorized controls. **Audit results and reproducibility scripts** are preserved within `source_archives/AI_Data_Evidence_Audit_v0.1.zip`.

