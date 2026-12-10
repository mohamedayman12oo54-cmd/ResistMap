# IP-04 — Quality gate review
Date: 2026-12-09 | planning candidate only.

The architecture skill A–H gates were assessed in BE06. These are separate from the IP milestones, the RG-00–08 release register and BA GATE-01–12. The latter register is copied byte-for-byte, all authorization fields NO; no original gate closes here. Technical review cannot establish scientific quality, policy delegation or real user value.

| Skill gate | BE06 position | IP04 required downstream evidence | Current disposition |
|---|---|---|---|
| A Context/intake | conditional planning pass | WP00 target, host, exact allowed scope/permissions and current cutoff | conditional; execution unresolved |
| B Drivers | conditional planning pass | Verify each mapped requirement and applicable risk/quality scenario, retain unknown targets | planning only |
| C Domain/data/ownership | conditional planning pass | actual PostgreSQL constraints, role grants, migrations, immutable records, provenance, rights negative tests | runtime unverified |
| D Responsibilities/interactions | conditional planning pass | actual module imports, service contracts, generated OpenAPI diff, actual consumer if integrated | runtime unverified |
| E Reliability/security | conditional planning pass | auth/CSRF, authorization, audit, rollback, lock/revocation races, timeout/failure, recoverable backup, scans | runtime unverified |
| F State/workflow | conditional planning pass | research journey and versions, unknown outcomes, report vs disclosure, disabled capabilities | runtime unverified |
| G Validation/decisions | conditional planning pass | independent review, evidence manifests, explicit exceptions/change decisions, actual coverage | runtime unverified |
| H Implementation readiness | blocked | final IP approval plus explicit authorized WP00/read-only scope, PF evidence, verified environment, branch/workflow and implementation permission before mutation | NOT CLEARED |

## Ten minimum BE05 release conditions, verification mapping
1. Clean installation from locked dependencies — OPS-17/27, WP15 actual environment and lock.
2. PostgreSQL migrations verified — DB-10/15, OPS-26, actual SQL grants and constraints.
3. Authorized synthetic data imported — DB-01–06/09/20, API-20, OPS-01/02/05/06.
4. Core research workflow tested — DB-07/08/11–14; API-03–05/09–14/24; M2/M3 journeys and actual M4 coverage.
5. Authentication/authorization negative checks — API-01–04/10, OPS-07–09/12/24.
6. No unresolved critical integrity/security failure — reviewed defect register, all required checks pass, no invented waivers.
7. Disabled ML and failure isolation — API-15/23, OPS-13/18 plus mandatory shared-boundary DB-16, API-16/17/18, OPS-19/20 (approved IP-DEC-004 delta applied to T-15.02).
8. Backup restored and validated — DB-15, OPS-16/17; fresh restore and session invalidation.
9. API contracts validated — actual OpenAPI 3.1 semantic validation + generated spec/response diff (T-15.01), not just JSON parse. Consumer validation separate for integrated label.
10. Reproducible startup instructions — exact tested commands, actual dependency lock/versions/commit/fixture hash/role provisioning and startup smoke evidence.

Performance baseline, audit/secret/DB role negatives, operational failure tests and all other applicable P0 are also required per BE05. A missing requirement may not be dropped because it is absent from this abbreviated checklist. Every scenario and task criterion retains its original required evidence. All conditions currently NOT_EXECUTED, no release.
