# ResistMap Backend Architecture — decision register
Updated: 2026-12-06. Architecture decisions are distinct from scientific, institutional and implementation release authority.

| ID | Decision | Status | Owner / conditions |
|---|---|---|---|
| BE-DEC-001 | C — M1 evidence-first engineering demonstrator + bounded exploratory phenotypic ML | Accepted with conditions | Product Owner explicitly selected C; synthetic fixtures default; real data and inference gates remain closed until separately cleared; no M2/Track B; no implementation GO. |
| BE-DEC-002 | B — modular monolith with lightweight layering, Python/FastAPI, PostgreSQL, isolated optional ML runtime | Accepted with conditions (2026-12-06) | Product Owner selected B; exact dependency versions, host, browser contract, data rights and ML verification remain gated. See BE-02. |
| BE-DEC-003 | A — normalized evidence-first relational model, immutable source occurrences, explicit linkage and separate review/rights/prediction | Accepted with conditions (2026-12-06) | Product Owner selected A; 24 core tables + 1 genomic contract-only table + 2 conditional ML tables; see BE-03 and schema dictionary. No biological key or scientific authority inferred. |
| BE-DEC-004 | A — nine module boundaries, versioned REST contract, offline import and gated ML runner | Accepted with conditions (2026-12-06) | Product Owner selected A; producer contract remains subject to consumer reconciliation, security decisions, runtime and external authority gates. See BE-04. |
| BE-DEC-005 | A — local-first defense-in-depth, bounded reliability and verification-first operations | Accepted with conditions (2026-12-06) | Product Owner explicitly selected A; operational controls accepted as design; defaults unmeasured; delta reviewed in BE-06; no actual runtime, restore, security or integration verification. |
| BE-DEC-006 | Documentary baseline packaging and reconciliation | Recorded — engineering handoff; no independent implementation approval | Requested by Product Owner in BE-06 instruction; reconciliation and limitations in BE-06. No change to institutional option, gates or implementation authority. |

No upstream institutional decision or BA/SD gate is superseded. No implementation started.
