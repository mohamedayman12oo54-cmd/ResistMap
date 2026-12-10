# BE-01 — Backend Scope and Architecture Drivers
Date: 2026-12-05 | Status: engineering scope accepted with conditions | Decision BE-DEC-001 accepted 2026-12-05

## Scope decision
Accepted C (explicit Product Owner selection 2026-12-05): conditional M1 evidence-first engineering demonstrator + bounded exploratory phenotypic AST adapter. No institutional approval implied. All 66 original requirements, 12 gates, and 39 unapplied BA proposals retain status. Synthetic, explicitly labelled fixtures only by default; real data processing/hosting/export requires documented purpose-specific rights. The supplied model is not authorized for live inference by its presence. Separate runtime, provenance and scientific approval gates. No M2 genomic prediction or Track B alerts. O0/I1 remain valid institutional options.

## Capability register (proposed engineering priorities)
| ID | Capability | Priority | Minimum delivery behavior |
|---|---|---|---|
| CAP-01 | Identity & access | P0 | Local demo identities, deny default, no scientific signoff by app role |
| CAP-02 | Import & validation | P0 | Controlled offline fixture import, immutable raw records, replay-safe import |
| CAP-03 | Genome & AST exploration | P0 | Bounded search, pagination, source values and context |
| CAP-04 | Provenance & quality | P0 | Source version, raw IDs, warnings, correction references |
| CAP-05 | Research cases | P0 | Question, purpose, references, eligibility independent of interpretation |
| CAP-06 | Identity investigation | P0 | Candidate links, ambiguity, no auto-verification |
| CAP-07 | Evidence comparison | P0 | Separate modalities, unavailable/not comparable, no automatic interpretation |
| CAP-08 | Review notes & disputes | P0 | Attributed append-only notes, unresolved disputes, no source overwrite or formal signoff |
| CAP-09 | Research summaries & disclosure | P0 | Internal draft, research-only limitations, external export denied by default |
| CAP-10 | Descriptive analytics | P0 | Counts computed from scoped fixture data, denominators and limits |
| CAP-11 | Phenotypic inference | P1 conditional | Ceftazidime S/I/R from other AST, reject unknowns/all missing, separate model output; disabled until authorized |
| CAP-12 | Model metadata | P1 | Version and reported evaluation only if disclosure permitted; distinguish artifact availability and runtime readiness |
| CAP-13 | Operations | P0 | Health, sanitized logs, configuration, restart and audit checks |

## Trace to canonical M1 candidates (not approval)
| Requirement | Original title | Capability | Treatment |
|---|---|---|---|
| FR-01 | Define bounded research case | CAP-05 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-02 | Expose case eligibility decision | CAP-05, CAP-01 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-03 | Retain data provenance references | CAP-02, CAP-04 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-04 | Differentiate evidence modality | CAP-03, CAP-07 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-05 | Display candidate isolate crosswalk | CAP-06 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-06 | Represent linkage uncertainty | CAP-06 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-07 | Preserve AST observations | CAP-02, CAP-03 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-08 | Preserve MIC precision | CAP-03 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-09 | Represent test context | CAP-03 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-10 | Avoid unapproved reinterpretation | CAP-03, CAP-07 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-11 | Present genomic findings separately | CAP-07 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-12 | Declare missing evidence | CAP-07 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-13 | Present comparability review | CAP-07, CAP-08 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-14 | Capture discordance without diagnosis | CAP-07, CAP-08 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-15 | Capture bounded research interpretation | CAP-08 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-16 | Represent unresolved review dispute | CAP-08 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-17 | Separate review from signoff | CAP-01, CAP-08 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-18 | Support independent case reconstruction | CAP-09 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-19 | Assess export eligibility | CAP-01, CAP-09 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-20 | Label research-only reports | CAP-09 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-21 | Capture corrections as distinct records | CAP-04, CAP-08 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-22 | Show reference release context | CAP-04, CAP-07 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-23 | Capture unresolved critical metadata | CAP-04, CAP-07 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-24 | Preserve measured versus claimed dates | CAP-04 | Synthetic engineering demonstration only; actual policy/authority remains open |
| FR-25 | Keep option-comparison observations | Deferred | Study/governance work; not an application feature for this release |
| FR-26 | Preserve case inclusion/exclusion reasons | Deferred | Study/governance work; not an application feature for this release |
| FR-27 | Compare alternatives on shared cases | Deferred | Study/governance work; not an application feature for this release |
| FR-28 | Record non-build conclusion | Deferred | Study/governance work; not an application feature for this release |
| FR-29 | Control lifecycle of candidate interpretation | CAP-08 | Synthetic engineering demonstration only; actual policy/authority remains open |

## Inherited architecture drivers (original priorities unchanged)
| ID | Source driver | Impact | Existing QS links |
|---|---|---|---|
| AD-01 | Nonclinical intended use and research communication | HIGH | QS-14 |
| AD-02 | Fair O0 / I1 / M1 choice including no-build | HIGH | QS-13 |
| AD-03 | Opaque identity integrity and ambiguous linkage | CRITICAL | QS-02 |
| AD-04 | AST/MIC category and measurement fidelity | CRITICAL | QS-03 |
| AD-05 | Source rights, privacy, purpose and export boundaries | CRITICAL | QS-01;QS-05;QS-10;QS-15 |
| AD-06 | Evidence provenance and independent reconstruction | HIGH | QS-02;QS-06;QS-08;QS-11 |
| AD-07 | Reviewer identity, separation of roles and dispute authority | HIGH | QS-04;QS-05;QS-09 |
| AD-08 | Evidence modality / M2 and Track B scope control | HIGH | QS-14 |
| AD-09 | Requirements, acceptance and threshold immaturity | HIGH | QS-16 |
| AD-10 | Real researcher workflow and user comprehension | HIGH | No direct QS; see upstream review |
| AD-11 | Corrections, supersession and date semantics | HIGH | QS-04;QS-06;QS-11;QS-15 |
| AD-12 | Operations, human effort, cost and reversibility | MEDIUM | QS-12;QS-13;QS-16 |
| AD-13 | External provider semantics and import interoperability | HIGH | QS-07;QS-08 |

## Additional proposed engineering drivers
- BE-AD-01: 48-hour delivery window; minimal deployable topology and testable increments.
- BE-AD-02: Frontend contract unknown; verify repository/screens/API client before freezing wire contracts.
- BE-AD-03: Model runtime/version/trust and permission uncertain; adapter disabled until explicit gates and real smoke test; no majority fallback as evidence.
- BE-AD-04: Bounded workload, historical reported source-frame sizes only; actual concurrency and SLA TBD. Measure local baseline; use bounded page sizes, no unbounded scans.

## Acceptance targets (engineering proposals, not scientific thresholds)
| Scenario | Expected result | Verification |
|---|---|---|
| Colliding raw IDs | No silent merge or verified linkage | Fixture replay; exact string round-trip |
| Censored/compound MIC | Original text and categories unchanged | Round-trip and negative mapping tests |
| Missing/denied/unavailable evidence | Explicit distinct states | API contract tests |
| Rights unknown | No real processing or external export | Negative authorization tests |
| Conflicting review | Both notes remain; no auto consensus | Persistence + API tests |
| Source changes | Prior references remain reconstructable | Versioned fixture test |
| Repeat import | No duplicate import-run effects; source duplicates retained | Import replay test |
| Model missing or all features missing | Explicit unavailable/insufficient-input, no prediction | Adapter contract tests; no untrusted deserialization |
| Restart | Persisted draft and source links recover | Restart smoke test |
| Workload | Record query latency, page size and concurrency on agreed environment | Benchmark; numeric business SLA TBD |

## Unresolved dependencies / release limits
- Source rights and institutional scientific review remain open (GATE-01–12 unchanged). Demo approval cannot override them. No real data import, processing or external export without documented permissions. Synthetic fixture outputs explicitly labelled, not research evidence.
- Frontend source/API consumer contract and actual runtime/repository unknown. Freeze endpoints only after inspection or record a provisional contract.
- Full raw CSVs and data preparation package not available in current attachments; historical counts not current database seed.
- Enhanced model notebook refits Logistic Regression and Random Forest, saves feature_columns, models, missing_value, fallback_class. No runtime compatibility test, trusted artifact approval, scientific validation or exact inference eligibility signoff. Do not load joblib until trust and runtime verified. No calibrated score claim. New scope requires explicit product decision; scientific authority remains separate.
- No automatic scientific thresholds, reviewer delegation, live external integrations or production/clinical claims.

## Source index
- Product Discovery v2.0 consolidated MD §§5–10.
- Business Analysis v2.0 consolidated MD §§5–11; Reference_Registers/BA_REQUIREMENTS_ORIGINAL_SOURCE_66.csv; BA10_AUTHORITY_GATES_12.csv; BA_ACCEPTANCE_SCENARIOS_32_UNEXECUTED.csv.
- System Design v2.0 consolidated MD §§1–12; nested v1.0 03_controlled_registers/SD08_ARCHITECTURE_DRIVER_ASSURANCE_13_UNCHANGED.csv and SD07_QUALITY_SCENARIOS_16_UNCHANGED.csv.
- Backend Architecture Skill: 01-core/architecture-drivers-and-quality-attributes.md.
- Enhanced model: 02_Model_Selection.ipynb (static inspection only).
- Data, Machine Learning & System Integration Reference §§5–9, 15–18.

Next: BE-02 style and technology choices; BE-DEC-001 engineering scope confirmed. Do not treat this file as final architecture or implementation authorization.
