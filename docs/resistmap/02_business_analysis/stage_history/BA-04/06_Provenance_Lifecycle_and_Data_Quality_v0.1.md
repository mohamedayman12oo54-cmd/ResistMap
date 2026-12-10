# BA-04 — Provenance, Information Lifecycle & Data Quality

## Proposed provenance chain (investigation, not deployed system)

```mermaid
flowchart LR
    S[Source provider + version + permission] --> I[Original ID and biological context]
    S --> A[Original AST test/measurement/category]
    S --> G[Original sequence asset]
    I --> L[Evidence-supported candidate association]
    A --> L
    G --> L
    G --> T[Genomic tool + database versions]
    T --> H[Genomic findings]
    L --> C[Evidence case, completeness explicit]
    H --> C
    C --> V[Domain review opinion with authority TBD]
    V -. export rights gate .-> R[Research report]
```

Every arrow requires a named original record and a reproducible evidence trail. The diagram **does not** assert that a specific dataset contains all fields or that any flow is operational.

## Five independent lifecycle questions

1. **Originality:** What are the exact original values, records, release versions and author identities? Preserve original rather than reconstructing it without a change log.
2. **Linkage:** What source record or vetted scientific explanation connects each biological sample, sequencing asset and AST event? Missing link is a first-class state.
3. **Transformation:** What parsing, normalization, filtering and annotation occurred? Store conceptual input/output source pointer, mapping version, exclusion reason and review authority. This is an *audit expectation*, not a DB design.
4. **Interpretation:** Which information is measured, inferred by a tool, or argued by a reviewer? Keep separated, date-scoped and revisable without mutating source truth.
5. **Release/use:** Do rights, privacy classification and review mandate permit a report, copy, upload, public demo or research collaboration? Unknown permissions must remain blocking for the affected action.

## Data-quality evaluation catalogue

See `DATA_QUALITY_AND_PROVENANCE_CONTROLS.csv` — **16 proposed controls**, all **NOT EXECUTED** in BA-04. The highest-risk dimensions are:

- **Referential integrity:** biological isolate ↔ BioSample ↔ sequence ↔ submitted AST.
- **Unit integrity:** raw MIC operators and units; disk zone must not be parsed as MIC; combinations remain pairs.
- **Semantic integrity:** source reported S/I/R/SDD and exact applicable standard/edition; missing method persists.
- **Independence:** multiple runs per same sample, duplicate isolate submissions and repeat AST events before deriving any denominator or external split.
- **Date provenance:** distinguish collection, test, sequencing, repository deposit, accession release and tool run dates; preserve source precision and time zone if given.
- **Software evidence:** caller, tool parameters, reference DB release, annotation definitions, QC method and criteria—versions can change output.
- **Permissions:** permitted citation vs export vs web display vs third-party upload are different purposes and must each be cleared where relevant.
- **Surveillance validity:** denominators, sampling strategy, specimen/case mix and repeat handling required to interpret trend claims.

## Completeness is conditional, not one universal score

For each source, define the row unit and expected observed attributes *before* computing missingness. A row of AST test results may lack standard, while its linked isolate may have an organism/year and genome sequence. Both are different counts. The earlier missing testing-standard proportion (~44.4%) used **74,356 AST source rows**, not a fraction of distinct genomes [D05].

No pass percentage, latency target, retention days, linkage confidence score or valid-censor conversion threshold is known or authorized. Their assessment requires documented stakeholder/scientific governance later.

## Data deletion and correction — unknown policy

No deletion or retention schedule has been accepted. Research revision, source lab correction, source archive version change and institutional erasure request are **different events**; the business authority for each is unknown. Do not turn 'audit history' into a promise to retain personal data forever. A lawful versioning/retention approach needs controller and counsel input for actual data uses.

## Reproducibility packet (future evidence)

Exact file hashes, source release, query/filter/export timestamp, named normalization map, transformation code and version, input/output row counts by *declared unit*, decision log with reversible joins, reviewer identity/scope, and output rights review. None of these has been completed for a fresh ResistMap dataset in BA-04.
