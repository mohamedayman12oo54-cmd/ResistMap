# Decision Authority, Hold Points and No-Go — SD-09

**Status:** carried-forward source-gate values, candidate responsible groups, no real signoffs. Original BA source values are in `03_controlled_registers/BA_AUTHORITY_GATES_12_UNCHANGED.csv`; this file is a reading guide, not approval.

## All 12 original authority gates

| ID | Original source state | Implementation authorized | Original question |
|---|---|---|---|
| GATE-01 | `NOT_SIGNED` | `NO` | Research-only vs clinical misuse boundary |
| GATE-02 | `NOT_CONFIRMED` | `NO` | Rights for access, processing, hosting and export |
| GATE-03 | `NOT_EXECUTED` | `NO` | Isolate–genome–AST linkage and usable cohort |
| GATE-04 | `NOT_APPROVED` | `NO` | AST/MIC/SIR and evidence comparability rules |
| GATE-05 | `NOT_CONFIRMED` | `NO` | Scientific review and institutional signoff |
| GATE-06 | `NOT_SET` | `NO` | Quality and acceptance thresholds |
| GATE-07 | `NOT_EXECUTED` | `NO` | Real representative researcher workflow |
| GATE-08 | `NOT_EXECUTED` | `NO` | Fair option choice O0/I1/M1 |
| GATE-09 | `EXCLUDED_PENDING_APPROVAL` | `NO` | Scope and exclusion M2 and Track B |
| GATE-10 | `NOT_CONFIRMED` | `NO` | Versioning, change approval and notification ownership |
| GATE-11 | `NOT_CONFIRMED` | `NO` | Transition readiness, sponsor and support burden |
| GATE-12 | `PENDING_39_PROPOSALS` | `NO` | BA09 wording corrections and classification |

**Do not read status text as a software defect classification**: statuses are business governance values. The upstream BA/PD and Stage SD-08 owners have not been appointed by this compilation. `GATE-09` remains exclusion/defer control rather than evidence that M2 or Track B may proceed.

## Evidence required to discuss closure

| Gate | Proposed closure evidence from SD-08, not supplied here |
|---|---|
| GATE-01 | Approved nonclinical intended-use and communications text |
| GATE-02 | Source and purpose-specific processing, hosting, retention and recipient permissions |
| GATE-03 | Authoritative full-string ID re-export, collision review and verified cohort linkage |
| GATE-04 | Source AST/MIC interpretation/comparability rubric with method and standards |
| GATE-05 | Real identity, responsibilities and scientific signoff limits |
| GATE-06 | Baseline, acceptance thresholds, independent adjudication plan |
| GATE-07 | Observed permitted real research-task walkthroughs |
| GATE-08 | Matched-case fair O0/I1/M1 option study with costs and non-conclusion |
| GATE-09 | Documented preservation of M2 block and Track B defer; any scope change formally gated |
| GATE-10 | Source revision, correction notification and version responsibilities |
| GATE-11 | Support budget/owner/cost/recovery feasibility for selected option |
| GATE-12 | 39 change proposals adjudicated and traceability versioned |

## Stop conditions

- **Rights:** no source-purpose-specific processing, storage, upload, access or disclosure unless confirmed by the relevant actual rights holder and institution.
- **Biology and data identity:** no automatic numeric or zero trimming of opaque Genome IDs; no scientific assertion from unresolved joins or mixed AST/MIC definitions.
- **Scientific authority:** no relabeling source AST, clinical reporting, or implied approval by a generic reviewer note.
- **Product:** no assumed M1 go-ahead, no preselected stack, schema, organizational workflow, production deployment or alert pipeline.
- **Test:** no claim of verified pass from a proposed QA scenario; approval targets and baseline must precede testing.
- **Change:** no silent merger of 39 BA proposals, 21 data requirement candidates or 22 issue candidates into original registers.

## Action and evidence ownership

`Proposed_Authority_Not_Confirmed` is a **proposed reviewer category**, not a named assignee. An actual Product Owner/institution must assign owners, obtain actual evidence, record whether evidence changes policy, and issue a versioned approved delta. Follow the [gates worklist](../03_controlled_registers/SD09_AUTHORITY_GATE_ESCALATION_12.csv). Formal BA Audit, if ordered, remains separate.
