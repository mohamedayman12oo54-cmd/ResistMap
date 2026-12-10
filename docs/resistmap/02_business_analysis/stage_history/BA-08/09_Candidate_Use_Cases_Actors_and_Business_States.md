# BA-08 — Use cases, actor scope, and possible business states

> **Control notice — BA-08 v0.1 | 5 November 2026:** The Product Owner authorized **starting BA-08**, but has not approved this requirements package. Prior BA-01–BA-07 approvals were conditional documentary/desk analyses. Every listed BA-08 requirement is a **draft candidate**, even when it restates an approved scope boundary. No organism, antibiotic, AI model, source-join, real-world role, AST reinterpretation policy, database, API, UI or implementation scope is approved. **BA-09 has NOT started.**

## Nature of these models

These are **candidate process narratives** derived from source capabilities and a proposed research journey. No institution's actual To-Be has been interviewed, observed or approved. They are business-level models, not implementation sequence diagrams, API designs, database schemas or UML class models.

## Candidate use cases

### UC-01 — Define an eligible research case

**Actor (unconfirmed role):** Target AMR researcher with PI / rights owner where relevant  
**Candidate precondition:** Research question and permitted data proposed  
**Candidate success outcome:** Research purpose recorded; eligibility unknown allowed as inquiry, not processing authorization  
**Important alternatives:** Missing rights or institutional approval → no presumed permission  
**Linked draft requirements:** `FR-01;FR-02;FR-25`  
**Proposed rules / policy blockers:** `POL-01;POL-02;POL-11`  
**Evidence limitation:** Not a real observed institutional case
### UC-02 — Inspect isolate and source identity

**Actor (unconfirmed role):** Bioinformatician  
**Candidate precondition:** Case and candidate identifiers available  
**Candidate success outcome:** Source crosswalk examined; ambiguity visible  
**Important alternatives:** Several SRA runs; unmatched AST; duplicated source record  
**Linked draft requirements:** `FR-03;FR-05;FR-06;FR-26`  
**Proposed rules / policy blockers:** `POL-03;POL-04`  
**Evidence limitation:** No identity-link algorithm approved
### UC-03 — Inspect original laboratory AST

**Actor (unconfirmed role):** Laboratory scientist / AMR researcher  
**Candidate precondition:** AST source permitted and identified  
**Candidate success outcome:** Original MIC/category plus qualifiers, method/version preserved where available  
**Important alternatives:** MIC qualifier; missing breakpoint edition; no AST  
**Linked draft requirements:** `FR-04;FR-07;FR-08;FR-09;FR-10;FR-12`  
**Proposed rules / policy blockers:** `POL-05;POL-06`  
**Evidence limitation:** No reinterpretation policy approved
### UC-04 — Inspect genomic evidence

**Actor (unconfirmed role):** Bioinformatician with microbiologist  
**Candidate precondition:** Genomic findings permitted and provenance known  
**Candidate success outcome:** Genotype tool results identified as findings, not measured AST  
**Important alternatives:** Genomic QC unknown, missing genome, tool release differs  
**Linked draft requirements:** `FR-04;FR-11;FR-12;FR-22`  
**Proposed rules / policy blockers:** `CND-25;CND-34`  
**Evidence limitation:** No model or tool selection approved
### UC-05 — Judge evidence comparability

**Actor (unconfirmed role):** Qualified microbiologist  
**Candidate precondition:** Original phenotype/genotype evidence and limitations visible  
**Candidate success outcome:** Comparability assessment is attributable and permits insufficient evidence  
**Important alternatives:** Discordant evidence, absent standard, unverified linkage  
**Linked draft requirements:** `FR-06;FR-12;FR-13;FR-14;FR-23`  
**Proposed rules / policy blockers:** `POL-05;POL-07`  
**Evidence limitation:** Scientific rubric has not been approved
### UC-06 — Review, dispute and attribute scientific interpretation

**Actor (unconfirmed role):** Qualified scientific reviewer and PI if authorized  
**Candidate precondition:** Available evidence and authority record  
**Candidate success outcome:** Bounded interpretation with review attribution; disputes remain unsettled  
**Important alternatives:** Unqualified reviewer, two reviewers disagree, signoff unknown  
**Linked draft requirements:** `FR-15;FR-16;FR-17;FR-29`  
**Proposed rules / policy blockers:** `POL-08;POL-09;POL-14`  
**Evidence limitation:** No institutional review authority confirmed
### UC-07 — Produce and share research evidence

**Actor (unconfirmed role):** Researcher/report reader and data steward  
**Candidate precondition:** Bounded research conclusion and sharing rights known  
**Candidate success outcome:** Provenance reconstructable; release permitted per data source and recipient  
**Important alternatives:** External export denied; clinical-use confusion; missing rights  
**Linked draft requirements:** `FR-18;FR-19;FR-20`  
**Proposed rules / policy blockers:** `POL-11;POL-14;POL-16`  
**Evidence limitation:** Exact report and licensing policy TBD
### UC-08 — Handle source corrections and versions

**Actor (unconfirmed role):** Data steward, laboratory source owner, research reviewer  
**Candidate precondition:** Upstream correction or reference release change documented  
**Candidate success outcome:** Old and new source context distinguishable, review impact understood  
**Important alternatives:** Source corrected after report; reference database update  
**Linked draft requirements:** `FR-21;FR-22;FR-24`  
**Proposed rules / policy blockers:** `POL-10;POL-13;POL-15`  
**Evidence limitation:** Correction/retention policies TBD
### UC-09 — Evaluate build vs no-build

**Actor (unconfirmed role):** Study lead, independent reviewer, Product Owner  
**Candidate precondition:** Study protocol with source rights, common cases and preapproved rubric  
**Candidate success outcome:** Quality/safety and cost outcomes compared fairly; O0 may win  
**Important alternatives:** Ineligible cases; O0 superior; I1 sufficient; unavailable scientific reviewer  
**Linked draft requirements:** `FR-25;FR-26;FR-27;FR-28`  
**Proposed rules / policy blockers:** `OWN-03;OWN-06`  
**Evidence limitation:** This is evaluation governance not an M1 product feature


## Reference journey — not a mandated operating process

```mermaid
flowchart TD
    A[Define permitted research question] --> B{Rights and case eligibility supported?}
    B -->|Unknown or denied| C[Record missing authority, do not assume permission]
    B -->|Evidence available| D[Investigate isolate, sample and source links]
    D --> E{Biological link supported?}
    E -->|Uncertain| F[Record identity uncertainty, seek confirmation]
    E -->|Supported| G[Inspect original AST context]
    G --> H[Inspect available genomic evidence separately]
    H --> I{Evidence comparable under expert rubric?}
    I -->|No or unknown| J[Document not comparable or insufficient evidence]
    I -->|Eligible for review| K[Qualified human scientific assessment]
    K --> L{Authorized release and report use?}
    L -->|No or unknown| M[Retain internal bounded result, no unauthorized export]
    L -->|Yes| N[Communicate traceable research finding]
```

**No branch in this diagram is a signed institution rule.** In particular, 'eligible' and 'comparable' require separate authority.

## Business interpretation states (not system state machine)

Candidate labels: `DRAFT_UNREVIEWED`, `EVIDENCE_INCOMPLETE`, `READY_FOR_SCIENTIFIC_REVIEW`, `UNDER_REVIEW`, `REVIEW_DISPUTED`, `REVIEWED_WITH_LIMITATIONS`, `SOURCE_CORRECTION_PENDING`. These are *proposed vocabulary*, not authorized statuses or mandatory transitions. Separate the case/process state from scientific disposition (`NOT_COMPARABLE`, `INSUFFICIENT_EVIDENCE`, `SCOPED_INTERPRETATION`) and from source AST validity.

## Access and authority reminders

A data steward may authorize source-specific sharing; a research reviewer may interpret within actual delegated scope; a lab may correct its original AST through its own policies; PI/ethics/legal approvals are not interchangeable. Names in BA02 are research role hypotheses, not signoffs.
