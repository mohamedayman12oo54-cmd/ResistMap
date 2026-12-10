# BA-07 — Traceability, Origin & Version Integrity

> **Status notice (5 November 2026):** BA-07 **analytical content is owner-approved conditionally**. These documents are the newly assembled archival package, which is **prepared for documentary review**. No user study, scientific validation, data permissions, software requirements, institutional To-Be, implementation approval or BA-08 work is implied. Historical “pending” wording in copied BA-06 sources refers to an earlier snapshot and is superseded by the current approval register.


## Control principle

`Source → Gap → Candidate Need → Desired Outcome → Measurement → Alternative/Experiment` describes an **analytical hypothesis**, not validated causation. Needs may connect to multiple sources, gaps and outcomes. No function or technology is an approved requirement until a later, separately authorized requirements stage.

## Inherited counts and status

- 20 needs, 20 gaps, 14 outcomes, 15 metrics, 10 falsifiable hypotheses, and 85 unresolved issues from the approved BA-06 package.
- All 9 copied snapshot CSVs stored in `BA06_APPROVED_REFERENCE_SNAPSHOTS/` without alteration.
- 16 newly opened BA-07 issues; **101 total unresolved**.
- 10 BA07 reference To-Be conditions, all **candidate**.
- 8 BA07 research protocol entries, all not executed or blocked.

## Need → gap → outcome → metric → option links

| Need | Need summary | BA-06 gaps | BA-06 outcomes | Alternatives | Original status |
| --- | --- | --- | --- | --- | --- |
| NEED-01 | Traceable multi-source case evidence | GAP-01;GAP-05 | OUT-01;OUT-03 | O0;I1;M1 | HYPOTHESIS_SUPPORTED_BY_TOOL_CONTEXT |
| NEED-02 | Reliable isolate-to-AST/genome identity | GAP-02;GAP-16 | OUT-02;OUT-11 | O0;I1;M1 | DOCUMENTED_DATA_RISK_UNVERIFIED_IN_CASES |
| NEED-03 | Distinguish phenotype, genotype and derived claims | GAP-04;GAP-05 | OUT-01;OUT-02 | O0;I1;M1 | DOCUMENTED_SOURCE_DISTINCTION |
| NEED-04 | Preserve original AST/MIC context | GAP-03;GAP-12 | OUT-01;OUT-04 | O0;I1;M1 | DOCUMENTED_SCIENTIFIC_CONTEXT_NEED |
| NEED-05 | Explicit scientific uncertainty and non-comparability | GAP-12;GAP-18 | OUT-04;OUT-05 | O0;I1;M1 | CANDIDATE_NEED |
| NEED-06 | Qualified review with attribution and unresolved disputes | GAP-06;GAP-19 | OUT-06;OUT-09 | O0;I1;M1 | CANDIDATE_NEED_AUTHORITY_UNCONFIRMED |
| NEED-07 | Permission-bounded access and use | GAP-07;GAP-13 | OUT-07 | O0;I1;M1 | DOCUMENTED_GOVERNANCE_DEPENDENCY |
| NEED-08 | Reproducible research interpretation | GAP-09;GAP-05 | OUT-03;OUT-09 | O0;I1;M1 | CANDIDATE_VALUE_UNPROVEN |
| NEED-09 | Evidence-review task clarity | GAP-01;GAP-10 | OUT-08;OUT-10 | O0;I1;M1 | UNVALIDATED_USER_NEED |
| NEED-10 | Defensible research-case eligibility | GAP-07;GAP-12;GAP-14 | OUT-07;OUT-11 | O0;I1;M1 | CANDIDATE_NEED |
| NEED-11 | Efficient work without quality compromise | GAP-10;GAP-11 | OUT-08;OUT-10 | O0;I1;M1 | UNTESTED_VALUE_HYPOTHESIS |
| NEED-12 | Evidence-based build versus no-build decision | GAP-11;GAP-15 | OUT-10 | O0;I1;M1 | APPROVED_COMPARATOR_UNTESTED |
| NEED-13 | Unambiguous source corrections and version changes | GAP-08;GAP-19 | OUT-03;OUT-09 | O0;I1;M1 | CANDIDATE_NEED |
| NEED-14 | Safe research-only communication | GAP-18;GAP-20 | OUT-05;OUT-12 | O0;I1;M1 | APPROVED_PROJECT_BOUNDARY |
| NEED-15 | Viable organizational adoption and operations | GAP-15;GAP-01 | OUT-08;OUT-10 | O0;I1;M1 | UNTESTED_ADOPTION_HYPOTHESIS |
| NEED-16 | Coverage of exceptions and cross-role handoffs | GAP-01;GAP-19 | OUT-04;OUT-06 | O0;I1;M1 | HYPOTHETICAL_PROCESS_NEED |
| NEED-17 | Auditable evidence limitations and correction history | GAP-05;GAP-08;GAP-13 | OUT-03;OUT-09 | O0;I1;M1 | CANDIDATE_NEED |
| NEED-18 | Usable study case pool with lawful data basis | GAP-14;GAP-16 | OUT-07;OUT-11 | O0;I1;M1 | PROJECT_EVIDENCE_GAP |
| NEED-19 | Scientific predictive reliability if M2 reconsidered | GAP-17 | OUT-13 | M2 | FUTURE_CONDITIONAL_M2_BLOCKED |
| NEED-20 | Surveillance representativeness if Track B reconsidered | GAP-17 | OUT-14 | TB | FUTURE_DEFERRED_TRACK_B |

The full `NEED_TO_OPTION_TRACEABILITY.csv` also includes original sources, original evidence status, inherited metrics, BA07 future conditions, owner/validator and next proof. All gap/outcome/metric IDs are validated against the BA06 snapshots by the package QA script.

## Evidence categories

- **Project-approved documentary facts:** explicit owner decisions and original proposal boundaries.
- **External provider / scientific source facts:** tools offer particular workflows; official criteria have applicability/version limits.
- **Desk-derived analysis:** hypothesized user flow, residual problem, future state and potential benefit.
- **Open or blocked:** actual case permissions, identity, scientific rubric, institution roles, adoption/costs, M2 and Track B.

An original proposal visualization, saved notebook output or illustrative workflow is not a real user observation, clinical approval, validated algorithm or commercial outcome.

## Release provenance

This release reconstructs the earlier **approved BA-07 conversation analysis** into materialized Markdown and CSV documents; the original WritingBlock was not an independently available byte stream. The package's manifest certifies **this assembled release's bytes**, not byte-level equivalence to the historical WritingBlock. This limit is explicitly recorded rather than hidden.
