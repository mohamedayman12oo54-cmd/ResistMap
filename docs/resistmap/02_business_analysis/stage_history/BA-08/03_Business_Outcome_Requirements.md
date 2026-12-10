# BA-08 — Business outcome requirements

> **Control notice — BA-08 v0.1 | 5 November 2026:** The Product Owner authorized **starting BA-08**, but has not approved this requirements package. Prior BA-01–BA-07 approvals were conditional documentary/desk analyses. Every listed BA-08 requirement is a **draft candidate**, even when it restates an approved scope boundary. No organism, antibiotic, AI model, source-join, real-world role, AST reinterpretation policy, database, API, UI or implementation scope is approved. **BA-09 has NOT started.**

These are intended business outcomes, NOT system functions. Review authority and actual user value remain unvalidated.

## Candidate register

| ID | Requirement (draft) | Need | Status |
| --- | --- | --- | --- |
| BR-01 | The initiative shall pursue research-support outcomes without presenting the work as clinical diagnosis, treatment guidance, or replacement of laboratory AST. | NEED-14 | DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED |
| BR-02 | The intended research outcome is that qualified reviewers can reconstruct the origin and limitations of scientific assertions relevant to a case. | NEED-01;NEED-08;NEED-17 | DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED |
| BR-03 | The intended research outcome is that insufficient, conflicting or non-comparable evidence can be represented without a misleading definitive resistance conclusion. | NEED-05;NEED-14 | DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED |
| BR-04 | The initiative shall pursue review of cases where relevant scientific identity, permitted use and minimum evidence suitability have been evaluated. | NEED-02;NEED-07;NEED-10;NEED-18 | DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED |
| BR-05 | The initiative shall seek attributable and reviewable scientific interpretation without asserting authority to amend original laboratory results. | NEED-06;NEED-16 | DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED |
| BR-06 | The initiative shall select O0, I1, M1 or no-build on comparative scientific safety, user value, cost and feasibility evidence, rather than assuming software construction is necessary. | NEED-11;NEED-12;NEED-15 | DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED |
| BR-07 | The intended research outcome is that evidence and scientific conclusions are only shared within source-specific, legal and institutional permissions. | NEED-07;NEED-14 | DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED |
| BR-08 | The intended research outcome is that sources and interpretations can be corrected, superseded and revisited while retaining appropriate provenance. | NEED-13;NEED-17 | DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED |

## Requirement-level details

### BR-01 — Research-only, bounded intended use

- **Draft statement:** The initiative shall pursue research-support outcomes without presenting the work as clinical diagnosis, treatment guidance, or replacement of laboratory AST.
- **Why / needs:** Safe research-only communication (`NEED-14`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED`
- **Evidence source IDs:** `SRC01;SRC09;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-08`; **Rule candidates:** `OWN-01;OWN-06`
- **Responsible validation:** Product Owner; qualified domain and legal reviewers
- **Proposed verification:** Claims/use-case review with actual intended readers
- **Dependencies:** Need applied-use and regulatory interpretation
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### BR-02 — Reconstructable evidence

- **Draft statement:** The intended research outcome is that qualified reviewers can reconstruct the origin and limitations of scientific assertions relevant to a case.
- **Why / needs:** Traceable multi-source case evidence; Reproducible research interpretation; Auditable evidence limitations and correction history (`NEED-01;NEED-08;NEED-17`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED`
- **Evidence source IDs:** `SRC01;SRC04;SRC07;SRC09;SRC13;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-04;FUT-07`; **Rule candidates:** `EXT-01;CND-03;CND-18`
- **Responsible validation:** Research user; independent scientific reviewer
- **Proposed verification:** Matched-case provenance reconstruction vs O0
- **Dependencies:** Real research case and reviewer needed
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### BR-03 — No forced conclusion

- **Draft statement:** The intended research outcome is that insufficient, conflicting or non-comparable evidence can be represented without a misleading definitive resistance conclusion.
- **Why / needs:** Explicit scientific uncertainty and non-comparability; Safe research-only communication (`NEED-05;NEED-14`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED`
- **Evidence source IDs:** `SRC01;SRC09;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-05`; **Rule candidates:** `CND-11;CND-14`
- **Responsible validation:** Qualified microbiologist
- **Proposed verification:** Expert-scored negative and discordant cases
- **Dependencies:** Scientific rubric not approved
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### BR-04 — Defensible case eligibility

- **Draft statement:** The initiative shall pursue review of cases where relevant scientific identity, permitted use and minimum evidence suitability have been evaluated.
- **Why / needs:** Reliable isolate-to-AST/genome identity; Permission-bounded access and use; Defensible research-case eligibility; Usable study case pool with lawful data basis (`NEED-02;NEED-07;NEED-10;NEED-18`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED`
- **Evidence source IDs:** `SRC01;SRC07;SRC08;SRC09;SRC11;SRC13;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-01;FUT-02`; **Rule candidates:** `CND-04;CND-23;POL-02`
- **Responsible validation:** Data owner; AI/Data; qualified domain reviewer
- **Proposed verification:** Data identity and permissions audit
- **Dependencies:** Exact identity / eligibility policies TBD
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### BR-05 — Accountable expert research review

- **Draft statement:** The initiative shall seek attributable and reviewable scientific interpretation without asserting authority to amend original laboratory results.
- **Why / needs:** Qualified review with attribution and unresolved disputes; Coverage of exceptions and cross-role handoffs (`NEED-06;NEED-16`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED`
- **Evidence source IDs:** `SRC03;SRC06;SRC09;SRC11;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-06`; **Rule candidates:** `CND-15;CND-19;POL-08`
- **Responsible validation:** PI; qualified microbiologist; laboratory authority
- **Proposed verification:** Actual responsibility and signoff verification
- **Dependencies:** Institutional permissions unconfirmed
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### BR-06 — Evidence-based option selection

- **Draft statement:** The initiative shall select O0, I1, M1 or no-build on comparative scientific safety, user value, cost and feasibility evidence, rather than assuming software construction is necessary.
- **Why / needs:** Efficient work without quality compromise; Evidence-based build versus no-build decision; Viable organizational adoption and operations (`NEED-11;NEED-12;NEED-15`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED`
- **Evidence source IDs:** `SRC01;SRC04;SRC05;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-09`; **Rule candidates:** `OWN-03;OWN-06`
- **Responsible validation:** Product Owner and domain/user reviewers
- **Proposed verification:** Prespecified matched-case option study
- **Dependencies:** O0 vs M1 studies not run
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### BR-07 — Responsible sharing

- **Draft statement:** The intended research outcome is that evidence and scientific conclusions are only shared within source-specific, legal and institutional permissions.
- **Why / needs:** Permission-bounded access and use; Safe research-only communication (`NEED-07;NEED-14`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED`
- **Evidence source IDs:** `SRC01;SRC07;SRC09;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-01;FUT-08`; **Rule candidates:** `CND-17;POL-11;POL-14`
- **Responsible validation:** Rights holder; data steward; legal/privacy
- **Proposed verification:** Rights/recipient/use-case determination
- **Dependencies:** Rights have not been cleared
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### BR-08 — Correctable scientific lineage

- **Draft statement:** The intended research outcome is that sources and interpretations can be corrected, superseded and revisited while retaining appropriate provenance.
- **Why / needs:** Unambiguous source corrections and version changes; Auditable evidence limitations and correction history (`NEED-13;NEED-17`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED`
- **Evidence source IDs:** `SRC07;SRC09;SRC11;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-10`; **Rule candidates:** `CND-19;CND-20`
- **Responsible validation:** Source owner; scientific reviewer
- **Proposed verification:** Source correction walkthrough
- **Dependencies:** Correction authority and retention TBD
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`
