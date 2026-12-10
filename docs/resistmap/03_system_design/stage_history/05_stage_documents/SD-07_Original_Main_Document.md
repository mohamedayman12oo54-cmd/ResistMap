# ResistMap — SD-07 Security, Quality Attributes & Operational Design

**Document ID:** RM-SD-07-001  
**Version:** 1.0 | **Date:** 2026-11-09 (Africa/Cairo)  
**Stage:** SD-07 of 09 — COMPLETE FOR DOCUMENTARY REVIEW; NOT IMPLEMENTATION READY  
**Authorization:** Product Owner accepted SD-06 documentation and authorized SD-07 only. No domain, legal, requirements, scientific or implementation approvals are inferred.  
**Status:** PROPOSED / OPTION-NEUTRAL QUALITY & OPERATIONS DESIGN.

## 1. Executive result

The principal security and quality problem in ResistMap is **misplaced authority and lost scientific provenance**, not merely the choice of authentication mechanism. A source observation is not an accepted biological identity; a researcher note is not a laboratory correction; a report draft is not permission to disclose; a timed-out integration is not evidence of failure or success. Quality controls must keep these distinctions visible in **O0, I1 and conditional M1**.

The minimum defensible near-term direction is *no new platform commitment*: test existing tools/SOP (O0) with lawful real research cases; document measured pain; consider the smallest I1 correction; pursue M1 only with validated incremental benefit and real operational ownership. No cloud account, IAM, database, retention period, uptime/latency SLA, incident notification commitment, hosting region, backup interval, RTO/RPO, encryption standard or budget is approved by this document. Such controls are **candidate discussion items**, not selected configurations.

## 2. Inputs and provenance

1. **Authoritative documentary baseline:** Product Discovery v1.2, final Business Analysis v1.0 and `HANDOFF_ONE_PAGE.md`; formal separate Final BA cross-stage audit remains unexecuted if requested.
2. **Approved design-stage analysis:** SD-01 Drivers (13); SD-02 context/options; SD-03 identity/provenance; SD-04 six conditional M1 logical blocks; SD-05 runtime (13 walkthroughs, 18 proposed exchanges); SD-06 ten semantic contract families, 13 failure modes, 9 orthogonal outcome dimensions.
3. **Skill:** `system-design-skill/SKILL.md` — adaptive, scenario-driven, risk-proportionate quality analysis, not a prescribed technology template.
4. **Source warning:** 62,385 metadata rows; 195,795 AMR rows; 6,983 crosswalk rows; 1,370 collided metadata ID strings; 1,282 unmatched AMR IDs / 21,991 unmatched AMR rows. These are inherited source-audit findings, **not** re-run measurements, and do not establish isolate cardinalities. Genome IDs are opaque; no auto numeric/zero-trim repair. Source sequences or resistance gene features are not in the inspected CSV archive; no M2 model is authorized.
5. **Governance:** 66 requirements remain draft/unapproved, 32 BA acceptance cases unexecuted, 12 authority gates unresolved, 39 proposed changes unapplied, 22 data issue candidates separately tracked and 21 data requirement deltas not merged.

## 3. Scope and deliberate exclusions

**In scope:** security and misuse boundaries, data minimization, source integrity, scientific communication safety, provenance fidelity, option-specific operational burden, recoverability questions, proposed quality scenarios, threat/abuse screening, responsibilities and test/evidence plan.

**Out of scope:** operational cybersecurity certification, production threat-model signoff, actual penetration testing, measured reliability, provider SLA, signed data processing agreement, IAM implementation or role permissions, current user tenancy model, approved cloud/data residency, retention/deletion schedule, approved monitoring stack, CI/CD deployment pipeline and clinical/surveillance alerting. Predictions (M2) are blocked; Track B deferred.

## 4. Security and trust boundaries — protect meaning before choosing tooling

- **Researcher ↔ evidence:** the researcher may request/interpret only within genuine permission. A technically accessible dataset is not automatically permitted for any purpose, host, redistribution or export.
- **Provider/lab ↔ internal investigation:** original source holds authoritative claims and amendments. Copying the export does not make ResistMap owner of AST findings or introduce a correction workflow.
- **Raw ID ↔ inferred join:** exact string identity and provenance are necessary, not sufficient, to prove distinct biological sample relationships. Preserve collisions, ambiguity and mismatched sources.
- **Scientific contributor ↔ source authority:** notes, disagreement and lab changes are independent; reviewer appointment, approval and signatures are unconfirmed.
- **Draft ↔ external recipient:** separate processing/use permission from export/disclosure and scientific/institutional signoff. Unknown means stop transfer, not allow.
- **Control plane ↔ evidence plane (candidate distinction only):** metadata about rights, versions and checks must not silently mutate original evidence; a production authorization model is TBD.

See `SD07_Trust_and_Authority_Boundaries.svg`; the diagram is a **conceptual trust map**, not system topology or confirmed identities.

## 5. Scenario-based quality attributes

`SD07_Quality_Scenarios_16_CANDIDATE.csv` defines 16 proposed scenarios with event, design-intended response, validation method, owner/gate, option applicability and **`Numeric_Target=TBD_OWNER_AND_BASELINE`**. They address rights-first intake, collisions, AST/MIC preservation, source versus reviewer authority, disclosure, reconstruction, unknown side effects, outages, disagreements, minimization, version drift, recovery, option cost, research-only messaging, revocation and the absence of measured performance targets.

**Priority interpretation, not authorized priority:** rights misuse, biological misidentification, unjustified AST reclassification, illicit disclosure and loss of source lineage have the highest potential *consequence* and merit early review; assigning a business priority or numeric risk score must wait for its owner. Reliability/availability/response-time claims must be defined through workloads and human expectations: what source, number of records, number of simultaneous reviewers, tolerated downtime, failure consequence, and existing O0 effort? No arbitrary 99.9%, 200 ms or RPO was assigned.

**Security versus privacy:** O0 notebooks and shared files may already create exposure, while M1 adds identity, logs, hosting, backup and role governance burden. Security design must apply to every option—not claim that "no build" equals "no risk."

## 6. Threat and misuse screening

The 10 `SD07_Threat_and_Abuse_Cases_10.csv` entries cover unauthorized source use, release/re-identification, ID merges, MIC/SIR reinterpretation, reviewer impersonation/authority confusion, release/correction drift, malicious imported artifacts, uncertain side effects, unsafe backups/retention, and clinical/prediction scope creep. This is **initial misuse screening**, not a completed STRIDE assessment, vulnerability scan, PIA/DPIA, or threat-model signoff. Each candidate safeguard needs an actual authority and implementation option to be evaluated against.

For code or data integrations later, assess threat exposure based on the actual input format, execution environment, external endpoint, credentials, user population, retention boundaries, malware exposure and transfer paths. In particular, do not conclude that downloaded public research files may be redistributed freely, and do not assume encryption or hash checks alone establish rights.

## 7. Reliability, recoverability and failure semantics

- **Not found** applies only to searched release/scope; **unavailable** means access failure; **unverified** means no sufficient basis for a claimed association; **denied/unknown rights** means no authorization. They must never collapse to one generic "failed" state.
- An interrupted action has an **intent**, an **attempt**, and an **independently observed outcome**. Before a potentially irreversible retry, reconcile what happened. Exactly-once semantics and automatic retry policies are not justified without provider behavior evidence.
- In an outage, preserve qualified prior evidence with source version and retrieval context; do not claim the source record disappeared or is current.
- Recovery strategy follows actual storage and rights constraints. Define permitted backup copies, loss tolerance, human reconstruction cost, retention and deletion authority **after** option and legal data scope are selected.
- Logs should support incident reconstruction with least sensitive data necessary and approved access/retention; full AST/host content in routine logs is not assumed.

See `SD07_Operational_Stop_Conditions.svg` for non-executable stop/continue reasoning.

## 8. Option-specific security/operations strategy

| Option | Minimum candidate security and operations posture | Key risk | Validating evidence |
|---|---|---|---|
| O0 | Controlled source rights SOP, versioned permitted notebook inputs, separate scientific notes and report-sharing check | Human omissions and drift | Run actual permitted end-to-end cases; time tasks; independent reproduction and disclosure review |
| I1 | Apply only a small proven safeguard to O0, measure change in error/effort and continuing maintenance | Small helper becomes unmaintained hidden platform | Before/after same-case evidence; named maintainer |
| M1 | If selected, logically separate case/evidence/identity/science/review/output and define minimum identity, incident and backup controls | Hosting, access management, cyber risk, data rights, ongoing operations | Real institutional ownership, licensed use, workload and cost, user comparison, tested quality controls |

No microservices, Kubernetes, cloud provider, message broker, distributed tracing, SIEM, enterprise SSO, global multi-tenant authorization, or secret management product is imposed now. If an executable application is eventually chosen, select the simplest supported mechanism that satisfies subsequently approved security and quality scenarios. **No-build can remain the result.**

## 9. Operational responsibilities and minimum control questions

`SD07_Operational_Controls_12_CANDIDATE.csv` separates owner confirmation from suggested practice. Real institutional policy must answer: who may access what under which lawful research purpose, who can revoke rights, who authorizes report recipients, who corrects lab observations, who manages incident evidence, who maintains scripts or application, and how support/recovery is funded. Source and research rights may vary across datasets and agreements; there is no global permission implied by the term *public data*.

Propose only if approved: source inventories and provenance manifests, restricted sharing of original datasets, manual review of report recipients, source-version and review-note attribution, auditable change record, dependency update discipline and recovery tabletop. These are **methods to evaluate**, not prescribed platform features.

## 10. Measurement and test plan — no false pass claims

| Category | How to test later | Necessary owner/evidence | Current status |
|---|---|---|---|
| Rights / privacy / disclosure | Rights-holder review, recipient-specific negative transfer, source-scope check | Rights holder, steward/legal | NOT EXECUTED |
| Identity & scientific fidelity | Collision corpus, compound MIC and contradictory AST replay | Bioinformatician, microbiologist, original lab | NOT EXECUTED |
| Access & impersonation | Role delegation and unauthorized-note/change scenario on selected environment | Institution/security and source authority | NOT EXECUTED |
| Provider failure | Outage, timeout, partial retrieval and uncertain-side-effect simulation | Source contract owner and ops | NOT EXECUTED |
| Reconstructability | Independent replay with source/release and tool versions | AI/Data and research reviewer | NOT EXECUTED |
| Performance / recovery | Workload + user-observed acceptable response and RTO/RPO | Product Owner, operations, users | BASELINE/TARGET TBD |
| Cost and operations | Case-matched O0/I1/M1 user effort, budget and maintenance burden | Product Owner and engineering | O0 REAL-USER STUDY NOT EXECUTED |

The inherited **32 BA acceptance scenarios remain NOT_EXECUTED**. This document does not carry out tests or certify compliance. It creates candidate verification intents and preserves dependency/owner information.

## 11. No-go holds and decisions that SD-07 cannot make

- **GATE-01:** research-only intended use and communications signoff pending.
- **GATE-02:** access, processing, hosting and export rights unconfirmed.
- **GATE-03:** isolate/genome/AST linkage cohort not independently verified.
- **GATE-04:** AST/MIC/SIR comparability rubric not approved.
- **GATE-05:** reviewer authority/delegation not confirmed.
- **GATE-06:** no fair measured option selection.
- **GATE-07:** real-user baseline missing.
- **GATE-08:** requirement/validation work unexecuted.
- **GATE-09:** predictive / operational alert scope excluded pending approval.
- **GATE-10:** scientific/institutional reporting authority unresolved.
- **GATE-11:** operating/legal/provider dependencies still unconfirmed.
- **GATE-12:** upstream BA proposed changes not applied.

These are *interpretive summaries* of the unchanged inherited `SD07_Authority_Gates_12_UNCHANGED.csv`; they do **not** alter statuses. There is no authorization to execute implementation, process unpermitted data, release an external report, label a biological isolate, or perform clinical activities.

## 12. Risk and decision disposition

**Candidate high-consequence issues** (not assigned scores): rights breaches; unauthorized sharing; erroneous biological claims; opaque ID merge; MIC/SIR overinterpretation; source release supersession confusion; malicious or malformed file import; unattributable reviewer notes; inability to reconstruct evidence; failed recovery with excessive or unlawful backup copies; unsupported ongoing operations; uncontrolled product expansion into clinical/predictive scope.

**Recommended design posture:** document independent authority decisions and retain no-build option; minimize irreversible choices; require provider, user and expert validation before selecting a runtime. Future technical ADRs must record selected option and rationale, data/review owner, security baseline, authorized processing scope, workload, availability and backup requirements, and operational support obligation. No ADR choosing technology is issued by SD-07.

## 13. Readiness for SD-08 and final handoff

**Ready for SD-08 (architecture validation planning and tabletop review):** quality scenarios are expressed, security/trust and operator boundaries are distinguished, O0/I1/M1 operational effort can be evaluated without preselecting the answer, adverse scenarios are identified, governance dependencies and baseline preservation are explicit.

**Not ready for implementation:** scientific joins and AST policies unvalidated; genuine rights and reviewer delegation unconfirmed; source/recipient operations not approved; real-world benchmarks missing; workloads, security compliance and thresholds unset; acceptance cases unexecuted. SD-08 must test architectural *reasoning* and traceability, not claim that future system performance/security has been demonstrated.

**Owner acceptance requested:** accept SD-07 as complete documentary analysis only; do not treat this acceptance as approval of M1, source integrations, access control policy, cloud hosting or operating budget. SD-08 begins only with separate owner authorization.

## 14. QA / appendix map

- `SD07_Quality_Scenarios_16_CANDIDATE.csv` — exact stimuli and test intents, targets intentionally TBD.
- `SD07_Threat_and_Abuse_Cases_10.csv` — preliminary threat surface/abuse cases.
- `SD07_Operational_Controls_12_CANDIDATE.csv` — owner-sensitive operational questions and candidates.
- `SD07_Option_Security_Operations_Comparison.csv` — cost/risk differences across all three options.
- `SD07_Requirements_66_UNCHANGED.csv`, `SD07_BA_Acceptance_32_UNEXECUTED.csv`, `SD07_Authority_Gates_12_UNCHANGED.csv`, `SD07_Drivers_13_UNCHANGED.csv`, `SD07_Contract_Catalogue_10_UNCHANGED.csv` — inherited traceability without status mutation.
- `SD07_Requirement_Quality_Mapping_66.csv` and `SD07_Acceptance_Coverage_32.csv` — documentary coverage aids, not completed tests.
- `SD07_Trust_and_Authority_Boundaries.(dot|svg|png)`, `SD07_Operational_Stop_Conditions.(dot|svg|png)` — candidate non-executable views.
- `PACKAGE_QA.json`, `SHA256_MANIFEST.csv` — integrity and source-preservation checks.
