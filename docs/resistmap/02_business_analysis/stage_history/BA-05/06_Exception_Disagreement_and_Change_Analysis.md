# BA-05 — Exceptions, Authority Conflicts & Change Impacts

**ResistMap / BA-05** · v0.1 · 2026-11-05 · Desk analysis and draft decision modeling only · **Awaiting Product Owner review**.  BA-01–BA-04 are owner-approved in their agreed conditional scopes; BA-06 is **NOT STARTED**.


## Exception classes

1. **Incomplete:** missing AST, genome, method, source rights, reference edition, reviewer or recipient permission.
2. **Conflicting:** inconsistent isolate IDs, conflicting test repeats, contradictory lab records, two reviewer opinions, mismatched genomic/phenotypic evidence.
3. **Out of scope:** patient treatment advice, official diagnostic report, cohort-wide real-time outbreak declaration, unreviewed predictive performance.
4. **Stale/superseded:** source dataset updated, breakpoint edition changed, amended lab result, revised genomic reference database.
5. **Rights and privacy:** public metadata but potentially identifiable associated human context; research access but no export permission; institutions with different agreements.

## Distinguish anomaly vs decision vs approved outcome

**Anomaly detected** means the analyst identified something worth investigation. **Scientific discordance** is a term of art requiring a defined study rubric and possibly a qualified decision. **Source lab error** must follow lab authority. **Research report release** needs both permitted rights and applicable review. These are *not* synonyms.

## Adversarial walkthrough cases (all hypothetical)

| Case | Scenario | What must NOT happen | Review owner / pending proof |
|---|---|---|---|
| EX-01 | AST absent | Infer Susceptible or Resistant | Microbiologist; phenotype provenance |
| EX-02 | Genome absent | Infer no resistance gene | Bioinformatics; source analysis completeness |
| EX-03 | Two SRA runs, one source sample | Count two isolates automatically | AI/Data; accession mapping |
| EX-04 | Same label appears in two studies | Treat label as globally unique isolate ID | Data steward; namespace context |
| EX-05 | MIC `>32 mg/L` | Treat as precisely 32 | Lab/qualified microbiologist; method context |
| EX-06 | Original `I`, standard not recorded | Impose EUCAST 2026 or reinterpret as R | Qualified microbiologist; original standard/edition |
| EX-07 | CLSI and EUCAST results juxtaposed | Apply a single unapproved conversion policy | Lab/qualified microbiologist; scoped standards |
| EX-08 | Gene hit + source AST suggests sensitivity | Declare lab error/clinical resistance | Qualified AMR reviewer; biological rule |
| EX-09 | Gene caller produces ambiguous hit | Treat hit as deterministic phenotype | AI/Data and microbiologist; algorithm relevance |
| EX-10 | Researcher flags AST typo | Edit original lab record | Source lab correction owner |
| EX-11 | Published dataset with no redistribution review | Host raw or derived dataset publicly | Rights holder/legal; explicit grant |
| EX-12 | Two qualified reviewers disagree | Force approve using unagreed precedence | Actual PI/scientific governance |
| EX-13 | Source release changes | Silently rewrite signed research report | Data steward/PI; revision governance |
| EX-14 | Present collection year, absent site and denominator | Publish prevalence/early-warning alarm | Surveillance/epidemiology SME |
| EX-15 | High test accuracy from one notebook | Claim clinical deployment readiness | AI/Data/domain/regulatory authorities |
| EX-16 | Source reviewer authorizes publication but data owner disagrees | Ignore data rights holder | Rights holder/controller/legal |
| EX-17 | Missing original isolate ID despite same antibiotic | Join on drug/name alone | AI/Data/source steward |
| EX-18 | Privacy classification unknown | Upload record to external AI/cloud | Controller/privacy/ethics review |
| EX-19 | Research case marked reviewed but no signed authority | Treat as formal clinical lab report | PI/institution/laboratory |
| EX-20 | Clinical breakpoint table v16.1 published | Reclassify older source labels automatically | Qualified microbiologist/lab policy |

## Change impact propagation

Source correction → identity/data lineage review → candidate comparability logic → applicable reviewer conclusion → report version and disclosure rights → linked rule/decision/test. This dependency graph is for future impact assessment; the project has no approved automatic invalidation rules or retention policy.

## No made-up policies

- We have no numeric threshold for confidence, matching, review count, amount of evidence, allowable errors, or audit retention.
- A timeout/escalation path cannot be inferred from research workflow diagrams.
- An incomplete medical result must never be silently transformed into a treatment suggestion.
