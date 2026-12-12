# B3 component and native API verification

Tested `7a5a42af5e4ca20099701e97c0d861125752afe3` on merged main `4b2dc5fda75636be6509e12be5e2bfe2ef95caaf`. No inference, optional storage or public API change.

* [features.py](../../../backend/app/modules/ml/features.py) revalidates PredictionInput. BE-04 explicitly orders the same 31 names as OpenAPI 0.5.0. Each field retains presence and missing state. Compact UTF-8 JSON and SHA-256 cover the sparse DTO, including explicit null. This is internal serialization. Trained order, class order, preprocessing and runtime remain unconfirmed.
* [service.py](../../../backend/app/modules/ml/service.py) separates strict receipts, prediction DTO validation, failure mapping, metadata and a persistence protocol. No runner receives feature data. The [fixed test adapter](../../../backend/tests/unit/diagnostic_adapter.py) runs only the existing data-free child. One slot, 15 s maximum and 32 KiB plus one overflow byte. Tests cover timeout, crash, invalid output, overflow and reuse. The only diagnostic success is a receipt.
* Released imports exclude these modules. Authenticated Core returns an empty registry, disabled prediction reads and writes (503) and ready 200. The contract and inventory checks retain 39 P0 operations, three disabled P1, ten migrations, 24 tables and 190 columns at `0010_audit_read`. Prior restoration and workload evidence still applies to unchanged released routes, storage, dependencies and fixtures. No new recovery or standalone performance exercise.

## Verification from backend

Use `$run = '.\.local\wp15\Scripts\python.exe'` with dedicated PostgreSQL 18.4 on 127.0.0.1 port 5434. Commands exited 0. Times are wall seconds. Pytest reported the existing Starlette TestClient deprecation.

```powershell
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider tests/unit/test_b3_components.py tests/unit/test_probe_wp15.py tests/integration/test_capabilities.py tests/contract tests/integration/test_evidence_schema.py
# 52 passed in 24.42 s
& $run -B -m tools.p0_coverage --check
# inventory verified in 15.61 s
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider
# 467 passed, 0 failed, 0 skipped in 570.04 s
```

Native run (13.40 s, exit 0) used the guarded account service and fixture registration/import CLIs in empty dev, then `& $run -B -m app.cli.serve --profile dev` with a real HTTP client at 127.0.0.1 port 8000. Three synthetic releases (20 rows), setup admin deactivated. Live, ready, researcher login, me, capabilities, dashboard and browsing returned 200. Dashboard and list agreed on 12 AST records. Case, two attachments and attributed note returned 201 with versions 1–4. Comparison returned both observations, no predictions and the saved note on refresh. Logout returned 204. A follow-up read initially omitted the public schema prefix. The qualified check confirmed saved version 4, note and account states after server shutdown. Test inventory and audit fingerprint matched pre-run. Dedicated cluster stopped. See the [local handoff](../../../frontend/README.md). Browser integration and deployment approval remain pending.

## D-007

B3-00 requires separate approval for integrated synthetic execution and isolated optional PostgreSQL storage, plus independent isolation review. Neither integrated runs nor optional SQL occurred. BE-03 model_versions (12 columns) and predictions (11) remain conditional. Independent acceptance is required for all six.

| Scenario | Existing Core evidence | New check | Still blocked |
| --- | --- | --- | --- |
| DB-16 | No optional writes | Typed interface only | Actual success and failure persistence consistency |
| API-16 | Disabled DTO validation | Ordered sparse inputs and invalid values | Eligible rejection before invocation |
| API-17 | Disabled 503 | Diagnostic failures and invalid results | Integrated errors and absence of writes |
| API-18 | No enabled execution | DTO case and model identity | Post-wait authority and version checks |
| OPS-19 | Single fixed probe | Bounded read, timeout and slot reuse | Independent isolation and full lifecycle review |
| OPS-20 | No application execution wait | Diagnostic has no DB dependency | Transaction separation and concurrent revalidation |

All six remain BLOCKED. F-WP10-001 stays open. All 13 obligation groups retain their dispositions. Full WP-15 outstanding and Core NO-GO.
