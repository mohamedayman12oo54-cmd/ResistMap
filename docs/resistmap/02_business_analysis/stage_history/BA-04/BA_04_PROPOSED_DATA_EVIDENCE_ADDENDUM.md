# BA-04 — Proposed Data Evidence Amendment

**Topic:** Information semantics and entity relationships  
**Scope:** documentary change request only, NOT a re-approval of the stage; preserve the original stage package unchanged.  
**Basis:** user-provided 2026-11-05 CSV audit; see `../01_CRITICAL_FINDINGS_AND_DECISION.md` and `../DATA_ISSUES_PROPOSED_DELTA.csv`.

## Copy-ready proposed addition

Fix any implication Genome ID is a unique trustworthy key in uploaded metadata. Treat Genome ID as opaque text; 1,370 duplicate strings, 1,282 AMR IDs and 21,991 AMR observations not exact-match. Reconcile original source IDs before isolate/AST relationship claims. Name+SRA agreement from 6,983 crosswalk rows is candidate evidence only. AST measurement and label are distinct; 10,166 compound `X/Y` values cannot be float-cast. Data rights/host metadata semantics are separate.

## Approval constraints

- Current owner approval of BA-04 remains conditional and historical, not scientific, institutional or implementation sign-off.
- All 66 original BA-08 requirements and 39 BA-09 change proposals remain **unmodified**.
- 151 inherited BA-10/BA-11 issues remain **unchanged**; new data candidate issues require deduplication before formal merge.
- No validated biological identity, AST reinterpretation, licensed hosting, model, BA Final Audit, System Design or deployment is established.

**Change status:** `PROPOSED_FOR_DOCUMENTARY_BASELINE_REVIEW`.

**New reconciliation:** 74,356-row historical AST slice, 33,035 missing standards and 4,987 name+SRA-linked year records are reproducible from this source; old derived labels are not.
