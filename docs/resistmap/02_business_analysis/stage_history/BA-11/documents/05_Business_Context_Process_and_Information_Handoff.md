# BA-11 — Business Context, Process & Information Handoff

## Problem and intended research value
The original proposal describes scattered laboratory AST, genomic data and historical AMR surveillance evidence. Desk review found existing AMR resources already deliver substantial portions of this functionality. What remains **unproven** is whether a target user's actual, permitted workflow has an operational gap large enough to justify O0 enhancement, I1, or M1.

The candidate user is an AMR researcher/bioinformatician with qualified microbiological scientific review; a PI, laboratory, data steward, institution, funder or downstream reader may participate under separate authorities. No actual user interview, institution, buyer or pilot agreement was confirmed in the project evidence.

## As-Is is not an institutional SOP
BA03's `A01–A10` composite is a reference desk-derived process. The NCBI/AMRFinderPlus/CARD/Pathogenwatch/WHONET functions described there are supported as external product workflows, **not** proof that any actual lab or researcher follows the exact combined route. BA07's To-Be is similarly a **candidate outcome path**, not a deployed or institutionally approved operating policy.

### Candidate research path (descriptive, not a policy)
1. Define research question and legitimate purpose.
2. Check data eligibility and source access.
3. Investigate isolate and related sample/run/assembly/AST identities.
4. Preserve original AST/MIC observation and interpretation standard context.
5. Inspect genomic evidence with tool/database/version provenance.
6. Determine scientific comparability and acknowledge insufficient evidence.
7. Obtain qualified research interpretation and record any disagreement.
8. Communicate a bounded conclusion only within permitted rights.

Normal and alternate paths must retain missing AST, multiple sequencing runs, ambiguous join, inequality-qualified MIC, missing standard, AST/genomic discordance, conflicting reviewers and prohibited export as distinct cases. No decision table from BA05 has been accepted by a real policy owner.

## Data semantics — not an approved database model
The BA04 conceptual inventory discusses isolate, sample, BioSample, sequencing runs, genome/assembly, laboratory AST observations, MIC/S/I/R source meaning, genomic determinant findings, evidence provenance, interpretation, reviewer and report. These are *business information objects* and scientific distinctions, **not** a relational schema, key policy, reference lab SOP, JSON payload, service or API.

Important scientific separations:
- Laboratory AST measurement ≠ genotypic determinant ≠ model prediction ≠ human interpretation.
- One sequencing run ≠ one independent isolate; genome IDs/assemblies and phenotypes require a checked crosswalk.
- `>32 mg/L` ≠ exactly `32 mg/L`; historical `I` must not be reinterpreted without its governing standard and version.
- Absence of evidence, `not comparable`, `conflict`, `not authorized` and `source corrected` are candidate dispositions rather than automatic clinical classifications.

## BA-05 rules as provenance
8 external scientific distinctions, 8 approved project boundary entries, 34 candidate workflow rules and 17 unknown institutional policy questions were documented historically. A rule ID can be linked to a requirement **without** granting it institutional approval.

## What receiver must ask
Which real process? Which exact source type and version? Which person has policy authority? What is missing from the record? Which scientific conclusion is permitted? Which workflow change reduces the burden relative to a competent O0? Record all answers with source and evidence strength before turning descriptions into acceptance or design constraints.
