# BA-05 — Traceability, Risk Ownership, Change Propagation

**ResistMap / BA-05** · v0.1 · 2026-11-05 · Desk analysis and draft decision modeling only · **Awaiting Product Owner review**.  BA-01–BA-04 are owner-approved in their agreed conditional scopes; BA-06 is **NOT STARTED**.


## Main traceability skeleton

`P00/D00/D05/D08 + BA01..04 + official W-* source` → `EXT/OWN/CND/POL rule layer` → `DEC-01..DEC-12` → `DT-01..DT-12` → `hypothetical EX case` → `future field-validated policy` → `future BA-08 candidate requirements`.

**One-to-one traceability is NOT required**; a single decision can depend on multiple rules and a source may support several decisions. CSV trace and explicit gates reduce the chance of orphan rule claims.

## Work-specific impacts

| New evidence/change | Reopen | Cannot assume |
|---|---|---|
| Dataset source updates or licensing changes | DEC-01/07/08, source index, permitted case selection | Existing host/export rights continue |
| Source identity crosswalk changes | DEC-02/03/04/05, case semantics and evaluation | Old paired labels remain valid |
| Lab AST category corrected | DEC-03/04/05/08, reviewer report | Researcher has amendment rights |
| EUCAST version changes | EXT-03/04, DEC-04, specific cases using that edition | Historic AST always uses newest version |
| New reviewer qualified/appointed | DEC-06/07, role map | All scientific outputs approved automatically |
| M1 vs O0 validation result | DEC-09, product scope, later needs | Implement now without decision |
| Model validated scientifically | DEC-10, M2 risk/claims and use scope | Clinical/regulatory clearance exists |
| Valid surveillance denominators available | DEC-11, research design | Early alert thresholds or events proved |

## Conflicts/risks

- **Critical**: wrong SIR meaning, inaccurate isolate matching, incorrect auto-phenotype inference, unauthorized sensitive data use, official lab edit, false treatment/release implication.
- **High**: unproven institutional authority, false value/efficiency claims, unmeasured changes in process, policy update impacts, accidental Track B scope expansion.

**Risk labels are qualitative provisional priorities**, not measured incident probabilities.

## Issue ledger control

`BA05_OPEN_ISSUES.csv` carries **all 49 inherited IDs** exactly and adds **18 BA05-I* IDs**, total **67**. None were closed by desk review. AI/Data, source owner, qualified microbiologist and rights/legal authorities remain separately necessary. `BA_APPROVAL_PROGRESS.csv` records BA-01..04 approvals as received from owner messages and BA-05 awaiting approval; BA-06..11 not started.
