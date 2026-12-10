# BA-07 — Candidate To-Be Research Workflow (NOT a Site SOP)

> **Status notice (5 November 2026):** BA-07 **analytical content is owner-approved conditionally**. These documents are the newly assembled archival package, which is **prepared for documentary review**. No user study, scientific validation, data permissions, software requirements, institutional To-Be, implementation approval or BA-08 work is implied. Historical “pending” wording in copied BA-06 sources refers to an earlier snapshot and is superseded by the current approval register.


## Status and limits

This is a **conceptual reference scenario** for option comparison. It must not be called the As-Is of an institution, an approved operational To-Be, a software state machine, an actor permission matrix, or a functional specification.

## Conceptual workflow

```mermaid
flowchart TD
    A[Research question and intended purpose] --> B{Data permissions and case eligibility verified?}
    B -->|No or unknown| C[Pause or request authorization]
    B -->|Yes| D[Investigate isolate genome AST links]
    D --> E{Identity and scientific comparability sufficient?}
    E -->|No| F[Record not comparable or insufficient evidence]
    E -->|Yes| G[Inspect original AST and genomic findings separately]
    G --> H[Qualified scientific interpretation under verified authority]
    H --> I{Report and use permissions verified?}
    I -->|No| J[Keep restricted review record]
    I -->|Yes| K[Bounded research evidence report]
    F --> L[Source clarification or unresolved closure according to policy TBD]
```


## Handoffs and authority checks

| Handoff | Trigger (candidate) | Information that must be identified | Owner to confirm |
|---|---|---|---|
| Researcher → Data steward | Permission or record-use uncertainty | Source, intended operation and terms | Actual rights holder |
| Researcher → Bioinformatician | Identity or genomic method ambiguity | Genome, assembly, run, identifiers, versions | AI/Data and source steward |
| Researcher → Microbiologist | AST meaning, discordance, non-comparability | AST origin, standard, method, MIC and genomic finding | Qualified scientific authority |
| Reviewer → PI/institution | Scientific disagreement or publication signoff | Evidence, differing conclusions and actual delegated powers | Actual institutional policy owner |
| Reviewer → Original laboratory | Suspected source-record error | Exact original AST record and inquiry context | Laboratory record owner |
| Research team → Recipient | Research report distribution | Rights, privacy, scope and intended use | Data controller/rights holder |

Every handoff is **hypothetical** until validated against a real case and role authority. Do not infer reporting/escalation deadlines, numeric thresholds or permissible sharing from this table.

## Proposed exception coverage (unexecuted)

| ID | Negative / exception case | Research safeguard to validate |
| --- | --- | --- |
| EX07-01 | AST absent; genome present | Prevent fabricated paired comparison |
| EX07-02 | Multiple runs per BioSample | Do not infer independent isolates |
| EX07-03 | Ambiguous isolate to AST link | Record uncertainty, seek source confirmation |
| EX07-04 | AST method/edition unknown | No unsupported reinterpretation |
| EX07-05 | MIC qualifier < or > | Preserve inequality sign and unit |
| EX07-06 | Historic I with unknown standard | No blind EUCAST reinterpretation |
| EX07-07 | Genotype–phenotype conflict | Review; no automatic assignment of error |
| EX07-08 | Different genomic tool results | Show tool/version distinct; no forced agreement |
| EX07-09 | Low quality genome | Limit conclusions until evidence is reviewed |
| EX07-10 | Reviewer without institutional mandate | Not a formal laboratory authorization |
| EX07-11 | Scientific reviewer disagreement | Record disputed, escalate per verified policy |
| EX07-12 | Source record correction | Version/provenance of correction captured |
| EX07-13 | Export/derivative sharing not permitted | Do not release case report or underlying data |
| EX07-14 | Report mistaken for clinical output | Comprehension study and risk response required |
| EX07-15 | O0 scientifically equal to M1 | No-build remains eligible to win |
| EX07-16 | Apparent temporal MIC shift | Not an outbreak or validated alert |

## Boundary from I1 and M1

The same future research outcome might be supported by an O0 notebook with a disciplined checklist, by I1 partial process change, or by M1 candidate workbench. The process described here intentionally does **not** assign which option implements any activity.
