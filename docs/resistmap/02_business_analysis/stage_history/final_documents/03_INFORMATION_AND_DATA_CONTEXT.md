# BA Information and Data Context — Controlled Semantics and Critical Corrections

## Conceptual information objects, not database tables
The BA04 analysis identified candidate objects including `Isolate`, `Genome`, `BioSample`, `SRA/Sequencing Run`, `Assembly`, `AST Observation`, `MIC Measurement`, `AST Testing Standard`, `Genomic Finding`, `Tool/Database Version`, `Scientific Reviewer`, `Review Interpretation`, `Source Rights` and `Research Report`. Relationships and cardinalities remain candidate; no ERD/database design or canonical clinical schema is approved.

### Identity contracts still missing
- `Genome ID` is an opaque identifier to be kept as original text; neither decimal conversion nor trimming trailing `0` is safe.
- `Genome Name`, `BioSample Accession`, `SRA Accession`, `Assembly Accession` and AST test provenance can relate in nontrivial ways; they cannot be collapsed into one independent isolate by convenience.
- A 6,983 SRA name/crosswalk textual match does not prove each physical specimen or test identity.
- The 913 source ID ambiguity flags require upstream re-export/curator confirmation and cardinality-specific review.

### AST and MIC semantics
- Retain raw measurement, comparator (`<`, `<=`, `=`, `>`, `>=`), unit, method, lab standard and **standard year/version** when available.
- Values such as `<=8/4` are compound strings and cannot become scalar MIC automatically.
- Phenotype label missingness and source `Intermediate`, `Nonsusceptible`, `Susceptible-dose dependent` categories must not be flattened to a new S/I/R policy without domain context.
- Different genome–drug phenotype reports (239 source pairs) require analysis of original test, method, year, duplicate/identity and missing policy before scientific claims.
- Genomic gene/variant evidence and model predictions, if later obtained, are not identical to laboratory AST.

### Ownership and data rights
A published provider general reuse statement does not prove the exact uploaded export's provenance, that third-party host/clinical fields are permissible to process/export, or that an institution authorizes use. A verified provider release manifest, source-specific rights and privacy review remain pending.

### Required information lifecycle for any later design
Document exact source URI/release/time, opaque IDs, original field and unit values, reviewer decision and its authority, source rights, transformation/code version, uncertainty, corrections and independent reconstruction. This is a **business information accountability goal**, not approval for database architecture.

**Supporting stage:** BA-04; **new evidence:** Data Impact Audit and BA04 proposed addendum under `stage_data_addenda/`.

