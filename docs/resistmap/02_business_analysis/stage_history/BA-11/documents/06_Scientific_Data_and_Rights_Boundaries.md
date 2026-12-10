# BA-11 — Scientific, AI/Data, Rights and Privacy Boundaries

## Scientific claims and gate owners

| Subject | Current evidence | What is NOT approved | Evidence and appropriate authority |
|---|---|---|---|
| Phenotypic AST | Submitted lab observations in external sources | Treating genotype as lab phenotype | Original laboratory context and qualified microbiologist |
| MIC qualifiers, units and S/I/R | Standard definitions may be externally documented | Uniform historical reinterpretation | Lab method, source standard/edition, qualified biological approval |
| Isolate–BioSample–Run–Genome–AST links | Inferred/historical identifiers in desk and notebook summaries | Authoritative same-isolate join or independent isolate counts | AI/Data crosswalk audit, provenance and domain review |
| Genomic determinant findings | Tools can report candidate AMR-associated findings | New AST measurements or universal phenotype conclusion | Tool/version provenance, qualified interpretation |
| M2 prediction labels | Historical source candidate datasets | Training, claimed accuracy, model choice, organism/drug target | AI/Data leakage-aware labels/splits + qualified biological review |
| Research scientific signoff | Candidate reviewer roles | Institutional laboratory approval or clinical authority | Confirmed PI/lab/institution delegation |
| Export/hosting/derivatives | Publicly accessible sources may exist | Redistribution/hosting/commercial use automatically | Explicit source-specific rights and legal/privacy review |
| Track B trend/alert | Surveillance tools exist | Prospective outbreak/resistance early-warning functionality | Separate denominators/sites/temporal data and policy review |

## Specific dataset audit debt carried forward
Earlier Discovery/PD05 notebook summaries reported **6,980** retained genome IDs, **66,984** genome–antibiotic labels and a separate reconstruction of **67,060**; the **76-record difference was not independently resolved**, and these quantities are not independent isolate counts. The historic metadata completeness and isolate/run link concerns also remain. **BA-11 did not rerun any notebook or independently inspect the raw dataset.** Do not represent the values as final dataset inventory or training eligibility.

No single target organism/antibiotic combination, model architecture, production dataset, training pipeline, thresholds or cohort permission is approved. The proposal's Egyptian *K. pneumoniae* context must not be converted into a selected scientific target by inference.

## No clinical overclaim
No personalized treatment advice, no replacement for formal AST, no diagnostic signoff, no validated resistance prediction or surveillance alert. Any externally distributed output must be assessed for how readers interpret its stated research-only scope; a disclaimer alone has not been validated as sufficient.

## Source-level rights work required
For each dataset: source identifier, actual rights holder/licence, jurisdiction, purpose, download/access, local processing, cross-source combination, derived output, retention, export, redistribution/hosting, permitted recipients and deletion obligations as applicable. `Available online` is not a legal decision.

## Handoff status
This is a **guardrail brief**, not approval by a microbiologist, lab, rights holder or AI/Data engineer. See `registers/BA11_HANDOFF_HOLD_POINTS.csv` for the 12 original unsigned authority questions.
