# Requirements Definition, Models and Non-Implementation Baseline Status

## Canonical requirement counts
| Category | Draft count |
|---|---:|
| Business | 8 |
| Stakeholder | 11 |
| Functional and evaluation candidates | 29 (25 M1 behaviors + 4 option-study items) |
| Quality / Nonfunctional | 12 |
| Transition | 6 |
| **Total** | **66** |

**All 66 are DRAFT and not authorized for implementation.** This is not a signed System Requirements Specification. The original wording and IDs are preserved verbatim in `canonical_and_overlay_registers/BA_REQUIREMENTS_ORIGINAL_SOURCE_66.csv` and BA11 handoff status.

## Modeling coverage
- 9 candidate use cases (research-case setup, evidence selection/identity verification, AST/genomic evidence review, discrepancy handling, authorized review, sharing and option evaluation).
- 32 BA08 Given/When/Then acceptance scenarios unexecuted, concentrated on Functional/evaluation items.
- 37 non-FR requirements lack detailed directly linked acceptance scenarios in BA08; BA09 proposed checks but did not execute them.
- BA09 identified 39 proposed requirement changes; these proposals are **not applied**.
- BA09 review identified 10 potential conflicts/dependencies, unresolved by qualified authority.
- BA10 assigned *review waves* for criticality/dependency analysis, not actual MoSCoW, sprint priority or product scope.

## Post-file-audit correction impact
The AI/Data file audit identified **21** additional candidate requirement clarifications, kept under `DATA_REQUIREMENTS_21_CHANGE_CANDIDATES.csv` and not substituted for BA09's 39 changes. Affected topics include typed source ID roundtrips, duplicate/collision behavior, original AST observations and comparability, source right eligibility and blocked/uncertain outcomes. Each needs appropriate owner/domain/rights approval and traceability propagation before any new revision.

## Draft requirement examples and limits
- Reconstruct source evidence with version, test method and reviewer context; measurable reconstruction set still to be agreed.
- Retain original MIC comparator/sign/unit, including compound values; interpretation policy not approved.
- Show source identity ambiguity explicitly rather than invent biologically valid matches.
- Track original and revised evidence versions without changing submitted lab test results.
- Avoid unsupported inference or report distribution not permitted by rights.

## Before an executable baseline
Product Owner + actual users must determine selected option, evidence-backed value, scope, implementation priorities and acceptance method. Qualified microbiologist/source lab must approve scientific interpretation. AI/Data must substantiate identity/labels and feasible inputs. Data steward/legal must approve rights, privacy and disclosure. Independent QA/validation must prepare executable tests with approved acceptance thresholds. None has been substituted by BA documentary approval.

