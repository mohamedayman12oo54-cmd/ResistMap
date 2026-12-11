# WP-02 verification

## Scope and predecessor

The owner accepted and merged WP-01 PR #2 at `2516e7053483df38f02f0cbdcfe4ac8344db40cf`, containing candidate `44f1247784c1d59fdf919cf731d933b673fe3f76`. GitHub confirmed that merge as remote main. The new `resistmap/wp-02` branch starts at that commit. The initial run on the accepted tree passed all 65 predecessor tests.

This candidate implements login, me, logout, and capabilities, bringing the implemented P0 count to six including liveness and readiness. Models, prediction listing and inference are three conditional P1 disabled-boundary operations. Source and case authorization, real data, genuine ML, genomic prediction, surveillance, external disclosure, and later release work are outside the implementation.

## Account, authorization and transport controls

- The operator CLI verifies the dedicated cluster and uses the selected database's migration identity. Secret prompts are non-echoing. It provisions, resets, deactivates and changes technical roles with audit atomicity. Reset, role change, and deactivation revoke existing sessions in the same transaction.
- The shared username policy applies NFKC, surrounding whitespace removal and case folding, then allows a bounded ASCII login name. Passwords preserve exact input. Operator passwords contain 15–1024 characters. Argon2id uses 19456 KiB, time cost 2, parallelism 1, and a fresh salt. Unknown or malformed stored credentials use a non-account dummy hash. At most four password verifications are admitted concurrently and the database lookup transaction ends before verification.
- Sessions use 32 random bytes encoded as unpadded base64url. Only SHA-256 digests are persisted. Sessions have eight-hour absolute expiry and active-user checks. Login rotates and revokes a still-valid presented session. Logout revokes before clearing the matching cookie. HTTP integration exercises the actual local bind and the browser attributes. A separate HTTPS ASGI test verifies Secure on set and clear.
- Access writers lock a domain-separated per-account PostgreSQL advisory key in the transaction. Login locks the target account and any presented session owner in ascending signed-key order, then rereads account/hash/role state. Logout locks and revalidates its account/session. This keeps runtime privileges unchanged and prevents a stale verified password or opposite cross-account rotation from creating an authorized race. Future resource code must preserve the release/case lock order and independently check membership and rights.
- Exact configured Origin is required for login and authenticated writes. Logout and disabled inference require HMAC-SHA256 CSRF bound to the authenticated session, using a separately generated key, a domain string and constant-time comparison. Session and CSRF values stay out of logs. Technical roles convey no resource, scientific, or governance authority.
- The process-local limiter admits at most 5 attempts per normalized username or 20 per actual peer in a sliding 60-second window, including successes and failures admitted to verification. Authenticated requests have a 120-per-user budget. Admission is atomic, buckets expire, capacity is 10,000 tracked keys, and rejected requests get positive Retry-After. Counters reset with the single process.
- The API admits up to 16 active requests including two reserved health slots. It enforces 4096 raw query bytes and 65536 actual body bytes for fixed and streamed content. Invalid JSON, duplicate JSON keys, and unsupported encodings fail with 400 at the application boundary. Invalid DTOs return sanitized 422 and oversized bodies return 413. Native malformed HTTP framing can be rejected by Uvicorn with plain 400 before the application receives it.
- Authentication and request guards apply to disabled endpoints. The model list returns a paginated empty page. Prediction listing returns 503 after syntactic checks without a case lookup. Inference validates the authenticated write and declared envelope, requires a correctly quoted If-Match, and returns 503 for a valid disabled request. Malformed transport is rejected before application route authorization. Invalid input or headers fail closed before disabled behavior. No optional table, model access, runner execution, result, or inference success audit exists.
- The test-only runner fixture defines unavailable, timeout, nonzero exit, malformed output, oversized output, and wrong-output-identity modes. WP-15 must exercise the real shared orchestration boundary and post-run revalidation of active session, case membership/version, rights and model approval before saving any result atomically. DB-16, API-16, API-17, API-18, OPS-19, and OPS-20 remain pending.

## Executed checks

| Command or probe | Observed outcome |
|---|---|
| GitHub main comparison and PR #2 lookup, scoped Git fetch and feature-branch creation | Accepted merge confirmed. Git exited 0. Local main was left at its original ref. |
| Isolated Python version and guarded verification of PostgreSQL, then `python -B -m pytest -q -s -p no:cacheprovider` before implementation | Python 3.13.2 and dedicated PostgreSQL 18.4. Exit 0, 65 passed, 0 failed, 0 skipped. |
| `python -I -m pip check` and `python -I -B -m pip_audit --strict --no-deps --disable-pip -r requirements.lock --progress-spinner off` | Both exit 0. No broken requirements or known locked-dependency advisories reported. |
| Initial focused account and contract run | Exit 1, 5 passed and 5 failed due to Argon2 memory allocation failures. The approved Argon2 parameters were preserved, dummy hash setup was reused within the process, and verification resource errors were mapped to a sanitized 503. |
| Subsequent full development run | Exit 0, 96 passed before adding the native HTTP, HTTPS-cookie, and real login lock-timeout assertions. |
| `python -B -m pytest -q -s --tb=short -p no:cacheprovider` | Exit 0, **99 passed, 0 failed, 0 skipped**. One inherited Starlette TestClient deprecation warning. |
| `python -I -B -m openapi_spec_validator contracts/BE-06_OpenAPI_Baseline.json` | Exit 0. The full suite also validated the generated nine-operation subset against the canonical specification and confirmed its byte-identical mirror. |
| `python -B -m tools.verify_lifecycle --restart-dedicated` | Exit 0. Liveness remained 200, readiness returned 503 during the dedicated outage, and readiness and a synthetic test marker recovered after restart. |

The original service remained Running on port 5432 with wildcard IPv4/IPv6 PID 6272 before and after. The dedicated cluster independently verified its data directory, PostgreSQL system identifier, executable, SCRAM, effective logging policy and its sole listener at `127.0.0.1:5434`. The dedicated PID changed from 20520 to 24048 during the required restart. The directory ACL is still protected with two explicit entries. Development and disposable test databases, restricted role isolation, three domain tables, 21 columns, and Alembic revision `0001_foundation` remain in place. Mutating verification used only the disposable database. No owner development account was created.

## WP-02 scenario assertions

| ID | Status | WP-02 evidence and cross-package boundary |
|---|---|---|
| API-01 | PASS | Valid and invalid login, opaque token persistence, cookie attributes, expiry, rotation, revocation, and me response. |
| API-02 | PASS | Exact Origin and session-bound CSRF deny invalid writes before session mutation. Disabled inference requires authenticated write guards. |
| API-06 | PARTIAL | Strict login and conditional DTOs passed, including unknown fields, numeric IDs and invalid categories. External evidence identifier fidelity belongs to later modules. |
| API-15 | PASS | No optional PostgreSQL query or table creation. Empty registry and disabled predictions/inference. Core remained ready. |
| API-21 | PASS | Sanitized error responses, correlation, audit and server-log canaries, and real login lock timeout through the WP-01 shared 503 mapping. Full-route negative coverage continues as routes are added. |
| API-23 | PARTIAL | Capability profile, startup rejection, and absence of excluded routes verified. Actual later capability consumers and authority tests remain pending. |
| DB-20 | PARTIAL | Real-data startup mode rejected and authenticated admin has no real-data capability. A real importer remains outside WP-02. |
| OPS-07 | PASS | Old-token replay, expiry, logout, inactive accounts, and reset, deactivation and role-change invalidation. Concurrent reset/deactivation fails closed and cross-account rotation uses consistent lock order. |
| OPS-08 | PASS | Exact, wrong, duplicate, malformed, null and missing Origin cases, plus CSRF denial and valid control with session state verified. |
| OPS-11 | PASS | 4095/4096/4097 query bytes, 65535/65536/65537 streamed body bytes, fixed oversized input, unsupported encoding, malformed JSON, strict DTO errors and native malformed request framing. |
| OPS-12 | PASS | Username aliases, actual peer limits despite forwarded headers, per-user caps, TTL and cardinality, concurrent admission, Retry-After, and bounded reserved health capacity. |
| OPS-18 | PASS | Excluded capabilities are explicit, and optional routes are uniform, query no optional resources and return no fabricated results. |
| OPS-24 | PASS | Unsafe flags, non-loopback profile, wrong Host, malformed or wrong Origin, and invalid DB targets rejected. |
| OPS-25 | PASS | Real audit insert errors roll back login and logout mutations. Predecessor tests preserve denial under a separate audit failure, and WP-02 covers separately recorded login dependency failure. Further business mutations remain assigned to their WPs. |

The post-test evidence update is documentation only. Frontend reconciliation, business-resource authorization, full Core verification, genuine model and real-data authority, and owner/coordinator acceptance remain open. RG-01 is pending coordinator and owner acceptance.

## Coordinator correction R1

Reviewed candidate `73854be30b0a099d693102062870390c88abe909`. Login and logout previously checked Origin before entering their rejection-audit scope. The valid disabled inference path raised its error without recording the outcome. R1 keeps the existing check order and adds the following coverage.

| Request outcome | Audit policy |
|---|---|
| Application-level login or logout 401/403, including missing or invalid Origin | One best-effort `denied` event with action `login` or `logout` and resource type `session`, subject to the separate audit budget. Invalid credentials and CSRF denials retain this behavior. |
| Authentication mutation dependency failure or database exception | One best-effort `failed` event under the same action, after the failed operation releases or rolls back its transaction. The original HTTP result remains authoritative. |
| Authenticated, fully validated disabled inference | One best-effort `failed` event with action `infer_disabled` and resource type `capability`. There is no case lookup or prediction write. |
| Ingress or DTO rejection, 429, invalid inference request, disabled prediction read, or audit budget exhaustion | The correlated structured request diagnostic is the evidence. These paths add no rejection-audit database write. |
| Successful authentication or account mutation | The existing success audit remains atomic with the mutation. |

The rejection-audit budget allows at most 20 persistence attempts per action in a process-local rolling 60-second window. Its only keys are the three fixed route actions. It uses no input-controlled buckets and does not consume login or authenticated request quotas. Persistence uses the existing separately bounded runtime transaction, with no retry. If persistence fails, one bounded `denial_audit_unavailable` diagnostic carries the same server-generated request ID as the original HTTP response and request diagnostic. Authentication and disabled-inference rejection rows have null actor and resource IDs and empty metadata. They carry no case assertion, payload, feature value, or authentication secret.

The focused regression verified one correlated denial row per tested login Origin rejection and logout guard rejection, no session mutation, and a single non-success disabled inference audit. It verified zero audit rows for rate and malformed-request rejections. After 20 Origin audit attempts, additional requests still returned 403 and the normal login quota remained available. Synthetic credential, session, CSRF, case, feature, and payload markers stayed out of the inspected diagnostics and audit metadata. PostgreSQL log verification read only the bounded test-generated interval.

On the disposable test database, a migration connection held an exclusive lock on `public.audit_events` and both real API audit inserts timed out with SQLSTATE `55P03`. Logout retained `403 FORBIDDEN`, disabled inference retained `503 FEATURE_DISABLED`, both fallback diagnostics matched their original request IDs, and the existing session remained valid. Neither attempted audit left a row.

| R1 command or verification | Outcome |
|---|---|
| `python -B -m pytest tests/integration/test_http_guards.py tests/integration/test_capabilities.py -q --tb=short -p no:cacheprovider` | Exit 0. 9 passed. |
| `python -B -m pytest -q -s --tb=short -p no:cacheprovider` | Exit 0. 102 passed, 0 failed, 0 skipped, including native HTTP, generated OpenAPI comparison, and predecessor schema and grant checks. One inherited Starlette TestClient deprecation warning. |
| `python -I -B -m openapi_spec_validator contracts/BE-06_OpenAPI_Baseline.json` | Exit 0. Canonical validation passed. |
| `python -B -m app.cli.cluster verify` before and after tests | Exit 0 both times. Verified the same dedicated PostgreSQL 18.4 identity, hardened logging and SCRAM on `127.0.0.1:5434`, PID 24048. |
| Git protected-path diff and blob comparison | Exit 0. Original migration, dependency lock, and both OpenAPI copies retain their exact Git bytes. |

The existing service stayed Running on port 5432 with PID 6272 on both listener addresses. Neither cluster was restarted. The schema remains at three domain tables and 21 columns, plus Alembic revision `0001_foundation`. Six P0 and three conditional disabled P1 operations remain. This correction addresses the WP-02 portions of API-21 and OPS-25 and leaves RG-01 pending review and acceptance.
