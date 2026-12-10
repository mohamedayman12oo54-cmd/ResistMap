# BA-11 — Scope, Options and Build/No-Build Boundaries

## Product line of authority
ResistMap is an explainable genomic AMR *research support* concept; it is not a treatment recommender, a substitute for clinical AST, a deployed epidemiological alert system, or a validated susceptibility predictor. The original Proposal included core genomic prediction; Discovery documented a **reversible, separately tracked departure** to the M1 Evidence-First research concept. This departure did not prove M1's value.

| Option | Defined role | Release position |
|---|---|---|
| **O0** | Competent existing tools + repeatable SOP + Notebook | Full legitimate winner including **No-Build** |
| **I1** | Targeted procedure or narrow integration | Must first establish a residual gap beyond O0 |
| **M1** | Evidence-First research workbench | Provisional hypothesis, conditional 25 M1-only draft FRs |
| **M2** | Prediction-inclusive extension | Blocked, no model, organism/drug, training, labels or release selected |
| **Track B** | Surveillance/early warning research | Deferred separate track, no validated alert or prospective claim |

The three first options must be compared on **the same permitted representative tasks** and against genuine scientific appropriateness, audit/reproducibility, rights, review burden, comprehensibility, total cost, and maintenance. Comparison must not handicap O0.

### Scope decision diagram
```mermaid
flowchart TD
 A[Permitted actual research need?] --> B{Scientific and rights eligibility established?}
 B -- No --> X[HOLD: do not process restricted data]
 B -- Yes --> C[Compare strong O0 fairly]
 C --> D{Residual need and incremental value?}
 D -- No --> E[O0 / no-build may win]
 D -- Narrow --> F[I1 targeted improvement may win]
 D -- Substantial --> G[Consider M1 with verified gates]
 G --> H{Owner selects and authorizes separate scope?}
 H -- No --> I[Remain research hypothesis]
 H -- Yes --> J[Future stage authorization needed]
```
All branches are proposed research decision logic; this diagram is **not** a policy from a real hospital/institution.

### Explicit exclusions
No confirmed institutional workflow, schema, access control matrix, method for MIC reinterpretation, source joins, numeric acceptance criteria, staffing budget, price, contract, clinical use, deployment, timeline, AI model, AMR prediction accuracy, organism/antibiotic target or surveillance alert threshold.

### Evidence needed before a final option decision
See BA07's fair comparison protocol, BA09 validation worklist, BA10 option matrix and BA11 release gates. If competent O0 suffices, the initiative must accept the no-build result without disguising it as a failed product test.
