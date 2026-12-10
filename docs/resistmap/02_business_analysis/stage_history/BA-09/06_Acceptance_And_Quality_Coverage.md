# Acceptance, quality and negative-case coverage audit

> **BA-09 control notice | 5 November 2026.** BA-08 was approved by the Product Owner **as conditional desk-derived draft requirements**. BA-09 was separately authorized **for documentary verification and validation planning**. No stakeholder interviews, medical/lab/domain approvals, technical assessment, data-permission audit, benchmark or acceptance execution occurred here. BA-10 is **NOT STARTED**; implementation is **NOT AUTHORIZED**. Source BA08 snapshots remain unchanged.


## BA08 32 acceptance scenarios
- All **32** have structured Given/When/Then fields and valid linked requirement references.
- All **29** FR-category entries have >=1 scenario link.
- **37** other requirements have no linked scenario in BA08.
- All scenarios remain **NOT_EXECUTED**; thresholds `TBD_WITH_OWNERS`.
- No scenario has been adjudicated using real authorized evidence or institution-approved policy.

## New BA09 proposed evidence checks
`BA09_PROPOSED_NON_FR_CHECKS.csv` includes one proposed evidence question/check for each of the 37 uncovered records. These are **review prompts** only; they should not be copied into a test suite as accepted outcomes.

## Critical negative-case themes retained
- Genome without AST; AST without genome; multiple runs for one isolate; conflicting identity.
- MIC with inequality and missing/unknown standard/version; historical `I` classification.
- Genotype/phenotype disagreement; source version mismatch; missing critical metadata.
- Unapproved reviewer, disputed interpretation, unauthorized export and clinical misinterpretation.
- Source correction requiring history; O0 parity, narrow I1 superiority or no budget owner.

## What needs stronger future scenarios
1. Denied rights must differ between **recording an inquiry** and **processing/uploading real data**.
2. Scientific comparability must specify *who approves the rubric and adjudicates negative cases*.
3. MIC tests should add unknown units, invalid units, mixed inequality syntax and impossible/contradictory source values.
4. `I` meaning requires source-specific standard and edition; no universal retrospective mapping.
5. Reviewer disagreement needs explicit status authority, not automatic “resolved”.
6. Source corrections need historical-reproducibility examples with downstream reports.
7. Report comprehension needs real audience assessment; disclaimer alone is insufficient.
8. O0/I1/M1 comparison must be paired, fair and allow no-build outcome.

## Quality acceptance gap
12/12 Quality entries lack approved numerical thresholds, representative study design and measured baseline. This is **not** equivalent to saying that all 12 are incorrect; they are unready for quantitative acceptance.
