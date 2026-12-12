# WP-15 Track A verification index

## Current Track B evidence

[Track B verification and file hashes](WP-15-Track-B-verification.md) records the B0-01 closure, execution dispositions and current obligations. The original B0 planning inventory remains unchanged.

## Current integration evidence

[Coordinator acceptance](WP-15-A1-acceptance.md) closes A1 and the D-012 integration review only. The final decision remains open. [Track B planning](track_b/track_b_plan.md) preserves the scenario ledger.

[WP-15-A1](WP-15-A1-integration-reconciliation.md) records the merge into the feature branch, [integrated regression](WP-15-A1-test_results.xml) and evidence reuse for `d713105d0f222a062d8aa818293e8389b12ca9e0`. The current contract, coverage, obligations and release decision refer to this candidate. The original [WP-15 record and hashes](https://github.com/mohamedayman12oo54-cmd/ResistMap/tree/cd868eb3cd660a3b53916342b12ee77c67009803/docs/evidence) remain available at `cd868eb3cd660a3b53916342b12ee77c67009803`. The following run history retains the original attribution.

## Original WP-15 identity and scope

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

SHA-256 values cover Git content with LF endings. A1 updates the contract, coverage, disposition and register. Original JUnit, control records, workload, recovery, consumer assessment and scenario ledger remain attributed to WP-15.

| Artifact | Purpose and verification | SHA-256 |
|---|---|---|
| [contract_diff.json](contract_diff.json) | Semantic checks, register and catalog inventory | `651ad31755264bbf7814239a887fab049af9cfec9b0f563fc6244e6995498926` |
| [test_results.xml](test_results.xml) | Sanitized frozen regression matched to restricted source | `694d63ed68d76d49655fcc4aa15409a73ee63a4f917eb06cab41acefd9206dbf` |
| [security_results.md](security_results.md) | Rerun controls and remaining specialist review | `bf769d16a0d458e19e2663372671ccea9b4e9112c7583bb3e0212e014697e3f8` |
| [ml_boundary_results.md](ml_boundary_results.md) | Disabled behavior and missing shared execution | `2fb28b6e3489c4872c60b54d9c48be74a1e5079d52d9f321365c5d8087a5f0c2` |
| [recovery.md](recovery.md) | Independent SQL, backup, restart and restored HTTP checks | `154999db5bbbd94a9b95998f7831c22127130d2c315a029f16d01e15b258aaae` |
| [performance.json](performance.json) | Actual response timings, process measurements and SQL plans | `0cc3a4e1b3dce48bb0d88ca0c8bb26fb628917082b6b3752148c3f7c2feae8ac` |
| [acceptance_status.csv](acceptance_status.csv) | CSV comparison to IP-04 and executed modules | `82b1d67fd5f9af2dbcbad46158fb94b7bdcdee81446036be3b37f934da707cdb` |
| [actual_coverage.json](actual_coverage.json) | Recomputed totals, identities and release decision | `d2da61d0b669ab67e099e1e5fd22ad93f1688dc384a467f1495c98a6064d234b` |
| [consumer_reconciliation.md](consumer_reconciliation.md) | Frontend tree inspection and wire expectations | `23cf6304bc157eef53962b66c00d7d96f4ddd64c165a9cc1970b26abf37e4c28` |
| [release_report.md](release_report.md) | Gate and scope reconciliation | `8dea47f8034f534841902ed618a54866f169e7a38b1d2aadcd80a32c1de2aa07` |
| [outstanding_obligations.json](outstanding_obligations.json) | Carry-forward review and dependencies | `f249a9254e7a47c086c828dc28471bf1b6209c4e9e715f8bedacd9a615689ac2` |
| [WP-15-A1-integration-reconciliation.md](WP-15-A1-integration-reconciliation.md) | A1 integration diff, verification and reuse | `a653152658b5c1463d6c5bf799858a7f30adef91e33aaa7468024c2726c2c5a9` |
| [WP-15-A1-test_results.xml](WP-15-A1-test_results.xml) | A1 full regression, matched to restricted XML | `92f5d2cba8f0e161adf3a7be2168f863e34bc2c63d0d8ea15dc3ff9f5958e68e` |
| [WP-15-A1-acceptance.md](WP-15-A1-acceptance.md) | Coordinator disposition and merge identity | `899e03df29ea91a8da92ba3b9b61976f095ed58a9f4e371b81d3a494577a7f12` |
| [WP-15-Track-B-verification.md](WP-15-Track-B-verification.md) | Current execution and disposition index | `ba34d090fc755a9be1987cc0be102e287941e3e7292cbbdf46a5566467ae65e0` |
