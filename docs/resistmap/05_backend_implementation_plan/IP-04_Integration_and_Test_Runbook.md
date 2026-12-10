# IP-04 — Execution runbook (accepted plan; no commands executed)

## Preconditions
Read final plan and normative architecture. Obtain authorized target and approved environment, exact versions and commands in WP00. Record actual branch and base commit, verify clean or explicitly preserved dirty state, segregate test DB and synthetic profile. Never install tools or start services before permission. Do not run a test marked destructive on working or real-data DB; confirm target connection without exposing credentials. No real artifact load.

## Suggested commands after authorization and repository mapping
Adapt names to actual repo/OS and lock; these are examples, not proof of installed tools.
- `python -m pytest --collect-only -q` — record collected test IDs, make sure selectors match. Empty collection is not pass.
- `python -m pytest -m unit -q --junitxml=unit.xml` — isolated business rules.
- `python -m alembic upgrade head` — authorized disposable PostgreSQL DB using migration identity only; log revision, compare actual constraints/grants, no production downgrade.
- `python -m pytest -m "pg or contract or e2e" --junitxml=core.xml` — app uses restricted runtime DB role; use test fixtures and explicit independent connections for concurrency.
- `python -m pytest -m "security or failure or ml_boundary" --junitxml=negative.xml` — include actual shared orchestration seam and process limits. Test-only runner does not load joblib. All injected paths unreachable from released app.
- Validate canonical OpenAPI with approved 3.1 validator; capture generated spec and compare normalized operations, schemas, headers/security and status contracts. Review actual wire responses; document discrepancies as deltas.
- Run restricted pg_dump custom archive and pg_restore into a new empty isolated DB, verify role grants, data, history, and revoke restored sessions before access. Actual credential-safe invocation chosen in preflight, never include secrets in CLI arguments or captured logs.
- `python -m pytest -m recovery --junitxml=recovery.xml` — actual restore assertions, never overwrite working DB. Record measured duration, no asserted RTO.
- Execute perf test workload on approved host; record measured statistics, fixture size/hash and environment. No fabricated load or pass by latency threshold that does not exist.
- Run approved dependency/secret scan with dated advisory DB and explicit exclusions; evaluate findings, not just exit code.
- If actual frontend authorized, inspect exact revision and run actual browser journey (not mocked API). Record consumer reconciliation and screenshots/redacted traces if permitted. No frontend source changes under backend-only plan.
- For WP16 only, after all independent approvals, use pinned ML environment and golden inputs; verify actual artifact digest/classes/feature ordering and isolation, rerun boundary suite and full core regression. If blocked, keep disabled.

## Integration order and evidence
M1 foundation startup/session -> M2 import+case -> M3 full critical journey (WP10 + WP11) -> M4 all P0 -> M5 verification -> independent integrated/ML labels. Freeze accepted commit before release testing. Record version, fixture, command, actual assertions and redacted artifacts per scenario. If a bug is fixed, rerun affected tests and required final regression on final commit; no evidence from old code passed off as current. Review diff and unresolved defects. No PASS if skipped, xfailed, not collected, absent oracle or test-only implementation masquerades as production. A conditional test is N/A only for named profile and with documented approval; inherited status remains unexecuted unless actual evidence. Report precise partial coverage separately, with owner-approved scope and no waived critical controls.

## Release evidence directory proposal
`docs/evidence/<release-id>/` with `commit_and_environment.json`, `fixture_manifest.json`, `actual_coverage.json`, `acceptance_status.csv`, `test_results/`, `contract_diff.json`, `security_results.md`, `recovery.md`, `performance.json`, `consumer_reconciliation.md` (if applicable), `ml_boundary_results.md`, `ml_extension_report.md` (if applicable), `release_report.md`. Store sensitive artifacts in restricted location; report only references and hashes. Evidence reviewed independently; no hidden real data or credentials. Agent assignment remains for agreed workflow after IP05.
