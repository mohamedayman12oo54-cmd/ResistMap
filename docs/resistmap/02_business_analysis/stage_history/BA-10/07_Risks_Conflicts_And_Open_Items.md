# BA-10 — Risk, Conflicts, Dependencies and Issues

## Issue inheritance (non-destructive)
BA09 contains **139** issue records. BA10 appends **12** governance issues to produce **151** records. The inherited portion retains original row order and values. **No prior item was marked closed**, regardless of whether its original status used `OPEN`, `BLOCKED`, `DEFERRED`, `UNKNOWN`, or another source-specific label.

## Main risk clusters
1. **Unverified scientific semantics:** AST/MIC historical interpretation, genotype/phenotype differences, isolate linkage and sample independence.
2. **Unknown actual decision owners:** institutions, original laboratories, research reviewers and escalation authorities.
3. **Rights and legal:** per-source purpose, recipient, derivative work, hosting and export permissions.
4. **Unvalidated benefits:** O0 fair comparison and total research cost not measured.
5. **Governance bypass:** BA09 proposed edits silently applied, or high review severity mistaken for Must-Have priority.
6. **Scope capture:** M1 provisional functional descriptions turn into build commitments; M2 and Track B accidentally slip into active scope.
7. **Missing acceptance evidence:** 32 BA08 AC unexecuted and 37 other detailed acceptance checks not linked/executed.
8. **Change propagation:** scientific dataset or policy change makes prior requirement, test, or communication invalid.

## Ten BA09 dependency/conflict rows
Their exact original values are in `historical_source_snapshots/BA09_POTENTIAL_CONFLICTS_AND_DEPENDENCIES.csv`. These are **potential analytical tensions**, not proven logical contradictions. Do not mechanically choose one policy when ownership is unknown.

## Priority and authority
BA10 issues are investigation questions; `First_Priority` in the inherited CSV is source metadata, not a Product Owner-approved product backlog ranking. See `BA10_NEW_ISSUES.csv` for the additional 12 specific questions, owners-to-confirm, and evidence needed to resolve them.

## Review triggers
Any proposed implementation, use of real patient/sample data, new contributor or institution, new data license, revised AST interpretation rule, AI model selection, or report claims change requires applicable checks and possibly re-opening upstream analysis.
