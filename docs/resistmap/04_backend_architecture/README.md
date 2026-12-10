# ResistMap Backend Architecture — v1.0.0
**Final engineering documentary handoff · 6 December 2026**  
**Scope:** Backend only. **Status:** Conditional planning readiness; implementation and institutional release NOT authorized. Local synthetic-only research engineering demonstrator; optional phenotypic Ceftazidime AST model disabled by default. Not clinical software.

## Start here
- `BE-06_Validation_and_Final_Handoff.md` — final baseline, precedence, reconciliation and release boundaries. Read first.
- `BE_Decision_Register.md` — five accepted conditional architecture decisions and documentary closure record.
- `BE-01_Scope_and_Drivers.md` — scope, exclusions, capability and driver map.
- `BE-02_Architecture_Style_and_Stack.md` — modular monolith, selected stack and ML boundary.
- `BE-03_Domain_and_Database_Architecture.md`, `BE-03_Physical_Schema_Dictionary.csv`, `BE-03_ERD.mmd` — relational model and constraints, not executable migrations.
- `BE-04_Modules_API_and_Integration_Architecture.md`, `BE-04_Endpoint_Register.csv` — modules, roles, workflows, endpoint catalogue. `BE-06_OpenAPI_Baseline.json` is the authoritative producer wire contract (0.5.0); `BE-04_OpenAPI_Candidate.json` is historical 0.4.0 only. Consumer agreement pending.
- `BE-04_ML_Feature_Contract.json` — reconstructed expected feature contract, not verified loaded artifact. No model/data bytes included.
- `BE-05_Security_Reliability_and_Operations.md`, `BE-05_Operational_Defaults.json`, `BE-05_Operational_Acceptance_Matrix.csv` — accepted design controls, defaults and planned tests. `BE-05_OpenAPI_Delta.json` is historical proposal; applied changes recorded in `BE-06_Applied_Contract_Changes.json`.
- `BE-06_Reconciliation_Register.csv`, `BE-06_Requirement_Traceability.csv`, `BE-06_Static_Verification_Results.json` — findings, original requirement status and verification limits.
- `BE-06_Source_Inventory.csv`, `BE-06_Upstream_Archive_Verification.csv`, `upstream_registers/` — original source lineage, exact archived register copies; do not edit original status. `SHA256_MANIFEST.csv` covers all payload files except itself. `verify_package.py` checks manifest and key static counts without installing dependencies.

## Rules for downstream consumers
Do not start code until a separate agreed backend implementation plan and authorization. No real source data, live model, genomic inference, surveillance or external sharing without independently cleared gates. No silent modification of original evidence, no inferred biological identity, no synthetic predictions in release. No claim of frontend compatibility without inspecting actual consumer. Preserve API and schema baselines; record any necessary delta, rationale, approval, and tests. No passwords, model binary, raw CSV, repository code, or secrets included. All acceptance scenarios remain NOT_EXECUTED. Actual run commands/versions and migrations will be produced in the authorized implementation phase, not invented here.

## Package integrity
From extracted package root: `python verify_package.py`. This is a documentary verification utility, not an implementation test or install command. It uses Python standard library only. SHA-256 verifies integrity against the included manifest; it is not a digital signature or provenance proof.
