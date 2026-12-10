# BA-11 — Release Gates, Hold Points and Go/No-Go Dependencies

## Mandatory separation of gates
1. **Documentary BA11 gate:** Product Owner may accept these records as a faithful statement of current analysis and uncertainty.
2. **Research evidence gate:** Actual authorized research participants confirm tasks, needs, current-state and acceptable scientific value.
3. **Scientific/data gate:** Qualified microbiologist, laboratory and AI/Data review AST/MIC context, identity joins, data quality and any proposed evaluation rubric.
4. **Rights/institutional gate:** Rights holder/privacy/legal and actual PI/institution policy owners confirm permissible source processing and review/export authority.
5. **Option/business gate:** Competent O0, I1 and M1 comparison (where permitted), measured scientific/user/operating impact, Product Owner choice and scoped business priority.
6. **Requirements-release gate:** Proposed BA09 edits decided, 37 non-FR checks clarified, QR baselines/thresholds approved and scenario evidence recorded as appropriate.
7. **Separate System Design start:** Only through **new explicit Product Owner instruction**. Acceptance of BA11 alone is insufficient.
8. **Implementation release:** A distinct future gate after architecture/test/authorities; not addressed here.

A later authorizing instruction may permit limited, isolated feasibility exploration only if it explicitly defines scope and permissions; **the current instruction permits none of System Design or implementation**.

## Gate outcome choices
`Pass with evidence`, `Hold / missing authority`, `Reject / unsupported`, `Defer for option-specific decision`, or `Withdraw / superseded with rationale`. These are recommendations for future governance, not statuses conferred in this package.

## Handoff dependency graph
```mermaid
flowchart TD
 A[BA11 documentary package candidate] --> B{Product Owner BA11 decision}
 B -- Not approved --> C[Revise documents only]
 B -- Conditionally approved --> D[Documentary baseline only]
 D --> E[Real workflow and permitted case evidence]
 E --> F[Qualified scientific/data/rights and institution gates]
 F --> G[O0 / I1 / M1 evidence and product option decision]
 G --> H[Requirements revision and acceptance baseline]
 H --> I{Separate System Design start authorized?}
 I -- No --> J[Do not begin design]
 I -- Yes --> K[Authorized future design stage]
```

## Owner-of-issue discipline
`BA11_OPEN_ISSUES_INHERITED_UNCHANGED.csv` preserves 151 issue records with source-proposed authority. These are **routing hypotheses**, not signed allocations; if an actual owner cannot be verified, mark confirmation outstanding instead of attributing approval to a team member.

## Stop conditions
- Loss of provenance or unreliable biological identity links.
- Inability to obtain lawful data use permissions for the proposed operation.
- Unqualified scientific interpretation or unsupported clinical-facing claim.
- O0 demonstrably satisfies value without marginal benefit from building.
- Missing scientific/domain/rights signoff for an option-dependent decision.
- Attempt to treat BA11 handoff as authorization to design, train a model, or release software.
