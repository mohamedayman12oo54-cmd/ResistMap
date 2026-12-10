# ResistMap — SD-06 Interfaces, Integration Boundaries & Semantic Contracts

**Document ID:** RM-SD-06-001  
**Version:** 1.0 | **Date:** 2026-11-09 (Africa/Cairo)  
**Stage:** SD-06 of 09 — COMPLETE FOR DOCUMENTARY REVIEW; NOT IMPLEMENTATION-READY  
**Authorization:** The Product Owner approved SD-05 documentation and explicitly requested SD-06. **This is design-stage authorization only.**  
**Design maturity:** CONTRACT SEMANTICS CANDIDATE / NO SELECTED TRANSPORT, PROVIDER CONNECTOR, DATABASE, ENDPOINT, OR DEPLOYMENT.

> **Primary finding.** The correct interface boundary is the difference between a *source claim*, an *unverified possible association*, an *expert annotation*, a *source-authoritative correction*, and an *authorized disclosure*. These must not become one unqualified result or a single global `approved` flag. This document proposes **information-exchange meanings** for all three options; it does **not** select M1 or define live APIs.

## 1. Executive disposition: what is and is not decided

SD-06 provides a bounded framework for testing whether source-attributable evidence can move between *responsibilities* without losing original strings, rights context, contradictory observations, reviewer authority, and the distinction between availability and certainty. The recommended near-term implementation posture is **no implementation commitment**: first test O0 with real authorized research cases; if a measured problem remains, test an I1 change; assess M1 only if its additional coordination value justifies its security, operating and scientific governance burden.

**What SD-06 may produce:** conceptual actor-to-responsibility exchanges, minimum semantic evidence shapes, independent outcome dimensions, human/source authority boundaries, failure and ambiguous-outcome analysis, retriability conditions for *possible future* integrations, test intents and traceability.

**What SD-06 may not decide:** REST/GraphQL/FTP/scheduled sync; API routes, HTTP codes, JSON schema or provider-specific access method; source ID canonicalization; ERD/multiplicity; IAM roles; signed scientific statements; automatic source correction; MIC scalarization or S/I/R conversion; new training labels, genomic prediction or early warning; operational export; fixed idempotency keys; throughput/latency targets; retention and hosting; selected O0/I1/M1 and implementation approval. None of the 66 draft requirements becomes approved by this package.

**Option-neutral is not option-identical:** O0 may satisfy each contract as an SOP/notebook/reference checklist; I1 might add one tightly defined helper; M1 may coordinate the same meanings in six conditional logical blocks (`M1-L01` … `M1-L06`). Contracts describe *information relationships*, not mandatory services or digital transports. [SRC-08–13]

## 2. Source authority and change discipline

**Documentary precedence:** PD v1.2 + BA v1.0 final/overlay baseline first; SD-01–05 are accepted *design-analysis interpretations*; October 2026 original proposal remains historical vision, not approved functionality; `system-design-skill.zip` controls method, not domain science. See `SD06_Source_Index.csv` for exact source artifacts and provenance. [SRC-01–14]

**Specific upstream evidence retained without reinterpretation:** metadata 62,385 rows; AMR export 195,795 rows; SRA/name crosswalk 6,983 rows; 1,370 collided metadata ID strings; 1,282 unmatched AMR IDs covering 21,991 rows; no trustworthy automatic zero-trim/numeric Genome ID repair. Missing/mixed AST phenotypes, compound MIC values (`<=8/4`), absent standards or standard years, and unavailable genomic sequence/feature inputs prevent a sound predictive contract. These are *prior audit observations about specific source exports*, not newly measured SD-06 counts, distinct isolates or validated biological labels. [SRC-01,SRC-02,SRC-10]

Original authority holds (all remain open): `GATE-01 NOT_SIGNED; 02 NOT_CONFIRMED; 03 NOT_EXECUTED; 04 NOT_APPROVED; 05 NOT_CONFIRMED; 06 NOT_SET; 07 NOT_EXECUTED; 08 NOT_EXECUTED; 09 EXCLUDED_PENDING_APPROVAL; 10 NOT_CONFIRMED; 11 NOT_CONFIRMED; 12 PENDING_39_PROPOSALS`. Product Owner progression of SD-01–SD-06 does **not** mutate these domain/business-authorization decisions. The 151 inherited issue records retain their statuses; 22 potential data issue records and 21 data requirement deltas remain candidate; 39 BA change proposals remain unapplied. The separate Final BA Cross-Stage Audit, if requested, is not substituted for by this stage.

## 3. Design of interface *meanings*, not transports

A semantic contract asks what another participant can *legitimately learn or rely upon* from an exchange, what evidence it must carry to make that meaning reconstructable, and which authority can validate it. This is different from choosing the channel or physical representation. Each candidate contract in `SD06_Contract_Catalogue_10_CANDIDATE.csv` contains: upstream SD-05 interactions and runtime scenarios; option applicability; proposed authority owner (none appointed); minimal meaning of input and output; dangerous inference to avoid or stop response; related BA authority gate and SD-01 driver; validation evidence needed; and **`CANDIDATE_UNAPPROVED` / `NOT_SELECTED` / `NO` implementation authorization**.

A later technical contract may have versions and identifiers, but these are **NOT** specified now as live fields. The following is a *documentary reference checklist*, not a DTO, canonical schema or validated provider grammar:

- **Original evidence locator:** provider name/namespace, exact raw identifier string, original export or release information if actually known, source row/document location, retrieval or audit evidence, and reference to applicable source rights. Missing information remains missing.
- **Identity claim:** separate original source references, exact relation being *proposed*, supporting and contradicting evidence, collision/unmatched uncertainty, identity-assessment owner and review source. Never elevate text equality to a confirmed biological isolate.
- **AST/MIC observation:** original raw string and recorded category (if present), assay/measurement context, units/comparator *only when explicit*, original method and testing standard/year *if available*, underlying source/release and distinct dates with date type. Do not infer a test event key or scalar MIC.
- **Scientific note:** cited original evidence/release and interpretation question, author assertion, observed note or dissent, and separately verifiable delegation when one is actually supplied. A note is not a source correction or institutional signoff.
- **Potential disclosure:** purpose and intended recipient, source-rights evidence for the exact data/use, separately sourced scientific approval if required, and the explicit disposition from authorized stakeholders. Missing decisions prohibit treating a request as permission.

An absent property means `unknown/not provided` in the design analysis; it is **not** an instruction to auto-fill, drop the record or impute a standard.

## 4. Contract-by-contract design rationale

| Candidate | Exchange meaning | Crucial separation | Source gate |
|---|---|---|---|
| **CT-01** Research context & use basis | A question and source-use request | Asking ≠ possessing processing rights | GATE-01/02/05/07 |
| **CT-02** Source reference & evidence | Exact original record/release evidence | Record found ≠ verified biological isolate; unavailable ≠ absent | GATE-02/03/11 |
| **CT-03** Candidate identity | Qualified investigation of competing associations | String match ≠ unique isolate | GATE-03/04 |
| **CT-04** Original AST & dates | Raw source AST/MIC plus available context | Measured string ≠ interpreted susceptibility label; date types differ | GATE-03/04/09/10 |
| **CT-05** Review annotation | Attributed note/dissent on cited evidence | Review note ≠ qualified signoff, correction or policy | GATE-01/04/10 |
| **CT-06** Source correction | Original authority's old/new claims and dependent-note impact | Researcher's edit ≠ source lab correction | GATE-03/04/10/11 |
| **CT-07** Draft & disclosure | Report draft, rights review and qualified science permission | Draft/review ≠ external disclosure | GATE-01/02/05/07/10 |
| **CT-08** Repeated attempt / external status | Distinguish observed action outcome from timeout/unknown | Duplicate *click* ≠ duplicate *scientific observation* | GATE-02/03/11 |
| **CT-09** Option evaluation | Same-case comparative evidence for O0/I1/M1 | Beautiful M1 design ≠ proven value or build authorization | GATE-05/06/07/08 |
| **CT-10** Scope rejection | Clear research-only boundary | Out-of-scope request ≠ M2 prediction or Track B signal | GATE-01/07/09 |

All ten are **proposed conceptual families**, deliberately grouped from the 18 SD-05 interactions to avoid 18 new independently owned services or artificial technical interfaces. Their mapping is exhaustive in `SD06_SD05_Interaction_Trace_18.csv`, but coverage is not validation. [SRC-12,SRC-13]

### 4.1 CT-02/CT-03: identity and source evidence

Suppose two metadata rows share the same `Genome ID` string in an existing export while an AMR row uses a different opaque identifier. A conceptual exchange may show the two *original claims*, the unmatched record, and their specific release context; it cannot pass a `verified_isolate_id` inferred by trimming, decimal conversion, name matching or a crosswalk line. The next legitimate activity is a separate source-level re-export and qualified biological linkage review. If the provider is unreachable, `source unavailable now` differs from `record definitively absent` and from `source identifier invalid` (none asserted without evidence). [SRC-01,SRC-02,SRC-10]

### 4.2 CT-04: AST observation fidelity

If a source measurement is `<=8/4`, the exchange should reproduce that **raw original text** with whatever unit, lab method and standard/year the source explicitly provides. A downstream consumer must not assume it equals `8`, strip `/4`, or derive a S/I/R class. The absence of phenotype means *missing in this record*, not susceptible. Conflicting source phenotypes remain two observations until a qualified lab/microbiologist establishes comparability and origin. Independent sample/AST test/release dates retain their event types; none becomes an unqualified chronological x-axis. [SRC-02,SRC-10]

### 4.3 CT-05/CT-06: annotation, correction and disagreement

A researcher may state a question; a microbiologist may write a qualified scientific assessment *if properly appointed*; the source lab/curator separately owns original AST corrections; institutional report signoff is another decision. Candidate record-of-note semantics preserve who asserted what, which source version they examined, and whether reviewers disagree. A source release amendment should keep old/new references and ask what opinions need reassessment; it must **not** silently rewrite past notes, assert an approved invalidation workflow, or claim an automatic provider correction feed. [SRC-03,SRC-04,SRC-12]

### 4.4 CT-07: disclose only on separately verified authority

Consider a draft research summary with carefully qualified results. A legitimate research note does not grant redistribution of source-host metadata, and permission to use a file for analysis is not necessarily permission to publish it or send it to a third party. The candidate contract distinguishes **purpose**, **recipient**, **data scope**, **data-source-specific rights** and **scientific/institutional signoff**. Unknown, denied, or unverified disclosure must *not* emit an outbound transfer. This is a design stop condition, not a claim that any institution already applies a specific clearance workflow. [SRC-03,SRC-04]

### 4.5 CT-08: duplicate and unknown-outcome handling

An interrupted attempt might leave no action, a completed action or a side effect that cannot yet be verified. Without a *selected* provider and proven side-effect/transport contract, no retry interval, idempotency key, exactly-once delivery, duplicate suppression policy, recovery time or API status code is defensible. The safe design intent is to preserve the distinction between user intent, the attempt and independently observed outcome, and require reconciliation prior to reattempting a potentially irreversible side effect. A repeated user click is not evidence that two AST observations represent one lab test. [SRC-12,SRC-13]

### 4.6 CT-09/CT-10: no-build comparison and scope boundaries

Evaluation exchange should allow the same lawful case(s), comparable expert adjudication and transparent human effort/cost across O0/I1/M1. O0 with an SOP and reproducible notebook may win. An AI model endpoint, genomic classifier, prediction target, surveillance alert, real-time data feed or medical recommendation is **not** a current candidate interface. The historical original proposal is not an authorization for these capabilities. [SRC-03,SRC-04,SRC-10]

## 5. External boundaries — no implicit real integration

`SD06_External_Boundaries_6.csv` inventories **six semantic external boundaries**, explicitly not confirmed connectors or permission to reach a provider. This distinction prevents an external authority box in a context diagram from becoming a fabricated API specification.

- **BV-BRC and SRA exports:** source snapshots in the feasibility audit. They are not proof of public API access, valid biological joins, continuing availability or redistribution rights.
- **Original AST laboratory/curator:** owns observations, method/time provenance and authentic source corrections. No data push/webhook is assumed.
- **Qualified bioinformatician/microbiologist/PI:** might be requested to review, not automatically appointed as system users or signing authorities.
- **Institutional steward/legal/rights holder:** determines actual use, privacy and disclosure permission. Research UI cannot create that authority.
- **NCBI/CARD and other historical sources:** possible later contextual evidence, not available sequence/features nor a configured integration by virtue of being named in the proposal.

**Engineering if a future data-source integration is authorized** (no implementation choice now): document permitted purpose and scope; provider namespace, exact record identity and version/release guarantees; source-of-truth for corrections; supported retries and side effects; authentic error/availability semantics; rate/cost obligations; preservation of origin; transport/security requirements; deletion/revocation/report restrictions; expert acceptance tests. If unknown, **stop at a candidate interface description** instead of guessing.

## 6. Failure, ambiguity and independently meaningful status

`SD06_Failure_and_Uncertainty_Matrix_13.csv` defines 13 **candidate design review** situations, not error codes. `SD06_Outcome_Dimensions_9.csv` separately describes source availability, rights, identity, AST evidence, review, disclosure, action outcome, correction version and scope. These are *orthogonal concerns*: a source can be available while its biological identity is unverified; an expert can record a note while disclosure remains forbidden. Do **not** build one giant linear state machine, a workflow engine, or a single `approved` boolean from this table.

**Negative/uncertain outcomes are distinct:**

| Observed condition | Meaning that may be recorded | A statement that is **not** justified |
|---|---|---|
| Original source record absent from currently searched file | Not found **in that checked release/scope** | No such biological sample exists anywhere |
| Provider unreachable during an attempt | Unavailable / retrieval unknown | Source row was deleted or never existed |
| Request timeout after possible side effect | External outcome unverified | Delivery or mutation definitely succeeded or failed |
| Multiple exact opaque IDs/text collisions | Candidate ambiguity | Same or different isolates conclusively established |
| Missing method/standard or compound MIC | Comparability not established | Clinically resistant/susceptible by implicit rule |
| Research review note exists | Human comment attributed to claimed author | Institutionally validated signoff |
| Data use or external disclosure uncertain | Permission unresolved | Approved because no denial recorded |
| Source correction reported | New source claim/release should be examined | Researcher's prior interpretation overwritten as fact |

No numeric thresholds, SLA, automatic alerting or error code taxonomy has been approved or created.

## 7. Contract versioning and evidence lineage — semantic safeguards

Versioned evidence means *attribution*, not full event sourcing. A possible future exchange must be able to distinguish: source record context; **source release/version** versus tool/code transformation version; observation date versus retrieval date versus source correction date; review note date versus AST test date; old vs revised source claim; and original vs reconstructed output. The right level of storage, representation and retention is **TBD** pending rights, verified source contract and real-option selection.

- A *new provider release* does not necessarily invalidate an earlier scientific observation; a qualified specialist must review material changes.
- A *different lab measurement* does not automatically supersede a previous test just because the antibiotic string matches.
- A *different data representation of an opaque ID* is not proof of identity correction; preserve the original and demand authoritative evidence.
- A *new report draft* does not inherit prior disclosure authorization automatically; the permitted purpose/recipient/data extent must be confirmed.
- A *tool rerun* must document relevant version and source inputs to substantiate reproducibility, without inventing a data retention policy.

## 8. Option-specific minimum viable exchange approaches

| Option | Proportional mechanism to **evaluate** | Decision boundary |
|---|---|---|
| **O0** — existing tools + SOP | Source reference checklist, rights-first case instructions, notebook trace cells and separate qualified human notes. | May meet the need without a new executable integration. |
| **I1** — narrow observed improvement | Add only a proven missing aid (for example, explicit provenance checklist or annotation aid) to O0. | Do not add M1-like platform concepts unless measured. |
| **M1** — evidence-first coordination (conditional) | Candidate logical collaboration between `M1-L01` case, `L02` evidence, `L03` identity, `L04` scientific view, `L05` review, `L06` output. Prefer initially one deployable if selected. | Six blocks are responsibilities, not six microservices; actual APIs, data ownership, IAM and runtime remain TBD. |

These approaches are illustrative evaluation hypotheses, not a selected solution or approved data processing design. [SRC-08–13]

## 9. Validation readiness — what passing means in this phase

**Documentary checks that can be executed now:** coverage of 18 source interactions / 13 runtime walkthroughs / 32 BA acceptance cases / 66 draft requirements / 13 architecture drivers / 12 authority gates / 14 SD-04 negative prompts; unchanged originals; diagram-source integrity; no invented endpoints; option-neutral concerns; explicit uncertainty and provenance; no unauthorized disclosure semantics.

**Checks still unexecuted:** provider full-text re-export; authentic rights/use and transfer approval; actual API/provider interface discovery; original lab and qualified microbiologist AST interpretation; bioinformatician source/identity validation; real institutional review delegation; user study O0/I1/M1; 32 BA acceptance executions; 15 SD-06 adversarial contract test intents; actual reliability/security, retention and cost tests; agreed quantitative thresholds; selected runtime/stack. These **remain open** even when coverage registers are complete.

Suggested future validation: a lawful and source-bounded dataset with curator confirmation; compare original vs displayed source strings byte-for-byte, verify no ID mutation, include compound/censored MIC and missing standards, observe rights-denial and unresolved identity case flow, provoke unavailable sources and ambiguous attempts, and compare report/disclosure controls using independently obtained authority evidence. Domain scientists validate scientific meaning; institution/legal validates rights and delegation; QA reports what actually ran. No synthetic thresholds are invented.

## 10. Explicit hold points and decisions (proposed owners, not appointed)

See `SD06_Decision_and_Holds.md` and preserved authority register. The design-stage recommendations here are limited to **separation of semantics** and **not committing to interfaces or integrations**. Key independently owned decisions:

1. **Source identifiers and provider retrieval:** original export/release/namespace, exact identifier equality, full-text recovery and permission to access. Qualified source provider + AI/Data/bioinformatician; `GATE-02/03/11`.
2. **AST semantics:** verified observation event and testing method/edition; original source lab + qualified microbiologist; `GATE-04`.
3. **Institutional rights, role and output policy:** actual rights holder, PI and legal/steward signoff; `GATE-01/02/05/10`.
4. **Operational error/retry semantics:** only after a specific lawful integration and provider guarantees are chosen; operations and provider; `GATE-02/11`.
5. **O0/I1/M1 scope, workload and requirements:** real user evidence, measured process, approved BA/PO signoff; `GATE-05/06/07/08/12`.
6. **Prediction and surveillance:** M2 blocked and Track B deferred until separate authorized scientific product/AI work; `GATE-09`.

No authorization has been supplied to close any of these. Design-stage approval only admits continued analysis for SD-07, and does not silently authorize uploading original source data to third parties.

## 11. SD-07 handoff and quality questions

SD-07 may assess **security boundaries, privacy/data minimization, permission evidence, availability/uncertainty communication, auditability, change detection, recoverability, testability, accessibility, user comprehension, and constrained cost/operability** using the options and semantic contracts here. In particular: confidentiality during source inspection, risk of re-identification/metadata exposure, safe behavior on missing rights, provenance preservation, independently owned scientific interpretation, denial of unapproved outbound reports, and the risk of a complicated platform creating more errors than an O0 SOP.

**Do not presume:** SSO, multi-tenancy, cloud host, encryption product, IAM matrix, audit log retention, disaster-recovery target, active monitoring/surveillance, API gateway, SLA, compliant deployment status or throughput/cost threshold. These may need design later, but are not established today.

**SD-06 documentary exit decision:** `COMPLETE_FOR_PRODUCT_OWNER_DOCUMENTARY_REVIEW`; `NO_INTERFACE_IMPLEMENTATION_AUTHORIZED`; `NO_PROVIDER_INTEGRATION_AUTHORIZED`; `NO_M1_SELECTED`. The appropriate next stage is SD-07 **only following separate Product Owner approval**.

## Appendix: accompanying assets

- `SD06_Contract_Catalogue_10_CANDIDATE.csv` — 10 proposed semantic families from 18 source interactions.
- `SD06_SD05_Interaction_Trace_18.csv`, `SD06_Runtime_Trace_13.csv`, `SD06_Requirements_Trace_66_UNCHANGED.csv`, `SD06_BA_Acceptance_Trace_32_UNEXECUTED.csv`, `SD06_Driver_Trace_13.csv`, `SD06_Authority_Gates_12_UNCHANGED.csv`, `SD06_SD04_Adversarial_Coverage_14.csv` — source-preserving design traces.
- `SD06_External_Boundaries_6.csv`, `SD06_Failure_and_Uncertainty_Matrix_13.csv`, `SD06_Outcome_Dimensions_9.csv` — non-technical integration/uncertainty reference.
- `SD06_Contract_Adversarial_Test_Intents_15_UNEXECUTED.csv` — future test plans only.
- `SD06_Candidate_Interface_Boundaries.{dot,svg,png}` and `SD06_Failure_Semantics.{dot,svg,png}` — labelled conceptual diagrams; `SD06_Sequence_01_Ambiguity_and_Evidence.mmd` — editable source, no endpoint invented.
- `SD06_Decision_and_Holds.md`, `README.md`, `SD06_Source_Index.csv`, `PACKAGE_QA.json`, `SHA256_MANIFEST.csv` — audit and use instructions.
