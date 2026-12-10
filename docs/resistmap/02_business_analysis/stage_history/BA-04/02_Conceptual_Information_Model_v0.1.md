# BA-04 — Conceptual Information Model and Boundaries (NOT an ERD)

**Status:** proposed investigation model, not a final entity set, physical schema, or implementation instruction.

## Diagram A — information layers (candidate)

```mermaid
flowchart TD
    S[Source release + rights status] --> B[Biological isolate / specimen context]
    S --> A[Original laboratory AST event]
    S --> G[Sequence asset and provenance]
    B -. candidate linkage evidence .-> A
    B -. candidate linkage evidence .-> G
    A --> M[Raw MIC or disk measurement]
    A --> I[Source reported interpretation]
    G --> C[Genomic analysis method + DB version]
    C --> F[Gene or variant finding]
    M -. optional cited evidence .-> E[Research evidence bundle: M1 candidate]
    I -. optional cited evidence .-> E
    F -. optional cited evidence .-> E
    E --> H[Human research opinion: authority TBD]
    H --> R[Permission-limited research report]
    G -. separately gated .-> P[Model prediction: M2 BLOCKED]
    A -. separately gated .-> T[Surveillance cohort: Track B DEFERRED]
```

All dotted lines and arrows in this drawing are **questions to validate**, not guaranteed associations or executed data transformations. `Research report` is a **concept**, and its external export is blocked pending rights review.

## Diagram B — identifier ambiguity (counterexample)

```mermaid
flowchart LR
    I[Provider isolate name X] --> BS[BioSample accession Y]
    BS --> RU1[SRA run 1]
    BS --> RU2[SRA run 2]
    BS --> AS[Assembly Z version 2]
    I -. source link must be proved .-> AST1[AST test at time T1]
    I -. source link must be proved .-> AST2[AST test at time T2]
```

Two runs do **not** establish two independent isolates; two AST rows do **not** establish two independent phenotypes. The exact number of physical isolates or test events requires source mapping and expert evaluation. The identifiers here are **illustrative fictional tokens**, not records from an actual patient, laboratory or dataset.

## Core distinctions

- `Specimen` and `Isolate` may differ in granularity; the source may expose only a simplified strain name.
- `BioSample` may hold isolate and phenotypic details; `SRA Run` represents sequence data generated in a sequencing run. [W03/W04]
- `AST observation` contains source measured values; `AST interpretation` records category/standard; `genomic finding` is a separate computational signal.
- `Research case` is an information view on evidence, not a copy of source truth or proof of a specific UI feature.
- `Reviewer opinion` is a distinct attributed claim, never a mutation of source AST.
- `Prediction result` is M2-only, **blocked** and cannot be treated as training ground truth by default.
- `Surveillance cohort/interval` is Track B-only and deferred; **no approved site-level data contract**.

## Candidate relationship risk table

| Relationship | What might hold | Main evidence still missing |
|---|---|---|
| Study ↔ sample/isolate | Multiple samples per study | Exact accession mappings and study submission semantics |
| Isolate ↔ sequencing run | One isolate may produce multiple runs | Submission crosswalk, duplicates, technical replication |
| Isolate ↔ AST test | Repeated events per organism/drug/source/time | Exact original isolate/sample and test event link |
| AST event ↔ MIC/category | Both might appear, or either may be missing | Assay/unit/operator/standard/version and lab-specific rules |
| Sequence asset ↔ genomic hit | Tool result depends on version and input | Exact run manifest and database release |
| Case ↔ review opinion | More than one reviewer/edition may exist | Actual reviewer authority, SOP and scientific validation |
| Review ↔ report/export | Report could reproduce evidence | Original licence and downstream recipient permission |

The full object and relationship registers (`INFORMATION_OBJECT_REGISTER.csv`, `CONCEPTUAL_RELATIONSHIPS.csv`) are authoritative **lists of analytical hypotheses**, not a logical schema to be frozen for system design.

## Modeling questions reserved for later authority

How is the *biological isolate* defined in the chosen source? Which accession version is authoritative? Are AST events repeated or corrected, and how is that recorded? What constitutes a comparable result? Can a researcher annotate a source discrepancy and when can an actual lab revise the report? Which permitted attributes may leave the institution? None is resolved by this diagram.
