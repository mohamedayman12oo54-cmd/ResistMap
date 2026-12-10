# ResistMap backend

WP-01 provides the local synthetic foundation for PostgreSQL 18 and Python 3.13 on Windows x64. The API exposes two public loopback operations, `GET /api/v1/health/live` and `GET /api/v1/health/ready`. Users, sessions, and audit events are the only domain tables. Authentication and application account provisioning belong to WP-02. Real data, genuine ML, external disclosure, and non-loopback operation are disabled.

Run the following commands in PowerShell from `backend/`. Use the trusted installed CPython executable directly if the Python launcher has no registered installation.

## Locked environment

```powershell
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
& $python -I --version
& $python -I -m venv .venv
$run = '.\.venv\Scripts\python.exe'
& $run -I -m pip --isolated install --index-url https://pypi.org/simple --only-binary=:all: --require-hashes -r requirements.lock
& $run -I -m pip --isolated check
```

The lock includes exact runtime, test, migration, and verification versions and one verified official PyPI wheel hash per package for CPython 3.13 on Windows x64. The first tested interpreter was 3.13.2. A maintained 3.13 patch on the same platform should repeat the installation and verification suite before being recorded as compatible. No activation is required. For a verified offline wheelhouse containing the locked artifacts, replace the index argument with `--no-index --find-links <wheelhouse>`. Keep wheel caches under the untracked virtual environment.

## Dedicated PostgreSQL

The cluster uses the trusted PostgreSQL 18 native binaries from Program Files. It owns `%LOCALAPPDATA%\ResistMap\postgresql18\data` and separate `runtime\` and `logs\` subdirectories. The cluster is a user process with no system service and listens only on `127.0.0.1:5434` using SCRAM. The local Windows build was accepted for synthetic development. It is past vendor servicing.

```powershell
# Run init once, against the absent dedicated directory.
& $run -B -m app.cli.cluster init
& $run -B -m app.cli.cluster start
& $run -B -m app.cli.cluster verify
& $run -B -m app.cli.cluster provision
& $run -B -m app.cli.cluster migrate --profile dev
& $run -B -m app.cli.cluster migrate --profile test
```

The guard verifies the registered data path, owner identity, PostgreSQL system identifier, actual server address and port, and the loopback listener's PID and executable before administrative actions. Initialization refuses to overwrite an existing directory. Provisioning can be repeated and preserves database contents. If initialization fails after creating its directory, inspect the failure and retain the directory for review before attempting recovery. The command targets port 5434 explicitly. Resolve any conflict on that port before starting ResistMap.

For a running dedicated cluster initialized with the original WP-01 configuration, apply the R1 logging policy once:

```powershell
& $run -B -m app.cli.cluster harden-logging
& $run -B -m app.cli.cluster verify
```

The command verifies the live cluster and recognized configuration, replaces its configuration atomically, and reloads it. New clusters receive the policy during initialization. PostgreSQL keeps lifecycle and other LOG-level diagnostics with terse messages and parameter logging disabled. Ordinary SQL errors stay out of the server log because PostgreSQL can include input values in the primary error message. The application logs the request ID, status, and safe code for mapped dependency errors. The disposable test suite inspects a bounded server-log interval between synthetic diagnostic markers.

Each of `resistmap_dev` and the disposable `resistmap_test` has distinct migration, runtime, import, and backup credentials. The migration role owns the database and foundation objects. Runtime can read access state and the migration marker, manage session rows within its grants, and append audit events. Runtime has no DDL, role escalation, audit history updates, or audit deletion. The offline import identity has no current table privileges. Backup has read access to the four installed tables. PUBLIC database and schema grants are revoked.

Provisioning generates the runtime database credentials and independent 32-byte CSRF keys and stores them in per-profile files under the restricted `runtime\` directory. `.env.example` documents the required fields. Keep credentials files and logs local. Use the guarded migration command instead of running Alembic directly.

## Start, verify, and stop

```powershell
& $run -B -m app.cli.serve --profile dev
```

From a second PowerShell window:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/v1/health/live
Invoke-RestMethod http://127.0.0.1:8000/api/v1/health/ready
```

Both responses are `{"status":"ok"}` with a current development migration. An unavailable database or incompatible schema revision yields a sanitized 503 on readiness. Liveness remains independent. A 400 with `Invalid host` means the request used a Host value outside the local allowlist. Use the loopback URL above. API diagnostics are safe structured logs. PostgreSQL startup diagnostics are in the dedicated restricted log directory.

Stop the foreground API using Ctrl+C in its terminal. Stop PostgreSQL using the guarded command, which checks the live identity before passing the exact ResistMap data directory to native `pg_ctl`.

```powershell
& $run -B -m app.cli.cluster stop
```

## Verification

```powershell
& $run -B -m pytest -q -s -p no:cacheprovider
& $run -I -B -m openapi_spec_validator contracts/BE-06_OpenAPI_Baseline.json
& $run -I -B -m pip_audit --strict --no-deps --disable-pip -r requirements.lock --progress-spinner off
```

The full suite requires the provisioned disposable test database. For a DB-free run use `pytest tests/unit tests/contract` through the same Python executable. Contract tests verify semantic validity, exact canonical Git bytes, and the generated two-operation subset. The canonical response catalog is represented in the generated document. Authentication and other future operation behavior is verified in its assigned packages.

With the API port free and no active development session, the lifecycle verifier starts its own API process and briefly stops **only** the guarded ResistMap cluster. Run it separately from the suite.

```powershell
& $run -B -m tools.verify_lifecycle --restart-dedicated
```

The verifier exercises HTTP liveness and readiness through the outage, then verifies a synthetic persistence marker and readiness recovery. It inserts and removes the marker in the disposable test database. Keep the cluster running for subsequent development or use the guarded stop command above.

The foundation tests do not establish full-Core or integrated release readiness. Consumer reconciliation, full authentication, real-data and ML authority gates, and later security, backup/restore, and acceptance obligations retain their assigned scope.
