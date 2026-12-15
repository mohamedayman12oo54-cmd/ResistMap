# Windows local execution

From PowerShell in E:\Ai2\ResistMap\frontend with Node 24 and installed dependencies, run the following.

    .\launch.ps1 -Mode Accounts
    .\launch.ps1 -Mode Accounts -CheckOnly

Use http://127.0.0.1:5173/#/login in the same Windows profile. The existing SQLite database lives under Documents\Codex\ResistMap-Accounts. No import, reset or password changes are needed. On first checkout without dependencies run npm.cmd ci with Vite stopped. The launcher requires an existing account database. Do not copy credentials into the repository.

## Original Core connection

The following is a conditional procedure. Core did not pass the cluster check in this environment. Stop the foreground Accounts Vite process using Ctrl+C before switching. Use the registered owner environment and existing dedicated development cluster. Never reinitialize an existing cluster.

    cd E:\Ai2\ResistMap\backend
    .\.venv\Scripts\python.exe -B -m app.cli.cluster start
    .\.venv\Scripts\python.exe -B -m app.cli.cluster verify

Stop on any failure. When verification succeeds, start the existing backend in the foreground.

    .\.venv\Scripts\python.exe -B -m app.cli.serve --profile dev

In a second console run the following.

    cd E:\Ai2\ResistMap\frontend
    .\launch.ps1 -Mode Core

The launcher checks database identity and API readiness before starting Vite. Use a provisioned Core account. Check the real identity and capability fields after login. The SQLite accounts are independent. Leave VITE_API_BASE_URL unset for the bundled proxy. Core serves identity and capabilities only. No automatic switch to SQLite occurs.

Use Ctrl+C in each console you started. Only stop the dedicated cluster if you started it and no other client needs it. Use the registered owner's backend console and .\.venv\Scripts\python.exe -B -m app.cli.cluster stop.

## Repeat checks

    cd E:\Ai2\ResistMap\frontend
    npm.cmd run build
    npm.cmd run build:core
    npm.cmd run lint
    npm.cmd run test:contract
    npm.cmd run test:pages
    cd ..\backend
    .\.venv\Scripts\python.exe -B -m pytest -q --tb=short -p no:cacheprovider tests/contract/test_baseline.py tests/unit/test_config.py tests/unit/test_database_failures.py

The frontend tests use a temporary SQLite store and a separate HTTP contract fixture. The Core build goes to dist-core, leaving dist for the Accounts server.
