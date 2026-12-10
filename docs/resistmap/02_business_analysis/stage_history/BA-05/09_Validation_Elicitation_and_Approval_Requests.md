# BA-05 — Rule and Decision Validation/Elicitation Plan

**ResistMap / BA-05** · v0.1 · 2026-11-05 · Desk analysis and draft decision modeling only · **Awaiting Product Owner review**.  BA-01–BA-04 are owner-approved in their agreed conditional scopes; BA-06 is **NOT STARTED**.


## Required future sessions (planned, not conducted)

| Session | Participant owner | Questions / real evidence to request | Deliverable |
|---|---|---|---|
| R01 | AMR researcher + bioinformatics analyst | Walk through a permitted recent case; what triggers review, which records are opened, what outcome is sufficient? | Actual case decision flow and constraints |
| R02 | Qualified microbiologist / source lab scientist | Review MIC qualifier, I/S/R standard versions, missing AST, genotype/AST mismatch, two contradictory reports | Validated science applicability rubric and disagreements |
| R03 | Source/data steward + AI/Data engineer | Demonstrate source ID mapping, multiple runs, repeated AST, audit historical 76-entry discrepancy | Evidence-based identity/duplicate/join rule proposals |
| R04 | PI / institutional research governance | Who opens/closes/reviews cases? What happens when reviewers disagree? What is the permitted signoff scope? | Policy owner matrix and signed decision policy |
| R05 | Rights holder / institutional legal/privacy | Exact operations: inspect, download, compute, host, export derivative, retain; any sensitive context? | Signed scope-specific permission evidence |
| R06 | Product Owner + users + SME | Compare O0 vs M1 case task, priorities, unsupported assertions and no-build alternative | Scope/benefit evidence; not build approval |
| R07 | AI/Data engineers + microbiologist (M2 only) | Dataset labels, organism/drug candidate, QC, splits, independent evaluation and confidence | Separate M2 feasibility signoff (not assumed) |
| R08 | Epidemiologist / surveillance authority (Track B only) | Denominator, repeat isolation, representative site/time frames, reference events, alert false-positive policy | Separate surveillance gate (deferred) |

## For every decision table

1. Prepare one positive, one negative, one ambiguous, and one contradictory **permitted** real case as applicable.
2. Ask participant to make the decision using existing SOP first. Capture their own words before showing BA's candidate outcomes.
3. Record original policy/document source, applicable site/version, participant role and date.
4. Confirm whether case “not comparable” is a legitimate response; do not force yes/no.
5. Identify contradicting expertise, authority or source facts; escalate rather than smooth over.
6. Require separate confirmation of scientific interpretation, source-data rights and product scope where appropriate.
7. Amend `BUSINESS_RULE_REGISTER.csv` only through a dated change record, with traceability and an approver; conditional owner acceptance does not sign external policies.

## Proposed review record fields

`session_ID, case_ID, participant_role, verified_authority_scope, source_URL_or_document, specimen_sensitivity, permission_reference, original_input_values, asserted_rule_IDs, decision_ID, observed_decision, participant_reason, mismatch_with_candidate, final_status, outstanding_authority, review_date, signoff_reference`. This is a research documentation template, **not an implemented data schema**.

## Conditions for validating a project rule later

A project rule should be demonstrably linked to real user need, correct original data meaning and scope, authorized policy owner decision, ambiguity/negative cases, and available verification approach. The order and sample size are to be decided before tests; no sample count or performance threshold is invented here.
