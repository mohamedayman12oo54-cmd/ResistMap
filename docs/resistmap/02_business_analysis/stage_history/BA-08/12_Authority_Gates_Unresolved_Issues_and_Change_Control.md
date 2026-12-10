# BA-08 — Authority gates, unresolved issues, and change control

> **Control notice — BA-08 v0.1 | 5 November 2026:** The Product Owner authorized **starting BA-08**, but has not approved this requirements package. Prior BA-01–BA-07 approvals were conditional documentary/desk analyses. Every listed BA-08 requirement is a **draft candidate**, even when it restates an approved scope boundary. No organism, antibiotic, AI model, source-join, real-world role, AST reinterpretation policy, database, API, UI or implementation scope is approved. **BA-09 has NOT started.**

## Issue conservation

- **101 exact BA07 issues** retained in the same order and with original columns/status values.
- **18 new BA08 issues** added, without changing earlier statuses.
- **119 total unresolved / blocked / deferred issues** (not all literally status `OPEN`).
- Full merged register: `BA08_OPEN_ISSUES.csv`; stage delta: `BA08_NEW_ISSUES.csv`.

## Material policy decisions before requirement approval

1. **Scientific:** lab phenotype handling; EUCAST or source standard applicability; MIC censoring; genome determinant interpretation; comparison/non-comparison rubric; human scientific signoff. *Owner: qualified microbiologist and original laboratory as applicable*.
2. **Data:** biological ID and label crosswalk, independent isolate count, source versions, QC evidence; source-of-truth correction. *Owner: AI/Data and source data stewards*.
3. **Legal/privacy:** exact source rights, purpose/recipient, permitted export, sensitivity, retention. *Owner: rights holder, responsible institution, legal/privacy*.
4. **Institutional authority:** reviewer qualification, approval delegation, dispute escalation, report release; actual SOP. *Owner: institution/PI/policy owner, not analyst*.
5. **Product and finances:** actual user need, option comparison, baseline/target, maintenance cost, implementation scope. *Owner: Product Owner and sponsor informed by real users*.

## BA08 → BA09 quality handoff (not BA09 start)

- Verify **atomicity, clarity and ambiguity** of all 66 draft statements; split/rewrite any composite requirement.
- Check source justification, role authority, scientific meaning and applicable option.
- Confirm negative paths, rights and scientific no-conclusion behavior.
- Challenge every `must/shall` against approved source, not mere author preference.
- Establish prospective acceptance metrics and scientific/ethical review thresholds before testing.
- Detect category mismatches: BR/SR not FR, evaluation process FR-25..28 not a workbench feature; QR not unmeasured target.
- Trace every scope change back to owner and downstream impacts; freeze approved snapshot only after review.

## Escalation rule

When future design suggests a new rule, a missing source, a default interpretation, an access permission, a model threshold or a reviewer role: **stop that dependent decision, return it to the relevant owner, document source evidence and propagate the correction**. No technical team should silently invent business meaning.
