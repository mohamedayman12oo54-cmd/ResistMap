# WP-12 verification — Membership lifecycle and evidence detachment

## Scope and provenance

Local synthetic backend only. GitHub confirmed [PR 12](https://github.com/mohamedayman12oo54-cmd/ResistMap/pull/12) merged at `e3fac37e26d606e3a3692e78cf574d229d3ad9ed`. Its second parent `ccad87c7e9ac9ea0a90bbf24ba55302d021d3fa8` had the same tree (`594a6f2563b40dc1da9ab56a5935a3019819befb`). A clean checkout was branched from fetched origin/main as `resistmap/wp-12`.

- Runtime and migration — `b207c62d200e9b61d5022648986b288a1283a784`
- Full regression target including tests — `ca38c04b79be4daed6af7b0183e1e4e13777df89`, tree `2a29569901de7c1d112cab3b88d0954e2629f169`
- Only this document and `backend/README.md` follow that target. Review with `git diff e3fac37e26d606e3a3692e78cf574d229d3ad9ed...HEAD`.

Requirements come from [WP-12](../resistmap/05_backend_implementation_plan/IP-03_Work_Packages/WP-12.md), IP-03, IP-04, BE-03/04 and the BE-06 baseline. The accepted WP-05, WP-07, WP-10 and WP-11 evidence remains historical. The current brief authorizes this slice while predecessor gates remain outstanding.

## Task evidence

Paths below are relative to `backend`. Integration tests live in `tests/integration`.

| Subtask | Implementation and ordinary verification | Portion |
| --- | --- | --- |
| T-12.01.1 | Owner list, set and revoke. Exact active user lookup, implicit owner, scoped pagination and strict input. `test_membership.py` lifecycle and input tests. | PASS |
| T-12.01.2 | Composite-key add, role change, revoke, reactivation and no-ops. Verified event sequence, case version, attribution, timestamps and rollback. | PASS |
| T-12.01.3 | The same signed-in member lost case access on revocation. Reactivation did not restore unavailable evidence. Technical role stayed unchanged. | PASS |
| T-12.02.1 | Owner, draft, scoped active occurrence, view and analyze, version. `test_detach.py` covered both rights changes before release lock, wrong case, missing and stale versions. | PASS |
| T-12.02.2 | Paired removal, one version advance, one success event, audit-failure rollback. Compared full source row, historical attachment fields, notes and reports. | PASS |
| T-12.02.3 | New UUID on reattachment, one active occurrence, historical references retained in original and later reports, unchanged original digest and computed staleness. | PASS |
| T-12.03.1 | `test_nested_case_workflows_follow_membership`, lifecycle and extended journey exercise enabled case reads and writes for owner, viewer, contributor, unrelated admin and revoked member. Conditional prediction paths stay disabled. | PASS for ordinary workflows |
| T-12.03.2 | Committed rights changes during detach, active comparison and eligibility, archived reads and refused writes, retained dispute and report relationships. | PASS |
| T-12.03.3 | Full regression including Research, Review, Output and Analytics. Four new operations covered by `tests/contract/test_baseline.py`. | PASS |

## Implementation and decisions

- `app/modules/research/{router,schemas,service,queries}.py` use existing models, policies, transport, write guard, Evidence publication queries, release locks and version helpers. `app/modules/access/service.py` resolves an exact active UUID. `app/core/request_context.py` includes PUT in existing JSON checks. `app/core/logging.py` registers route templates. `app/modules/operations/{service,rejection_audit}.py` register fixed actions, the bounded denial path and two typed membership metadata fields.
- GET `/api/v1/cases/{case_id}/members` returns MemberPage ordered by added_at then user_id, including revoked rows. Default limit 50, range 1–100, offset 0–1000000. Reads use a single consistent snapshot. PUT and DELETE append `/{user_id}` to this path. Only viewer or contributor is accepted. The implicit owner, unknown or inactive targets and missing memberships on DELETE return generic 404. No directory or source grant is introduced.
- Both account locks are acquired in established sorted order before case locking. The service rechecks the principal, owner, draft and version. First assignment sets server time and owner. Changing an active role preserves added_at and added_by. Revocation retains the row and sets revoked_at. Reactivation refreshes added_at and added_by and clears revoked_at. Identical assignments and repeat revocations with a current version preserve the timestamp, version and event count. Stale no-ops return 412. Missing If-Match gives 428. Archived mutations give 409.
- Membership events use case UUID, actor, request ID, action (`member_add`, `member_change`, `member_revoke`, `member_reactivate`), target UUID and level. DELETE `/api/v1/cases/{case_id}/evidence/{attachment_id}` acquires account, release and case locks, rechecks active scope and current publication, then sets removed_at and removed_by once. `case_detach` targets the attachment UUID. Missing, foreign and already detached occurrences return 404. All actual changes, one version increment, updated_at and success audit commit together. Both DELETEs return empty 204. PUT returns 200. All three return the quoted case ETag. No mutation retry.
- In `test_occurrence_history_and_stale_reports` the first report captured version 3. Detachment produced 4, empty active scope, unknown eligibility and stale report with identical snapshot and SHA-256. Reattachment produced 5, restored eligibility and a new active ID. The later report included both the active UUID and the earlier note reference. The old report still matched except for stale. `test_research_journey.py` retained notes and the dispute after detach, reattachment and contributor revocation. No change to Output, the codec, disclosure or the historical snapshot format.
- Generated and canonical OpenAPI semantic validation and normalized comparison cover methods, paths, operation IDs (`members`, `setMember`, `revokeMember`, `detach`), tags, access, headers, pagination, MemberInput, Member, MemberPage, errors, ETags and empty 204 declarations. 35 implemented P0, three disabled conditional P1. No baseline, dependency or policy edits.

## Migration and preservation

Revision `0008_output` intentionally denied direct runtime membership insert/update and case_evidence update. Those predecessor assertions still run unchanged. The necessary forward migration `alembic/versions/0009_case_actions.py` exposes only scoped `rm_change_member` and `rm_detach` functions to the profile runtime. These use qualified tables, fixed search path, revoked PUBLIC execution and owner/draft predicates. The application retains responsibility for session, rights, version and atomic audit checks. No new domain storage, broad table grant or edit to migrations 0001–0008. Readiness revision in `app/core/database.py`, predecessor backup support in `app/cli/evidence_backup.py`, forward marker rehearsal in `test_evidence_schema.py`.

CPython 3.13.2, existing virtual environment and lock. The dedicated cluster was stopped initially. Sandbox access to the controller required approval. After the controller started the cluster, the first unqualified revision read failed. The corrected read used public.alembic_version. PostgreSQL 18.4, 127.0.0.1:5434, verified system identifier 7717734856410800736. No operation targeted port 5432.

The project controller verified database, role and system identifier before read-only inventory. Both profiles had 24 domain tables and 190 columns before and after, excluding alembic_version. Development had zero rows across all 24 before and after. Test had nine domain rows both before and after the suite. Before development migration, the restricted 0008 backup listing and independent file hash matched, SHA-256 `c1309b20a58aa739b043b19e1f32dcf1dc34d7057b78e1dc7d9d6eee04cd28c3`. No restore claim. Both profiles advanced to 0009_case_actions. Nine migrations total.

## Reproduction and observations

From `backend` with `$run = '.\.venv\Scripts\python.exe'`. The [README](../../backend/README.md#wp-12-membership-and-evidence-history) includes the backup verification and migration sequence. Only the disposable profile was used for fixtures.

```powershell
& $run -B -m app.cli.cluster start
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider
& $run -B -m app.cli.cluster migrate --profile test
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider tests/integration/test_membership.py tests/integration/test_detach.py tests/contract/test_baseline.py tests/integration/test_research_journey.py tests/integration/test_evidence_schema.py tests/integration/test_case_evidence.py::test_research_schema_constraints_and_runtime_grants
& $run -B -m app.cli.evidence_backup --revision 0008_output --candidate ca38c04b79be4daed6af7b0183e1e4e13777df89
# Verify receipt and Get-FileHash as in README before development migration.
& $run -B -m app.cli.cluster migrate --profile dev
& $run -I -B -m pip --isolated check
& $run -I -B -m openapi_spec_validator contracts/BE-06_OpenAPI_Baseline.json
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider
```

| Run | Observed result | Exit |
| --- | --- | --- |
| Unmodified base | 415 passed, 0 failed, 0 skipped in 599.73 s | 0 |
| First focused run | 35 passed in 42.94 s | 0 |
| Expanded focused run after target checks and role matrix | 37 passed, 0 failed, 0 skipped in 50.34 s | 0 |
| Migration, backup, inventory | Verified as above. Test upgrade and clean forward rehearsal both succeeded. | 0 |
| Dependency check and canonical validator | No broken requirements. Canonical contract OK. | 0 |
| Final complete run | 425 passed, 0 failed, 0 skipped in 624.72 s | 0 |

Pytest emitted the existing Starlette TestClient deprecation warning. Durations are pytest elapsed times. Administrative steps were not individually timed.

The final suite measured zero unexpected errors in the inherited one/five-client workloads. Dashboard overview p95 was 22.623/100.955 ms. Review workload read p95 was 26.338/112.139 ms. These are local regression measurements only.

After the suite, read-only inventory and TestClient GET /api/v1/health/ready returned the expected counts and HTTP 200 on both profiles. The controller then restored the initial stopped state with `& $run -B -m app.cli.cluster stop`. The separate test-profile OPS-25 check below exited 0. It preserved 403 FORBIDDEN in 2.146 s with exactly one fallback containing only event and request_id.

```powershell
@"
import io,json,logging,time
from uuid import uuid4
from fastapi.testclient import TestClient
from app.cli.cluster import Cluster
from app.core.config import load_settings
from app.main import create_app
c=Cluster()
settings=load_settings(c.runtime / "runtime-test.env")
assert not (c.data / "postmaster.pid").exists()
stream=io.StringIO()
handler=logging.StreamHandler(stream)
handler.setLevel(logging.WARNING)
logging.getLogger("resistmap").addHandler(handler)
with TestClient(create_app(settings),base_url="http://127.0.0.1:8000") as client:
 start=time.monotonic()
 result=client.delete(f"/api/v1/cases/{uuid4()}/members/{uuid4()}")
 elapsed=time.monotonic()-start
 print("OPS-25",result.status_code, result.json()["code"],round(elapsed,3))
 assert result.status_code==403 and elapsed < settings.db_connect_timeout_seconds+2
 assert [json.loads(line) for line in stream.getvalue().splitlines()] == [
  {"event":"denial_audit_unavailable","request_id":result.headers["X-Request-ID"]}]
 print("Single correlated fallback, exact field set verified")
"@ | & $run -B -
if ($LASTEXITCODE) { throw 'Outage check failed' }
```

## IP-04 scenario evidence

Statuses apply only to the WP-12 portion. No independent assessment, specialized testing or release-gate sign-off is inferred. Shared scenarios remain subject to WP-15 consolidation.

| ID | Applicable requirement and observed ordinary evidence | Status and remaining scope |
| --- | --- | --- |
| DB-11 | `test_membership.py::test_concurrent_assignments` used two clients at a barrier, one 200 and one 412, version 2 and one event. Lifecycle and detach tests also rejected stale writes. | PASS for WP-12 concurrency |
| DB-13 | `test_detach.py` compared the full source row, original occurrence attribution, old snapshot and digest. Journey exercised correction and retained old report. Existing Output restrictions ran in `test_output_schema.py`. | PASS for WP-12 history. No claim on F-WP10-001. |
| API-03 | `test_nested_case_workflows_follow_membership` checked viewer and contributor access, unrelated admin 404, owner controls, later revoked-member 404. | PASS for ordinary roles |
| API-04 | Same matrix plus `test_detach_scope_preconditions_rollback_and_archive` used another owned case and an out-of-scope occurrence. Generic 404 and unchanged state. Existing Review and Dispute regressions cover scoped IDs. | PASS for ordinary scoped workflows |
| API-05 | Both new test modules check absent 428, stale 412, quoted current ETag and archived 409. No-op preconditions evaluated first. | PASS for the three writes |
| API-11 | Both new modules failed the success audit insert. HTTP 500 and no retained mutation, version increment or orphan success. Existing attachment, review, dispute and report rollback tests reran. | PASS for transaction rollback |
| OPS-09 | Role matrix exercised nested operations, controlled 403/404 and unchanged case state. Strict member input and exact-user lookup. | PASS for functional roles and scope. No specialized assessment. |
| OPS-10 | Two-session barrier, discarded assignment response and reconciliation by detail and list. Detach followed by read reconciliation. No blind retries. | PASS for ordinary reconciliation |
| OPS-25 | Success-audit failure rolled back. `test_denial_audit_fallback` forced a failed denial insert, original 403 and request-correlated fallback. `test_foundation.py::test_pool_exhaustion_preserves_denial` covers bounded unavailable connection and sanitized log. | PASS including stopped-cluster check above. |

## Deferred Tasks & Outstanding Obligations

| Origin and ID | Status and reason | Outstanding verification, references and impact |
| --- | --- | --- |
| WP-10 T-10.02, F-WP10-001 | OPEN_DEFERRED_TO_WP15. Report authorization and cardinality finding. Conditional local synthetic integration only. Coordinator deferred the correction. No Output correction in this branch. | WP-15 must resolve and independently verify DB-14, API-10, OPS-04 before RG-05/M5. See [coordinator decision](https://github.com/mohamedayman12oo54-cmd/ResistMap/pull/11#issuecomment-7633146600), [WP-10](WP-10-verification.md) and `app/modules/output`. |
| WP-11 T-11.02.3 | Functional work merged. Formal S2/M3 and RG-03 acceptance OUTSTANDING. Specialized verification outside this assignment. | Coordinator and authorized verifier must assess predecessor exception and remaining evidence. See [WP-11](WP-11-verification.md) and IP-04 release gate register. RG-03 not fully cleared. |
| WP-12 T-12.03.1–3 | Ordinary implementation and regression delivered. Independent review and any specialized verification NOT_RUN by the implementation agent under the assigned boundaries. | Coordinator review of Research, migration and functional role/rights evidence above. Authorized assessment where required. RG-04 requires WP-12 through WP-14 and 39 accepted P0 operations. No release approval. |

No WP-13 work, release, deployment, merge, or Daybreak assessment. This evidence covers the existing synthetic profile only.
