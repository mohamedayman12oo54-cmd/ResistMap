# Desired Business Outcomes & Measurement Framework

**Document classification:** Desk-derived Business Needs, Gaps & Impact Analysis — draft, owner review pending. **Not** a user research result, approved business requirement, scientific policy, software specification, commercial forecast, or permission to implement.

**Owner approval carried forward:** Product Discovery approved as a documentary baseline; BA-01 through BA-05 approved in their respective conditional scopes; BA-06 only authorized to begin. Current owner decision supersedes the *historical* "BA-06 not started" statements in archived BA-05 documents. BA-07 has not started.

**Caution on causality:** Published scientific data/tool limitations are not automatically validated user pain, and possible benefits are not realized benefits. Measured business impact and causal significance remain unknown.

## Outcomes are not implementation specifications

A true outcome answers *what a research stakeholder should be able to determine or achieve*. A screenshot, dashboard tab, RAG interface, LLM or notification is a solution hypothesis. BA-07 will only later assess future state/options if independently authorized.

| ID | Intended outcome | Recognition test | State |
| --- | --- | --- | --- |
| OUT-01 | Evidence-bounded scientific understanding | Researchers can accurately identify what is measured vs computational and its original source | CANDIDATE_VALUE |
| OUT-02 | Correct biological identity accounting | Independent isolate identity and linkage assertions are based on audited evidence | BLOCKED_DEPENDS_ON_DATA_AUDIT |
| OUT-03 | Traceable and reproducible research evidence | A second researcher can reconstruct scoped finding and source/version provenance | CANDIDATE_VALUE |
| OUT-04 | No forced conclusion from insufficient evidence | Non-comparable and missing-context cases produce appropriately limited dispositions | SAFETY_OUTCOME_TO_VALIDATE |
| OUT-05 | Avoid misleading clinical/predictive claims | Research reports do not appear to be patient treatment advice or proven M2 | PROJECT_SCOPE_BOUNDARY |
| OUT-06 | Decision ownership and review accountability | Reviewer, original lab, data owner and PI responsibilities are distinguished | UNVERIFIED_INSTITUTIONAL_POLICY |
| OUT-07 | Lawful, authorized evidence use | Only approved data operations/recipients occur in scoped research tests | LEGAL_RIGHTS_UNRESOLVED |
| OUT-08 | User task friction understood and if possible reduced | Measure whether target task is meaningful, frequent and less effortful without degrading quality | UNTESTED_VALUE |
| OUT-09 | Reproducible reviewer decisions and corrections | Versioned attribution and change history are understandable to independent expert | CANDIDATE_VALUE |
| OUT-10 | Defensible M1/O0 choice | An independent comparison justifies continue, integrate, pivot or no-build | VALIDATION_PLAN_ONLY |
| OUT-11 | Eligible reviewable case pool defined | Allowed linked cases satisfy predetermined provenance, completeness and quality conditions | UNTESTED_CASE_POOL |
| OUT-12 | Bounded responsible research communication | Source interpretations, research opinions and clinical reports are never presented as interchangeable | PROJECT_SCOPE_BOUNDARY |
| OUT-13 | M2 predictive claims supported if later authorized | Only independently audited labels and comparable validation could justify future M2 | BLOCKED_FUTURE_M2 |
| OUT-14 | Track B trends with defensible denominators if revisited | Only epidemiologically comparable site/time/population evidence may support future signals | DEFERRED_TRACK_B |

## Measurement catalogue: prior baseline + new quality measures

BA-03 defined ten measurement questions but none of their values was observed. BA-06 now maps scientific appropriateness, source integrity, reproducibility, work effort, funding and harm measures to explicit candidate outcomes. This does not imply that all are measurable under existing legal/ethics permissions.

| Metric | Indicator | Numerator / data | Denominator or scope | Baseline | Target status | Study status |
| --- | --- | --- | --- | --- | --- | --- |
| MET-01 | Correct evidence-type attribution | Correctly identified phenotype/genotype/prediction/report distinctions | Eligible evidence assertions across adjudicated cases | NOT_MEASURED | TBD_BEFORE_STUDY | PLANNED_NOT_EXECUTED |
| MET-02 | Scientific disposition adequacy | Eligible cases with appropriate bounded disposition and zero unsupported confident assertion | All predeclared eligible scored cases | NOT_MEASURED | TBD_BEFORE_STUDY | PLANNED_NOT_EXECUTED |
| MET-03 | Identity linkage audit resolution | Audited links supported by source proof within approved scope | Links assessed from permissible selected cohort | NOT_MEASURED | TBD_BY_AIDATA | BLOCKED_ON_DATA_ACCESS |
| MET-04 | Independent reconstruction success | Reviews fully reconstructable including source versions and uncertainty | Cases assigned for independent reproducibility check | NOT_MEASURED | TBD_BEFORE_STUDY | PLANNED_NOT_EXECUTED |
| MET-05 | Essential provenance coverage | Applicable source fields with accurate links/versions | All applicable, predeclared mandatory evidence fields | NOT_MEASURED | TBD_AFTER_FIELD_REVIEW | PLANNED_NOT_EXECUTED |
| MET-06 | Unsupported high-confidence claim rate | Adjudicated misleading confident assertions across cases | All scored model/review outputs | NOT_MEASURED | TBD_WITH_DOMAIN_RISK_TOLERANCE | PLANNED_NOT_EXECUTED |
| MET-07 | Correct owner and authority attribution | Review/correction/export steps attributed to authorized role | All adjudicated authority decisions in reviewed cases | NOT_MEASURED | TBD_INSTITUTION | BLOCKED_ON_AUTHORITY |
| MET-08 | Rights-cleared case ratio | Case datasets with written authorization for each proposed operation | All proposed study cases/operations | NOT_MEASURED | ALL_OPERATIONS_MUST_BE_AUTHORIZED | BLOCKED_ON_RIGHTS |
| MET-09 | Active investigation time | Sum measured active working minutes across process actions | Number of completed eligible cases | NOT_MEASURED | TBD_AFTER_BASELINE | PLANNED_NOT_EXECUTED |
| MET-10 | Total case lead time | Elapsed time between approved case start/end event | Eligible completed cases | NOT_MEASURED | TBD_AFTER_BASELINE | PLANNED_NOT_EXECUTED |
| MET-11 | Incremental M1 versus O0 performance | Difference in agreed outcome under M1 vs O0 | Same eligible cases by counterbalanced workflow | NOT_MEASURED | TBD_PRESPECIFIED | NOT_RUN |
| MET-12 | All-in resources per reviewable case | Attributable compute/storage/review/setup/support expenditure | Number of properly eligible, completed research cases | NOT_MEASURED | TBD_BY_BUDGET_OWNER | NOT_MEASURED |
| MET-13 | Misinterpretation in report comprehension | Readers wrongly treating research output as clinical advice/proven prediction | Tested readers in approved comprehension sessions | NOT_MEASURED | TBD_WITH_SPECIALISTS | NOT_RUN |
| MET-14 | M2 external generalization validity | Prespecified held-out performance and calibration on independent eligible data | Scientifically appropriate stratified study cohort | NOT_MEASURED | TBD_AIDATA_DOMAIN | BLOCKED_M2 |
| MET-15 | Track B denominator representativeness | Eligible comparable period/site/population records | Defined sampling frame and denominators | NOT_MEASURED | TBD_SURVEILLANCE_OWNER | DEFERRED_TRACK_B |

## Study design requirements to **agree**, not executed

- The denominator is **eligible cases**, with exclusions and biological independence controlled by a domain-approved rule.
- Independent adjudicator(s) and tie-break procedure **must exist before** cases are scored.
- Establish an error taxonomy: false comparable, invented AST, wrong clinical interpretation, unauthorized sharing, missing source attribution, unverified link, harm through unwarranted certainty.
- Freeze O0 version, M1 candidate workflow, instructions, and counterbalanced case order before comparing.
- Publish all predeclared measures including non-significant differences and adverse cases; do not cherry-pick.
- Scientific harm endpoints must be examined separately and never averaged into speed gains.
- Numeric effect thresholds, power, confidence intervals and sample size belong to authorized evaluators; **all TBD**.
- For `MET-14` M2 and `MET-15` Track B: **blocked/deferred**, even metric design needs qualified owners.

## Minimal result recording fields (future)

`study_id`, `permission_record`, `case_id`, `independent_biological_unit`, `eligibility_reason`, `arm`, `tool_and_source_versions`, `case_order`, `observer`, `reviewer`, `original_AST_context`, `quality_decision`, `harm_flag`, `active_seconds`, `waiting_seconds`, `denominator_membership`, `missingness`, `report_reconstructable`, `cost_resources`, `dispute_resolution`, `consent_basis`.

Do not create real patient-linked records from this draft template without prior approval.
