# BA-05 — Business Rules & Decision Analysis | Main Assessment

**ResistMap / BA-05** · v0.1 · 2026-11-05 · Desk analysis and draft decision modeling only · **Awaiting Product Owner review**.  BA-01–BA-04 are owner-approved in their agreed conditional scopes; BA-06 is **NOT STARTED**.


## Executive assessment

ResistMap currently has **documented scientific/source definitions and approved project scope boundaries**, but not an institution-approved operating rulebook. The safest useful BA-05 output is therefore a **layered rules catalogue and falsifiable example decision logic**, not a deployment-ready policy or engine. Scientific evidence is not itself permission to reinterpret a source laboratory result, correct lab data, export protected records or release clinical advice.

**Candidate result: Conditional BA-05 Rules/Decision Desk Baseline**, for Product Owner review. Approval means accepting the investigation framework, source mapping, and unresolved owners; it **does not** approve any candidate rule as institutional policy or scientific algorithm.

## 1. Evidence inheritance

| Source | Grounded contribution | Not licensed by it |
|---|---|---|
| Discovery Final Baseline / Proposal | M1 as provisional research direction, M2 technically blocked, Track B deferred; O0 comparator remains live | Implementation scope, model/organism/drug choice |
| BA-01 | Analysis charter and open issues | Institutional process authority |
| BA-02 | Candidate actors and decision owners | Actual delegated laboratory, data or reviewer roles |
| BA-03 | Tool workflow documentation; reconstructed reference As-Is | Actual site's As-Is SOP |
| BA-04 | Candidate information semantics, source vs derived evidence, 49 open issues | Approved schema, data transformations, rights or AST policy |
| NCBI/EUCAST/WHO | Source-specific fact/standard/constraint | Automatic institutional adoption or retrospective interpretation |

## 2. Rules taxonomy and precedence **as an analysis classification**, not operative policy

- **EXTERNAL: 8** documented source/standard facts; only applicable in the original source/standard scope; not a ResistMap rule adoption.
- **PROJECT: 8** explicit Product Owner direction and exclusions. This binds product planning, not qualified clinical/scientific interpretations.
- **CANDIDATE: 34** proposals for M1 research tasks, falsifiable with authorized cases; all need appropriate confirmation.
- **INSTITUTIONAL_POLICY: 17** questions for actual source-lab/PI/controller/reviewer policy owners, all TBD.

Do NOT treat the four categories as a universal executable precedence hierarchy. When an external rule, source-lab statement and PI preference conflict, the responsible real-world authority is scope-specific and needs verification; see DEC-12.

## 3. Business decisions and non-decisions

There are **12 decision families** with inputs, candidate outcomes, authority and missing-information conditions. An important separation: a reviewer may issue a *research interpretation* but cannot unilaterally modify *source AST*, sign a *clinical laboratory result*, or authorize *data export*. A missing source cannot be replaced by a helpful default value.

## 4. Central research-case example (hypothetical)

A proposed case contains two SRA sequencing runs, one ambiguous isolate link, submitted MIC `>32 mg/L`, source category `I` without an identified standard, and a genomic determinant hit. There is **no factual basis** to treat the runs as independent isolates, replace MIC `>32` with `32`, interpret `I` as EUCAST 2026, or conclude biological discordance. The **candidate research disposition** is to retain source assertions, flag identity and interpretation uncertainty, and seek qualified review; no original data changes and no authorized export are implied. See `05_Decision_Tables_and_Conflict_Cases.md`.

## 5. Distinct outcomes vs control language

`Candidate eligible for review`, `source evidence complete`, `scientifically comparable`, `reviewed research opinion`, `authorized to share`, `laboratory corrected`, `clinically approved` and `surveillance ready` are **different decisions**. Even a positive result in one does not automatically grant the next. Candidate statuses such as `not comparable` or `insufficient evidence` are proposals to evaluate with real reviewers, not finalized enum values or use-case state machines.

## 6. Decision authority

- **Original AST correction:** submitting laboratory's documented correction authority, not researcher or platform owner.
- **Scientific AST category meaning:** qualified microbiologist + applicable source laboratory standard/version.
- **Identity and technical links:** dataset steward and AI/Data engineers; qualified microbiologist when biologic identity/significance implicated.
- **Research review:** actual PI/institution with appointed expert reviewer and defined scope; not yet established.
- **Access, processing, transfer, export:** rights holder/controller plus privacy/legal/ethics where applicable.
- **M1 business scope / no-build:** Product Owner, based on later validated tasks and comparison with O0.
- **M2/Track B:** AI/Data and microbiology or epidemiology review plus owner scope decisions. Not adopted.

## 7. What the desk review can and cannot verify

**Documented:** EUCAST changed I meaning in 2019 and has a versioned breakpoint table (2026 v16.1); NCBI distinguishes submitted phenotype from genotype and does not fully vet submitter methodology; WHO GLASS has a defined surveillance population and reporting methods. [W01–W10]

**Unverified:** actual laboratory rulebook, institutional review authorizations, full source AST provenance, M1 participant workflow, data rights, case policy, real adjudicated cases, M2 model readiness or any Track B alert performance.

## 8. Open items and gate

All **49 previously open issues** from BA-04 are preserved without fictional closure. **18 BA-05-specific issues** are appended: **67 unique open/deferred/blocked records**, whose existing statuses remain intact. No issue is resolved by writing a candidate decision table.

**Quality recommendation:** approve BA-05 **conditionally as desk-derived rule/decision analysis only**, authorize the later BA-06 analysis only by separate owner instruction. Do not approve a clinical breakpoint conversion, data permission, scientific signoff, rights policy, user agreement, report release or model choice.

## 9. Audit/navigation

- `BUSINESS_RULE_REGISTER.csv`: precise record fields and 67 tiered rules.
- `DECISION_CATALOGUE.csv`: 12 decisions.
- `DECISION_TABLES_SCENARIOS.csv`: 34 candidate scenario rows.
- `SOURCE_TO_RULE_DECISION_TRACE.csv`: source and decision trace.
- `BA05_OPEN_ISSUES.csv`: 67 inherited/new questions.
- `11_BA05_Quality_Gate_and_Owner_Review.md`: acceptance wording and limits.

**BA-06: not started.**
