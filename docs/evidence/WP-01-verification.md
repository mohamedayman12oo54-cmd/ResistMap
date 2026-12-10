# WP-01 verification record

Base `61f1c7433603d93ccdd7fc03ffe779eec3e40f79` was verified as both local and remote `main` before creating `resistmap/wp-01`.

## Environment and isolation

- Windows 10 Pro 20H2 x64 and trusted Python 3.13.2. The isolated Windows x64 lock contains 74 exact official PyPI wheels with SHA-256 hashes. Native PostgreSQL 18.4 binaries were reused.
- The dedicated cluster is in `%LOCALAPPDATA%\ResistMap\postgresql18\data`. Its parent ACL has inheritance disabled and two explicit entries for the current user and SYSTEM. Verified live 18.4 version, SCRAM, expected data path and system identifier, and loopback listener matching the trusted executable and postmaster PID. It remained running at `127.0.0.1:5434` after verification.
- The existing `postgresql-x64-18` service was Running before and after. IPv4 and IPv6 wildcard listeners on port 5432 retained PID 6272. No command connected to that cluster, altered its files, or controlled its service.
- `resistmap_dev` and `resistmap_test` have separate migration, runtime, import, and backup identities. Both received `0001_foundation`. Restart and transaction mutations used only the disposable test database.

## Executed checks

| Command or check | Result |
|---|---|
| Official PyPI resolution using pip dry-run, ignore-installed, and binary wheels | Exit 0. Resolved 74 compatible wheels. |
| Fresh installation using pip install with no-index, the isolated local wheelhouse, require-hashes, and requirements.lock | Exit 0 after the first direct install raised MemoryError. Official PyPI wheels were downloaded in bounded chunks and verified before the local install. |
| `python -I -m pip --isolated check` | Exit 0. No broken requirements. |
| `python -I -B -m pip_audit --strict --no-deps --disable-pip -r requirements.lock --progress-spinner off` | Exit 0. No known vulnerabilities returned for the lock. |
| `python -I -B -m openapi_spec_validator contracts/BE-06_OpenAPI_Baseline.json` | Exit 0. Exact canonical Git payload, SHA-256 `5a589c81d7ccb9d8dcdcb4b74763d3cb4b53e939326c4ace8958e09c6aad49ad`. |
| `python -B -m app.cli.cluster provision` and `migrate --profile dev` and `migrate --profile test` | Exit 0. Dedicated identity and both migrations verified. |
| `python -B -m pytest -q -s -p no:cacheprovider` | Exit 0. **42 passed, 0 failed, 0 skipped.** One Starlette warning about its HTTPX TestClient adapter. |
| `python -B -m tools.verify_lifecycle --restart-dedicated` | Exit 0. Live/ready 200 before outage. Live 200 and ready 503 during outage. Ready 200 and a persisted synthetic marker after restart. |

The initial PostgreSQL controller timed out waiting on inherited Windows output handles after the loopback listener started. Later guarded starts succeeded after detaching the output handles and preserving the dedicated log. The initial full suite identified a byte-order mark in the dictionary and a pytest temporary-path permission conflict. Both harness issues were fixed before the passing run.

## Scenario evidence

Status applies to the assigned WP-01 assertions. Cross-package completion remains open.

| Scenario | WP-01 evidence | Remaining scope |
|---|---|---|
| DB-15 | PASS. Both new databases migrated. Test catalog matched 21 normative domain columns, three domain tables, version table, indexes and constraints. Marker persisted across restart. | Final migration-chain and release rehearsal. |
| DB-19 | PASS. Request canaries excluded from logs and responses. Audit write records contain only approved technical data. | Business-path coverage. |
| API-21 | PASS. Sanitized errors, generated UUID correlation, no-store, nosniff, and payload/query limits. | Full API negative-case suite. |
| OPS-13 | PASS. Real DB outage, incompatible revision, recovery, and readiness without optional ML tables or artifacts. | Release-profile regression. |
| OPS-14 | PASS. Measured 1.02 s pool wait at one-second limit, 2.11 s lock wait at two-second timeout, and 0.21 s for the bounded 200 ms statement timeout. Default session settings verified. | Later business transaction and load verification. |
| OPS-15 | PASS. Synthetic credential, raw-content and newline canaries omitted from structured failure logs and responses. Audit write interface excludes arbitrary metadata. | End-to-end feature canaries. |
| OPS-17 | PASS. Clean lock install, migrations, actual startup and restart, persistence and simulated PostgreSQL disk-full SQLSTATE followed by rollback. The simulation allocated no disk. | Final startup, restore, and operational rehearsal. |
| OPS-24 | PASS. Unsafe modes, invalid origins, non-loopback exposure, unapproved database endpoint and identity, missing credentials and invalid timeout settings refused. | Authentication and consumer-specific behavior. |
| OPS-25 | PASS. Failed audit insert rolled back its mutation. Separate best-effort audit failure preserved denial. | End-to-end mutation and denial coverage. |
| OPS-26 | PASS. Actual runtime DDL, audit update/delete/truncate, and role escalation denied. Test runtime cannot connect to development. Import and backup restrictions verified. | Future raw-evidence and expanded grants. |
| OPS-27 | PASS. Hash-locked install, dependency audit, safe startup and candidate secrets review. | Final lock/scan and release checks. |

Two health operations are implemented. RG-01 retains WP-02 requirements. Coordinator review and owner acceptance are pending.

## Coordinator correction R1

The reviewed starting commit was `a7d6aaabb83e2f95b4642b2797eac4a33ec02fcb`. The results in this section supersede the initial test totals above. The dependency lock, migration payload, grants, OpenAPI baseline, and two production routes are unchanged.

| Finding | Verified correction |
|---|---|
| F-01 | Shared declarative base and module-owned mappings registered with Alembic. Model registration has exactly the 21 normative columns across the three domain tables. PostgreSQL metadata comparison returned no migration differences, and separate catalog assertions checked keys and named constraints. Runtime ORM session reads, inserts and updates, append-only audit insertion, and backup-role reads succeeded. The ORM maps the database column `metadata` to the Python attribute `audit_metadata`. |
| F-02 | A shared, selective exception handler maps database dependency failures to the canonical sanitized 503. Actual pool saturation, PostgreSQL lock timeout (55P03), statement cancellation (57014), and termination of the test-owned database connection returned 503 through the same handler. Actual foreign-key audit failure (23503) and invalid SQL (42601) returned sanitized 500s. Tests verified UUID correlation, no-store and nosniff headers, safe structured log codes, response secrecy, and rollback. |
| F-03 | The pre-change server-log interval contained generated synthetic credential, evidence, and parameter markers after SQLSTATE 23514 and 22P02. The guarded reload enabled LOG-level diagnostics and terse output, disabled statement and parameter logging, and raised the failing-statement threshold to PANIC. Fresh log tests bracketed SQLSTATE 23514, 22P02 and 23503 between two positive server LOG markers. The bounded interval contained zero credential, evidence, parameter, or foreign-key marker matches, both before and after the subsequent restart. Historical synthetic log entries were left in the restricted file. |

The full-run API probes measured pool exhaustion at 1.05 s, lock timeout at 0.37 s, statement timeout at 0.41 s and disconnect handling at 0.45 s. These are observations from the bounded test configuration. The OPS-14 assertions cover real dependency failures through shared HTTP handling. API-21 assertions cover the standard Error body and correlated, sanitized HTTP and structured logs. OPS-25 assertions cover rollback after a failed audit insert and preservation of denial when the separate audit write fails.

| R1 command or probe | Result |
|---|---|
| Guarded pre-change PostgreSQL server-log probe with generated canaries | Exit 0. Leakage reproduced in the bounded test interval. |
| `python -B -m app.cli.cluster harden-logging`, then `python -B -m app.cli.cluster verify` | Exit 0. Same PostgreSQL identity and PID 22956 after reload. The policy was effective on the live cluster. |
| Focused R1 pytest run | Exit 0. 23 passed. |
| `python -B -m app.cli.cluster migrate --profile dev` and `--profile test` | Exit 0 for each. Both confirmed revision `0001_foundation`. |
| `python -B -m pytest -q -s -p no:cacheprovider` | Exit 0. **65 passed, 0 failed, 0 skipped**. One existing Starlette TestClient deprecation warning. |
| `python -I -B -m openapi_spec_validator contracts/BE-06_OpenAPI_Baseline.json` | Exit 0. The full suite also passed generated OpenAPI validation and two-route comparison. |
| `python -B -m tools.verify_lifecycle --restart-dedicated` | Exit 0. Live 200 and ready 503 during outage, then ready 200 and the test marker persisted. The dedicated PID changed from 22956 to 20520. |
| `python -B -m pytest tests/integration/test_postgres_server_log.py -q -s -p no:cacheprovider` after restart | Exit 0. One passed, zero canary matches in the bounded interval. |

The existing `postgresql-x64-18` service remained Running with listener PID 6272 on both IPv4 and IPv6 port 5432. No operation connected to that instance or controlled its service. Only the dedicated cluster was reloaded and restarted. Its restricted directory ACL and SCRAM loopback binding remained in force.
