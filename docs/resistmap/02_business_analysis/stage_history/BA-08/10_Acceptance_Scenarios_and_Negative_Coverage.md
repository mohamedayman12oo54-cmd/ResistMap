# BA-08 — Candidate acceptance and negative-case scenarios

> **Control notice — BA-08 v0.1 | 5 November 2026:** The Product Owner authorized **starting BA-08**, but has not approved this requirements package. Prior BA-01–BA-07 approvals were conditional documentary/desk analyses. Every listed BA-08 requirement is a **draft candidate**, even when it restates an approved scope boundary. No organism, antibiotic, AI model, source-join, real-world role, AST reinterpretation policy, database, API, UI or implementation scope is approved. **BA-09 has NOT started.**

**Important:** Scenario outcomes below are *proposed test expectations*, not validated acceptance criteria. BA09 must verify which criteria represent an authentic approved business need and who may validate them. No tests have been executed.

## Full scenario list (32)

| ID | Given | When | Then (draft) | Related |
| --- | --- | --- | --- | --- |
| AC-01 | Known purpose and documented permission | Researcher requests eligibility assessment | Candidate case records scope and documented rights basis, without claiming broad permission | FR-01;FR-02 |
| AC-02 | Source license or recipient permissions absent | Researcher tries to proceed or export | Authorization is not assumed; missing legal/rights basis remains visible | FR-02;FR-19 |
| AC-03 | One isolate with two runs | Analyst loads identifiers | The proposed information view does not assert two independent isolates merely from two run IDs | FR-05;FR-06 |
| AC-04 | Genome present, no measured AST | Reviewer attempts phenotype comparison | Missing phenotype remains missing; outcome cannot assert measured susceptibility | FR-12;FR-13 |
| AC-05 | AST exists, no genome | Reviewer inspects genetic evidence | Missing genome not represented as absent resistance determinants | FR-12 |
| AC-06 | Original MIC >32 mg/L | User opens AST evidence | Value retains >32 mg/L; not silently changed to 32 mg/L | FR-07;FR-08 |
| AC-07 | Original MIC <0.25 mg/L | User opens AST evidence | Value retains <0.25 mg/L; not silently changed to equality | FR-07;FR-08 |
| AC-08 | S/I/R available, standard/edition unknown | Reviewer asks for reclassification | Original observation shown; unapproved retrospective category not asserted | FR-09;FR-10;FR-23 |
| AC-09 | Historical source uses I, method/standard unclear | Researcher interprets I | Source I retained; modern EUCAST definition not imposed without applicability evidence | FR-09;FR-10 |
| AC-10 | Recorded genomic finding and phenotypic AST differ | Reviewer documents discrepancy | Evidence categories remain distinct; cause or lab error not automatically declared | FR-11;FR-14 |
| AC-11 | Different tool/reference versions | Analyst compares reports | Versions and source provenance visible; no assumption of equivalence | FR-11;FR-22 |
| AC-12 | AST and sequence IDs inconsistent | Researcher requests comparison | Ambiguity surfaced; no unsupported automatic pair | FR-05;FR-06 |
| AC-13 | Lab method absent | Reviewer inspects AST | Unknown method remains explicitly unknown | FR-09;FR-23 |
| AC-14 | Unresolved identity/standard mismatch | Reviewer records judgment | Proposed comparability record can be non-comparable with reason; no definitive claim forced | FR-13;FR-23 |
| AC-15 | Two valid but conflicting expert assessments | Later reviewer disagrees | Both interpretations retained; status unresolved until authorized process | FR-16;FR-29 |
| AC-16 | Person has reviewer title but no verified delegation | Person attempts formal signoff | No formal institutional approval inferred from role name | FR-17;FR-29 |
| AC-17 | Original AST updated upstream | User inspects previous conclusion | Correction distinguished from prior record; impacts identified without rewriting history | FR-07;FR-21;FR-22 |
| AC-18 | Viewing allowed, redistribution restricted | Researcher requests external export | Viewing does not confer export; destination rights unresolved/denied | FR-19;FR-20 |
| AC-19 | Research-only report shown to potential reader | Reader infers treatment advice | Report wording/understanding flagged for revision; no claim that disclaimer alone is sufficient | FR-20 |
| AC-20 | Report of permitted reviewable case | Independent reviewer retraces supporting evidence | All required provenance identified or limitations explicitly documented | FR-03;FR-18 |
| AC-21 | Permitted case, matched isolate evidence, authorized reviewer | Scientific review and report preparation | Evidence assertions and interpretation remain distinct, attributable and reconstructable | FR-01;FR-03;FR-04;FR-07;FR-11;FR-15;FR-18 |
| AC-22 | Target evidence item absent | Researcher views summary | No claim of negative phenotype or absent gene derived solely from missingness | FR-12;FR-23 |
| AC-23 | Collection and submission dates differ | Researcher examines source time | Original event type retained, not silently treated as same event | FR-24 |
| AC-24 | Fair shared cases with expert O0 SOP | Study comparison concludes equivalent outcomes | No-build O0 option remains an authorized decision candidate | FR-25;FR-27;FR-28 |
| AC-25 | A limited integration fixes demonstrated handoff gap | Comparison suggests I1 sufficient | I1 can be selected without assuming full M1 platform | FR-25;FR-27;FR-28 |
| AC-26 | Scientific rubric and matched cases approved | Study measures safe incremental value | Evidence allows consideration of M1; does not automatically authorize implementation | FR-25;FR-27;FR-28 |
| AC-27 | Multiple labels/runs for same biological isolate | Study calculates independent case count | Independent denominator excludes unverified duplicate/isolate inflation | FR-26 |
| AC-28 | Reviewer proposes lab AST correction | User records reviewer note | Original lab record not silently rewritten; lab correction requires source channel | FR-16;FR-21 |
| AC-29 | Data eligible but required expert absent | Case flagged for scientific signoff | Formal scientific approval not declared; assessment remains draft or unresolved | FR-15;FR-17 |
| AC-30 | Option study done but funding owner unknown | Decision asks to deploy | No deployment authorization asserted based on analytical approval | FR-28 |
| AC-31 | Source tool/database updated | Case is reopened | Prior reference release remains known and scientific effect requires review | FR-21;FR-22 |
| AC-32 | Provider label contains phenotype, comment, prediction | Researcher loads mixed types | Evidence type and source of each assertion represented without conflation | FR-04;FR-11 |

## Evaluation safeguards

- A competent O0 must be afforded appropriate SOP, resources and expert evaluation; do not manufacture an M1 advantage.
- A faster answer must not substitute for scientific correctness, authorized sharing or truthful uncertainty.
- Negative cases include missing AST/genome, ambiguity, MIC inequality, old S/I/R, source conflict, denied export, review dispute and misleading clinical interpretation.
- Decisions like `NOT_COMPARABLE` are plausible candidate categories; scientific policy owners must approve terminology and rubric.
- The trial plan must distinguish error in the product/workflow from invalid source data and from incompletely observed institutional practice.

## Unset test attributes

Sample size, case source permission, expert ground-truth protocol, safety tolerance, comparison metrics, evaluator blinding, targets and exit criteria are **TBD with appropriate authorities**. This file is input to BA09, not evidence BA09 was executed.
