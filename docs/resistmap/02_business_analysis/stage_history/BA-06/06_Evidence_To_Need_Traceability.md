# Evidence → Findings → Gaps → Needs → Outcomes → Tests

**Document classification:** Desk-derived Business Needs, Gaps & Impact Analysis — draft, owner review pending. **Not** a user research result, approved business requirement, scientific policy, software specification, commercial forecast, or permission to implement.

**Owner approval carried forward:** Product Discovery approved as a documentary baseline; BA-01 through BA-05 approved in their respective conditional scopes; BA-06 only authorized to begin. Current owner decision supersedes the *historical* "BA-06 not started" statements in archived BA-05 documents. BA-07 has not started.

**Caution on causality:** Published scientific data/tool limitations are not automatically validated user pain, and possible benefits are not realized benefits. Measured business impact and causal significance remain unknown.

## Reasoning chain catalogue

| Chain | Actual/documented condition | Gap | Candidate need | Impact hypothesis | Outcome | Test | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CHAIN-01 | NCBI provides submitted AST and cross-linked genomes; methodology not fully vetted | GAP-03;GAP-04 | NEED-03;NEED-04 | Risk of inappropriate comparison only if method hidden or misused; event/frequency unmeasured | OUT-01;OUT-04 | VAL-03;VAL-04 | SRC14;SRC15 |
| CHAIN-02 | Source notebook shows several counts and accession ambiguity, not rerun | GAP-02;GAP-16 | NEED-02;NEED-18 | Cannot yet claim independent eligible isolate count or sound test-case pool | OUT-02;OUT-11 | VAL-03 | SRC08 |
| CHAIN-03 | Existing tools offer retrieval, gene results and standardized pipelines | GAP-01;GAP-11;GAP-20 | NEED-09;NEED-11;NEED-12 | Platform benefit and future time savings remain unproven | OUT-08;OUT-10 | VAL-01;VAL-02 | SRC04;SRC13;SRC14 |
| CHAIN-04 | Candidate review cases include missing or contradictory evidence; not actual incidents | GAP-12;GAP-19 | NEED-05;NEED-16 | Unresolved research conclusions could be overclaimed if no bounded rubric | OUT-04;OUT-06 | VAL-04;VAL-09 | SRC06;SRC09 |
| CHAIN-05 | BA02 candidates do not confer actual delegated review/correction authority | GAP-06 | NEED-06 | Report signoff and lab-record amendment authority cannot be assumed | OUT-06;OUT-09 | VAL-01;VAL-04 | SRC03;SRC09 |
| CHAIN-06 | Public source availability does not clear the intended operations | GAP-07;GAP-13;GAP-14 | NEED-07;NEED-10 | Data pilot, export or sharing may be blocked in specific contexts | OUT-07 | VAL-03;VAL-09 | SRC07;SRC09 |
| CHAIN-07 | No timed real cases or unit cost measurement exists | GAP-10;GAP-15 | NEED-11;NEED-15 | Efficiency/financial viability claims have no measured basis | OUT-08;OUT-10 | VAL-01;VAL-06 | SRC05;SRC13 |
| CHAIN-08 | Genomic evidence is distinct from phenotypic testing and clinical interpretation | GAP-04;GAP-18 | NEED-14 | Unsupported AI/clinical claim could mislead end users; no incidents observed | OUT-05;OUT-12 | VAL-09 | SRC01;SRC14 |
| CHAIN-09 | M2 was conditionally deferred pending domain and AI/Data review | GAP-17 | NEED-19 | Unvalidated genotype-phenotype predictive claims are not permissible | OUT-13 | VAL-07 | SRC01;SRC08;SRC13 |
| CHAIN-10 | Track B lacks documented representative sampling and denominators | GAP-17 | NEED-20 | No valid early-warning effectiveness or epidemiological inference yet | OUT-14 | VAL-08 | SRC17;SRC13 |
| CHAIN-11 | Source-linked research evidence and independent reconstruction have not been tested | GAP-05;GAP-09 | NEED-01;NEED-08;NEED-17 | Reconstruction effort and possible omitted context remain unmeasured | OUT-03;OUT-09 | VAL-02;VAL-05 | SRC01;SRC07;SRC13 |
| CHAIN-12 | Original laboratory correction authority and report version policy are unresolved | GAP-08;GAP-19 | NEED-13 | Research-version provenance could be misrepresented if source corrections are treated as researcher edits | OUT-03;OUT-09 | VAL-01;VAL-05 | SRC07;SRC09;SRC11 |

## Orphan and inference checks

- Every `NEED-01..NEED-20` maps to at least one gap and a proposed outcome; no need is automatically approved merely because linked to an approved project document.
- Every first-slice candidate finding has a source and an **epistemic class**: provider fact, project documentary decision, notebook-output uncertainty, user research hypothesis or policy unknown.
- `OWN-*` owner directives can constrain scope, but they are not scientific semantics, employment agreements, laboratory SOPs or rights permissions.
- Real user claims are absent. **This is an explicit material missing-evidence category**, not a silent `Validated` field.
- M2 and Track B needs are for dependency visibility only, not permission to prioritize or implement.
- **No requirements IDs, ERD, use cases, system context diagram, API or state machine are approved here.**

## Traceability cross-check process

When later observation contradicts a need: capture verbatim evidence, assess effects on gaps/chain/metrics, notify Product Owner, revise or retire need without editing prior historical evidence. Business Rules, BA-04 semantics and BA-05 example Decision Tables must be revisited with their original authority; never auto-propagate an unapproved rule.

Machine-readable records: `EVIDENCE_TO_NEED_TRACE.csv`, `BUSINESS_NEEDS_REGISTER.csv`, `GAP_AND_LIMITATION_REGISTER.csv`, and `OUTCOME_AND_VALUE_MAP.csv`.
