# ResistMap — Backend Implementation Plan v1.0.0
**Final documentary handoff · 2026-12-09 · submitted for owner acceptance · implementation HOLD.**

## Start here
1. `IP-05_Validation_and_Final_Implementation_Handoff.md` and `IP_Decision_Register.md`: scope, applied changes, blockers and permissions.
2. `IP-01_Implementation_Scope_and_Repository_Preflight.md`, PF register and probe guide: read-only preflight only after target and permission.
3. `IP-02_Implementation_Roadmap_and_Dependency_Graph.md`, WP register and graphs: dependency order, milestones, deadline controls.
4. `IP-03_Work_Packages/WP-XX.md`, `IP-03_Task_Register.csv`, `IP-03_Task_Graph.json`: current task instructions; use only authorized package and files. Paths are proposed, map to actual repository before writes.
5. `IP-04_Testing_Integration_and_Release_Plan.md`, execution matrix, gate register and runbook: actual evidence needed; no test or release passed yet.
6. `IP-05_Applied_Planning_Delta.csv`, `IP-05_Task_Change_Register.csv` and detailed JSON: approved changes, not extra tasks. Final root copies already incorporate them; do not apply again.
7. `architecture_contracts/` provides byte-identical copies for fast reference; full immutable Architecture ZIP is under `source_archives/`. OpenAPI 0.5.0 is normative. Original IP03/IP04 ZIPs are historical evidence only, not active instructions. Original hashes in source inventory; final manifest covers all payloads including nested ZIPs. Use `python verify_package.py` after extraction; static integrity only.

## Hard boundaries
No repository changes, installations, agent invocation or real model loading authorized. Synthetic local demonstrator only. Core 39 P0 / 24 tables; WP16 3 optional P1 operations / 2 conditional tables, genomic_findings excluded. No real source ingestion, external disclosure, genomic prediction, surveillance, institutional/clinical/public deployment, or fabricated inference. Exact target/repo, host, new deadline, permissions and workflow must be confirmed. Six ML boundary checks required for Core; genuine model remains gated. Actual frontend integration separately gated. Full release requires 66 mandatory scenarios plus applicable task/release conditions; never count skipped or blocked as passed. Final owner acceptance and execution permission are separate.
