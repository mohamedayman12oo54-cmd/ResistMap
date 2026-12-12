# Mandatory boundary evidence

Candidate `70fd768130f10ce8f0e3277d359dc6742de3499b` retains the disabled public application. See IP-03 WP-15 T-15.02.2–3 and the corresponding rows in [IP-04](../resistmap/05_backend_implementation_plan/IP-04_Acceptance_Execution_Matrix.csv). The task explicitly classifies a missing integrated seam or persistence oracle as BLOCKED. Component checks below are separate evidence. None of the six scenarios is waived.

| Scenario | Required assertion | Executed evidence | Missing prerequisite or verification | Status |
|---|---|---|---|---|
| DB-16 | Invalid input and timeout produce no prediction | test_capabilities and real schema inventory find no optional tables, no optional query and disabled response | Separate authorized optional schema and SQL before/after evidence through shared orchestration | BLOCKED |
| API-16 | Invalid, unknown, target and all-null input rejected before execution | Public 422 checks plus test_disabled_envelope_validation exercising the actual DTO. Valid disabled request returned 503 | Eligible shared input order, no-call counter and error mapping | BLOCKED |
| API-17 | Runner failures map to 503 without persistence | Four fixed probe failures observed separately. Public 503 is FEATURE_DISABLED | Actual shared adapter, response mapping, cleanup and SQL assertions | BLOCKED |
| API-18 | Post-wait changes prevent saved result | No eligible execution or concurrent inference test | Shared wait and locked version, model, session, membership and release-rights revalidation with SQL oracle | BLOCKED |
| OPS-19 | Runner bounded and capacity recovered | Single fixed child crash, malformed and oversize output, timeout, reaping, occupied slot and successful next probe | Shared adapter, independently assessed isolation, full process tree and persistence verification | BLOCKED |
| OPS-20 | No transaction held during wait or success after revocation | No eligible wait or revocation barrier | Two-connection barrier, post-wait checks and negative prediction and success-audit SQL assertions | BLOCKED |

[Router](../../backend/app/modules/ml/router.py) and [schemas](../../backend/app/modules/ml/schemas.py) implement the disabled contract. The [capability test](../../backend/tests/integration/test_capabilities.py) observed an empty model page, disabled GET and POST prediction responses, no optional queries, and live and ready 200. The critical journey confirmed no comparison predictions. No genuine artifact was opened. The profile remains synthetic with genomic findings unavailable, surveillance out of scope and external disclosure disabled.

[Probe tests](../../backend/tests/unit/test_probe_wp15.py) run a fixed project-authored [child](../../backend/tests/unit/synthetic_probe.py) with no data, no database environment and no prediction output. They use a 15 s default budget, an accelerated 250 ms hang check and an output fixture capped at 32 KiB plus one byte. The check rejects the extra byte after collection. It does not demonstrate streaming enforcement against arbitrary output, descendant cleanup, OS isolation or ordered model inference. Only a test slot and one trusted child are exercised. No shipped injection or fake inference route was added.

D-007 requires separate authorization for the optional-schema fixture, shared application implementation and specialist verification before integrated claims. Rerun affected contract and full regression on any changed implementation. The genuine ML extension remains independently gated.
