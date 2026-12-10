# BA-08 — Candidate functional and evaluation requirements

> **Control notice — BA-08 v0.1 | 5 November 2026:** The Product Owner authorized **starting BA-08**, but has not approved this requirements package. Prior BA-01–BA-07 approvals were conditional documentary/desk analyses. Every listed BA-08 requirement is a **draft candidate**, even when it restates an approved scope boundary. No organism, antibiotic, AI model, source-join, real-world role, AST reinterpretation policy, database, API, UI or implementation scope is approved. **BA-09 has NOT started.**

FR-01 through FR-24 and FR-29 describe M1 only if selected; FR-25 through FR-28 describe possible evaluation processes, not a product feature commitment.

## Candidate register

| ID | Requirement (draft) | Need | Status |
| --- | --- | --- | --- |
| FR-01 | If M1 is selected, the candidate solution shall capture a declared research question, intended purpose and source references for each proposed case. | NEED-09;NEED-10 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-02 | If M1 is selected, the candidate solution shall represent the known case-eligibility determination separately from scientific conclusions and show missing authorization evidence. | NEED-07;NEED-10 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-03 | If M1 is selected, the candidate solution shall associate each imported evidence item with source identity, version and available provenance. | NEED-01;NEED-17 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-04 | If M1 is selected, the candidate solution shall distinguish submitted phenotypic AST, genomic detection, human review and any future prediction as separate evidence categories. | NEED-03 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-05 | If M1 is selected, the candidate solution shall present the available isolate, BioSample, sequence-run and assembly identifiers without asserting unverified one-to-one correspondence. | NEED-02;NEED-18 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-06 | If M1 is selected, the candidate solution shall make disputed or unavailable cross-source identity evidence visible rather than silently inferring a match. | NEED-02;NEED-05 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-07 | If M1 is selected, the candidate solution shall retain and distinguish the original imported AST value and submitter category from research interpretations or corrections. | NEED-04;NEED-13 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-08 | If M1 is selected, the candidate solution shall retain an available MIC inequality qualifier, numeric reported value and unit without silently replacing a censored value by equality. | NEED-04 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-09 | If M1 is selected, the candidate solution shall identify the available AST method, standard and edition, while making absent or unknown context explicit. | NEED-04 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-10 | If M1 is selected, the candidate solution shall not silently replace an original AST category with a retrospectively inferred category based on an unverified standard or version. | NEED-04;NEED-14 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-11 | If M1 is selected, the candidate solution shall show available genomic determinant findings separately from phenotypic AST measurements, with available tool and reference information. | NEED-03;NEED-01 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-12 | If M1 is selected, the candidate solution shall expose unavailable AST or genome evidence rather than treating the missing observation as a negative finding. | NEED-05;NEED-14 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-13 | If M1 is selected, the candidate solution shall provide a place for a qualified reviewer to document whether available evidence is comparable, not comparable or not yet determined under a separately approved rubric. | NEED-05;NEED-06 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-14 | If M1 is selected, the candidate solution shall support documenting observed differences between genomic findings and AST without automatically attributing their cause or modifying the laboratory result. | NEED-05;NEED-03 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-15 | If M1 is selected, the candidate solution shall retain a reviewer-authored research interpretation with evidence references, scope, uncertainty and attribution. | NEED-06;NEED-08 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-16 | If M1 is selected, the candidate solution shall preserve conflicting reviewer interpretations as unresolved until an authorized resolution is documented; it shall not choose a winner automatically. | NEED-06;NEED-16 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-17 | If M1 is selected, the candidate solution shall distinguish researcher contribution, scientific review and authorized final signoff without assigning real-world powers by job title alone. | NEED-06;NEED-16 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-18 | If M1 is selected, the candidate solution shall provide a research case summary that identifies reviewed evidence, decision limitations and originating sources needed for independent reinspection. | NEED-08;NEED-17 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-19 | If M1 is selected, the candidate solution shall distinguish internal viewing from external data/report sharing and shall not treat viewing permission as export permission. | NEED-07;NEED-14 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-20 | If M1 is selected, the candidate solution shall identify scientific scope and limitations in research report outputs without presenting them as certified clinical reports. | NEED-14;NEED-03 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-21 | If M1 is selected, the candidate solution shall distinguish a source record correction from a reviewer annotation and preserve references needed to examine superseded evidence. | NEED-13;NEED-17 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-22 | If M1 is selected, the candidate solution shall expose available tool/reference release identifiers used to produce any displayed genomic findings. | NEED-13;NEED-17 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-23 | If M1 is selected, the candidate solution shall explicitly identify unknown critical evidence attributes rather than silently substituting defaults. | NEED-05;NEED-17 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-24 | If M1 is selected, the candidate solution shall distinguish recorded source date types (e.g. collection versus submission when available) rather than treating them as the same event date. | NEED-13;NEED-17 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-25 | If a future comparative study is authorized, its evaluation record shall distinguish the tested option and permitted case, the reviewer, reference rubric, time, limitations and outcome. | NEED-11;NEED-12 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-26 | If a future validation study is authorized, its case log shall capture the rationale for included, excluded and unresolved cases without implying all available records are independent eligible isolates. | NEED-02;NEED-18 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-27 | If an option-comparison study is authorized, its methodology shall compare O0, I1 where applicable, and M1 under common case eligibility and scientific adjudication conditions. | NEED-11;NEED-12 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-28 | If comparative evidence favors O0 or a narrow I1, the decision record shall allow an authorized no-build or limited-improvement outcome without assuming M1 is required. | NEED-12 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |
| FR-29 | If M1 is selected, the candidate research workflow shall distinguish an unreviewed draft from an independently reviewed or disputed interpretation without equating those states to laboratory-result validity. | NEED-06;NEED-16 | CANDIDATE_CONDITIONAL_NOT_AUTHORIZED |

## Requirement-level details

### FR-01 — Define bounded research case

- **Draft statement:** If M1 is selected, the candidate solution shall capture a declared research question, intended purpose and source references for each proposed case.
- **Why / needs:** Evidence-review task clarity; Defensible research-case eligibility (`NEED-09;NEED-10`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC03;SRC04;SRC06;SRC11;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-01`; **Rule candidates:** `CND-23`
- **Responsible validation:** Researcher; PI
- **Proposed verification:** UC-01 walkthrough
- **Dependencies:** Purpose/eligibility rubric not approved
- **Acceptance scenarios:** `AC-01;AC-21`

### FR-02 — Expose case eligibility decision

- **Draft statement:** If M1 is selected, the candidate solution shall represent the known case-eligibility determination separately from scientific conclusions and show missing authorization evidence.
- **Why / needs:** Permission-bounded access and use; Defensible research-case eligibility (`NEED-07;NEED-10`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC01;SRC07;SRC09;SRC11;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-01`; **Rule candidates:** `POL-01;POL-02;CND-23`
- **Responsible validation:** Rights holder; research PI
- **Proposed verification:** Rights denied/unknown examples
- **Dependencies:** No source-specific clearance
- **Acceptance scenarios:** `AC-01;AC-02`

### FR-03 — Retain data provenance references

- **Draft statement:** If M1 is selected, the candidate solution shall associate each imported evidence item with source identity, version and available provenance.
- **Why / needs:** Traceable multi-source case evidence; Auditable evidence limitations and correction history (`NEED-01;NEED-17`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC01;SRC04;SRC07;SRC09;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-04;FUT-07`; **Rule candidates:** `CND-03;CND-34`
- **Responsible validation:** Bioinformatics analyst; researcher
- **Proposed verification:** Inspect lineage of representative record
- **Dependencies:** Source formats TBD
- **Acceptance scenarios:** `AC-20;AC-21`

### FR-04 — Differentiate evidence modality

- **Draft statement:** If M1 is selected, the candidate solution shall distinguish submitted phenotypic AST, genomic detection, human review and any future prediction as separate evidence categories.
- **Why / needs:** Distinguish phenotype, genotype and derived claims (`NEED-03`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC07;SRC09;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-04`; **Rule candidates:** `EXT-01;CND-25`
- **Responsible validation:** Microbiologist; researcher
- **Proposed verification:** Mixed evidence case inspection
- **Dependencies:** Source mapping not audited
- **Acceptance scenarios:** `AC-21;AC-32`

### FR-05 — Display candidate isolate crosswalk

- **Draft statement:** If M1 is selected, the candidate solution shall present the available isolate, BioSample, sequence-run and assembly identifiers without asserting unverified one-to-one correspondence.
- **Why / needs:** Reliable isolate-to-AST/genome identity; Usable study case pool with lawful data basis (`NEED-02;NEED-18`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC07;SRC08;SRC13;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-02`; **Rule candidates:** `CND-04;CND-05;POL-03`
- **Responsible validation:** AI/Data engineer; data steward
- **Proposed verification:** Multiple-runs scenario
- **Dependencies:** Identity policy/joins not approved
- **Acceptance scenarios:** `AC-03;AC-12`

### FR-06 — Represent linkage uncertainty

- **Draft statement:** If M1 is selected, the candidate solution shall make disputed or unavailable cross-source identity evidence visible rather than silently inferring a match.
- **Why / needs:** Reliable isolate-to-AST/genome identity; Explicit scientific uncertainty and non-comparability (`NEED-02;NEED-05`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC07;SRC08;SRC09;SRC13;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-02;FUT-05`; **Rule candidates:** `CND-05;CND-32`
- **Responsible validation:** AI/Data engineer; microbiologist
- **Proposed verification:** Ambiguous IDs scenario
- **Dependencies:** Confidence / resolution policy TBD
- **Acceptance scenarios:** `AC-03;AC-12`

### FR-07 — Preserve AST observations

- **Draft statement:** If M1 is selected, the candidate solution shall retain and distinguish the original imported AST value and submitter category from research interpretations or corrections.
- **Why / needs:** Preserve original AST/MIC context; Unambiguous source corrections and version changes (`NEED-04;NEED-13`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC07;SRC09;SRC11;SRC15;SRC16;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-03;FUT-10`; **Rule candidates:** `CND-01;CND-02;EXT-01`
- **Responsible validation:** Laboratory scientist; data steward
- **Proposed verification:** Original value before/after review
- **Dependencies:** Record rights/source version TBD
- **Acceptance scenarios:** `AC-06;AC-07;AC-17;AC-21`

### FR-08 — Preserve MIC precision

- **Draft statement:** If M1 is selected, the candidate solution shall retain an available MIC inequality qualifier, numeric reported value and unit without silently replacing a censored value by equality.
- **Why / needs:** Preserve original AST/MIC context (`NEED-04`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC07;SRC09;SRC15;SRC16;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-03`; **Rule candidates:** `CND-08`
- **Responsible validation:** AST specialist; microbiologist
- **Proposed verification:** MIC > and < example
- **Dependencies:** MIC source field mapping not validated
- **Acceptance scenarios:** `AC-06;AC-07`

### FR-09 — Represent test context

- **Draft statement:** If M1 is selected, the candidate solution shall identify the available AST method, standard and edition, while making absent or unknown context explicit.
- **Why / needs:** Preserve original AST/MIC context (`NEED-04`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC07;SRC09;SRC15;SRC16;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-03`; **Rule candidates:** `EXT-04;EXT-07;POL-05`
- **Responsible validation:** AST specialist
- **Proposed verification:** Missing standard/edition example
- **Dependencies:** Policy & standard mapping TBD
- **Acceptance scenarios:** `AC-08;AC-09;AC-13`

### FR-10 — Avoid unapproved reinterpretation

- **Draft statement:** If M1 is selected, the candidate solution shall not silently replace an original AST category with a retrospectively inferred category based on an unverified standard or version.
- **Why / needs:** Preserve original AST/MIC context; Safe research-only communication (`NEED-04;NEED-14`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC01;SRC07;SRC09;SRC13;SRC15;SRC16;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-03;FUT-05`; **Rule candidates:** `CND-09;POL-06`
- **Responsible validation:** Microbiologist; source owner
- **Proposed verification:** Historical SIR scenario
- **Dependencies:** Historical reinterpretation policy TBD
- **Acceptance scenarios:** `AC-08;AC-09`

### FR-11 — Present genomic findings separately

- **Draft statement:** If M1 is selected, the candidate solution shall show available genomic determinant findings separately from phenotypic AST measurements, with available tool and reference information.
- **Why / needs:** Distinguish phenotype, genotype and derived claims; Traceable multi-source case evidence (`NEED-03;NEED-01`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC01;SRC04;SRC07;SRC09;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-04`; **Rule candidates:** `EXT-06;CND-25;CND-34`
- **Responsible validation:** Bioinformatician; microbiologist
- **Proposed verification:** Genotype/AST discordant example
- **Dependencies:** Genomic tools & versions not selected
- **Acceptance scenarios:** `AC-10;AC-11;AC-21;AC-32`

### FR-12 — Declare missing evidence

- **Draft statement:** If M1 is selected, the candidate solution shall expose unavailable AST or genome evidence rather than treating the missing observation as a negative finding.
- **Why / needs:** Explicit scientific uncertainty and non-comparability; Safe research-only communication (`NEED-05;NEED-14`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC01;SRC09;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-05`; **Rule candidates:** `CND-06;CND-07;CND-13`
- **Responsible validation:** Scientific reviewer
- **Proposed verification:** Missing AST or genome cases
- **Dependencies:** Evidence completeness criteria TBD
- **Acceptance scenarios:** `AC-04;AC-05;AC-22`

### FR-13 — Present comparability review

- **Draft statement:** If M1 is selected, the candidate solution shall provide a place for a qualified reviewer to document whether available evidence is comparable, not comparable or not yet determined under a separately approved rubric.
- **Why / needs:** Explicit scientific uncertainty and non-comparability; Qualified review with attribution and unresolved disputes (`NEED-05;NEED-06`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC03;SRC09;SRC11;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-05;FUT-06`; **Rule candidates:** `CND-11;POL-07`
- **Responsible validation:** Qualified microbiologist
- **Proposed verification:** Expert-reviewed comparability scenario
- **Dependencies:** Rubric and authority TBD
- **Acceptance scenarios:** `AC-04;AC-14`

### FR-14 — Capture discordance without diagnosis

- **Draft statement:** If M1 is selected, the candidate solution shall support documenting observed differences between genomic findings and AST without automatically attributing their cause or modifying the laboratory result.
- **Why / needs:** Explicit scientific uncertainty and non-comparability; Distinguish phenotype, genotype and derived claims (`NEED-05;NEED-03`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC07;SRC09;SRC13;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-05`; **Rule candidates:** `CND-12;CND-22`
- **Responsible validation:** Microbiologist; lab reviewer
- **Proposed verification:** Discordant case review
- **Dependencies:** Domain interpretation policy TBD
- **Acceptance scenarios:** `AC-10`

### FR-15 — Capture bounded research interpretation

- **Draft statement:** If M1 is selected, the candidate solution shall retain a reviewer-authored research interpretation with evidence references, scope, uncertainty and attribution.
- **Why / needs:** Qualified review with attribution and unresolved disputes; Reproducible research interpretation (`NEED-06;NEED-08`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC01;SRC03;SRC09;SRC11;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-06;FUT-07`; **Rule candidates:** `CND-15;CND-16;CND-18`
- **Responsible validation:** Qualified reviewer; PI
- **Proposed verification:** Interpretation walkthrough
- **Dependencies:** Reviewer qualifications unconfirmed
- **Acceptance scenarios:** `AC-21;AC-29`

### FR-16 — Represent unresolved review dispute

- **Draft statement:** If M1 is selected, the candidate solution shall preserve conflicting reviewer interpretations as unresolved until an authorized resolution is documented; it shall not choose a winner automatically.
- **Why / needs:** Qualified review with attribution and unresolved disputes; Coverage of exceptions and cross-role handoffs (`NEED-06;NEED-16`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC03;SRC06;SRC09;SRC11;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-06`; **Rule candidates:** `CND-21;POL-09`
- **Responsible validation:** PI; scientific policy owner
- **Proposed verification:** Two reviewers disagree scenario
- **Dependencies:** Institution dispute procedure TBD
- **Acceptance scenarios:** `AC-15;AC-28`

### FR-17 — Separate review from signoff

- **Draft statement:** If M1 is selected, the candidate solution shall distinguish researcher contribution, scientific review and authorized final signoff without assigning real-world powers by job title alone.
- **Why / needs:** Qualified review with attribution and unresolved disputes; Coverage of exceptions and cross-role handoffs (`NEED-06;NEED-16`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC03;SRC06;SRC09;SRC11;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-06`; **Rule candidates:** `CND-22;POL-08;POL-14`
- **Responsible validation:** PI; institution
- **Proposed verification:** Unauthorized reviewer scenario
- **Dependencies:** Institution authority mapping TBD
- **Acceptance scenarios:** `AC-16;AC-29`

### FR-18 — Support independent case reconstruction

- **Draft statement:** If M1 is selected, the candidate solution shall provide a research case summary that identifies reviewed evidence, decision limitations and originating sources needed for independent reinspection.
- **Why / needs:** Reproducible research interpretation; Auditable evidence limitations and correction history (`NEED-08;NEED-17`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC01;SRC07;SRC09;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-07`; **Rule candidates:** `CND-03;CND-18`
- **Responsible validation:** Researcher; independent reviewer
- **Proposed verification:** Reconstruct case against original source
- **Dependencies:** Minimum report content not approved
- **Acceptance scenarios:** `AC-20;AC-21`

### FR-19 — Assess export eligibility

- **Draft statement:** If M1 is selected, the candidate solution shall distinguish internal viewing from external data/report sharing and shall not treat viewing permission as export permission.
- **Why / needs:** Permission-bounded access and use; Safe research-only communication (`NEED-07;NEED-14`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC01;SRC07;SRC09;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-08`; **Rule candidates:** `CND-17;POL-11;POL-14`
- **Responsible validation:** Rights holder; legal/privacy
- **Proposed verification:** Recipient not authorized case
- **Dependencies:** Rights/recipient classification TBD
- **Acceptance scenarios:** `AC-02;AC-18`

### FR-20 — Label research-only reports

- **Draft statement:** If M1 is selected, the candidate solution shall identify scientific scope and limitations in research report outputs without presenting them as certified clinical reports.
- **Why / needs:** Safe research-only communication; Distinguish phenotype, genotype and derived claims (`NEED-14;NEED-03`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC01;SRC07;SRC09;SRC13;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-08`; **Rule candidates:** `OWN-01;CND-30`
- **Responsible validation:** Qualified scientific reviewer; legal
- **Proposed verification:** Report comprehension and misuse study
- **Dependencies:** Exact legal intended-use wording TBD
- **Acceptance scenarios:** `AC-18;AC-19`

### FR-21 — Capture corrections as distinct records

- **Draft statement:** If M1 is selected, the candidate solution shall distinguish a source record correction from a reviewer annotation and preserve references needed to examine superseded evidence.
- **Why / needs:** Unambiguous source corrections and version changes; Auditable evidence limitations and correction history (`NEED-13;NEED-17`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC07;SRC09;SRC11;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-10`; **Rule candidates:** `CND-19;CND-20;POL-10`
- **Responsible validation:** Source owner; researcher
- **Proposed verification:** Source correction/version scenario
- **Dependencies:** Retention and correction rights TBD
- **Acceptance scenarios:** `AC-17;AC-28;AC-31`

### FR-22 — Show reference release context

- **Draft statement:** If M1 is selected, the candidate solution shall expose available tool/reference release identifiers used to produce any displayed genomic findings.
- **Why / needs:** Unambiguous source corrections and version changes; Auditable evidence limitations and correction history (`NEED-13;NEED-17`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC07;SRC09;SRC11;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-10`; **Rule candidates:** `CND-34;POL-15`
- **Responsible validation:** AI/Data engineer
- **Proposed verification:** Versioned source change example
- **Dependencies:** Reference versions not selected
- **Acceptance scenarios:** `AC-11;AC-17;AC-31`

### FR-23 — Capture unresolved critical metadata

- **Draft statement:** If M1 is selected, the candidate solution shall explicitly identify unknown critical evidence attributes rather than silently substituting defaults.
- **Why / needs:** Explicit scientific uncertainty and non-comparability; Auditable evidence limitations and correction history (`NEED-05;NEED-17`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC07;SRC09;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-05;FUT-07`; **Rule candidates:** `CND-32`
- **Responsible validation:** Scientific reviewer; source steward
- **Proposed verification:** Unknown method/rights examples
- **Dependencies:** Critical attributes rubric TBD
- **Acceptance scenarios:** `AC-08;AC-13;AC-14;AC-22`

### FR-24 — Preserve measured versus claimed dates

- **Draft statement:** If M1 is selected, the candidate solution shall distinguish recorded source date types (e.g. collection versus submission when available) rather than treating them as the same event date.
- **Why / needs:** Unambiguous source corrections and version changes; Auditable evidence limitations and correction history (`NEED-13;NEED-17`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC07;SRC09;SRC11;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-10`; **Rule candidates:** `CND-26`
- **Responsible validation:** Data steward; bioinformatician
- **Proposed verification:** Ambiguous date comparison
- **Dependencies:** No source date mapping audit
- **Acceptance scenarios:** `AC-23`

### FR-25 — Keep option-comparison observations

- **Draft statement:** If a future comparative study is authorized, its evaluation record shall distinguish the tested option and permitted case, the reviewer, reference rubric, time, limitations and outcome.
- **Why / needs:** Efficient work without quality compromise; Evidence-based build versus no-build decision (`NEED-11;NEED-12`)
- **Scope:** `EVALUATION_PROCESS_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC01;SRC04;SRC05;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-09`; **Rule candidates:** `OWN-03`
- **Responsible validation:** Product Owner; study lead
- **Proposed verification:** Study protocol peer review
- **Dependencies:** Study design and consent not approved
- **Acceptance scenarios:** `AC-24;AC-25;AC-26`

### FR-26 — Preserve case inclusion/exclusion reasons

- **Draft statement:** If a future validation study is authorized, its case log shall capture the rationale for included, excluded and unresolved cases without implying all available records are independent eligible isolates.
- **Why / needs:** Reliable isolate-to-AST/genome identity; Usable study case pool with lawful data basis (`NEED-02;NEED-18`)
- **Scope:** `EVALUATION_PROCESS_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC07;SRC08;SRC13;SRC14;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-01;FUT-09`; **Rule candidates:** `CND-24`
- **Responsible validation:** AI/Data; scientific study lead
- **Proposed verification:** Case sampling audit
- **Dependencies:** Cohort not independently validated
- **Acceptance scenarios:** `AC-27`

### FR-27 — Compare alternatives on shared cases

- **Draft statement:** If an option-comparison study is authorized, its methodology shall compare O0, I1 where applicable, and M1 under common case eligibility and scientific adjudication conditions.
- **Why / needs:** Efficient work without quality compromise; Evidence-based build versus no-build decision (`NEED-11;NEED-12`)
- **Scope:** `EVALUATION_PROCESS_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC01;SRC04;SRC05;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-09`; **Rule candidates:** `OWN-03`
- **Responsible validation:** Product Owner; scientific reviewer
- **Proposed verification:** Prospective study quality review
- **Dependencies:** No sample size/targets set
- **Acceptance scenarios:** `AC-24;AC-25;AC-26`

### FR-28 — Record non-build conclusion

- **Draft statement:** If comparative evidence favors O0 or a narrow I1, the decision record shall allow an authorized no-build or limited-improvement outcome without assuming M1 is required.
- **Why / needs:** Evidence-based build versus no-build decision (`NEED-12`)
- **Scope:** `EVALUATION_PROCESS_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC01;SRC04;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-09`; **Rule candidates:** `OWN-03;OWN-06`
- **Responsible validation:** Product Owner
- **Proposed verification:** Decision meeting evidence audit
- **Dependencies:** Outcome unknown
- **Acceptance scenarios:** `AC-24;AC-25;AC-26;AC-30`

### FR-29 — Control lifecycle of candidate interpretation

- **Draft statement:** If M1 is selected, the candidate research workflow shall distinguish an unreviewed draft from an independently reviewed or disputed interpretation without equating those states to laboratory-result validity.
- **Why / needs:** Qualified review with attribution and unresolved disputes; Coverage of exceptions and cross-role handoffs (`NEED-06;NEED-16`)
- **Scope:** `M1_ONLY_CANDIDATE`; **Status:** `CANDIDATE_CONDITIONAL_NOT_AUTHORIZED`
- **Evidence source IDs:** `SRC03;SRC06;SRC09;SRC11;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-06`; **Rule candidates:** `CND-29;POL-08`
- **Responsible validation:** PI; reviewer
- **Proposed verification:** State scenario review
- **Dependencies:** States and transition authority not approved
- **Acceptance scenarios:** `AC-15;AC-16`
