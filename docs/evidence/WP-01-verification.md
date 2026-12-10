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
