# Change proposals and requirements lifecycle control

> **BA-09 control notice | 5 November 2026.** BA-08 was approved by the Product Owner **as conditional desk-derived draft requirements**. BA-09 was separately authorized **for documentary verification and validation planning**. No stakeholder interviews, medical/lab/domain approvals, technical assessment, data-permission audit, benchmark or acceptance execution occurred here. BA-10 is **NOT STARTED**; implementation is **NOT AUTHORIZED**. Source BA08 snapshots remain unchanged.


## Approval distinctions
The Product Owner has approved BA08 as a **conditional documented draft candidate package**, and now authorized BA09 work. This approval does not certify the statements as final, required, testable against an agreed standard, or implementable.

## Change strategy
- Keep all original BA08 records **unchanged** in `SOURCE_SNAPSHOTS/`.
- Record suggestions for 39 requirement records separately in `BA09_DRAFT_CHANGE_PROPOSALS.csv`.
- For every approved future change: record decision authority, textual delta, reason, updated linked needs/rules/AC/UC/quality scenarios, evidence and approval status.
- No future stage may silently convert a draft QR measurement into an approved target, or a proposed lab/rights rule into an operational mandate.
- Do not change stable requirement IDs during this audit; if a later split is needed, explicitly preserve lineage and mark superseded versions.
- O0 no-build and I1 narrow improvement remain legitimate outcomes.

## BA08 historical status overlay
Historical BA08 documents contain pre-approval language; their original bytes are intentionally preserved. `BA_APPROVAL_PROGRESS.csv` in this BA09 package records the **later** BA08 conditional approval and the current BA09 documentary status. This is a release-control overlay, not retrospective alteration.

## Separation from BA10
This file is **not** a prioritization, ownership signoff or baseline exercise. BA10 must be explicitly authorized as a separate next stage after BA09 owner review.
