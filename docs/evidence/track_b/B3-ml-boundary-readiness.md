# B3 · Mandatory synthetic boundary readiness

**Prerequisite inventory complete. All seven work items blocked for integrated execution.** D-007 remains mandatory for RG-05 even with genuine ML disabled. No separate authority or independent isolation acceptance was supplied.

At `d713105d0f222a062d8aa818293e8389b12ca9e0` the [router](../../../backend/app/modules/ml/router.py) exposes only the three conditional P1 operations in [OpenAPI 0.5.0](../../../backend/contracts/BE-06_OpenAPI_Baseline.json). The [schemas](../../../backend/app/modules/ml/schemas.py) supply the envelope and feature validation. The application comparison interface returns disabled status and no predictions. [A1 results](../WP-15-A1-test_results.xml) include test_disabled_capabilities_and_optional_routes_never_query_optional_storage. Empty model registry, disabled 503 responses, no optional SQL storage and ready 200 are Core evidence. The 24-table database excludes optional persistence.

[Component evidence](../ml_boundary_results.md) covers malformed, unknown, target and missing values at the DTO boundary and a fixed data-free child with timeout, crash, oversize and malformed output outcomes. It includes capacity reuse and checks size after collection. It supplies neither an application inference path nor proof of process-tree isolation or actual prediction persistence.

**B3-00** requires owner and coordinator authorization for shared synthetic application work and isolated test-only storage, with independent isolation review. Missing inputs include a reviewed shared orchestration interface and process adapter, a separately approved database fixture and a revision-bound evidence plan. The ordinary engineering team needs these before integrated verification. Reviewers must assess lifecycle, isolation and consistency independently. No permission is inferred from this inventory.

| Item | Scenario | Component evidence or limit | Missing integrated requirement | Required evidence |
| --- | --- | --- | --- | --- |
| B3-01 | DB-16 | No optional tables or genuine execution in Core | Isolated optional schema and shared timeout persistence oracle | DB-16 Separate Core and isolated database outcome record |
| B3-02 | API-16 | Public DTO and disabled route checks only | Eligible orchestration with invocation counter absent | API-16 Shared validation and invocation evidence |
| B3-03 | API-17 | Fixed child failures observed in isolation | Shared process adapter, HTTP mapping, tree and persistence proof absent | API-17 Correlated application and persistence record |
| B3-04 | API-18 | No enabled orchestration | Shared post-wait revalidation and isolated persistence absent | API-18 Independent application and database consistency record |
| B3-05 | OPS-19 | Test-only single child failure and capacity checks | Shared process adapter, isolation and complete cleanup evidence absent | OPS-19 Runtime lifecycle and independent isolation opinion |
| B3-06 | OPS-20 | No shared execution path | Concurrent post-wait version and authorization checks and SQL oracle absent | OPS-20 Concurrent operation and persistence disposition |

Each row depends on B3-00, remains BLOCKED and needs independent review and explicit coordinator acceptance. Any future authorized implementation change requires affected contract checks and full regression. No optional migration, shared runner, new environment, artifact access or WP-16 implementation occurred.
