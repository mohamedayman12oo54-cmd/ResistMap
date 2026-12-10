# Cross-category findings and quality gaps

> **BA-09 control notice | 5 November 2026.** BA-08 was approved by the Product Owner **as conditional desk-derived draft requirements**. BA-09 was separately authorized **for documentary verification and validation planning**. No stakeholder interviews, medical/lab/domain approvals, technical assessment, data-permission audit, benchmark or acceptance execution occurred here. BA-10 is **NOT STARTED**; implementation is **NOT AUTHORIZED**. Source BA08 snapshots remain unchanged.


## Category coverage
| Category | Source records | Linked BA08 AC cases | BA09 response |
|---|---:|---:|---|
| Business | 8 | 0 | 8 proposed evidence checks |
| Stakeholder | 11 | 0 | 11 proposed confirmation checks |
| Functional-category | 29 | 29 have >=1 linked AC | Audit all 32 AC and retain as drafts |
| Quality | 12 | 0 | 12 proposed measurable-study checks, threshold TBD |
| Transition | 6 | 0 | 6 proposed institutional transition checks |

**Important:** 32 scenarios are not 32 passed acceptance tests; none was executed or validated.

## Requirement intent versus classification
`FR-25–FR-28` concern evidence collection, case study and build/no-build governance. Their BA08 `Option_Scope` already says `EVALUATION_PROCESS_CANDIDATE`, but broad `FUNCTIONAL` category and FR-prefix risk misclassification for downstream readers. Keep the original IDs and propose category-review only; do not alter BA08.

## Quality scenario problem
Most QR lines have the shape *“A chosen approach shall be evaluated for whether…”*. This establishes an **evaluation activity**, not a quantitatively testable non-functional acceptance criterion. Missing: representative context/stimulus, metric definition, reference judgments, baseline, sample method, approved target/threshold and policy owner. The BA08 quality register explicitly records `NOT_MEASURED` and `TBD_BEFORE_EVALUATION`.

## Example of testable wording (NOT APPROVED)
**QR-02 draft aim:** An independent reviewer can recover cited source/version evidence. **Future validation scenario:** Under an authorized reference set of N cases (N=**TBD**) with independent reviewers, record correct reconstruction of mandatory source/version fields (set=**TBD**) and compare O0/I1/M1 with threshold=**TBD**, adjudicated by agreed domain owner. This is a *measurement design candidate*, not a proposed numerical acceptance.

## Other structural observations
- Requirements often use “shall” inside explicitly conditional BA08 scope. Do not strip conditions and treat them as binding.
- `PENDING_SCENARIO_DETAIL_BA09` is present in 37 BA08 rows; BA09 provides candidate checks but cannot claim approval.
- Several records use `when available`, `critical` and `appropriate` without an authorized glossary/minimum set.
- A formal role name does not imply authority to correct lab AST, approve reports, or authorize data release.
- O0/I1/M1 option-neutral outcomes cannot be silently translated to a specific M1 feature.
- M2/Track B remain outside active M1 scope despite scientific terms appearing in the research story.
