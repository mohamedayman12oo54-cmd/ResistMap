# BA-03 | Research Reference Process Models (Desk-derived; NOT an observed As-Is)

**Record:** RM-BA03-MODEL-003 | **Version:** 0.1.  
The diagrams are **analysis aids** to organize possible actions and exceptions. They are NOT approved BPMN, system behavior, sequencing pipeline, RBAC, business rules, or instructions for processing patient data. The names `A01–A10` cross-reference `01_BA03_Current_State_Assessment_v0.1.md`.

## M-A: Composite first-slice case review; branching and stopping are essential

```mermaid
flowchart TD
  A[Research question / candidate isolate A01] --> B{Source use permitted? A02}
  B -- No or unknown --> X[Stop / await source-rights decision]
  B -- Yes for defined task --> C[Locate AST / genome sources A03]
  C --> D{Identity link supported? A04}
  D -- Missing / ambiguous --> U[Record identity uncertainty; source clarification]
  D -- Supported --> E[Inspect submitted AST method / comparator A05]
  E --> F[Inspect genomic output / quality / version A06]
  F --> G{Scientific comparison appropriate? A07}
  G -- No / unknown --> V[Non-comparable or insufficient evidence: do not force S/I/R]
  G -- Potentially --> H[Investigate alignments / discordance A08]
  H --> I{Qualified reviewer & mandate confirmed? A09}
  I -- No --> W[Research draft only / reviewer pending]
  I -- Yes --> J[Document bounded research review and uncertainty]
  J --> K{Permitted audience / export? A10}
  K -- No / unknown --> Y[Withhold sharing; review use rights]
  K -- Yes --> L[Share permitted, traceable research summary]
```

### Interpretation

- The 'Yes' and 'No' labels are **questions for future authorized policies**, not rules that BA-03 sets.
- Missing AST prevents a meaningful phenotype/genotype comparison; a standalone genomic summary is a *different job*.
- Analyst's classification 'potentially discordant' is not correction of the AST source or an automatically validated scientific finding.
- Experts can legitimately conclude insufficient evidence, and may disagree. No default override hierarchy is invented.
- A research draft can exist before expert review only where actual permitted research practice and use allow it. No clinical output is authorized.

## M-B: Candidate swimlane-oriented handoffs (responsibilities unconfirmed)

```mermaid
flowchart LR
  subgraph RESEARCH[Research operator — candidate]
    R1[Frame question]
    R2[Find source records]
    R3[Prepare evidence package]
    R4[Write bounded note]
  end
  subgraph STEWARD[Data source / steward — authority TBD]
    S1[Confirm use permissions]
    S2[Clarify source fields / identifiers]
  end
  subgraph BIOINFO[Bioinformatics analyst — candidate]
    B1[Check genome linkage / QC]
    B2[Inspect versioned determinant calls]
  end
  subgraph LAB[AST source laboratory — authority TBD]
    L1[Clarify method / original phenotype]
  end
  subgraph EXPERT[Qualified AMR expert — not yet engaged]
    E1[Review comparability and biological meaning]
    E2[Record expert conclusion or unresolved issue]
  end
  R1 --> S1 --> R2 --> B1 --> B2 --> R3
  R2 -. Source ambiguity .-> S2 -. Clarification .-> R3
  R3 -. AST question .-> L1 -. Source reply .-> R3
  R3 --> E1 --> E2 --> R4
```

### Important constraints

This layout illustrates **possible distinct authority types** and handoff questions, not how a specific institution is staffed or which person has signoff. Any organization may combine or omit roles, and many researchers work entirely with published, third-party information and cannot request direct lab clarification. The diagram is **not a claim** that all handoffs are feasible or usual.

## M-C: Documented NCBI provider surface (tool flow, not ResistMap institution flow)

```mermaid
flowchart TD
  N1[Search/filter user-submitted AST rows in NCBI AST Browser] --> N2[Inspect source AST fields]
  N2 --> N3{Investigator needs more genomic context?}
  N3 -- Yes --> N4[Cross-select Isolates Browser / MicroBIGG-E]
  N3 -- No --> N5[Export selected AST table if appropriate]
  N4 --> N5
  N5 --> N6[Independent downstream scientific review OUTSIDE documented browser action]
```

Only `N1/N2/N4/N5` are provider-supported in this cited capability sequence (E01); `N3` is user's possible choice; `N6` is **our external handoff hypothesis** and must not be attributed to NCBI as an internal verification workflow.

## M-D: Deferred and separate Track B context

```mermaid
flowchart TD
  T1[Laboratory AST/LIS/instrument data] --> T2[BacLink format conversion and code mapping — where used]
  T2 --> T3[WHONET analysis / authorized surveillance reporting]
  T3 --> T4{Site / methods / denominator / data permissions sufficient?}
  T4 -- Unknown --> T5[No validated ResistMap early-warning claim]
  T4 -- Potentially --> T6[Separate surveillance governance and validation still required]
```

`T4–T6` are ResistMap investigation/decision questions, **not** claims that WHONET requires or implements this exact decision. Track B stays separately deferred. WHO GLASS national coordination and NRL roles cannot be inferred as partners.

## M-E: Evidence record lifecycle — candidate descriptions, NOT states agreed for implementation

```mermaid
flowchart TD
  Q[Candidate case] --> R{Rights/source eligibility clear?}
  R -- No --> HOLD[Hold — cannot use/share]
  R -- Yes --> I[Sources identified]
  I --> C{Identity and inputs recoverable?}
  C -- No --> UNRESOLVED[Unresolved source linkage]
  C -- Yes --> COMP[Scientific comparability review pending]
  COMP --> NO[Not comparable / insufficient evidence]
  COMP --> REVIEW[Candidate for qualified review]
  REVIEW --> DRAFT[Documented bounded scientific disposition]
  DRAFT --> PERM{Export authorized?}
  PERM -- No --> HOLD
  PERM -- Yes --> SHARED[Permitted research communication]
```

**Anti-patterns excluded:** no `Automatically approved`, `Predicted resistant = true AST`, `Alert hospital`, `Send treatment recommendation`, `Override lab result`, or `Confirmed outbreak` transitions.

## M-F: Information movement (conceptual, not a data architecture)

| Origin context | Observed source type | Possible downstream inquiry | Source-of-truth boundary |
|---|---|---|---|
| Lab AST / submitted BioSample | MIC, zone, category, method, submitted standard | Does original lab context support research comparison? | Submission is not the same as authoritative local lab SOP; source lab owns original testing record. |
| Genome database / reads / assembly | Accession, assembly/run metadata and quality information | Is genomic material linked to the exact isolate? | NCBI identifiers don't settle every custom dataset crosswalk. |
| Genomic analysis tool | Determinant annotation with tool/database version | What resistance evidence is supported? | Tool output ≠ measured phenotype. |
| Research review notes | Attributed interpretation, open questions and references | Can another researcher reproduce the judgment? | Research reviewer is not automatically a clinical signatory. |
| Data owner / institution | Use terms, ethics/privacy/contract limits | Can source/output be exported or used in a pilot? | Software export capability does not grant rights. |

**BA-04 is NOT STARTED:** this is an input/output context view for BA-03 only; no authoritative data dictionary, cardinality, ERD, canonical API or retention schema is declared.

## Model review questions before any real As-Is confirmation

1. Where does the actual task start and end? Which systems are used in which order?
2. Does the participant work on **paired genome + original AST** routinely, occasionally or never?
3. Are internal laboratory records available, or only deposited public data?
4. Can accession/run identity be independently confirmed?
5. How does a case stop/branch when a method or version is missing?
6. Who (if anyone) signs a research evidence review? Who can correct an AST source record?
7. Are source changes or resubmissions ever observed, and how are old notes tracked?
8. Which outputs are actually shared; which are prohibited?
9. In which cases is O0 good enough? When does it fail?
10. Could a scientific reviewer reject this whole diagram as an unrealistic task? **Record that contrary finding.**

Only after a permitted walkthrough and appropriate confirmation may a site-specific version be labeled `OBSERVED/CONFIRMED`, with its institution/time/case boundaries recorded. Keep this original S-model immutable for audit.
