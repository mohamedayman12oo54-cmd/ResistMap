# BA-10 — Prioritization Method, Readiness & Option Fairness

## The two priority axes must not be collapsed
**A. Evidence/gate resolution order** answers which *unknowns* to investigate first so future decisions become safe. This is the ONLY sequencing proposed here.

**B. Product/business requirement priority** answers which *verified value or capability* should be delivered, if any, after solution-option approval. This is NOT ASSIGNED for all 66 requirements.

The BA08 `EARLY_REVIEW` field is a historical investigation label, not business priority. BA09 `HIGH` severity is a review risk/quality label, not feature importance.

## Proposed, non-authorized review waves
| Wave | Inclusion rule | Purpose | Status |
|---|---|---|---|
| W0 | BA09 `HIGH` review severity | Clarify safety, rights, authority or wording that could contaminate later analysis | Analyst-proposed; not owner's schedule |
| W1 | Remaining option-neutral BR/SR/QR + evaluation-process items | Verify genuine needs and define fair O0/I1/M1 comparison evidence | Analyst-proposed |
| W2 | Remaining M1-only functional candidates | Refine **conditional** behaviors only if option evidence justifies | Analyst-proposed; build blocked |
| W3 | Remaining transition items | Ask transition questions after valid option and institution decisions | Analyst-proposed |

No numeric weights, RICE/WSJF scores or MoSCoW ranks are assigned, because benefit, costs, true urgency and feasibility are not measured.

### Actual review-queue counts (not product priorities)
| `W0_CRITICAL_AUTHORITY_OR_TEXT_REVIEW` | 28 |
| `W1_CONFIRM_VALUE_NEEDS_AND_QUALITY` | 20 |
| `W2_CONDITIONAL_M1_BEHAVIOR_REVIEW` | 16 |
| `W3_POST_OPTION_TRANSITION_REVIEW` | 2 |

## Per-requirement readiness labels
- `NEEDS_WORDING_REVIEW_AND_EXTERNAL_VALIDATION` — BA09 found revision needed.
- `PROVISIONAL_DRAFT_EXTERNAL_VALIDATION_MISSING` — original wording provisionally clear but scientific/user/authority proof remains absent.
- All 66 have `Business_Priority=NOT_ASSIGNED_BY_PRODUCT_OWNER`, `Implementation_Priority=NOT_APPLICABLE_NO_BUILD_DECISION`, and `External_Validation=NOT_PERFORMED`.

## Proposed owner-led prioritization workshop (NOT held)
Preconditions: a permitted real workflow, qualified scientific and data reviewers, rights-cleared cases, agreed safety gates and fair baseline method. For each candidate, ask: (1) Which validated need is it serving? (2) Can O0 already do it safely? (3) Would I1 be sufficient? (4) Does M1 add measured incremental value? (5) What scientific/rights/operating harms could outweigh value? (6) What cost/effort/uncertainty remains? (7) Which authorized person signs the decision?

*Potential* final rank types if authorized: `Must`, `Should`, `Could`, `Won't-for-this-scope`, or `No-Build`. No classification is currently applied. If a policy must be obeyed, record it as a **constraint/gate** irrespective of feature priority.

## Comparison integrity
O0 must be genuinely competent and properly supported; do not give M1 easier cases or greater scientific review assistance. I1 may become appropriate only if a limited, evidenced gap survives O0. Keep separate comparison criteria for scientific correctness, uncertainty, independent reproducibility, rights, review burden, total cost and user comprehension. Faster work cannot offset unsafe output.

See `BA10_PRIORITY_READINESS_REGISTER.csv` (66 rows), `BA10_OPTION_DECISION_MATRIX.csv`, and `BA10_AUTHORITY_GATE_REGISTER.csv`.
