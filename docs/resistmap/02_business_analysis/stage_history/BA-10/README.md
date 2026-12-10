# ResistMap — BA-10 Prioritization, Traceability & Governance v0.1
**Date:** 5 November 2026 (Africa/Cairo)  
**Status:** BA-10 **DRAFT FOR OWNER REVIEW**; BA-09 **CONDITIONALLY APPROVED**; BA-11 **NOT STARTED**.  
**Implementation authorization:** NO. This is documentary governance for a future decision, not a requirements release or product priority approval.

## Read in order
1. `01_BA10_Executive_Assessment.md` — findings and what is/not approved.
2. `02_Prioritization_Method_And_Readiness.md` — separate evidence/review order from business priorities.
3. `03_Bidirectional_Traceability_Audit.md` — structural link checks and orphan analysis.
4. `04_Governance_Decision_Rights_And_Baseline.md` — policy and authorization boundaries.
5. `05_Change_Control_And_Impact_Propagation.md` — handling BA09's 39 proposed edits.
6. `06_Stakeholder_Review_And_Fair_Option_Decision.md` — unexecuted actual prioritization and evidence workshops.
7. `07_Risks_Conflicts_And_Open_Items.md` — inherited and newly created issues.
8. `08_BA10_Quality_Gate_And_Owner_Review.md` — owner decision packet.
9. `09_ARABIC_EXECUTIVE_OVERVIEW.md` — accessible Arabic overview.
10. `10_BA11_Input_And_Stage_Boundary_NOT_START.md` — boundary notice, not BA-11 activity.

## Machine-readable registers
- `BA10_PRIORITY_READINESS_REGISTER.csv`: all 66 draft requirements; priority unassigned, investigation sequence only.
- `BA10_TRACEABILITY_EDGES.csv`: 1560 structured links, each existence-checked against source registries.
- `BA10_TRACEABILITY_AUDIT.csv`: 66 per-requirement checks.
- `BA10_NEED_REVERSE_COVERAGE.csv`: 20 needs including NEED-19 and NEED-20 exclusions.
- `BA10_CROSS_REFERENCE_ANOMALIES.csv`: 0 structural anomalies from audited link fields.
- `BA10_CHANGE_INBOX.csv`: 39 BA09 proposals, none applied.
- `BA10_CHANGE_IMPACT_REGISTER.csv`: dependent reference analysis for the 39 changes.
- `BA10_OPEN_ISSUES.csv`: 151 = 139 original inherited records + 12 new.
- `BA10_AUTHORITY_GATE_REGISTER.csv`: 12 prospective decision gates, none signed off.
- `BA10_OPTION_DECISION_MATRIX.csv`: O0/I1/M1/M2/Track B without invented winning rank.
- `BA10_CHANGE_PROPAGATION_CASES.csv`: 8 hypothetical change-impact rehearsals, not executed.
- `BA_APPROVAL_PROGRESS.csv`: owner-controlled phase status; BA-10 awaiting approval; BA-11 not started.

## Immutable source snapshots
`historical_source_snapshots/` contains 18 byte-for-byte copies of source CSV registers from BA-05…BA-09. They are there for reproducibility, not to replace original packages.

## Scientific/authority restrictions
No actual research-user validation, real lab policy, qualified microbiologist or data-rights approval, source-data rerun, cost comparison or build authorization was granted or performed in BA-10. No requirement, policy, threshold, option, scope, ranking, or BA09 correction has been approved as a side effect of writing the package.

## Verification
`VERIFY_PACKAGE.py` verifies SHA256, source snapshots, record counts, issue inheritance byte-equivalence at CSV row value level, requirement IDs, references, and the stage boundary. Run `python VERIFY_PACKAGE.py` inside the extracted directory. `PACKAGE_QA.json` contains the build checks.
