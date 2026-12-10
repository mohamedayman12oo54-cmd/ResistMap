# Final BA Documentary Integrity Review and Source Precedence

## What was checked
- Original BA11 inherited requirement register contains exactly 66 unique IDs, no implementation authorization and unassigned business priority.
- Inherited issue ledger contains 151 unique issue IDs with preserved source status codes and fields.
- Inherited BA09 change register contains 39 unique proposal IDs, all `PROPOSED_ONLY_NOT_APPLIED`.
- Data correction packet contains 22 issue candidates (`Already_Approved_As_BA_Change = NO`) and 21 candidate requirement clarifications (`PROPOSED_DO_NOT_APPLY`).
- The new file audit contains the source-frame metrics with provenance and source-input hashes; it does not certify physical identity or biological interpretations.
- BA01–BA11 original stage ZIPs are kept under `historical_stage_packages/` unchanged; BA11 source docs and canonical registers are preserved unchanged in separate namespaces.

## What was not checked / cannot be inferred
No physical laboratory sample verification, real-user validation, domain sign-off, licensing grant, completed acceptance test, model evaluation, implemented code or institutional review was performed. The separate **Formal Final BA Cross-Stage Audit**, earlier restricted by the Product Owner, **has not been initiated**; this release performs only its own *file and documentary consistency QA*.

## Current source precedence
1. Actual source CSV evidence via the reproducible Data Audit (for observed counts and CSV structural issues only).
2. Explicit Product Owner stage conditional approvals (for documentary status and scope; not specialist science/legal approval).
3. Original BA stage/Discovery source documents and reviewed addenda; interpret status fields as of their creation date.
4. New `final_documents/` compiled interpretation and evidence corrections, never treated as rewriting historical approvals.
5. Candidate process/decision/requirements models clearly labeled as proposals.

## Preservation and supersession policy
Every historic source ZIP is original by SHA256. No original requirements, issue statuses or 39 BA09 changes are rewritten. Post-data addenda and 21/22 candidates are separate. When the Product Owner later authorizes formal audit or changes, create a versioned approval delta and rerun impact checks rather than replacing these original records.

## Reproducibility controls
Every file in this release has a SHA-256 manifest entry except the manifest itself and QA JSON. Archive ZIP CRC and extracted-bytes checks are executed, plus comparisons of source registers. `VERIFY_PACKAGE.py` lets recipients reproduce the integrity check independently.

