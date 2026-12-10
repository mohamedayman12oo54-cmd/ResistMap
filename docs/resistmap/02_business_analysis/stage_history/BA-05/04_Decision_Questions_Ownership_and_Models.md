# BA-05 — Decision Families, Authority, and Decision Dependencies

**ResistMap / BA-05** · v0.1 · 2026-11-05 · Desk analysis and draft decision modeling only · **Awaiting Product Owner review**.  BA-01–BA-04 are owner-approved in their agreed conditional scopes; BA-06 is **NOT STARTED**.


## Decision catalogue

| Decision_ID | Decision_Name | Decision_Question | Needed_Authority | Decision_Status |
| --- | --- | --- | --- | --- |
| DEC-01 | Permitted case entry | May the intended dataset/case be accessed/processed for this research purpose? | Rights holder; controller; privacy/legal; PI | POLICY_UNRESOLVED |
| DEC-02 | Identity/association | Are source AST and genome linked to the same audited biological isolate? | Source steward; AI/Data; biology SME | TECHNICAL_UNVERIFIED |
| DEC-03 | Evidence kind/completeness | What measurements and molecular evidence are actually available? | Source steward; AI/Data; biology SME | DESK_ONLY |
| DEC-04 | Scientific comparability | Can reported AST and genomic evidence be interpreted together for the organism-drug context? | Microbiologist; lab; AI/Data | SCIENTIFICALLY_BLOCKED |
| DEC-05 | Concordance/discordance review | Does the evidence warrant a research-level concordance observation? | Qualified microbiologist; research PI | SCIENTIFICALLY_BLOCKED |
| DEC-06 | Research review responsibility | Who may interpret, resolve disagreement, and attest research findings? | PI; research organization; qualified reviewer | INSTITUTIONAL_POLICY_UNKNOWN |
| DEC-07 | Report and export permission | Can a proposed research finding be disclosed to this audience? | Rights holder; controller; PI; privacy/legal | LEGALLY_BLOCKED_WHEN_UNKNOWN |
| DEC-08 | Original record correction/version | May source AST or linked evidence be corrected, and how does research annotation change? | Original laboratory/source owner; research PI | SOURCE_POLICY_UNKNOWN |
| DEC-09 | M1 value and scope gate | Does empirical evidence justify M1 compared with O0 or no-build? | Product Owner with researchers and qualified reviewers | VALIDATION_NOT_RUN |
| DEC-10 | M2 technical/scientific go/no-go | Is adding a prediction capability scientifically feasible and authorized? | AI/Data engineers; qualified microbiologist; Product Owner | BLOCKED_M2 |
| DEC-11 | Track B surveillance readiness | Is a surveillance measure/alert interpretable for a defined population? | Epidemiology/public-health authority; data steward | DEFERRED_TRACK_B |
| DEC-12 | Conflicting authority claims | What happens if researchers, source lab, PI and rights holder give conflicting instructions? | Scope-specific rights/lab/scientific/institutional authority | NO_PRECEDENCE_DEFINED |

## Model 1 — Decisions are NOT automatically a single approved pipeline

```mermaid
flowchart TD
  A[Research case proposed] --> B{DEC-01 Permitted purpose and source use?}
  B -->|unknown or blocked| U[Stop affected data-use proposal; ask rights owner]
  B -->|permitted for exact operation| C{DEC-02 Original isolate linkage audited?}
  C -->|ambiguous| CI[Record unresolved association; request audit]
  C -->|supported| D{DEC-03 Which source evidence types exist?}
  D --> E{DEC-04 Comparability under qualified rubric?}
  E -->|unknown or not comparable| NC[Bounded insufficient/not-comparable research disposition hypothesis]
  E -->|reviewable| F{DEC-05 Scientific relation evaluated?}
  F --> G{DEC-06 Appropriate review authority confirmed?}
  G --> H{DEC-07 Report/share permission exists?}
  H -->|missing| Z[Retain limited internal research draft if permitted]
  H -->|confirmed in scope| R[Candidate bounded research output]
```

*Above chart is an elicitation model, not a live institutional SOP, automatable rules engine, authorization algorithm or final state machine.* Actual steps may be skipped, reordered or specialized by study/site.

## Model 2 — No scientific review or data-use authority can be inherited by software roles

```mermaid
flowchart LR
  S[Source laboratory] -->|Original AST / correction authority| F[Source evidence]
  I[AI/Data + data steward] -->|Audit ID relationships and data transformations| F
  R[Qualified microbiologist] -->|Scoped interpretation review| X[Research interpretation]
  P[Actual PI / research governance] -->|Research-use responsibility / signoff scope TBD| X
  H[Rights holder / controller / legal] -->|Rights for operation + recipient| O[Disclosure eligibility]
  X --> O
  F --> X
  N[Product Owner] -->|Product investigation direction| M[M1 candidate]
```

## Competing authority cases

- PI requests publication but source licence prohibits redistribution: no declaration that PI approval supersedes licence; escalate source rights and report scope [DEC-07;DEC-12].
- Research analyst calls an AST record erroneous but lab has no signed correction: annotate research concern only, no edited source result [DEC-08].
- AI/Data identifies genetic evidence but microbiologist says the organism/antibiotic relationship isn't validated: no deterministic resistance verdict [DEC-04;DEC-05].
- One expert asks for a new clinical treatment feature: outside currently approved research-use boundary, new scope, safety and legal review needed [OWN-01].

## Unresolved precedence

There is no globally authorized priority order among lab reporting SOP, standards interpretation, research governance, privacy/rights obligations and product owner preferences; each governs a different assertion/operation. `DEC-12` must be resolved with the actual competent authorities for each deployment context.
