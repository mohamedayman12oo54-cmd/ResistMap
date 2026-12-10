# BA-04 — Source-Specific Data Context and Evidence-Type Comparison

**Scope:** external *source documentation and catalog* audit only. No source datasets downloaded, no file-level permission determined and no live source data profiles computed in BA-04. No dataset winner, organism–drug pair or AI engineering decision is made.

| Source (index) | What its documentation makes available | Granularity and data-type caution | Information use for BA-04 | Not yet supported |
|---|---|---|---|---|
| **NCBI Pathogen Detection AST Browser** [W01/W02/W04] | Lab-submitted phenotypic MIC, disk diffusion, categories and contextual fields; cross-browser evidence with linked isolate/genome | Submitted AST field relationships and methods not broadly NCBI-vetted; isolate–AST–genome linkage needs case checks | Reference for **lab measurement vs genetic evidence**, source fields and explicit missingness | Uniform method quality, universally comparable S/I/R or a defined surveillance population |
| **BV-BRC `genome_amr`** [W17] | Genome-linked AMR records, raw measurement/sign/unit, test standard/year, evidence/source fields and potentially computational method | Official documentation explicitly distinguishes *Phenotype / AMR Panel* from *Computational Prediction* and comments; predicted values must not be called measured AST | Candidate taxonomy for evidence-kind classification; reasons source `resistant_phenotype` cannot be used alone as lab ground truth | Actual per-record eligibility, completeness, deduplication or permissions |
| **Arcadia E. coli v1** [W13/D05] | Public processed dataset, genome/AMR metadata files, code and SRA crosswalk listings in 6.1-GB archive | More than 7,000 reported strains in study; earlier notebook **6,980 IDs** and **66,984 labels** unverified locally; original sequencing reads separate | Source manifest/lineage reconstruction planning and historic audit discrepancies | Exact eligible isolate/AST pairing, source-rights clearance, reproducible counts, independent test |
| **Hu et al. AMR benchmark** [W18/D05] | v1 deposited binary `1/0` single-species/drug tasks and random/phylogeny/homology folds | Curated binary task files are **not** original MIC observations or source lab categories; versions v1 and v2 exist separately | Potential benchmark context for future M2-only engineering evaluation | Original measurement policy and independence from a chosen ResistMap cohort |
| **2024 K. pneumoniae MIC study** [W19/D05] | Published genomic MIC modeling work and linked research materials | Study describes modeling context, not a newly audited downloadable paired cohort in this project | Alternative organism/data research lead, **not selected** | Source data access, per-drug eligibility, identity audit, usage rights and independent generalization |
| **CARD/RGI, AMRFinderPlus, PHA4GE** [W09–W11/W16] | Detected genes/variants, tool/classification output and normalized genomic evidence formats | These are *genotype tool results*, not original lab AST | Caller/reference/version semantics and evidence association | Accepted per-drug phenotype or clinical prediction validity |
| **WHONET/BacLink and WHO GLASS** [W12/W14] | Isolate/dates/specimen/organism/antibiotics and structured surveillance context | Surveillance methods and target populations are not interchangeable with submitted genome counts | Business context for Track B information requirements | An eligible ResistMap Track B denominator or operational early-warning signal |
| **Vivli AMR Register / data access** [W20/D05] | Data catalog and study-specific request/review/DUA procedures | A listed dataset may require approval and purpose-limited agreement | Separate catalog vs access vs publication rights | Unconditional ResistMap data license or source record accessibility |

## Critical provider distinction: BV-BRC evidence type

BV-BRC's documentation separately identifies genomic AMR evidence from measured phenotype/AMR panel information, **computational predictions**, and *comments*. This is a concrete example of why the conceptual glossary distinguishes `source_evidence_kind_original` from `reported_ast_category_original` and from ResistMap's own future `prediction_result` [W17]. Source-provided field names and data types may change between releases, so record provider endpoint/version and original text before building an interpretation policy. An apparently categorical value such as `Resistant` is **not sufficient** by itself to prove a lab measured it.

## Version warning: Mendeley benchmark

The previously reviewed project source referred to the Hu **version 1** dataset. A **version 2** page also exists in the current external catalog, but its existence does not authorize silently swapping versions or imply that test folds, files or labels are identical. Any future evaluation must freeze the explicitly selected version and file hashes with AI/Data reviewer authorization.

## Source-specific future audit questions

1. What exact files/API endpoints/releases were retrieved, and are they permitted for this use and export context?
2. Are each record's original evidence type, method, standard, laboratory measurement, and accession relationships actually present?
3. Are AST test values source-measured or computationally inferred? Are missing values coded as explicit null, absent fields or text?
4. What are the per-drug/source denominators, study/submission/lineage duplicates, site and time coverage?
5. Can a qualified reviewer reproduce a specific non-sensitive research case and distinguish conflicting evidence without changing original source records?

**Decision still open:** whether any provider source is appropriate for M1 case research or M2 labels. Current document is an evidence-context map, **not a procurement/licensing or technical selection decision**.
