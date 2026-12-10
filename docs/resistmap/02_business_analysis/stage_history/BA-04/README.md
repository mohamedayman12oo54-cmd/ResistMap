# ResistMap — BA-04 Business Information & Data Context Package

**Edition:** v0.1 | **Date:** 2026-11-05 | **Gate:** BA-04 DRAFT — Product Owner acceptance pending.  
**Predecessor:** BA-03 conditionally owner-approved as desk-derived process analysis; no real institutional As-Is confirmed.  
**Next:** BA-05 Business Rules & Decision Analysis **NOT STARTED**.

## Start here

1. [01 Main Business Information Assessment](01_BA04_Business_Information_Assessment_v0.1.md) — claim/status distinctions and stage conclusions.
2. [02 Conceptual Information Model](02_Conceptual_Information_Model_v0.1.md) — domains, two Mermaid drawings, association caveats; **not an ERD**.
3. [03 Business Glossary](03_Information_Glossary_and_Value_Semantics_v0.1.md) — meanings and negative equivalences.
4. [04 Identity Join Audit Brief](04_Identifier_Identity_Join_Audit_Brief_v0.1.md) — technical review package, counts and contradictions.
5. [05 AST MIC Semantics](05_AST_MIC_Interpretation_Boundary_v0.1.md) — source measurement vs interpretation, standards.
6. [06 Provenance and Data Quality](06_Provenance_Lifecycle_and_Data_Quality_v0.1.md) — data lineage, revisions and prospective checks.
7. [07 Authority, Rights, Privacy and Tracks](07_Information_Ownership_Rights_Privacy_Tracks_v0.1.md) — scoped rights, privacy, M2/Track B boundaries.
8. [08 Information Verification Plan](08_Information_Verification_Plan_and_Case_Workbook_v0.1.md) — future-only research checklist + synthetic worksheet.
9. [09 BA-04 Quality Gate / Owner Decision](09_BA04_Quality_Gate_and_Owner_Decision_v0.1.md) — why conditional acceptance is appropriate.
10. [10 Traceability and Decision Index](10_BA04_Traceability_and_Decision_Index_v0.1.md) — source → object → issue → authority.
11. [11 Arabic Executive Overview](11_ARABIC_EXECUTIVE_OVERVIEW.md) — plain-language team summary.
12. [12 Source-specific Data Context Comparison](12_Source_Specific_Data_Context_Comparison_v0.1.md) — official providers and dataset granularity without dataset selection.

## Machine-readable registers (UTF-8 with BOM for spreadsheet compatibility)

| File | Entries | Scope |
|---|---:|---|
| `INFORMATION_OBJECT_REGISTER.csv` | 23 | Candidate business-level information concepts; **not DB tables** |
| `FIELD_SEMANTICS_DICTIONARY.csv` | 57 | Candidate data fields and source semantics; **not API/schema** |
| `CONCEPTUAL_RELATIONSHIPS.csv` | 13 | Association hypothesis and cardinality caveats |
| `INFORMATION_AUTHORITY_AND_USE.csv` | 11 | Candidate assertion owners and decision rights |
| `DATA_QUALITY_AND_PROVENANCE_CONTROLS.csv` | 16 | Prospective data controls; **none executed** |
| `SOURCE_TO_REPORT_INFORMATION_GATES.csv` | 9 | Evidence and authority needed before processing/reporting |
| `BA04_OPEN_ISSUES.csv` | 49 | **32 inherited open** from BA-03 + 17 new, no silent closure |
| `SOURCE_INDEX.csv` | 27 | Project artifacts and official scientific/data context |
| `BA_APPROVAL_PROGRESS.csv` | 5 | Gate statuses and progression freeze |

## Interpretive status and scope controls

- `Documented`: cited original source descriptions or previous stage decision. `Previously saved notebook output`: evidence not independently rerun. `Proposed`: analytical candidate. `Unknown/blocked/deferred`: missing scientific, rights, or user authority. `Approved`: only the narrow owner-approved step/condition, not external approval.
- M1 is provisional; O0 comparison mandatory; M2 blocked until technical and qualified microbiology review; Track B early warning deferred.
- This package does not authorize real patient data, dataset redistribution, clinical interpretation or implementation, and does not begin BA-05.
- Source refs used are indexed in `SOURCE_INDEX.csv`. Direct path references to previous files are sources **outside this ZIP**; they are not re-packaged or changed. A recipient needing source-original bytes must obtain the approved prior-phase packages separately.

## Delivery QA

`SHA256_MANIFEST.csv` lists all payload hashes excluding the manifest itself; `PACKAGE_QA.json` summarizes counts, archive check and doc links. Hash consistency demonstrates file integrity, **not** scientific correctness.
