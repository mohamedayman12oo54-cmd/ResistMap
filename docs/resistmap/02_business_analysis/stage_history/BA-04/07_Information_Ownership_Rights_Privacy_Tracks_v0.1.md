# BA-04 — Information Stewardship, Rights, Privacy and Separate Tracks

## Ownership is scoped by assertion, not by a single 'admin' label

| Information | Probable source for original assertion | Who must be involved to change/approve | Boundary |
|---|---|---|---|
| Source isolate and AST observation | Submitting laboratory/source data owner | Actual lab SOP/QA and data steward | Research opinion never silently edits lab result |
| BioSample/SRA/assembly metadata | Source submitter and repository | Source steward, bioinformatics engineer as interpreter | Different accession levels are not interchangeable |
| Gene hit / software output | Tool with exact database release | Bioinformatics and scientific experts | Genotype output not direct lab phenotype |
| Research evidence bundle | Research team assembling existing permissible evidence | Actual PI, assigned reviewer, data rights owner as applicable | Proposed M1 capability only |
| Review opinion | Qualified expert with defined scope | PI / research governance / reviewer | No confirmed signatory as yet |
| Model prediction | M2 future AI/Data task | AI/Data engineers + microbiologist + owner for scope | Scientifically blocked |
| Source copy, public report, hosting | Dataset rights holder, institution/controller, legal | Written intended-use-specific clearance | Access does not imply redistribution |
| Population trend or warning | Surveillance data owner/epidemiologist | Qualified epidemiology/public-health authority | Track B deferred, no outbreak claims |

**Not a RACI:** This is an *information-authority investigation map*. BA-02 has not confirmed actual institutional delegations. `INFORMATION_AUTHORITY_AND_USE.csv` keeps each unknown explicit.

## Proposed information-use boundary (research M1 only)

```mermaid
flowchart TD
    P[Source or dataset] --> Q{Exact permitted purpose verified?}
    Q -->|No/unknown| X[Stop proposed upload, processing or redistribution; record rights question]
    Q -->|Yes, scoped| K{Sensitive or institution-linked data?}
    K -->|Unknown / yes| Y[Controller, privacy/legal and ethics checks where applicable]
    K -->|No, within grant| E[Permitted research evidence review concept]
    Y -->|Not authorized| X
    Y -->|Authorization within scope| E
    E --> Z{Export/report use allowed?}
    Z -->|Unknown/no| N[Research note without unauthorized copy/export]
    Z -->|Yes within scope| R[Eligible report concept, reviewer approval still TBD]
```

This is **proposed gate reasoning**, not a binding legal policy or implemented access-control flow. Permissions depend on file, data origin, use case, jurisdiction, contract and recipient. No blanket consent or institutional partnership is assumed.

## M1 vs M2 vs Track B information dependencies

**M1 — research evidence review direction (provisional):** can investigate traceable source AST + genomic findings + qualified uncertainty; still needs valid source links, allowed usage and user value testing. May be evaluated first with permitted synthetic/non-sensitive cases where legally appropriate, but no dataset actually selected/authorized here.

**M2 — genomic phenotype prediction (blocked):** requires selected organism/drug, valid phenotype labels, model input provenance, QC, dataset split/generalization and qualified expert signoff. M1's concept does **not** authorize model/label decisions.

**Track B — surveillance trends/alerts (deferred):** requires defined source population, site/time frame, sampling and eligible denominator, AST regime consistency, duplicate/repeat-isolate rule, uncertainty, and approved expert adjudication. A published country or genome count cannot establish site burden, warning thresholds or outbreak capability. WHO GLASS [W12] is a source of surveillance context, not authorization for ResistMap's early-warning feature.

## Privacy and security unknowns

- Bacterial sequences may be available publicly while contextual metadata may describe human clinical samples, dates, location or institutions. Risk depends on linkage, granularity and handling.
- No participant-specific or patient-linked data are approved for third-party model upload, cloud hosting, publication or retention.
- No agreed information-access roles, report recipients, encryption standard, audit retention duration, institutional data-controller relationship or governing contract exists.
- No formal claim of compliance with Egyptian, EU, US or other law can be made from this conceptual review; counsel and actual controller must determine scope and approvals.

## Required clearance record — candidate fields

`source_name, exact_file_or_API, rights_holder, source_version, licence/terms URL and date, intended_operation (download/analyze/host/display/export), recipient/environment, attribution, derivative restrictions, sensitivity classification, lawful basis if applicable, controller/institution, reviewing authority, decision evidence/date, expiry/revisit trigger, decision_status`.

Unapproved legal judgement cannot be replaced by the Product Owner's BA-04 approval.
