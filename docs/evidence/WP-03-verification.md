# WP-03 verification

## Scope and predecessor

The accepted merge of WP-02 is `804d395672336ade850b7356861468b37cc25e3f`, containing WP-02 candidate `3f079c724ec3f44859eae97dedbbdb873bcbd1bb`. GitHub verified the merge as remote main. The WP-03 branch starts at that merge. Its accepted predecessor suite passed 102 tests before implementation.

WP-03 adds the offline synthetic evidence schema, catalog, rights and import services, and candidate correction history. The API remains at six P0 and three conditional disabled P1 operations. Python 3.13.2, the isolated backend environment, the dependency lock, the canonical OpenAPI copies, and the original migration bytes were preserved.

## Migration and grants

`0002_evidence` is a forward-only Alembic revision. It adds `data_sources`, `dataset_releases`, `usage_decisions`, `import_runs`, `source_records`, `identifier_claims`, `genome_metadata`, `ast_observations`, `data_quality_flags`, and `source_corrections`. The new subset is 10 tables and 88 columns. The actual cumulative catalog is 13 domain tables and 109 domain columns, plus Alembic metadata. Dictionary validation covers actual types, nullability, and identifier collation. Alembic metadata comparison returned no differences against the migrated catalog. The empty, separately verified rehearsal database was upgraded to the original revision and then the new revision and removed from the dedicated cluster.

Database checks and triggers enforce the composite run/release reference, per-occurrence ordinal, nonunique raw digest, string/null JSON fields, exact C collation, matching projection kinds, typed parse-state consistency, one successful run per release, valid terminal transitions, explicit same-scope supersession, and candidate-only acyclic corrections. The correction insert trigger serializes graph changes, including opposite concurrent edges. Restricted roles lack update and delete rights for raw evidence and rights history. The rights decision policy, fixture trust, artifact checks, coordination, and atomic publication are enforced in the offline service. The operator migration identity retains its DDL authority.

| Identity | Verified scope |
|---|---|
| Migration | Owns evidence DDL and records approved synthetic registration and rights decisions. |
| Runtime | Reads evidence and retains predecessor session permissions. PostgreSQL returned 42501 for inserting, updating or deleting source records, deleting rights history, and running importer-only functions. Predecessor DDL and audit-change denials still passed. |
| Import | Reads evidence, inserts only the publication and candidate tables it needs, and updates terminal run fields only. Narrow guarded functions handle release row locking, selected active operator UUID lookup, and constrained audit insertion. PostgreSQL returned 42501 for reading password hashes or session digests, editing release/rights/parser history, and arbitrary audit inserts and deletes. |
| Backup | Reads the dedicated domain and version tables. PostgreSQL denied writes. |

## Synthetic authority and reconciliation

The immutable manifest records project-authored fictional provenance under `resistmap-fictional-demo`. The code pins manifest SHA-256 `90958e59d6e8ff06b7933ce1b255f066bfcaa16d98950a06e564360e5c8edd4a` and each approved file digest. Its policy is `engineering_demo`, audience `internal_engineering`, and internal import, view and analyze operations. Authority and basis are verified against the pinned project fixture policy and an explicitly selected active operator. A technical role alone grants no data rights. Expiry and supersession affect the current exact scope. Multiple current heads, unknown rights, unverified authority, real-data metadata and explicit denial failed closed. An opener spy verified zero protected file access for each denial and for revoked replay.

| Snapshot | File SHA-256 | Source | Genome | AST | Claims | Flags | Candidate corrections |
|---|---|---:|---:|---:|---:|---:|---:|
| genome-v1 | `4d8ab55fd2666c0d94c4f8f869d1785a37ce20b5612cc61b71574450e4114a7f` | 4 | 4 | 0 | 7 | 10 | 1 |
| ast-v1 | `b2053a6121436b334767b6532f1c9e780c24403fc8d838bad9ab2a228291e52b` | 12 | 0 | 12 | 12 | 30 | 0 |
| crosswalk-v1 | `1124a8dd39fe525e96e6acc864071c9b7474ab680faec8f379acbd16283969d6` | 4 | 0 | 0 | 6 | 3 | 0 |

Expected and observed counts matched. Each publication reached succeeded and exact replay retained run ID, row IDs and hashes, claims and flags. The genome and AST fixtures each contain a duplicate pair with distinct IDs and the same logical digest. One separate candidate correction was registered for the genome snapshot. Counts are source occurrences and technical projections.

CSV is strict UTF-8 without BOM, with an approved comma delimiter, exact headers, and a reserved null marker and leading-backslash escape. The file limit is 65,536 bytes, with 100 rows, 16 columns and 1,024 characters per cell. Hashing and parsing use the same bounded bytes from a verified handle. The logical digest hashes compact UTF-8 JSON pairs in declared header order. JSONB stores the decoded raw strings and nulls. Identifiers preserve trailing and leading zeroes, whitespace and collisions. Dates remain event-specific raw text. Parser `synthetic-csv-v1` preserves scalar and censored Decimal bounds, compound values without a numeric projection, ambiguity and sign conflict, missing and invalid forms, and original phenotype. `synthetic-rules-v1` flags are technical observations. A second rule version was appended in a test and the first remained present.

## Import, failure and recovery

An import owns a bounded session advisory lease before taking transaction locks. An initial unprotected metadata screen reads neither artifact nor receipts. Each protected transaction verifies the operator, then locks the release rows in UUID order. Rights, exact bytes, parser and fixture counts are verified before the durable started attempt. Publication rechecks rights and commits all occurrences, projections, flags, success state and success audit together. The lease prevents live attempts from being mistaken for abandoned attempts. When the process exits, its physical connection releases the lease and any uncommitted publication. A retry reconciles the abandoned attempt before a new publication. An ambiguous existing partial publication is rejected by the database transition check.

Tests observed unchanged state through two concurrent identical calls and through a controlled concurrent digest conflict. A changed parser version rejected replay. An independent database connection saw no rows staged before commit. Both an injected mid-publication failure and a real success-audit insert failure rolled back publication and left failed attempt history. A rights denial recorded after durable start blocked publication. A separately spawned test importer signaled after staging, and only that process was terminated. A parallel retry while it was live returned IMPORT_ACTIVE and preserved the started attempt. A later retry recorded ABANDONED, then published successfully with a new attempt.

Correction links require current view rights and successful project-owned occurrences of the same kind. The original source records are retained. They cannot refer to themselves, form duplicate pairs or cycles, or assert provider attestation. The service uses sorted release locks before the correction graph lock, preserves the established account lock discipline, and introduces no case lock.

## Execution evidence

| Command or verification | Actual result |
|---|---|
| Scoped Git fetch, guarded dedicated identity, and predecessor `python -B -m pytest -q -s --tb=short -p no:cacheprovider` | Exit 0. 102 passed, 0 failed, 0 skipped before implementation. |
| Guarded `python -B -m app.cli.cluster migrate --profile test` | Exit 0. Forward migration applied. |
| Focused parser, schema, rights, and ORM tests | Exit 0. 56 passed. |
| Focused import runs | The first run identified a lock-order issue returning PUBLICATION_FAILED during a live competing import. Lease acquisition was moved before transaction locks. The follow-up verified active-attempt preservation and crash recovery, and identified a test-only canary fixture reference that was corrected before the final suite. |
| `python -I -m pip check` and `python -I -B -m pip_audit --strict --no-deps --disable-pip -r requirements.lock --progress-spinner off` | Exit 0. No broken requirements or known locked-dependency advisories. |
| Final `python -B -m pytest -q -s --tb=short -p no:cacheprovider` | Exit 0. 166 passed, 0 failed, 0 skipped. One existing Starlette TestClient deprecation warning. |
| `python -I -B -m openapi_spec_validator contracts/BE-06_OpenAPI_Baseline.json` | Exit 0. Canonical semantic validation passed. Generated contract validation and operation comparison passed in the suite. |
| `python -B -m app.cli.evidence_backup --candidate 804d395672336ade850b7356861468b37cc25e3f` | Exit 0. Restricted custom development backup at `0001_foundation`. SHA-256 `1032e74f34d0ebca5a00d33178eea4601f94e1fd6292d1c8bbc0f8f9c5f065d6`. Archive listing verified. No restore was performed. |
| Guarded development migration with backup digest and before/after fingerprints | Exit 0. Advanced to `0002_evidence`. Account, session and audit row counts and ID fingerprints matched. Development had zero fixture rows. |
| Dedicated lifecycle test with evidence publication | Passed in the final suite. Liveness remained 200, readiness returned 503 during the dedicated outage and recovered to 200, and evidence replay returned the original receipt after restart. |
| Separate guarded test CLI run using `app.cli.fixtures register/rights` and `app.cli.import_data import/correction` | Exit 0 for registration, deny and allow decisions, authorized import and candidate correction. Denied import exited 1 with only the safe rights code and correlation. |
| `python -B -m pytest tests/integration/test_evidence_schema.py -q -s --tb=short -p no:cacheprovider` | Exit 0, 16 passed after removal of trailing whitespace from the frozen SQL. The SQL token sequence was unchanged. |

The dedicated PostgreSQL 18.4 cluster verified its system identifier, data directory, SCRAM policy, protected ACL and loopback listener on 5434. Its PID changed from 24048 to 19540 on controlled restart. The existing PostgreSQL service remained Running with PID 6272 on both port-5432 listeners. Mutating import tests used only the verified disposable test database. Synthetic canary values remained absent from inspected CLI, audit metadata and bounded server-log intervals. No unauthorized artifact copy was retained.

## Assigned scenarios

| Scenario | Status | WP-03 evidence and remaining scope |
|---|---|---|
| DB-01 | PASS | Trailing zeros, leading zeros, exact whitespace and colliding claims preserved. |
| DB-02 | PASS | Duplicate occurrences are separate, and replay preserved row and projection identity. |
| DB-03 | PASS | Conflicting bytes rejected for the same snapshot without replacement. |
| DB-04 | PASS | Mid-import rollback and no partial visibility on an independent connection. |
| DB-05 | PASS | Compound, censored, malformed, missing, and contradictory MIC expressions preserved. |
| DB-06 | PASS | Source phenotype retained, including blank and null. |
| DB-09 | PASS | Missing, unknown, expired, conflicting, revoked and unverified rights denied before the artifact opener. |
| DB-13 | PARTIAL | Candidate history and immutable references verified. Report pinning remains future work. |
| DB-20 | PASS | Real-kind registration metadata rejected as an import target even for the verified admin operator. |
| API-07 | PARTIAL | Internal occurrence and exact identifier fidelity passed. Evidence wire behavior belongs to WP-04. |
| API-08 | PARTIAL | Internal null, blank, and compound fidelity passed. Wire behavior belongs to WP-04. |
| API-20 | PASS | Offline CLI replay and guarded failure behavior verified. |
| OPS-01 | PASS | No protected reads, publication, or count in rights-denied paths. |
| OPS-02 | PASS | Colliding claims and lexical uncertainty represented without biological identity or characterization. |
| OPS-05 | PASS | Replay, conflicts, and candidate correction provenance. |
| OPS-06 | PASS | Real test importer terminated before commit, live attempt protected, stale attempt reconciled, retry succeeded. |
| OPS-26 | PASS | PostgreSQL-enforced runtime, importer, migration and backup separation. |

The WP-03 portions are complete. Frontend, evidence APIs, report history, case authorization, authority gates, and full release verification retain their assigned scope. RG-02 remains uncleared pending WP-04 and WP-05.
