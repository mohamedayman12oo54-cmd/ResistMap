# BA-08 — Stakeholder requirements

> **Control notice — BA-08 v0.1 | 5 November 2026:** The Product Owner authorized **starting BA-08**, but has not approved this requirements package. Prior BA-01–BA-07 approvals were conditional documentary/desk analyses. Every listed BA-08 requirement is a **draft candidate**, even when it restates an approved scope boundary. No organism, antibiotic, AI model, source-join, real-world role, AST reinterpretation policy, database, API, UI or implementation scope is approved. **BA-09 has NOT started.**

Role names are candidates, not proof of institutional authority; validate against real participants.

## Candidate register

| ID | Requirement (draft) | Need | Status |
| --- | --- | --- | --- |
| SR-01 | Researcher needs to identify the original provenance, modality and limitations of laboratory versus genomic evidence for a permitted case. | NEED-01;NEED-03 | DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED |
| SR-02 | Bioinformatician needs to inspect isolate/BioSample/run/assembly/AST relationship claims and identify ambiguous cross-source matches. | NEED-02;NEED-18 | DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED |
| SR-03 | Original laboratory or scientific reviewer needs to see original AST/MIC observation, qualifier, unit, method and standard/version when known without silent reinterpretation. | NEED-03;NEED-04 | DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED |
| SR-04 | Qualified reviewer needs to record unresolved or scientifically non-comparable evidence rather than an unsupported resistance interpretation. | NEED-05;NEED-14 | DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED |
| SR-05 | Reviewer and PI need to know what review, approval, dispute and correction powers they actually hold for an institution or research project. | NEED-06;NEED-16 | DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED |
| SR-06 | Data steward needs evidence of the intended operation, recipients and permissions before approving any case access or external sharing. | NEED-07;NEED-10;NEED-18 | DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED |
| SR-07 | Independent research reviewer needs enough source/version and decision context to reconstruct what was claimed and why. | NEED-08;NEED-13;NEED-17 | DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED |
| SR-08 | Research team and sponsor need measurable effort, scientific review burden and support cost for O0, I1 and M1 alternatives. | NEED-09;NEED-11;NEED-15 | DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED |
| SR-09 | Report recipient needs to distinguish measured AST, genomic evidence, human interpretation and any future prediction, without inferring treatment guidance. | NEED-03;NEED-14 | DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED |
| SR-10 | Original source steward needs correction requests to be distinguished from a scientific reviewer’s proposed reinterpretation. | NEED-13;NEED-17 | DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED |
| SR-11 | Product Owner needs transparent evidence of whether O0 or small I1 already satisfies the real research task before approving any M1 build. | NEED-12;NEED-15 | DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED |

## Requirement-level details

### SR-01 — Researcher evidence context

- **Draft statement:** Researcher needs to identify the original provenance, modality and limitations of laboratory versus genomic evidence for a permitted case.
- **Why / needs:** Traceable multi-source case evidence; Distinguish phenotype, genotype and derived claims (`NEED-01;NEED-03`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED`
- **Evidence source IDs:** `SRC01;SRC04;SRC07;SRC09;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-04;FUT-07`; **Rule candidates:** `EXT-01;EXT-06`
- **Responsible validation:** AMR researcher; qualified reviewer
- **Proposed verification:** Real-case interview and evidence task
- **Dependencies:** 
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### SR-02 — Bioinformatician linkage clarity

- **Draft statement:** Bioinformatician needs to inspect isolate/BioSample/run/assembly/AST relationship claims and identify ambiguous cross-source matches.
- **Why / needs:** Reliable isolate-to-AST/genome identity; Usable study case pool with lawful data basis (`NEED-02;NEED-18`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED`
- **Evidence source IDs:** `SRC07;SRC08;SRC13;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-02`; **Rule candidates:** `CND-04;CND-05;POL-03`
- **Responsible validation:** AI/Data engineer; source steward
- **Proposed verification:** Identifier audit with actual data
- **Dependencies:** 
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### SR-03 — Laboratory method fidelity

- **Draft statement:** Original laboratory or scientific reviewer needs to see original AST/MIC observation, qualifier, unit, method and standard/version when known without silent reinterpretation.
- **Why / needs:** Distinguish phenotype, genotype and derived claims; Preserve original AST/MIC context (`NEED-03;NEED-04`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED`
- **Evidence source IDs:** `SRC07;SRC09;SRC14;SRC15;SRC16;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-03`; **Rule candidates:** `EXT-02;EXT-03;CND-08;POL-05`
- **Responsible validation:** Laboratory AST scientist; qualified microbiologist
- **Proposed verification:** Representative AST case review
- **Dependencies:** 
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### SR-04 — Scientist non-conclusion

- **Draft statement:** Qualified reviewer needs to record unresolved or scientifically non-comparable evidence rather than an unsupported resistance interpretation.
- **Why / needs:** Explicit scientific uncertainty and non-comparability; Safe research-only communication (`NEED-05;NEED-14`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED`
- **Evidence source IDs:** `SRC01;SRC09;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-05`; **Rule candidates:** `CND-14;CND-12;POL-07`
- **Responsible validation:** Qualified microbiologist
- **Proposed verification:** Blind review of negative cases
- **Dependencies:** 
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### SR-05 — Review authority clarity

- **Draft statement:** Reviewer and PI need to know what review, approval, dispute and correction powers they actually hold for an institution or research project.
- **Why / needs:** Qualified review with attribution and unresolved disputes; Coverage of exceptions and cross-role handoffs (`NEED-06;NEED-16`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED`
- **Evidence source IDs:** `SRC03;SRC06;SRC09;SRC11;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-06`; **Rule candidates:** `CND-15;POL-08;POL-09`
- **Responsible validation:** PI; institutional scientific policy owner
- **Proposed verification:** Authority interview and policy document
- **Dependencies:** 
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### SR-06 — Rights holder control

- **Draft statement:** Data steward needs evidence of the intended operation, recipients and permissions before approving any case access or external sharing.
- **Why / needs:** Permission-bounded access and use; Defensible research-case eligibility; Usable study case pool with lawful data basis (`NEED-07;NEED-10;NEED-18`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED`
- **Evidence source IDs:** `SRC01;SRC07;SRC08;SRC09;SRC11;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-01;FUT-08`; **Rule candidates:** `CND-17;POL-11;POL-12`
- **Responsible validation:** Rights holder; privacy/legal
- **Proposed verification:** Data rights agreement review
- **Dependencies:** 
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### SR-07 — Independent reproducibility

- **Draft statement:** Independent research reviewer needs enough source/version and decision context to reconstruct what was claimed and why.
- **Why / needs:** Reproducible research interpretation; Unambiguous source corrections and version changes; Auditable evidence limitations and correction history (`NEED-08;NEED-13;NEED-17`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED`
- **Evidence source IDs:** `SRC01;SRC07;SRC09;SRC11;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-07;FUT-10`; **Rule candidates:** `CND-03;CND-20`
- **Responsible validation:** Independent reviewer; PI
- **Proposed verification:** Reconstruct same case from report
- **Dependencies:** 
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### SR-08 — Workload transparency

- **Draft statement:** Research team and sponsor need measurable effort, scientific review burden and support cost for O0, I1 and M1 alternatives.
- **Why / needs:** Evidence-review task clarity; Efficient work without quality compromise; Viable organizational adoption and operations (`NEED-09;NEED-11;NEED-15`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED`
- **Evidence source IDs:** `SRC01;SRC03;SRC04;SRC05;SRC06;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-09`; **Rule candidates:** `OWN-03`
- **Responsible validation:** Target users; budget owner; engineering
- **Proposed verification:** Work sampling and cost study
- **Dependencies:** 
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### SR-09 — Research communication comprehension

- **Draft statement:** Report recipient needs to distinguish measured AST, genomic evidence, human interpretation and any future prediction, without inferring treatment guidance.
- **Why / needs:** Distinguish phenotype, genotype and derived claims; Safe research-only communication (`NEED-03;NEED-14`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED`
- **Evidence source IDs:** `SRC01;SRC07;SRC09;SRC13;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-04;FUT-08`; **Rule candidates:** `CND-18;CND-30`
- **Responsible validation:** Research reader; qualified reviewer
- **Proposed verification:** Report comprehension study
- **Dependencies:** 
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### SR-10 — Source correction channel

- **Draft statement:** Original source steward needs correction requests to be distinguished from a scientific reviewer’s proposed reinterpretation.
- **Why / needs:** Unambiguous source corrections and version changes; Auditable evidence limitations and correction history (`NEED-13;NEED-17`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED`
- **Evidence source IDs:** `SRC07;SRC09;SRC11;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-10`; **Rule candidates:** `CND-19;POL-10`
- **Responsible validation:** Laboratory source owner; data steward
- **Proposed verification:** Walkthrough source correction policy
- **Dependencies:** 
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### SR-11 — Meaningful comparison decision

- **Draft statement:** Product Owner needs transparent evidence of whether O0 or small I1 already satisfies the real research task before approving any M1 build.
- **Why / needs:** Evidence-based build versus no-build decision; Viable organizational adoption and operations (`NEED-12;NEED-15`)
- **Scope:** `OPTION_NEUTRAL`; **Status:** `DRAFT_STAKEHOLDER_REQUIREMENT_UNCONFIRMED`
- **Evidence source IDs:** `SRC01;SRC04;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-09`; **Rule candidates:** `OWN-03;OWN-06`
- **Responsible validation:** Product Owner; qualified independent reviewers
- **Proposed verification:** Review study protocol/results
- **Dependencies:** No implemented comparisons
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`
