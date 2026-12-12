# WP-15 Track A verification index

## Identity and scope

Executed on 2026-12-12 on Windows, Python 3.13.2, PostgreSQL 18.4. [PR 15](https://github.com/mohamedayman12oo54-cmd/ResistMap/pull/15) merged `589ba74d896c9a0fe019095229f646e02dfbd1eb` into `20516b1e005ee5fc6b949cb2b11826d9dff2d63a` with identical file trees. The initial clean checkout was resistmap/wp-14. After fetch, origin/main had advanced only under ml. The feature branch resistmap/wp-15 starts at the requested verified merge. No change to main, architecture, historical evidence, lock, migrations or runtime.

The test and contract commit is `4bf98a3893ad45ac62fabe8cfd078542c2c52e93`. Recovery and workload checks froze the implementation at `70fd768130f10ce8f0e3277d359dc6742de3499b`, backend tree `809642c837da8acdc7fbe0a2e35a749b96a6e694`. Only README and evidence follow. The published head is identified by the PR. This index avoids a self-referential SHA.

## Runs

From backend, use `$run = '.\.venv\Scripts\python.exe'` for the predecessor and `$run = '.\.local\wp15\Scripts\python.exe'` for the candidate. All commands below exited 0. Durations are pytest times for test runs and wall time for other commands. No deselections, errors, skips, expected failures or unexpected passes were reported. TestClient emitted the inherited Starlette httpx deprecation warning once in each pytest invocation.

| Run | Command | Result | Seconds |
|---|---|---|---:|
| Predecessor full suite | `& $run -B -m pytest -q -s --tb=short -p no:cacheprovider` | 441 collected and passed | 637.47 |
| Focused | `& $run -B -m pytest -q -s --tb=short -p no:cacheprovider tests/unit/test_probe_wp15.py tests/contract tests/integration/test_capabilities.py tests/integration/test_evidence_schema.py tests/integration/test_research_journey.py` | 32 passed | 25.75 |
| Existing inventory | `& $run -B -m tools.p0_coverage --check` | Exact WP-14 match | 17.393 |
| Producer capture | `& $run -B -m tools.release_contract` | PASS | 25.242 |
| Separate recovery and workload | `& $run -B -m pytest -q -s --tb=short -p no:cacheprovider tests/integration/recovery_wp15.py` | 1 passed | 17.63 |
| Dependency recheck | `& $run -I -m pip --isolated check` | No broken requirements | 0.657 |
| Frozen full suite | `& $run -B -m pytest -q -s --tb=short -p no:cacheprovider --junitxml="$env:LOCALAPPDATA\ResistMap\postgresql18\backups\wp15-r485jpbd\full.xml"` | 446 collected and passed | 590.93 |

The complete default suite includes the five new probe cases. The explicit recovery exercise is intentionally outside default discovery. Neither it nor the focused runs are added to the full total. The unmodified JUnit is restricted under `%LOCALAPPDATA%\ResistMap\postgresql18\backups\wp15-r485jpbd\full.xml`, SHA-256 `5f708130a115953693b0b7d1e3d8b677718ba3edf4d7bfe227af7499ec72d322`. The committed copy omits hostname and timestamp, replacing parameter text with ordinal case labels. Class, function, count, timing and outcomes remain intact.

The [README](../../backend/README.md#wp-15-track-a-operator-handoff) records the offline venv and pip commands. The first separate installation, exact metadata check, pip check and application import took 33.367 s combined. All 74 pins matched. The Windows checkout SHA-256 of requirements.lock was `ea52e8ce5a84de3ca42fb3eae757aa6806709981a894475005cf0e9384d851b3`. The new environment used pip 26.3.1, pytest 9.2.0, Alembic 1.20.1, psycopg 3.3.10 and openapi-spec-validator 0.9.0. Existing PostgreSQL provisioning and approved wheels were prerequisites. This demonstrates clean application installation on this host, not a fresh OS installation. The original working environment was retained. Current advisory and repository assurance remain outstanding.

## Results and reconciliation

All three tracked copies of OpenAPI 0.5.0 share blob `3ceb549a86a8ed477aee6ca96c2df7b94fa79cd8`. The canonical Git bytes and generated compact JSON digests are in contract_diff.json. The local generated document is `backend/.local/70fd768130f10ce8f0e3277d359dc6742de3499b/generated.json`. Both contracts passed semantic validation and the existing normalized comparator and endpoint register agreed across 42 operations. The PostgreSQL dictionary and schema regressions checked 24 tables, 190 fields, types, nullability, collation, constraints and the ten preserved revisions through 0010_audit_read. The controller was initially stopped and returned to that state. Development stayed empty. The disposable profile retained nine audit rows with the original ordered MD5 `996df9900b90a35e37b10be75d8df4b6`.

Python CSV parsing reconciled each scenario's ID, original description, mappings, applicability, release requirement, procedure and oracle to IP-04. Verification checked referenced files and executed module coverage against JUnit, tallied status by applicability and checked workload totals, generated contract hash, predecessor inventory and obligations. The original execution matrix remains immutable. Review [the disposition](release_report.md) before any scope decision.

## Evidence files

All entries refer to the frozen implementation above. Hashes are SHA-256 of Git content with LF line endings. This file indexes the other eleven artifacts.

| Artifact | Purpose and verification | SHA-256 |
|---|---|---|
| [contract_diff.json](contract_diff.json) | Semantic checks, register and catalog inventory | `2efb6a6d83083effe3c45ce486322dfecc4c83878ab61d07d4d63ce0c0e733ba` |
| [test_results.xml](test_results.xml) | Sanitized frozen regression matched to restricted source | `694d63ed68d76d49655fcc4aa15409a73ee63a4f917eb06cab41acefd9206dbf` |
| [security_results.md](security_results.md) | Rerun controls and remaining specialist review | `bf769d16a0d458e19e2663372671ccea9b4e9112c7583bb3e0212e014697e3f8` |
| [ml_boundary_results.md](ml_boundary_results.md) | Disabled behavior and missing shared execution | `2fb28b6e3489c4872c60b54d9c48be74a1e5079d52d9f321365c5d8087a5f0c2` |
| [recovery.md](recovery.md) | Independent SQL, backup, restart and restored HTTP checks | `154999db5bbbd94a9b95998f7831c22127130d2c315a029f16d01e15b258aaae` |
| [performance.json](performance.json) | Actual response timings, process measurements and SQL plans | `0cc3a4e1b3dce48bb0d88ca0c8bb26fb628917082b6b3752148c3f7c2feae8ac` |
| [acceptance_status.csv](acceptance_status.csv) | CSV comparison to IP-04 and executed modules | `82b1d67fd5f9af2dbcbad46158fb94b7bdcdee81446036be3b37f934da707cdb` |
| [actual_coverage.json](actual_coverage.json) | Recomputed totals, identities and release decision | `c7f0d12ced122d2effc0f666e76647612f21c990d993bbe3ecfcdac25df8ecbe` |
| [consumer_reconciliation.md](consumer_reconciliation.md) | Frontend tree inspection and wire expectations | `23cf6304bc157eef53962b66c00d7d96f4ddd64c165a9cc1970b26abf37e4c28` |
| [release_report.md](release_report.md) | Gate and scope reconciliation | `8bcdaf0f37450a972c546b9070131812cd45d51c70a69439f84653ad12840c2d` |
| [outstanding_obligations.json](outstanding_obligations.json) | Carry-forward review and dependencies | `88e5d025ad52075e33e6841c8fd8a955fc3d1936e97794806e6bbd2b6fca8da3` |
