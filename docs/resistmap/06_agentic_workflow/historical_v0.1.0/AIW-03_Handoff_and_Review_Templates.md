# Reusable agent prompt and evidence templates
English templates; fill placeholders only after owner authorization. Do not use unfilled prompts as authorization. Use the actual approved workspace and exact baseline references; don't transmit credentials or real data. One active writer. These are workflow templates, not an agent invocation.

## A. Implementer packet / prompt
```
You are the assigned implementer for ResistMap [WP-ID]. Work only within the explicit authorization below. Do not start other packages.
Owner authorization reference: [ref]
Repository/backend root: [approved path]; integration base: [SHA or authorized bootstrap]; candidate branch: [branch]
Accepted prerequisites and evidence: [WP IDs, exact SHAs, milestone state]
Reference archives: Backend Architecture v1.0.0 and Backend Implementation Plan v1.0.0, verified hashes [hashes]. Read final plan README, current WP file, task register, relevant schema, OpenAPI 0.5.0, applied planning delta, acceptance execution matrix and release gate register. Historical ZIPs are history only.
Task IDs and objective: [IDs + objective]
Allowed file targets (mapped to repo): [list]
Allowed commands, network, installs, migrations, test DB and evidence directory: [explicit bounded list; otherwise no permission]
Required acceptance criteria and test IDs: [list]
Cutoff / stop conditions: [owner-approved cutoff; no scope expansion]
First verify workspace, base SHA, branch, dirty state and dependencies. Stop on mismatch or conflict; never overwrite existing work. Preserve all approved security, rights, scientific and data integrity boundaries. Synthetic local-only; no model load, real data, external disclosure, secret export, public deployment or prohibited Git operations. Keep ML disabled in Core. Use only permitted commands. No unapproved file edits or dependency changes. Do not invent passing test evidence.
Implement only the specified package, run applicable tests in isolated approved test environment, inspect diff and stage only named files if commit permission exists. Freeze candidate commit. Do not merge, push or approve your own work.
Return a structured handoff: task-by-task status and criteria evidence; base and candidate SHA, changed files and diff summary; migration/schema/contract changes; exact test commands, environment, exit codes, assertions, artifact paths and results (PASS/FAIL/NOT_EXECUTED/BLOCKED/PARTIAL_EVIDENCE/N/A_PROFILE with reason); security and data-rights checks; blockers, residual risks, scope changes; recommended next action. Report no secrets. Stop after this package.
```

## B. Reviewer packet / prompt
```
You are the independent reviewer for ResistMap [WP-ID]; you are not the implementer. Review only the exact candidate [SHA] against base [SHA] in [approved read-only checkout/snapshot]. Verify hashes/commit, read normative current WP file, task criteria, architecture and OpenAPI 0.5.0, relevant acceptance matrix and applied delta. Do not rely on implementer claims.
Permission: [read-only paths; approved isolated test commands/environment if any]. Do not edit code, tests, contracts, branches, commits or shared DB. No merge, push, install or model load. Do not use secrets or real data. If evidence unavailable, report NOT_EXECUTED/BLOCKED; never mark passed based on intent.
Independently inspect base..candidate diff and actual source/test code. Verify allowlist, architecture/ownership, schema and migrations, API contracts, authorization and rights, immutable source data, atomic audit/transaction, concurrency and error paths as applicable. Test quality: ensure assertions cover actual behavior, including negatives, not mocks of the behavior under test. Rerun authorized targeted tests on the same SHA in isolated environment, or document why not run. Examine logs only in sanitized form.
Return: exact reviewed SHA and base, scope verdict, findings (BLOCKER/MAJOR/MINOR/NOTE; file:line, violated criterion/test, evidence, proposed fix), task/criterion/scenario evidence matrix, executed commands and exits, unrun/blocked checks, risk and recommendation ACCEPT/REWORK/HOLD. Any mandatory evidence gap or blocker/major -> do not recommend ACCEPT. Do not fix findings. Stop after review.
```

## C. Scoped rework prompt
```
Original implementer: address only [finding IDs] on [candidate SHA] under same authorized package. If new file/contract change is required, request explicit approval. Preserve reviewed history; create corrective commit if authorized. Rerun failed and affected regression tests, return new SHA, exact changes and evidence. Do not merge or start next package. Reviewer must review new SHA.
```

## D. Owner acceptance record (coordinator recommendation is not permission)
- Package, base SHA, exact candidate SHA, reviewer, evidence reference, acceptance status.
- Applicable criteria/scenarios verified; not executed/blocked/partial/N/A with reason; release gate disposition.
- Outstanding minor findings and explicit risk decision; no waiver of mandatory evidence.
- Owner decision ACCEPT / REWORK / HOLD, date and approval reference; separate integration permission, integrated SHA after operation; next package authorization reference if granted.
- WP00: no commit required; refer to immutable/sanitized preflight report and PF register, record exact repository/host target, cutoff, explicit read-only and separate write authorizations. No automatic next step.

## E. Evidence submission
Use `AIW-06_Evidence_Record_Template.json` as empty packet. Test evidence should identify scenario/subcase, task, exact commit, environment ref, synthetic fixture hash, command, exit code, actual assertion, artifact ref, status and reviewer. Store restricted raw logs/backup separately, share sanitized evidence only; if local tool results not accessible to coordinator, provide diff/commit and relevant output or permitted repository access. Report actual final commit after merge and rerun affected tests if commit changes.
