# Prioritization, Change Control, Governance and Traceability

## Controls inherited from BA10/11
- 66 draft requirements and **1,560** recorded traceability edges; the stage's ID checks found no broken references in the tested scope. This is referential integrity, **not** scientific validity.
- All 66 approved business priorities remain `UNASSIGNED`. W0–W3 are **review sequence** categories, not sprint commitments or MoSCoW ranking.
- 39 BA09 change proposals are maintained without changing original BA08 requirements.
- 151 issue records have exact source statuses preserved; do not turn `BLOCKED` or `DEFERRED` into `OPEN` or `CLOSED`.
- 12 authority gates are documentation candidates pending confirmed actual decision holders and signoff.

## New data evidence must not corrupt history
The post-data audit created 22 issue candidates and 21 requirement change candidates. They **do not automatically become** 173 canonical issues, 60 applied changes, or 87 requirements. Each should go through an authorized change request: cross-reference older issues to prevent duplicates, classify evidence and risk, identify affected requirements/decisions/acceptance tests, consult domain rights holders, document decision/signature, publish a versioned replacement only if approved.

## Recommended change propagation chain
Source data release or correction → evidence audit → affected identity information model → business/scientific rule candidate → requirements dependency analysis → test case revisions → stakeholder/authority confirmation → change decision → controlled downstream interpretation. Don't permit a changed field definition to silently alter earlier approved documentary decisions.

## Priority versus readiness
A data integrity issue may block the validity of an investigation without proving a new interface is a high-priority development feature. The first *investigation priority* is obtaining original full-text IDs and rights, not writing database logic or training an ML model. Option selection, budgets, accepted risks and feature priority remain Product Owner/institutional decisions after qualified evidence.

## Release governance
Every future revised file should record parent artifact hash, changed IDs, author/approver, evidence, actual decision type, date, unresolved dependencies and effect on acceptance cases. Nothing in this documentary handoff is retroactively an approved executable baseline.

