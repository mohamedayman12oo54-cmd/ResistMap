# B1-02 · OPS-11 transport evidence

**Ordinary application checks complete. Work item PARTIAL, real ingress and consumer evidence outstanding.** OPS-11 remains mandatory for RG-05. API-22 and OPS-23 are separate RG-06 requirements.

| Input or boundary | Required or expected behavior | Observed status, media and result | Evidence |
|---|---|---|---|
| Malformed JSON | Application rejects syntax | 400 application/json INVALID_REQUEST | Native loopback parsed JSON at d713105. B1 confirmed media in process. |
| Invalid DTO | Reject wrong type or unknown field | 422 application/json VALIDATION_FAILED | B1 numeric username case plus original strict DTO tests |
| Query length in bytes | Accept through 4096 before route processing, reject above | Health 4095 and 4096 returned 200. 4097 returned 400 application/json INVALID_REQUEST. | Adjacent boundary tests and B1 |
| Fixed and streamed body bytes | Allow through 65536 and reject excess | Health 65535 and 65536 streamed returned 200. At 65537 both forms returned 413 application/json PAYLOAD_TOO_LARGE. | Adjacent boundary tests and B1 |
| Native malformed request line | Server may reject before application | 400 text/plain without application request ID | Native A1 test, distinct from malformed JSON |
| Upstream 413 and consumer | Actual configuration and client handling required | Unobserved. JSON cannot be assumed. | No approved proxy configuration, upstream trace or consumer revision supplied |

## Additional observation on the unchanged B0 tree

The accepted results cover status and parsing. To check actual Content-Type and application state, a one-off in-process check ran from backend with the existing .local/wp15 Python interpreter, -B and standard input. It used create_app, tests/conftest.py local_settings, FastAPI TestClient and a SQLAlchemy before_cursor_execute counter. It used the existing loopback origin. No server, alternate ingress, browser, database setup or changed settings were introduced.

Five rejections were measured on 59ca90b. POST /api/v1/auth/login received incomplete JSON and an invalid numeric username DTO. GET /api/v1/health/live received a 4097-byte query, a fixed 65537-byte body and a stream of 32768 plus 32769 bytes. Each response matched the table, with exactly code, message, request_id and details, empty details, matching X-Request-ID and no Set-Cookie. The client retained no cookies, no SQL statement was observed and the following live request returned 200. Exit 0, 0.136 s measured inside Python, one inherited TestClient deprecation warning. This establishes limited application-side state preservation for these inputs. No claim of complete persistent-state verification through an external ingress follows.

## Sources and remaining acceptance

[OpenAPI 0.5.0](../../../backend/contracts/BE-06_OpenAPI_Baseline.json), [error model](../../../backend/app/core/errors.py), [adjacent input tests](../../../backend/tests/unit/test_access_guards.py), [request boundary](../../../backend/tests/unit/test_request_boundary.py), [native HTTP](../../../backend/tests/integration/test_native_http_access.py), [A1 results](../WP-15-A1-test_results.xml) and [consumer reconciliation](../consumer_reconciliation.md).

Only the native loopback configuration and its existing evidence are available. The reserved frontend supplies neither a consumer nor a named responsible owner. The ingress and consumer owners must supply the actual approved configuration, versioned traces and error-handling disposition for independent QA and coordinator acceptance. See [B4](B4-external-dependencies.md). No substitute ingress or frontend was created.
