# BA-07 — Future Evaluation Protocol (NOT EXECUTED)

> **Status notice (5 November 2026):** BA-07 **analytical content is owner-approved conditionally**. These documents are the newly assembled archival package, which is **prepared for documentary review**. No user study, scientific validation, data permissions, software requirements, institutional To-Be, implementation approval or BA-08 work is implied. Historical “pending” wording in copied BA-06 sources refers to an earlier snapshot and is superseded by the current approval register.


## Prerequisite scientific and permissions gates

Before any real data study: obtain source-specific usage permission, institution/ethics and privacy review as applicable, an actual qualified microbiology reviewer, verified isolate-genome-AST identities for eligible cases, and a prospectively agreed scientific reference rubric and study-stop rules. The BA team does not grant any of these approvals.

## Sequenced validation activities

| Protocol | Planned work | Evidence to collect | Owner / reviewer | Status |
| --- | --- | --- | --- | --- |
| VAL-BA07-01 | Recent case user walkthrough | Actual user task and workflow, no leading feature claims | Research participant + PO | UNEXECUTED |
| VAL-BA07-02 | Competent O0 SOP baseline | Reproducible current-tools workflow on permissioned case | Researcher + qualified expert | UNEXECUTED |
| VAL-BA07-03 | Data and rights eligibility audit | Authorizations, identity, source labels, case inclusion/exclusion | Rights holder + AI/Data + domain | BLOCKED_ON_PERMISSIONS |
| VAL-BA07-04 | Expert adjudication rubric | Scientific reference outcomes, uncertainty and harm cases | Qualified microbiologist + PI | BLOCKED_ON_DOMAIN_REVIEW |
| VAL-BA07-05 | Matched case option comparison | Scientific accuracy, source reconstruction, cases excluded and error modes | Study lead + independent reviewers | NOT_RUN |
| VAL-BA07-06 | Independent reconstruction | Second reviewer reconstructs sources and bounded conclusion | Independent qualified reviewer | NOT_RUN |
| VAL-BA07-07 | Operating cost and adoption | Measured total time, review burden and costs per eligible case | Sponsor + operations + PO | NOT_MEASURED |
| VAL-BA07-08 | Misuse and report comprehension | Qualified users do not confuse research output with patient guidance | Domain + rights/legal + reader | NOT_RUN |

## Comparison methodology

- **Task basis:** actual, permitted isolate-level research cases, with inclusion/exclusion criteria pre-agreed. Report cases rejected because of identity, labeling, rights or insufficient context.
- **Alternatives:** strong baseline O0; evidence-justified I1; bounded M1 concept, not model prediction.
- **Participants:** researcher and reviewer(s) with relevant qualifications and confirmed permissions. Record training and familiarity to prevent bias.
- **Primary scientific guardrails:** correct evidence attribution, appropriate abstention for unavailable/ambiguous data, no unsupported confident classification or clinical claim.
- **Additional outcomes:** provenance recovery, independent repeatability, active effort, waiting, rework, end-to-end cost and report reader comprehension.
- **Study robustness:** counterbalance task order where possible; same permitted case material; adjudication independent of option labels if feasible; prospectively record missing cases and conflicts.
- **Stop conditions:** unauthorized source access; invalid isolate identity for stated claim; misleading clinical advice; lack of scientific reviewer or agreed rubric.

## Inherited BA-06 measurement definitions

| Metric | Purpose | Actual inherited evidence status |
| --- | --- | --- |
| MET-01 | Correct evidence-type attribution | PLANNED_NOT_EXECUTED |
| MET-02 | Scientific disposition adequacy | PLANNED_NOT_EXECUTED |
| MET-03 | Identity linkage audit resolution | BLOCKED_ON_DATA_ACCESS |
| MET-04 | Independent reconstruction success | PLANNED_NOT_EXECUTED |
| MET-05 | Essential provenance coverage | PLANNED_NOT_EXECUTED |
| MET-06 | Unsupported high-confidence claim rate | PLANNED_NOT_EXECUTED |
| MET-07 | Correct owner and authority attribution | BLOCKED_ON_AUTHORITY |
| MET-08 | Rights-cleared case ratio | BLOCKED_ON_RIGHTS |
| MET-09 | Active investigation time | PLANNED_NOT_EXECUTED |
| MET-10 | Total case lead time | PLANNED_NOT_EXECUTED |
| MET-11 | Incremental M1 versus O0 performance | NOT_RUN |
| MET-12 | All-in resources per reviewable case | NOT_MEASURED |
| MET-13 | Misinterpretation in report comprehension | NOT_RUN |
| MET-14 | M2 external generalization validity | BLOCKED_M2 |
| MET-15 | Track B denominator representativeness | DEFERRED_TRACK_B |

No baselines, targets, case counts, thresholds, effect estimates or statistical success statements have been invented. These must be prospectively agreed by the relevant owners before experiments; user approval of BA-07's *analysis* does not constitute protocol authorization.

## Hypotheses with evidence that might disconfirm the platform

| ID | Existing BA-06 hypothesis | Evidence that would refute it |
| --- | --- | --- |
| HYP-01 | Researchers are spending avoidable effort reconstructing evidence | Existing NCBI+SOP handles it with little friction |
| HYP-02 | A traceable M1 review improves scientific decisions | O0 achieves equal or better adequacy |
| HYP-03 | Provenance reconstruction is materially difficult today | O0 can reconstruct cases fully |
| HYP-04 | Identity join issues affect real candidate cases | Crosswalk resolves cohort with no comparable errors |
| HYP-05 | Current AST context is insufficient for some intended comparisons | Limited selection yields sufficient fully documented cases |
| HYP-06 | Reviewer sign-off needs explicit workflow | Single authorized research reviewer with SOP suffices |
| HYP-07 | Suitable permissioned evaluation data can be secured | Source limitations prohibit intended review operations |
| HYP-08 | An adopter can sustain maintenance and review effort | No entity has authority/resources; existing tools favored |
| HYP-09 | Research reports can avoid medical overinterpretation | Users confuse research findings with clinical guidance |
| HYP-10 | The appropriate product may be integration/no-build | M1 shows robust additive quality over O0 |

## Reporting template for later studies

Store `Case_ID` (de-identified where appropriate), source/permission reference, actor and verified authority, option, source data versions, inclusion/exclusion reason, original phenotype, derived genotype separately, scientific adjudication, abstention, duration, review work, rework, cost inputs, recipient comprehension, findings and deviation log. This is a **study capture proposal**, not an implemented schema or license grant.
