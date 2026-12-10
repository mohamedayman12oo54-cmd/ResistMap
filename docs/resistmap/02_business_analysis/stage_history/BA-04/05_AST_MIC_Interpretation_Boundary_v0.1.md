# BA-04 — AST / MIC / S-I-R Scientific Information Boundary

**Purpose:** preserve meanings necessary for future expert review; **NOT** define business rules, trained labels, decision thresholds or patient instructions.

## Five scientifically distinct information assertions

| Assertion class | Example of statement | Evidence origin | Must never be silently substituted with |
|---|---|---|---|
| Laboratory measurement | Source MIC bound and unit, or zone mm | Lab-reported AST method | Numeric MIC converted from category only |
| Laboratory interpretation | Source category `S`, `I`, `R`, or `SDD` under standard/version | Source lab / standard context | Category generated using the newest reference without justification |
| Genomic detection | AMR gene/variant identified by caller/version | RGI/AMRFinderPlus and sequence | Direct laboratory susceptibility or definitive treatment advice |
| Human research opinion | Reviewer describes concordance/unresolved evidence with a citation | Qualified domain expert in approved research context | Change to original lab report or clinical diagnosis |
| Predictive model output | Future organism–drug-specific research prediction | M2 only if approved | Original AST truth, probability of clinical outcome |

NCBI states AST values are submitted lab phenotype data, not computed from genomic sequence, and does not broadly vet methods [W01/W02]. EUCAST defines its S/I/R categorization in current framework [W05], with versioned tables [W06]. CLSI is a separate standards family [W07].

## Information questions / negative cases

| Case | Descriptive information needed | What BA-04 refuses to decide |
|---|---|---|
| `>32 mg/L` | raw string, operator `>`, numeric magnitude, unit, AST method | Treat as `32` equality or pick a breakpoint for the row |
| `<0.5 mg/L` | raw string and left-censor bound | Claim exact MIC or map to an unapproved clinical label |
| `32/4` drug combination | original combination name and paired concentration | Flatten to one base drug or drop inhibitor concentration |
| Category I without date/standard | source I and context missingness | Convert I to R or EUCAST 2019 meaning universally |
| CLSI SDD | original category, agent and standard | Automatically merge with EUCAST I without expert policy |
| Categorical R only, no MIC | preserve `R` and absent measurement | Invent raw MIC via cutoff |
| MIC present, no interpretation edition | raw MIC and uncertainty | Automatically apply current EUCAST 2026 v16.1 |
| Contradictory lab tests | separate events, dates, methods, values | Majority-vote a single 'ground truth' |
| Reported AST vs genomic absence | correct data type and analytic limits | Declare lab error, new mechanism or clinical susceptibility |
| No valid AST | AST missing status | Insert susceptible as default or generate supervised target |
| Genomic finding only | tool version, reference DB, hit quality | Treat as a measured phenotype |

## Information boundary decisions for later authorities

- Exact organism × drug × test-method × standard/edition grouping: qualified microbiologist and AI/Data, with original lab input where available.
- Which clinical interpretation may be reproduced in a research report: source policies and scientific reviewer, with legal/right constraints.
- Whether any derived category exists: explicit future review and traceable separate value, never overwrite source.
- Which records are scientifically comparable or eligible for M2: evidence-backed expert decision, **not** BA-04.
- Whether original lab result can be corrected: original lab policy/report authority only.

**Version caution:** EUCAST's category `I` definition changed in 2019 and the 2026 v16.1 breakpoint files have 2026-specific effectivity. This contextual fact **does not identify which edition was applied to a historical AST record**. If `testing_standard` is missing, record that absence rather than invent an interpretation regime.

## Source evidence

[W01 NCBI AST Browser](https://www.ncbi.nlm.nih.gov/pathogens/docs/ast/) | [W05 EUCAST Definitions](https://www.eucast.org/bacteria/clinical-breakpoints-and-interpretation/definition-of-s-i-and-r/) | [W06 EUCAST Breakpoint Versions](https://www.eucast.org/bacteria/clinical-breakpoints-and-interpretation/clinical-breakpoint-tables/) | [W07 CLSI Breakpoint Implementation Toolkit](https://clsi.org/resources/breakpoint-implementation-toolkit/).
