# WP-15-A1 integration reconciliation

**2026-12-12 · READY_FOR_COORDINATOR_REVIEW · Full Core NO-GO**

## Tested revision

| Reference | Commit |
|---|---|
| Accepted WP-15 base | `20516b1e005ee5fc6b949cb2b11826d9dff2d63a` |
| Original tested implementation | `70fd768130f10ce8f0e3277d359dc6742de3499b` |
| Prior [PR 17](https://github.com/mohamedayman12oo54-cmd/ResistMap/pull/17) head and first parent | `cd868eb3cd660a3b53916342b12ee77c67009803` |
| Fetched main after [PR 16](https://github.com/mohamedayman12oo54-cmd/ResistMap/pull/16) and second parent | `6a592766aeb824292042c9c3a6be8da9b594f145` |
| Reconciled implementation on resistmap/wp-15 | `d713105d0f222a062d8aa818293e8389b12ca9e0` |

The clean feature branch matched its remote before fetching main and WP-15. A single normal merge of origin/main into resistmap/wp-15 completed without conflicts. The resumed run used that existing merge. Only evidence changes follow the tested revision.

### Exact integration diff

`git diff --name-status cd868eb d713105` showed only these additions.

```text
A  ml/notebooks/01_Data_Analysis.ipynb
A  ml/notebooks/02_Model_Selection.ipynb
A  ml/notebooks/03_Evaluation_Metrics.ipynb
A  ml/results/held_out_predictions.csv
A  ml/results/metrics.csv
A  ml/results/other_ast_data.csv
A  ml/results/other_ast_models.joblib
```

The ML subtree matched main at Git ID `4a2cf972c3bf3c9aa94922c39e3c4c99f383307b`. No notebooks ran, no contributed dataset was processed and no Joblib file was loaded. Provenance, compatibility and model acceptance remain outside scope.

Relative to main, the tested merge contains the following WP-15 changes. Relative to 70fd768, only the README and twelve evidence files below changed in addition to the seven ML paths. The five verification files already existed at 70fd768.

```text
M  backend/README.md
A  backend/tests/integration/recovery_wp15.py
A  backend/tests/integration/workload_wp15.py
A  backend/tests/unit/synthetic_probe.py
A  backend/tests/unit/test_probe_wp15.py
A  backend/tools/release_contract.py
A  docs/evidence/WP-15-verification.md
A  docs/evidence/acceptance_status.csv
A  docs/evidence/actual_coverage.json
A  docs/evidence/consumer_reconciliation.md
A  docs/evidence/contract_diff.json
A  docs/evidence/ml_boundary_results.md
A  docs/evidence/outstanding_obligations.json
A  docs/evidence/performance.json
A  docs/evidence/recovery.md
A  docs/evidence/release_report.md
A  docs/evidence/security_results.md
A  docs/evidence/test_results.xml
```

The A1 publication adds this report and WP-15-A1-test_results.xml and refreshes WP-15-verification.md, release_report.md, contract_diff.json, actual_coverage.json and outstanding_obligations.json.

## Verification record

The initial A1 checks used Python 3.13.2 in the existing clean environment. All three exited 0. Their results were preserved across the interruption.

| Command under backend | Wall seconds | Outcome |
|---|---:|---|
| `& $run -I -m pip --isolated check` | 0.732 | No broken requirements |
| `& $run -B -m tools.p0_coverage --check` | 17.077 | Historical inventory matched |
| `& $run -B -m tools.release_contract` | 25.182 | Semantic and generated comparison passed |

The [contract report](contract_diff.json) retained the canonical OpenAPI 0.5.0 and generated SHA-256 values. Only the tested revision and backend tree ID changed in the parsed report. All 39 P0 and three disabled P1 operations matched with no missing, unexpected or duplicate IDs. PostgreSQL 18.4 had 24 Core tables, 190 columns, no optional ML tables and ten unchanged migrations through 0010_audit_read.

### Interrupted run and final regression

The interrupted attempt had no complete XML or recoverable exit status. It is excluded from the totals. The dedicated server was down with a stale PID file. The controller's local identity, empty listener check and native pg_ctl status confirmed the stopped instance before native startup and controller revalidation. Only the dedicated 127.0.0.1 port 5434 cluster (identifier 7717734856410800736) was used.

One interrupted project-authored fixture remained. Its account, namespace, timestamps and four new audit events were checked against the original nine-row fingerprint. A serializable transaction completed scoped teardown with row-count guards and verified the original checksum before commit. Before and after regression, development had zero domain rows and test had only the nine original audit rows with ordered MD5 `996df9900b90a35e37b10be75d8df4b6`. The dedicated cluster was returned to its pre-A1 stopped state.

```powershell
$run = '.\.local\wp15\Scripts\python.exe'
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider --junitxml="$env:LOCALAPPDATA\ResistMap\postgresql18\backups\wp15-a1-d713105d-resume\full.xml"
```

[Final regression](WP-15-A1-test_results.xml) at `d713105d0f222a062d8aa818293e8389b12ca9e0` collected and passed 446 tests with zero failures, errors or skips. Exit 0. Pytest reported 599.92 seconds, JUnit recorded 599.910 seconds and command wall time was 602.908 seconds. One inherited Starlette TestClient deprecation warning remained. The run included real PostgreSQL forward migration, native restart, critical journey and the existing disabled-capability test. The model page remained empty, prediction requests remained disabled, readiness worked and no optional tables were queried.

The restricted XML at the path in the command has SHA-256 `d318c18135b5211bf2353f724928e0a3c41c07e33e77434f387933997455102a`. Its sibling execution.txt records commit, elapsed seconds and exit. The published copy omits hostname, timestamp and raw parameter labels. All ordered class and test identifiers matched [the original sanitized JUnit](test_results.xml).

## Evidence reuse

`git diff --exit-code 70fd768 d713105 -- backend ':!backend/README.md'` returned 0. The backend tree ID changed solely because of README content. The architecture baselines and dependency lock were unchanged.

| Original evidence | Decision |
|---|---|
| [Recovery](recovery.md) | Same controller, migration chain, fixture, session handling, application and restore harness. Retain the original dump and restored-data and session checks. No repeat restore or new archive. |
| [Reproduction](WP-15-verification.md) | Same Python environment, wheel-based installation and lock. Dependency consistency, startup and the suite were checked without reinstalling. |
| [Performance](performance.json) | Same queries, workload harness and fixture. Retain measurements at 70fd768. Ordinary suite workloads ran again. No new restored-database timing claim. |
| [Acceptance](acceptance_status.csv) | Original 73 rows and their commit attribution retained. No scenario promotion. |

The coordinator accepted D-006 engineering evidence within its original tested scope. The [register](outstanding_obligations.json) retains 13 groups with 12 outstanding. D-012 awaits independent review of the reconciled candidate. F-WP10-001 remains open. All six integrated ML boundary scenarios remain BLOCKED. Mandatory totals remain 39 PASS, 21 PARTIAL and 6 BLOCKED. Conditional records remain two blocked frontend cases, two unexecuted studies and three inapplicable genuine ML cases. RG-03, RG-04 and RG-05 remain uncleared. Specialist assessment, deferred remediation, genuine ML activation and WP-16 remain outside this assignment.
