# BA-08 — Evidence and traceability map

> **Control notice — BA-08 v0.1 | 5 November 2026:** The Product Owner authorized **starting BA-08**, but has not approved this requirements package. Prior BA-01–BA-07 approvals were conditional documentary/desk analyses. Every listed BA-08 requirement is a **draft candidate**, even when it restates an approved scope boundary. No organism, antibiotic, AI model, source-join, real-world role, AST reinterpretation policy, database, API, UI or implementation scope is approved. **BA-09 has NOT started.**

## Traceability logic

`Source → BA06 Gap / Need → BA07 FUT outcome → BA08 draft business/stakeholder/solution/quality/transition requirement → Candidate scenario → future BA09 validation evidence`. These are **many-to-many** links, not a claim that one requirement has one causal source.

- Full machine-readable relationships in `REQUIREMENTS_TRACEABILITY.csv`.
- Original BA06 evidence and need states retained within `APPROVED_INPUT_SNAPSHOTS/`.
- Original BA05 rules (`EXT`, `OWN`, `CND`, `POL`) copied byte-for-byte and never upgraded to implemented policies.
- Evidence from BA07 is an approved desk analysis, not a completed user comparison.

## Traceability coverage

| Group | Count |
| --- | --- |
| BUSINESS | 8 |
| STAKEHOLDER | 11 |
| FUNCTIONAL | 29 |
| QUALITY | 12 |
| TRANSITION | 6 |

**Needs 19 and 20** remain referenced by scope-exclusion logic only; the absence of an active prediction or surveillance software requirement is intentional, not an orphan data-quality error. The remaining NEED-01..18 are all linked to one or more draft requirements.

## Detect change propagation

A source correction can change the meaning of `FR-07`, `FR-09`, `FR-21`, `QR-10`, acceptance cases and report review. An identity-policy decision can affect `FR-05`, `FR-06`, `FR-26`, `QR-03`, and future scientific conclusions. A genuine O0 win can withdraw all M1 candidate functional requirements without invalidating documented user outcomes.

## Source of authority

A webpage can document external tool behavior or scientific terminology, but cannot grant ResistMap clinical, institutional or data rights. User approval of BA08's planning artifacts does not grant authority for an institution or scientific result. `SOURCE_INDEX.csv` preserves where each claim came from, while historical copies remain immutable.
