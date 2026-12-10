# ResistMap — BA-05 Business Rules & Decision Analysis

**Release:** v0.1 · 2026-11-05 · **OWNER REVIEW REQUIRED** · **Desk-derived only**

> This is a **rules and decisions analysis**, not an approved operating policy, decision-engine specification, AST rulebook or implementation/clinical authorization. `BA-06` is **NOT STARTED**.

## Key record counts

- **67** tiered rule/definition records = 8 external + 8 project boundary + 34 candidate + 17 missing institutional policies.
- **12** candidate decision families; **34** rows across **12** illustrative decision tables.
- **67** issues: **49 inherited, unchanged** + **18 new**; none closed.

## Reading order

1. `01_BA05_Business_Rules_and_Decision_Assessment.md` — main assessment and findings.
2. `02_Scientific_and_Project_Rule_Boundaries.md` — status/authority hierarchy distinctions.
3. `03_Draft_Business_Rules_Catalogue.md` — candidate and missing policy details.
4. `04_Decision_Questions_Ownership_and_Models.md` — decision owners and Mermaid models.
5. `05_Decision_Tables_and_Conflict_Cases.md` — hypothetical branches, including negative cases.
6. `06_Exception_Disagreement_and_Change_Analysis.md` — challenges and change impact.
7. `07_AST_Genotype_Scientific_Policy_Gates.md` — microbiology and AST boundary.
8. `08_Permissions_Review_Authority_and_Reporting_Gates.md` — rights/PI/reviewer boundaries.
9. `09_Validation_Elicitation_and_Approval_Requests.md` — actual evidence needed later.
10. `10_Traceability_Risk_and_Change_Propagation.md` — source–decision–risk links.
11. `11_BA05_Quality_Gate_and_Owner_Review.md` — gate and suggested conditional owner acceptance.
12. `12_ARABIC_EXECUTIVE_OVERVIEW.md` — readable Egyptian-Arabic summary.

## Machine-readable registers

`BUSINESS_RULE_REGISTER.csv`, `DECISION_CATALOGUE.csv`, `DECISION_TABLES_SCENARIOS.csv`, `SOURCE_TO_RULE_DECISION_TRACE.csv`, `BA05_OPEN_ISSUES.csv`, `BA_APPROVAL_PROGRESS.csv`, `SOURCE_INDEX.csv`, `SHA256_MANIFEST.csv`.

## Preservation / method

All BA-04 issue IDs and their field values are imported unmodified. Original Proposal, approved Discovery and BA-01..04 remain historic sources; nothing is rewritten retroactively. The research project is **not** conducting clinical treatment, source lab reporting, or automated early warning. No user interviews, policy signoffs, scientific experiments, AI model runs or data-licence approvals occurred in this BA-05 drafting.

## Validation

`PACKAGE_QA.json` reports automated uniqueness/ID/linkage/zip hash checks. A passing packaging test is **NOT** a scientific or institutional approval.
