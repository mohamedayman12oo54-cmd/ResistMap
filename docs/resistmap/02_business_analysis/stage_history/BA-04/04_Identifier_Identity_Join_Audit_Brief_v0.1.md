# BA-04 — Isolate Identity, Genome-to-AST Linking and Notebook Discrepancy Audit Brief

**Status:** technical review **request**; no raw-data recalculation or join approval occurred in BA-04. This is an information question for AI/Data Engineering and qualified biological/source reviewers, not a chosen algorithm or SQL key.

## A. Exact historical evidence to reconcile [D05]

| Prior notebook-reported observation | Unit and context | What remains unknown |
|---|---|---|
| 6,983 cohort names; 6,986 name-ID pairs | Two different apparent tallies in older analysis | Source rows behind those totals; duplicates/collisions |
| 6,980 retained IDs after six ambiguous IDs excluded | IDs accepted by prior logic | Physical isolate uniqueness and source meaning of exclusions |
| 66,984 retained labels across 48 antibiotics | *Genome–antibiotic label* rows | Unique biological samples, lab test events, class eligibility |
| 67,060 source-matrix label records | Separate source/matrix construct | Exact 76-label difference, filter/aggregation difference |
| 74,356 earlier inspected AST rows, 33,035 missing standard | AST rows, **not genomes** | Which source rows and standards/versions; per-drug distributions |
| 4,987 / 6,980 IDs with year | Snapshot of year field completeness | Whether collection vs test year and if exact enough for temporal analysis |
| Narrative refers to 21 SRA mismatches; code result zero mismatches and 21 names with multiple SRA runs | Different text/code claims | Whether same source state and semantics; do not 'repair' by assertion |
| 143 Egyptian metadata records, zero linked AST in inspected slice | Source slice of metadata | Not zero Egyptian AMR data broadly; no local paired prediction claim |
| 5,802 outside-cohort IDs | Candidate source IDs | Not independent holdout/external validation |

No fresh source CSV, 6.1-GB archive, FASTQ files, or original notebook were executed or reconstructed here. The figures remain **unreproduced and ineligible for a new exact source model**.

## B. Source-object distinctions to test

1. Trace a row from exact source release and file hash to source genome name and isolate source metadata.
2. Locate BioSample accession(s), SRA sample/experiment/run(s), assembly accession/version(s) and genomic feature rows.
3. Locate each *lab-submitted* AST result and its isolate/sample key, antibiotic, original assay, measurement, categorical interpretation, test date/standard.
4. Enumerate **one-to-many**, **many-to-one**, **many-to-many**, **orphan**, **ambiguous**, **conflicting**, **duplicate** link cardinalities; preserve all raw rows during audit.
5. Produce a versioned **link-evidence table** (original IDs + source record locations, not just a matching heuristic) and a versioned exclusion/reconciliation log.
6. Establish separate *physical isolate count*, *unique BioSample count*, *sequencing runs*, *assemblies*, *test events*, *antibiotic observations* and *eligible labels*; each with its own denominator and definitions.
7. Resolve the 76-label discrepancy and 21-multiple-run versus mismatch ambiguity by inspecting actual code/output/source rows. If it cannot be resolved, report **OPEN/BLOCKED**, not an approximate fix.
8. Check identity collision/near-duplicates across studies before any proposed M2 split or independent validation claim.

## C. Example audit ledger columns (not a DB schema)

`source_release, source_file, row_ref, submitted_isolate_id, biosample, sra_sample, sra_experiment, sra_run, assembly_acc_version, ast_record_ref, ast_drug_raw, ast_event_date_raw, mapping_method, mapping_evidence, candidate_cardinality, acceptance_status, exclusion_reason, reviewer, review_date, approval_scope`.

The status set and acceptance criteria are deliberately **TBD**; they must not be assigned without the actual source definitions, review authority and evidence. Any fixed thresholds, deduplication policy or phenotype label selection is deferred to qualified technical/scientific review.

## D. Minimum audit deliverables before claims

- Executable rerun notebook, exact source file/version/bytes and hash manifest.
- Input-to-output count reconciliation by stage; source-row-level reconciliation for the **76** discrepancy.
- Identity crosswalk with each ambiguous/multi-run case and reviewer disposition.
- AST test method/version/missingness stratified by study, organism, drug, relevant dates.
- Documented access and data rights sufficient for that audit environment.
- Reviewer signoff **only within their authority**; no clinical validation implied.

**Business impact:** these findings determine whether BA-04's candidate *source keys* and data relationships can become credible requirements later. Until then, no implementation team should interpret the sketch as a validated one-isolate/one-genome/one-label table.
