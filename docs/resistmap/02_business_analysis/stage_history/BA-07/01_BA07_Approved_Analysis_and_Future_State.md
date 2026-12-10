# BA-07 — Future-State & Solution Options: Approved Conditional Analysis

> **Status notice (5 November 2026):** BA-07 **analytical content is owner-approved conditionally**. These documents are the newly assembled archival package, which is **prepared for documentary review**. No user study, scientific validation, data permissions, software requirements, institutional To-Be, implementation approval or BA-08 work is implied. Historical “pending” wording in copied BA-06 sources refers to an earlier snapshot and is superseded by the current approval register.


**Version:** 0.1 — documentary reconstruction of approved conversation analysis.  
**Evidence category:** Desk-derived.  
**Approved scope:** Compare change approaches and candidate future outcomes; do not commit to a solution.  
**Previous gate:** BA-06 approved conditionally by owner.  
**Next gate:** BA-08 not authorized.

## 1. Business question

What future research-work outcomes would address the evidenced scientific context and **as-yet unvalidated** researcher need, and which change option (including competent use of existing tools) is justified by future evidence? The purpose is to avoid treating a proposed platform as the inevitable solution.

## 2. Evidence preserved

The ResistMap October 2026 proposal included prediction and surveillance; owner-approved Discovery and BA-01–BA-06 now provisionally prefer **M1 Evidence-First** while preserving O0 as the mandatory competitor, M2 as a blocked future capability, and Track B as deferred [SRC01;SRC20;SRC22;SRC23]. The user study, real institutional As-Is, scientific adjudication, cohort identity, source permissions and measured gains remain absent [SRC03;SRC04;SRC08;SRC09;SRC13].

Existing providers cover significant functions already: NCBI AST Browser supports contributed AST data and links to genomic context [SRC14]; Pathogenwatch has genomic AMR workflows [SRC26]; CARD RGI supports detection of resistance determinants [SRC28]; hAMRonization harmonizes tool output [SRC27]; WHONET supports laboratory AMR analysis and surveillance [SRC29]. Existence is **not** an empirical comparison with ResistMap.

## 3. Desired future research outcome

> An authorized researcher investigating a permitted isolate-level AMR question can identify what laboratory and genomic evidence actually supports, recognize missing or incompatible information, document a scientifically bounded human interpretation, and preserve provenance sufficient for qualified independent review — with no presumption that new software is necessary.

This is a **candidate business future-state outcome**, not approved software behavior. `FUTURE_STATE_OUTCOME_REGISTER.csv` contains the ten linked conditions with owner and evidence gaps.

## 4. Candidate information and science safeguards

- Maintain a distinction among **isolate, BioSample, sequencing run, assembly, laboratory AST observation, genomic finding and research interpretation**.
- Preserve MIC qualifiers such as `>` and `<`, units, original categorization and test method/version where known.
- EUCAST `I` means susceptible with increased exposure under its modern definition [SRC15]; historical rows cannot be reclassified without evidence of actual standard/edition and expert-authorized policy.
- Preserve genotype/phenotype mismatch as reviewable evidence, not automatic laboratory error.
- When rights, identity or comparability are unknown, **no forced scientific conclusion**.
- Distinguish scientific case review from laboratory result correction, institutional release approval, and data sharing authorization.
- Define explicit non-clinical research communication boundaries.

These reflect source semantics and candidate research safeguards, **not** approved policies, algorithms or feature requirements.

## 5. Options that remain genuinely open

**O0:** Existing tools plus an adequately resourced SOP/reproducible notebook. Must be allowed to win.  
**I1:** Small process change or targeted integration if a specific residual gap is demonstrated. Candidate only.  
**M1:** Evidence-first research workbench remains the provisionally preferred option for investigation; no build approval.  
**M2:** Prediction-inclusive option blocked pending separate AI/Data and microbiology review.  
**Track B:** Separate deferred surveillance/early-warning hypothesis, lacking required representative data and validation.

`SOLUTION_OPTION_REGISTER.csv` contains option status and caveats.

## 6. Candidate future-state conditions

| ID | Possible outcome/condition | Related BA-06 needs | Open authority/evidence |
| --- | --- | --- | --- |
| FUT-01 | Permitted purpose and case eligibility | NEED-07;NEED-10;NEED-18 | Rights/institution TBD |
| FUT-02 | Auditable isolate-genome-AST identity | NEED-02;NEED-03;NEED-18 | AI/Data source audit pending |
| FUT-03 | Retain original AST/MIC and testing context | NEED-03;NEED-04 | Domain approval pending |
| FUT-04 | Separate genomic findings from measured phenotype | NEED-01;NEED-03;NEED-04 | Evidence-based distinction; implementation TBD |
| FUT-05 | Permit explicit non-comparison and insufficient evidence | NEED-05;NEED-14;NEED-16 | Candidate review rubric |
| FUT-06 | Accountable qualified review and unresolved dispute | NEED-06;NEED-16 | Institutional powers unknown |
| FUT-07 | Independently reconstructable research interpretation | NEED-01;NEED-08;NEED-13;NEED-17 | User/independent review pending |
| FUT-08 | Permitted bounded research communication | NEED-07;NEED-14 | Source-specific rights and misuse review pending |
| FUT-09 | Measurement of researcher effort and total burden | NEED-09;NEED-11;NEED-15 | No baselines or targets |
| FUT-10 | Trace correction/version changes and option reversibility | NEED-12;NEED-13;NEED-17 | Institutional/source correction rights TBD |

Future conditions specify desired **business outcomes**, not a UI, database, service design or state-machine implementation.

## 7. Existing stakeholder/decision boundaries

- AMR researcher: conducts and documents research; formal institutional authority unverified.
- Bioinformatician: investigates linkage and technical evidence; does not independently authorize biological interpretation.
- Qualified microbiologist: scientific review within actual delegated scope; no assumed laboratory result correction authority.
- Original laboratory: source of original AST record and applicable correction policy.
- PI/institution: possible research oversight, escalation and signoff, requiring confirmation.
- Rights holder/data steward/legal/privacy: per-source access, use, export and retention authority.
- Product Owner: scope and analysis-stage approval, not substitute for scientific, legal or data authority.
- AI/Data engineers: technical validity and model/data decisions within assigned scope, not business-policy authors.

## 8. Change and impact hypotheses

**Scientific:** Better provenance and bounded interpretation *might* lower misinterpretation; may also increase verification workload.  
**Operational:** A narrow template might reduce steps, or O0 may already be adequate. Total active review time, waiting and support cost unknown.  
**Institutional:** New review/report transitions could require governance, but no institution has approved those transitions.  
**Data:** A workbench cannot fix source identity/standard gaps without legitimate source verification.  
**Adoption:** User, sponsor and budget owner not validated.  
**Safety:** A more polished system can generate false confidence and clinical misuse if communication is not tested.

There are **no approved ROI, time-saving, clinical accuracy, model accuracy, research-site adoption or satisfaction statistics**.

## 9. Fair option validation and measurable value

Only a prospectively agreed study may compare O0, I1, M1 under the same permitted cases, input evidence, staff expertise and scientifically defensible rubric. Record exclusions, wrong confident interpretations, case provenance reconstruction, time, waiting, reviewer burden, operating cost and report comprehension. O0 must not be set up to fail through inadequate SOP or training. See `04_Fair_Comparison_and_Validation_Protocol.md` and `VALIDATION_STUDY_REGISTER.csv`.

## 10. Stop, pivot and no-build rules (proposed for owner/SME agreement)

- **Continue evaluating M1** only if real need and additive scientifically safe value survive comparison.
- **Prefer I1** if a narrow validated gap can be resolved without a separate platform.
- **Prefer O0/no-build** if a competent current-tools process achieves equal or stronger result with lower burden.
- **Pause affected work** if data rights, identities, scientific methods, reviewer authority or evaluation safety are unresolved.
- **Keep M2/Track B blocked or deferred** until their separate evidence gates are met.

These are proposed decision criteria; numeric cutoffs and study-stop thresholds have **not** been agreed or measured.

## 11. Stage decision, not stage execution

User's actual BA-07 decision, 5 November 2026: **Conditional Desk-Derived Future-State & Solution Options Analysis approved.** Also preserve O0 as possible winner, I1 as candidate, M1 as provisional research direction, and deny BA-08 permission until separately given. The present task completes **documentary packaging** only. The implementation decision remains outstanding.

## 12. Evidence use and limitations

All inherited BA-06 records retain their original labels and status. Earlier chat BA-07 WritingBlock is represented here as an editorial reconstruction, not as a forensic export. Original sources and new decisions are cross-referenced in `SOURCE_INDEX.csv`. No source-specific rights have been cleared, no institutional interview has taken place, and no clinical or scientific signoff has been implied.
