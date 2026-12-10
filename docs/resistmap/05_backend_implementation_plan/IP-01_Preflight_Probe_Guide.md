# IP-01 — Read-only preflight probe guide
Status: proposed; not run on the ResistMap execution host. Use only after the Product/Backend owner identifies the intended workspace and permits read-only inspection. Do not execute Claude Code/Codex, install dependencies, change files, create branches, start containers or provision a database under this guide.

## Operator-supplied evidence
- Repository: exact non-secret URL or local workspace path; existing vs greenfield; authorized owner; intended default branch and PR policy. Do not include credentials in URL.
- Host: operating system/version, architecture, CPU, RAM, available disk, intended runtime path. Report summary only, not serial numbers, usernames, secrets or environment dumps.
- Deadline: exact cutoff time on 2026-12-07 Africa/Cairo and available implementation/review time.
- Frontend: source revision and exact planned origin or explicitly unavailable; no assumption of consumer compatibility.

## Optional command probes (trusted tools on intended host only)
Run from the intended repository directory where applicable. A missing executable or command failure is evidence, not permission to install. Use the Python launcher appropriate to the host (`python`, `python3`, or `py -3`).

```text
git --version
git rev-parse --is-inside-work-tree
git branch --show-current
git rev-parse HEAD
git --no-optional-locks -c core.fsmonitor=false -c core.untrackedCache=false status --porcelain --ignore-submodules=all
python --version
python -m venv --help
psql --version
pg_dump --version
pg_restore --version
docker --version
docker compose version
```

Share only clean/dirty and counts from status, not filenames if sensitive. An unborn repository has no HEAD; do not create a commit during preflight. Client versions do not establish server/daemon readiness. Do not show `.env`, remote credentials, shell history or environment variables. Do not run `git fetch`, `git clone`, dependency resolution, DB queries, Docker daemon operations or network tests without separate permission and a known target. A tool version by itself does not establish compatibility.

## Later gated checks (not run now)
- Inspect actual dependency manifests, application tree and tests without mutation. Confirm the canonical repo and commit before any coding.
- Verify supported dependency resolution and a locked install in a controlled environment; record exact versions and dependency scan.
- Confirm local PostgreSQL server version, connectivity, separate synthetic test DB, roles and client compatibility, and loopback port availability with operator-approved local probes.
- Verify Docker daemon only if Compose selected and owner authorizes its use. Never start a container solely to see whether Docker exists.
- Reconcile OpenAPI 0.5.0 with actual frontend source; check origin/CSRF and cookies in browser after authorized implementation.
- Real datasets and ML activation remain blocked; do not deserialize Joblib or inspect secrets.

Record results in IP-01_Preflight_Register.csv. A successful documentary preflight is not implementation authorization.
