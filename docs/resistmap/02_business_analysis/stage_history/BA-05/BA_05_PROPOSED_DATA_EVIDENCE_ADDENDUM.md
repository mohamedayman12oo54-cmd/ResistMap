# BA-05 — Proposed Data Evidence Amendment

**Topic:** Rule classification  
**Scope:** documentary change request only, NOT a re-approval of the stage; preserve the original stage package unchanged.  
**Basis:** user-provided 2026-11-05 CSV audit; see `../01_CRITICAL_FINDINGS_AND_DECISION.md` and `../DATA_ISSUES_PROPOSED_DELTA.csv`.

## Copy-ready proposed addition

Add draft candidate decision question: Is full-text source Genome ID verified? If NO, candidate outcome `BLOCK_JOIN`. Do NOT approve or implement a normalized numeric join. Additional unapproved gates: same genome/antibiotic with discrepant classifications, duplicates without AMR test event key, unknown standard/year, compound ratio MIC, Evidence missing and absent genotype. Preserve all 67 previous rules and institutional TBD decisions unchanged.

## Approval constraints

- Current owner approval of BA-05 remains conditional and historical, not scientific, institutional or implementation sign-off.
- All 66 original BA-08 requirements and 39 BA-09 change proposals remain **unmodified**.
- 151 inherited BA-10/BA-11 issues remain **unchanged**; new data candidate issues require deduplication before formal merge.
- No validated biological identity, AST reinterpretation, licensed hosting, model, BA Final Audit, System Design or deployment is established.

**Change status:** `PROPOSED_FOR_DOCUMENTARY_BASELINE_REVIEW`.
