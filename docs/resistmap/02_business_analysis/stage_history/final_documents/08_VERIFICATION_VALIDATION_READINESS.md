# Requirements Verification, Validation Plan and Acceptance Readiness

**BA09 source review:** all 66 requirements reviewed textually; 39 recommended for rewrite/reclassification; 27 retained provisionally with caveats. Not one received formal real-world requirement validation from a confirmed user or qualified institution as a consequence of this review.

## Verification versus validation
- **Verification:** text clarity, traceable ID, unambiguous source, testability, consistency and non-duplication within the documents.
- **Validation:** demonstrated real user need, properly appointed scientific reviewer, legal/institutional legitimacy and measurable correctness against actual tasks.

## Current documentary results
- BA08 original 32 acceptance scenarios and BA09 proposed non-FR checks are *test ideas*, not executed checks.
- Important acceptance standards remain unset, including numeric quality thresholds, review authority and privacy/permitted export decisions.
- Research-only claims, non-comparable dispositions and source-data limitations need independently reviewed acceptance criteria.

## Critical suggested test cases
1. Two different source genomes with collapsed metadata `Genome ID` cannot be treated as one valid join.
2. Genome ID ending `0` is preserved exactly; roundtrip export/import does not numerically change text.
3. Fuzzy/zero-trim matching is rejected as an unapproved identity-repair policy.
4. Missing phenotype retains missing/unknown, rather than inferred S/R.
5. Compound MIC `<=8/4`, raw `==6`, units and signs remain visible and are not coerced to scalar MIC.
6. Different reported categories for the same genome–drug pair are not silently resolved or treated as proven lab error.
7. Multiple SRA/assembly/BioSample ties do not automatically create independent isolate counts.
8. Historical S/I/R is interpreted only under the appropriate actual standard/year and qualified domain policy.
9. Disallowed rights, absent reviewer authority or prohibited sharing trigger appropriate non-execution/non-release.
10. Same-case O0/I1/M1 comparison can select no-build or narrower improvement.
11. No M2 prediction claims without source sequence/features, validated labels and leakage-aware evaluation.
12. No Track B alert claims without authorized surveillance reference population and method comparability.

**Execution status: not executed.** Specialist review and method/threshold signoff must precede testing; source data must be repaired or excluded on explicit grounds.

