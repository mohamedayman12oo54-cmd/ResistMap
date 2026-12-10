# BA-05 — Example Decision Tables & Adversarial Cases

**ResistMap / BA-05** · v0.1 · 2026-11-05 · Desk analysis and draft decision modeling only · **Awaiting Product Owner review**.  BA-01–BA-04 are owner-approved in their agreed conditional scopes; BA-06 is **NOT STARTED**.


**Status for every row:** EXAMPLE ONLY / NOT APPROVED. These are elicitation examples and negative tests for authorized reviewers, not operational policy.

## DT-01 — Permitted case entry
| Scenario | Conditions | Illustrative_Research_Outcome | Caution |
| --- | --- | --- | --- |
| A | Rights allow specified access; sensitivity ruled out within documented scope | Candidate: eligible to inspect for specified purpose; not blanket share | Does not authorize separate export or storage |
| B | Licence/access exists; intended export prohibited | Candidate: inspection only within grant, no export | Check use-specific operations |
| C | Rights or controller unknown | Candidate: no proposed processing until clarified | Not legal ruling; protective analysis disposition |
| D | Patient-linked context; no applicable privacy/ethics decision | Candidate: sensitive-data pilot blocked pending independent clearance | No automatic de-identification assertion |
**Required authority:** Rights holder / PI.  No real expert or policy owner signed this decision table.

## DT-02 — Identity/association
| Scenario | Conditions | Illustrative_Research_Outcome | Caution |
| --- | --- | --- | --- |
| A | Source-supported same isolate IDs; no conflicts; independent audit confirms | Candidate: association supported, audit scope documented | Does not establish scientific comparability |
| B | Two SRA runs map to one BioSample; original isolate unverified | Candidate: ambiguity about independent isolates, not two by default | One BioSample not always one independent clinical isolate |
| C | Conflicting source IDs for one AST entry | Candidate: identity disputed, no genotype–AST association conclusion | Never silently choose nearest join |
**Required authority:** Source steward/AI/Data.  No real expert or policy owner signed this decision table.

## DT-03 — Evidence kind/completeness
| Scenario | Conditions | Illustrative_Research_Outcome | Caution |
| --- | --- | --- | --- |
| A | Phenotypic AST absent; genomic result present | Candidate: genomic evidence only; no genotype–AST concordance | No Resistant/Susceptible prediction from missing AST |
| B | Genomic result absent; AST present | Candidate: phenotype only; comparison unavailable | Absence of report not proof of no gene |
| C | AST category from computational prediction field only | Candidate: not accepted as lab phenotype until source class verified | BV-BRC/source-specific type matters |
**Required authority:** Biology reviewer.  No real expert or policy owner signed this decision table.

## DT-04 — Scientific comparability
| Scenario | Conditions | Illustrative_Research_Outcome | Caution |
| --- | --- | --- | --- |
| A | Reported MIC >32 mg/L; no standard/version; SIR may be present | Candidate: preserve literal MIC; sourced category only; no derived category | >32 is not exactly 32 |
| B | Original EUCAST 2026 edition explicitly supplied, species/drug and QC eligible | Candidate: qualified expert may assess per edition; no automatic owner policy | Requires actual scientific rule/interpretation approval |
| C | Only "I" supplied; test standard/edition absent | Candidate: report original "I" without imposing current EUCAST meaning | Do not map unknown I to R or S |
| D | External EUCAST 2019+ I and R categories in aggregate | Candidate: preserve separately unless approved valid aggregation | No numeric aggregate rule adopted |
**Required authority:** Lab/microbiology SME.  No real expert or policy owner signed this decision table.

## DT-05 — Concordance/discordance review
| Scenario | Conditions | Illustrative_Research_Outcome | Caution |
| --- | --- | --- | --- |
| A | Comparable sources and linked case; genomic and AST appear contradictory | Candidate: potential discordance for qualified review, not cause | No automated lab error verdict |
| B | Genomic signal unclear; lab AST known; mechanism relevance unknown | Candidate: insufficient evidence for mechanistic conclusion | Mechanism/drug associations unapproved |
| C | Identity unverified or standard unknown | Candidate: not comparable or insufficient information, subject to SME rubric | Need distinct outputs; rubric TBD |
**Required authority:** Qualified AMR reviewer.  No real expert or policy owner signed this decision table.

## DT-06 — Research review responsibility
| Scenario | Conditions | Illustrative_Research_Outcome | Caution |
| --- | --- | --- | --- |
| A | Assigned qualified reviewer confirms limited research interpretation | Candidate: scoped research review record; not clinical lab release | Authority delegation still required |
| B | Two reviewers disagree; escalation procedure unspecified | Candidate: disputed/unresolved; preserve both notes | No default tie-break by seniority |
| C | Analyst signs without recognized scientific role | Candidate: analyst-drafted, no qualified endorsement | Training or employment alone not institutional authority |
**Required authority:** PI/institution.  No real expert or policy owner signed this decision table.

## DT-07 — Report and export permission
| Scenario | Conditions | Illustrative_Research_Outcome | Caution |
| --- | --- | --- | --- |
| A | Dataset use allowed but downstream distribution not cleared | Candidate: do not export derivative/raw report until separate clearance | Access != redistribution |
| B | Report permissible; qualified science review missing | Candidate: hold as draft for applicable approval | Not necessarily clinical signoff |
| C | Research report shared within exact permission and required approval | Candidate: scoped release; include provenance and caveats | Must verify each exact permission/recipient |
**Required authority:** Rights holder/legal.  No real expert or policy owner signed this decision table.

## DT-08 — Original record correction/version
| Scenario | Conditions | Illustrative_Research_Outcome | Caution |
| --- | --- | --- | --- |
| A | Laboratory corrects original AST under actual SOP | Candidate: revised source version, old conclusion flagged for review | Never directly edit source provenance |
| B | Researcher suggests AST source typo without evidence | Candidate: comment/request clarification; original unmodified | Annotation != source correction |
**Required authority:** Source laboratory.  No real expert or policy owner signed this decision table.

## DT-09 — M1 value and scope gate
| Scenario | Conditions | Illustrative_Research_Outcome | Caution |
| --- | --- | --- | --- |
| A | M1 not yet tested vs O0 on real eligible cases | Candidate: validation only; no confirmed product superiority | No assumed speed or accuracy uplift |
| B | High risk of harm or rights issue in planned test | Candidate: pause affected test pending safeguards | Does not overrule external authority |
**Required authority:** Product Owner/research users.  No real expert or policy owner signed this decision table.

## DT-10 — M2 technical/scientific go/no-go
| Scenario | Conditions | Illustrative_Research_Outcome | Caution |
| --- | --- | --- | --- |
| A | No approved phenotype labels/target/split/SME signoff | Candidate: keep M2 BLOCKED | Do not choose organism/drugs/model |
| B | Reviewed data and evaluation exist but new clinical scope requested | Candidate: separate clinical/regulatory approval required | High model metric alone not permission |
**Required authority:** AI/Data and microbiologist.  No real expert or policy owner signed this decision table.

## DT-11 — Track B surveillance readiness
| Scenario | Conditions | Illustrative_Research_Outcome | Caution |
| --- | --- | --- | --- |
| A | Dated genomes exist; site denominator absent | Candidate: no valid site resistance rate or alert | Collection dates alone insufficient |
| B | Counts and denominator present but sampling changes unknown | Candidate: trend non-comparable until sampling examined | No invented early-warning threshold |
**Required authority:** Epidemiology authority.  No real expert or policy owner signed this decision table.

## DT-12 — Conflicting authority claims
| Scenario | Conditions | Illustrative_Research_Outcome | Caution |
| --- | --- | --- | --- |
| A | PI wants report release; rights holder denies redistribution | Candidate: rights decision on copies/export unresolved, do not share | PI authority != rights-holder grant |
| B | Bioinformatics analyst calls case comparable; microbiologist disagrees | Candidate: document conflict, scientific review unresolved | Neither automatically overrides formal lab data |
| C | Two laboratory source reports conflict | Candidate: source provenance retained, request source reconciliation | No arbitrary latest-wins assumption |
**Required authority:** Rights holder + legal.  No real expert or policy owner signed this decision table.

## Cross-table hazards and non-committal fail paths

- A source-rights check and an analyst’s scientific review are **distinct** checks. A positive result in one cannot be used to bypass another.
- A documented gene finding is not a phenotype, nor a reason to modify a lab AST.
- “Not comparable” and “insufficient evidence” are **candidate outcomes** until an actual qualified reviewer agrees definitions and examples.
- Do not automatically label a case “resistant” or “susceptible” based only on an unverified table row.
- No default precedence, tie-breaking, cutoff, quorum, signatory, timeout, retry count, retention period, numeric tolerance, or alert threshold is approved.
