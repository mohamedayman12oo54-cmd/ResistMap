# BA-07 — Fair Option Analysis: O0 / I1 / M1

> **Status notice (5 November 2026):** BA-07 **analytical content is owner-approved conditionally**. These documents are the newly assembled archival package, which is **prepared for documentary review**. No user study, scientific validation, data permissions, software requirements, institutional To-Be, implementation approval or BA-08 work is implied. Historical “pending” wording in copied BA-06 sources refers to an earlier snapshot and is superseded by the current approval register.


## Why three first-slice options?

The original proposal motivates genomic and susceptibility evidence interpretation; the Discovery decision provisionally favors M1, **but a user task has not been observed**. The possible missing value is therefore the *outcome*, not necessarily software. I1 is an additional analytical hypothesis that allows a small workflow change to outperform a whole product.

| Option | Scope | Potential value (not measured) | Trade-off / risk | Decision |
| --- | --- | --- | --- | --- |
| O0 | Existing tools + strong SOP and reproducible Notebook | Existing tool familiarity, less new platform burden | Manual reconciliation may persist; must measure | Owner-approved comparator; not validated |
| I1 | Narrow SOP improvement, template or limited integration | Targeted change may address residual gap | May duplicate tools; interface/version and rights risks | New candidate; requires residual-gap proof |
| M1 | Provisional evidence-first research workbench | May unify provenance and qualified review | New cost, governance, maintenance and false-confidence risk | NOT implementation-approved |
| M2 | M1 plus predictive research capability | Would explore AI prediction under separate study | Labels, identity, model and generalization unapproved | BLOCKED_AI_DATA_BIOLOGY |
| TB | Track B longitudinal surveillance/early warning | Possible future surveillance workflow | Representativeness, denominator, false alert, governance unproven | DEFERRED_SEPARATE_TRACK |

## Mandatory comparison rules

1. **Same biological cases and eligibility checks** for O0/I1/M1 (do not favor the platform with cleaner or easier cases).
2. **Competent O0** including good existing tools, versioned SOP, appropriate research support and available permissions.
3. **Predefined independent scientific rubric**, including whether abstention/non-comparability is correct.
4. **Measure full work**, including data permissions, review, exception clarification, changes and maintenance — not UI click counts alone.
5. **Report selection exclusions**, negative cases, uncertainty and source provenance.
6. **Strict safety/authorization precedence**: no time saving can override a false confident claim or unlawful data handling.
7. **No committed winner** until agreed thresholds and blinded adjudication wherever feasible.

## Option comparison matrix (study design; NOT performance scores)

| Criterion | Method | Current_Status | Guardrail |
| --- | --- | --- | --- |
| Scientific interpretation adequacy | Qualified independent reviewer rubric; abstention scored appropriately | NOT_MEASURED | Critical safety guardrail |
| Source data provenance | Can reconstruct tool, version, original AST, identity and interpretation | NOT_MEASURED | Critical for research value |
| Identity validity | Source-proven isolate-genome-AST joins; no silent duplicate inflation | BLOCKED_AUDIT | Critical gate |
| User task completion | Actual permitted case end-to-end, including appropriate non-conclusion | NOT_OBSERVED | Do not equate speed with correctness |
| Time and rework | Active task duration, waiting, clarification, reviewer intervention | NOT_MEASURED | Real work; matched O0 baseline |
| Independent reproducibility | Second reviewer reconstructs science, sources and limits | NOT_MEASURED | Blind where feasible |
| Data rights and privacy | Operation-specific permissions to view, compute, host and export | NOT_CLEARED | Stop when not authorized |
| Maintenance burden | Version updates, integrations, hosting, support and reviewer labor | NOT_MEASURED | Must include total cost |
| Report interpretation safety | Readers can distinguish research evidence from clinical advice | NOT_TESTED | Stop for misleading claims |
| Adoption and sponsorship | Verified user workflow and budget/maintenance decision owner | NOT_CONFIRMED | No assumed customers |

### O0 win scenario

If existing tools and a verified SOP allow a suitably trained analyst and qualified reviewer to reconstruct sources and report limitations with no meaningful scientific quality disadvantage, an independent ResistMap platform is not presently justified. This must remain an explicit and acceptable product decision.

### I1 win scenario

If a particular export step, evidence-template requirement, correction handoff or review boundary is the only substantial gap after O0, test the **minimum** process/integration change first; do not expand it to M1 by naming a capability.

### M1 investigation continuation scenario

If matched cases demonstrate materially improved **scientific integrity and/or reconstructability** at an acceptable total burden (thresholds set before study), the Product Owner may separately commission deeper requirements and scope definition. BA-07 itself is not that authorization.

### Unsafe/invalid scenario

Without rights, case identity verification, qualified review or agreed evaluation criteria, **pause** the affected experiment. A synthetic walkthrough is useful for comprehension but does not demonstrate real research demand, epidemiological performance or clinical safety.

## Explicit non-goals

Do not decide UI, backend, schema, model architecture, predictor, organism–drug choice, alert threshold, S/I/R conversion policy or institutional release authority here. These require their own owners and later process gates.
