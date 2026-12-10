# ResistMap — BA-08: Requirements Definition & Modeling

> **Control notice — BA-08 v0.1 | 5 November 2026:** The Product Owner authorized **starting BA-08**, but has not approved this requirements package. Prior BA-01–BA-07 approvals were conditional documentary/desk analyses. Every listed BA-08 requirement is a **draft candidate**, even when it restates an approved scope boundary. No organism, antibiotic, AI model, source-join, real-world role, AST reinterpretation policy, database, API, UI or implementation scope is approved. **BA-09 has NOT started.**

## Executive finding

The requirements can be **specified as hypotheses and option-conditional candidate behaviors**, but are **not validated** for an institution, scientific interpretation policy, data rights or build. The prior 20 BA06 needs and 10 BA07 future-state conditions have been traced into a draft requirements register without forcing M1. O0 remains a potential winner; I1 remains narrow; M2 and Track B remain excluded.

## Decision now needed

Does the Owner approve this **requirements analysis package as a draft candidate baseline for later BA09 review**, while preserving the non-build option, the 101 inherited issues, and all scientific/legal/domain authority gates? This is not approval of implementation.

## Why no straight conversion from Needs to Features?

`NEED-01` traceable evidence could be satisfied by a competent notebook and SOP (O0), narrow integration (I1), or workbench (M1). A feature such as a report page is therefore not deducible from the need. Candidate M1 functions are explicitly labelled as conditional.

## Analysis inventory

- **8 business outcomes**; **11 stakeholder requirements**.
- **29 conditional functional/evaluation candidates**, not approved software requirements.
- **12 quality requirements** (thresholds TBD).
- **6 transition conditions** (change-option dependent).
- **9 proposed use-case narratives**; **32 proposed scenario-based acceptance checks**.
- **101 inherited issues preserved** + **18 BA08 new issues** = **119 issues** still unresolved or blocked/deferred.

## Stage inputs

- Approved Documentary Discovery Baseline `SRC01` plus BA01–BA06 historical conditional approvals.
- BA07 conditionally approved option analysis `SRC23` and the explicit new BA08 starting authorization `SRC32`.
- Faithful snapshots of BA06 and BA07 need/outcome/option/issue registers, as well as BA05 rules and BA04 field semantics, are supplied in `APPROVED_INPUT_SNAPSHOTS/`.
- Official taxonomy and traceability from IIBA `SRC30` and standard catalog context from ISO/IEC/IEEE 29148 `SRC31`.

## Scope control: never silently authorize

O0: existing tool + competent SOP/Notebook (may win); I1: limited integration process change candidate; M1: provisional workbench candidate only; M2: blocked; Track B: deferred. Requirement drafting does NOT authorize any of them. This stage does not choose a database, technical stack, model, bacterium, antibiotic, data-join policy, breakpoint policy, UI or access-control matrix.

## Distinctions material to science and safety

1. A lab phenotype, genomic determinant, prediction and reviewer interpretation are different evidence claims.
2. Genomic runs, assemblies, samples, isolates and AST rows need verified relationships; row count is not independent isolate count.
3. MIC inequalities, units and original source standard/edition cannot silently be rewritten.
4. An unknown/comparison failure must not be turned into a confident susceptibility statement.
5. A research reviewer does not automatically control the lab record, publication rights or institutional signoff.
6. Permissions to view do not establish permission to export or redistribute.

## Completion type

This is **modeling complete enough for Owner review**, not requirements verification (BA09), scientific validation, pilot execution, clinical authorization or final system handoff.
