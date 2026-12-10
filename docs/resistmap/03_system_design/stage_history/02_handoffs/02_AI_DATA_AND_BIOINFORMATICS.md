# Engineering Handoff — AI/Data Engineers and Bioinformaticians

**Receive as:** source/audit constraints, not permission to create training data or build M2. Primary references: BA final `03/10/11` in the BA upstream ZIP, [SD-03 scientific model](../05_stage_documents/SD-03_Original_Main_Document.md), [SD-06 contracts](../05_stage_documents/SD-06_Original_Main_Document.md) and [SD-08 assurance](../05_stage_documents/SD-08_Original_Main_Document.md).

## Recorded evidence and limits

- Metadata **62,385**, AMR **195,795**, SRA crosswalk **6,983** rows in the prior audited snapshot.
- **1,370** collided metadata ID groups and **1,282** unmatched AMR text IDs spanning **21,991** rows; these are not physical-isolate counts. Source IDs must be preserved exactly as text; automatic numeric/zero-trim repair prohibited.
- `Genome Name`, `BioSample`, `SRA/run`, `Assembly`, `Genome ID`, AST event and isolate identity are distinct claims. A crosswalk textual match does not settle biological provenance or cardinality.
- Original AST categories and MIC comparator/unit/compound syntax must be retained. `<=8/4` is not a scalar MIC by convenience; method, testing standard and year matter.
- This CSV set does not itself contain genomic gene/variant/sequence features for supervised M2 prediction. Do not train/claim a genomic classifier or invent an antibiotic target.

## Candidate evidence activity when authorized

1. Obtain permission for the **exact** source exports, fields and transformations; verify provider release/URI and keep immutable originals.
2. Request authoritative untruncated, uncoerced ID values; compare full text collisions and unmatched IDs with source curator.
3. Work with source lab/microbiologist to define AST observation unit and comparability; preserve all ambiguous or compound fields without relabeling.
4. Document candidate linkage evidence and uncertainty; allow an explicit **no-link / non-conclusion** outcome.
5. Produce a reproducible data-quality audit and versioned provenance report. Sign-off comes from actual domain/source owners, not from a convenient accuracy metric.
6. Only if M2 is separately reconsidered: new scope/gate, legally available genomic features, valid target and split design, independent generalization/clinical safety review. No automatic promotion.

## Deliverables to return before further engineering

Authoritative source identity report and transformations; data-use signoff; source AST interpretation rubric; qualified linkage review with examples and exclusions; provenance and version mapping; known ambiguity and non-conclusion rates based on **permitted and reviewed** evidence. No numerical acceptance target is currently approved.
