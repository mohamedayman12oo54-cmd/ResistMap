# BA-08 — O0 / I1 / M1 option guards and change impact

> **Control notice — BA-08 v0.1 | 5 November 2026:** The Product Owner authorized **starting BA-08**, but has not approved this requirements package. Prior BA-01–BA-07 approvals were conditional documentary/desk analyses. Every listed BA-08 requirement is a **draft candidate**, even when it restates an approved scope boundary. No organism, antibiotic, AI model, source-join, real-world role, AST reinterpretation policy, database, API, UI or implementation scope is approved. **BA-09 has NOT started.**

## Option register

| Option | Scope | Status | Authorization |
| --- | --- | --- | --- |
| O0 | Reference procedure and fair no-build test | REAL_OPTION_NOT_TESTED | NO |
| I1 | Alternative option, not assumed software feature | CANDIDATE_NOT_SELECTED | NO |
| M1 | Candidate conditional functional requirements only | PROVISIONAL_NOT_SELECTED_FOR_BUILD | NO |
| M2 | Not in BA08 active functional requirements | BLOCKED_PENDING_AI_DATA_DOMAIN | NO |
| Track B | Not in BA08 active functional requirements | DEFERRED_SEPARATE | NO |

## How the requirements affect a decision

`BR`, `SR`, `QR` describe outcomes/needs/qualities to compare in all appropriate options; **do not imply implementation**. `FR-01..24,29` are candidate M1 behavior only; **O0 can meet many needs through existing tools and human SOP**. `FR-25..28` are prospective study governance statements, not a software backlog. `TR-*` become relevant only after a change option is selected.

**No-build is a first-class result** if O0 meets the scientific and organizational need safely and with acceptable total burden. I1 may be sufficient where a narrow evidence-backed gap exists. No numerical superiority is asserted.

## M2 and Track B excluded

- `NEED-19` and `OUT-13`: remain the future M2 prediction evaluation gate and are intentionally not converted to approved `FR-*`.
- `NEED-20` and `OUT-14`: remain Track B surveillance denominator/representativeness concerns; no early-warning function drafted as active requirement.

## Change impact triggers

If O0 wins, retire M1 candidate FRs; evaluate whether objective/quality needs remain achieved through process and evidence. If I1 is selected, replace M1-only functional drafts with limited integration specifications after source permission verification. If M1 becomes justifiable, run institution/domain/rights gate before baselining each function. If source AST rules, identifiers, permissions, intended users, organism choice or model scope change, re-run traceability impact and notify the Product Owner.
