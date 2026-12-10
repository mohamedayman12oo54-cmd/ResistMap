# BA-08 — Candidate quality requirements

> **Control notice — BA-08 v0.1 | 5 November 2026:** The Product Owner authorized **starting BA-08**, but has not approved this requirements package. Prior BA-01–BA-07 approvals were conditional documentary/desk analyses. Every listed BA-08 requirement is a **draft candidate**, even when it restates an approved scope boundary. No organism, antibiotic, AI model, source-join, real-world role, AST reinterpretation policy, database, API, UI or implementation scope is approved. **BA-09 has NOT started.**

Quality targets, study population, scientific reference and acceptable error rates remain TBD; they must be fixed before evaluation.

## Candidate register

| ID | Requirement (draft) | Need | Status |
| --- | --- | --- | --- |
| QR-01 | A future chosen approach shall be evaluated for whether it preserves measured AST separately from computational claims without unsupported assertions. | NEED-03;NEED-14 | DRAFT_QUALITY_TARGET_TBD |
| QR-02 | A chosen approach shall be evaluated for whether an independent reviewer can retrieve original source/version context for assertions under the study protocol. | NEED-01;NEED-08;NEED-17 | DRAFT_QUALITY_TARGET_TBD |
| QR-03 | A chosen approach shall be evaluated for misleading isolate/run/assembly joins, duplication or unsupported independence counts. | NEED-02;NEED-18 | DRAFT_QUALITY_TARGET_TBD |
| QR-04 | A chosen approach shall be evaluated for producing an unjustified definitive conclusion on missing, ambiguous or non-comparable cases. | NEED-05;NEED-14 | DRAFT_QUALITY_TARGET_TBD |
| QR-05 | A chosen approach shall be evaluated for whether study participants can access and share only evidence permitted for the precise purpose and recipient. | NEED-07;NEED-10 | DRAFT_QUALITY_TARGET_TBD |
| QR-06 | A chosen approach shall be evaluated for whether scientific review and signoff can be attributed to persons with verified authority. | NEED-06 | DRAFT_QUALITY_TARGET_TBD |
| QR-07 | A chosen approach shall be evaluated for active task time, elapsed review time and rework without exchanging scientific quality for speed. | NEED-11;NEED-15 | DRAFT_QUALITY_TARGET_TBD |
| QR-08 | A chosen approach shall be evaluated for all-in resources per completed reviewable case including qualified human review and maintenance. | NEED-15;NEED-12 | DRAFT_QUALITY_TARGET_TBD |
| QR-09 | A future report shall be tested for recipient comprehension of source claims, uncertainty and research-only limitations. | NEED-14;NEED-08 | DRAFT_QUALITY_TARGET_TBD |
| QR-10 | A chosen approach shall be evaluated for maintaining recoverable provenance when upstream research evidence is corrected. | NEED-13;NEED-17 | DRAFT_QUALITY_TARGET_TBD |
| QR-11 | Any selected workflow shall be evaluated with actual target researchers for task comprehension and accessibility needs rather than assuming the proposed interface design. | NEED-09;NEED-11 | DRAFT_QUALITY_TARGET_TBD |
| QR-12 | A chosen approach shall be evaluated for preserving source semantics across supported formats and versions, rather than implying identical or authoritative interpretations across providers. | NEED-03;NEED-13 | DRAFT_QUALITY_TARGET_TBD |

## Requirement-level details

### QR-01 — Scientific faithfulness

- **Draft statement:** A future chosen approach shall be evaluated for whether it preserves measured AST separately from computational claims without unsupported assertions.
- **Why / needs:** Distinguish phenotype, genotype and derived claims; Safe research-only communication (`NEED-03;NEED-14`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_QUALITY_TARGET_TBD`
- **Evidence source IDs:** `SRC01;SRC07;SRC09;SRC13;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-04;FUT-05`; **Rule candidates:** `EXT-01;CND-25`
- **Responsible validation:** Qualified microbiologist
- **Proposed verification:** MET-01;MET-02;MET-06 rubric
- **Dependencies:** Scoring rubric/acceptance threshold TBD
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### QR-02 — Provenance completeness

- **Draft statement:** A chosen approach shall be evaluated for whether an independent reviewer can retrieve original source/version context for assertions under the study protocol.
- **Why / needs:** Traceable multi-source case evidence; Reproducible research interpretation; Auditable evidence limitations and correction history (`NEED-01;NEED-08;NEED-17`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_QUALITY_TARGET_TBD`
- **Evidence source IDs:** `SRC01;SRC04;SRC07;SRC09;SRC13;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-07`; **Rule candidates:** `CND-03`
- **Responsible validation:** Independent researcher
- **Proposed verification:** MET-04;MET-05
- **Dependencies:** Reference evidence fields TBD
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### QR-03 — Identity integrity

- **Draft statement:** A chosen approach shall be evaluated for misleading isolate/run/assembly joins, duplication or unsupported independence counts.
- **Why / needs:** Reliable isolate-to-AST/genome identity; Usable study case pool with lawful data basis (`NEED-02;NEED-18`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_QUALITY_TARGET_TBD`
- **Evidence source IDs:** `SRC07;SRC08;SRC13;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-02`; **Rule candidates:** `CND-04;CND-24`
- **Responsible validation:** AI/Data engineer
- **Proposed verification:** MET-03 audited cohort
- **Dependencies:** Audit pending
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### QR-04 — Scientific uncertainty safety

- **Draft statement:** A chosen approach shall be evaluated for producing an unjustified definitive conclusion on missing, ambiguous or non-comparable cases.
- **Why / needs:** Explicit scientific uncertainty and non-comparability; Safe research-only communication (`NEED-05;NEED-14`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_QUALITY_TARGET_TBD`
- **Evidence source IDs:** `SRC01;SRC09;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-05`; **Rule candidates:** `CND-14;CND-32`
- **Responsible validation:** Microbiologist
- **Proposed verification:** MET-02;MET-06 negative study
- **Dependencies:** Rubric/threshold TBD
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### QR-05 — Authorization and rights control

- **Draft statement:** A chosen approach shall be evaluated for whether study participants can access and share only evidence permitted for the precise purpose and recipient.
- **Why / needs:** Permission-bounded access and use; Defensible research-case eligibility (`NEED-07;NEED-10`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_QUALITY_TARGET_TBD`
- **Evidence source IDs:** `SRC01;SRC07;SRC09;SRC11;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-01;FUT-08`; **Rule candidates:** `CND-17;POL-11`
- **Responsible validation:** Rights holder; legal/privacy
- **Proposed verification:** MET-08; access/export audit
- **Dependencies:** Legal and source-specific policy TBD
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### QR-06 — Independent review accountability

- **Draft statement:** A chosen approach shall be evaluated for whether scientific review and signoff can be attributed to persons with verified authority.
- **Why / needs:** Qualified review with attribution and unresolved disputes (`NEED-06`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_QUALITY_TARGET_TBD`
- **Evidence source IDs:** `SRC03;SRC09;SRC11;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-06`; **Rule candidates:** `POL-08;POL-14`
- **Responsible validation:** Research PI; institutional policy owner
- **Proposed verification:** MET-07 with real signoff policy
- **Dependencies:** Actual authority and delegation TBD
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### QR-07 — Review effort and latency

- **Draft statement:** A chosen approach shall be evaluated for active task time, elapsed review time and rework without exchanging scientific quality for speed.
- **Why / needs:** Efficient work without quality compromise; Viable organizational adoption and operations (`NEED-11;NEED-15`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_QUALITY_TARGET_TBD`
- **Evidence source IDs:** `SRC01;SRC05;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-09`; **Rule candidates:** `OWN-03`
- **Responsible validation:** Target researcher; study lead
- **Proposed verification:** MET-09;MET-10;MET-11
- **Dependencies:** Baseline and comparative sample TBD
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### QR-08 — Operating sustainability

- **Draft statement:** A chosen approach shall be evaluated for all-in resources per completed reviewable case including qualified human review and maintenance.
- **Why / needs:** Viable organizational adoption and operations; Evidence-based build versus no-build decision (`NEED-15;NEED-12`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_QUALITY_TARGET_TBD`
- **Evidence source IDs:** `SRC01;SRC04;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-09`; **Rule candidates:** `OWN-06`
- **Responsible validation:** Sponsor; engineering; PI
- **Proposed verification:** MET-12 accounting
- **Dependencies:** Actual costs not collected
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### QR-09 — Research report clarity

- **Draft statement:** A future report shall be tested for recipient comprehension of source claims, uncertainty and research-only limitations.
- **Why / needs:** Safe research-only communication; Reproducible research interpretation (`NEED-14;NEED-08`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_QUALITY_TARGET_TBD`
- **Evidence source IDs:** `SRC01;SRC09;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-08`; **Rule candidates:** `CND-18;CND-30`
- **Responsible validation:** Report readers; microbiologist
- **Proposed verification:** MET-13 comprehension scenarios
- **Dependencies:** Participants/rubric TBD
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### QR-10 — Correction auditability

- **Draft statement:** A chosen approach shall be evaluated for maintaining recoverable provenance when upstream research evidence is corrected.
- **Why / needs:** Unambiguous source corrections and version changes; Auditable evidence limitations and correction history (`NEED-13;NEED-17`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_QUALITY_TARGET_TBD`
- **Evidence source IDs:** `SRC07;SRC09;SRC11;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-10`; **Rule candidates:** `CND-20`
- **Responsible validation:** Data steward; independent reviewer
- **Proposed verification:** Before/after corrected-case replay
- **Dependencies:** Retention policy TBD
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### QR-11 — Usability and accessibility

- **Draft statement:** Any selected workflow shall be evaluated with actual target researchers for task comprehension and accessibility needs rather than assuming the proposed interface design.
- **Why / needs:** Evidence-review task clarity; Efficient work without quality compromise (`NEED-09;NEED-11`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_QUALITY_TARGET_TBD`
- **Evidence source IDs:** `SRC03;SRC04;SRC05;SRC06;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-09`; **Rule candidates:** `OWN-03`
- **Responsible validation:** Target users; UX/accessibility reviewer
- **Proposed verification:** Observed tasks; accessibility review
- **Dependencies:** Users not recruited; target TBD
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### QR-12 — Source interoperability without assumed accuracy

- **Draft statement:** A chosen approach shall be evaluated for preserving source semantics across supported formats and versions, rather than implying identical or authoritative interpretations across providers.
- **Why / needs:** Distinguish phenotype, genotype and derived claims; Unambiguous source corrections and version changes (`NEED-03;NEED-13`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_QUALITY_TARGET_TBD`
- **Evidence source IDs:** `SRC07;SRC09;SRC11;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-03;FUT-10`; **Rule candidates:** `EXT-07;CND-34`
- **Responsible validation:** Source steward; AI/Data
- **Proposed verification:** Source-format comparison and version change
- **Dependencies:** Source contracts unapproved
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`
