# WP-15 recovery record

On 2026-12-12T13:41:39.184793+00:00 the explicit integration test at `70fd768130f10ce8f0e3277d359dc6742de3499b` exercised DB-15, OPS-16 and the restart and storage portions of OPS-17. PostgreSQL 18.4 used the existing dedicated cluster `7717734856410800736` on 127.0.0.1 port 5434. The controller verified its installation, configuration and identity. The initial listener was stopped before this package. No operation targeted port 5432.

## Isolated procedure

From backend in the clean environment, `& $run -B -m pytest -q -s --tb=short -p no:cacheprovider tests/integration/recovery_wp15.py` passed one explicit test in 17.63 s, exit 0. It created `resistmap_test_wp15_2bc9269bcfe64fcca7ffa4df1d891e28` from template0, applied the ten original migrations through `0010_audit_read` using the test migration owner, then ran the actual critical journey with the test runtime and importer. The harness created fresh in-memory CSRF keys and scoped the validated test settings to verified scratch databases. Each runtime connection still checks database, principal, server and cluster. No server was exposed to a browser. The native controller stopped and restarted PostgreSQL after the journey. The same schema and data were recovered and a new application lifespan returned ready 200 and authenticated the original user before backup.

The approved manifest is `backend/tests/fixtures/synthetic/manifest.json`, SHA-256 `90958e59d6e8ff06b7933ce1b255f066bfcaa16d98950a06e564360e5c8edd4a`. Only project-authored fixtures were imported. The restricted local directory is `%LOCALAPPDATA%\ResistMap\postgresql18\backups\wp15-r485jpbd`. It contains history.dump (141541 bytes, custom format), inventory.txt (301 lines, 25 TABLE DATA entries including alembic_version), receipt.json and the separately recorded full suite XML. Archive SHA-256 is `66ff81b6640c861f1178e46859ebbfbde3fe27fd32b203b9d6bf2a3ddf81fc7b`. The test checked the digest again immediately before restore. The directory and temporary password file use the existing restricted backup location. Global roles and binary fixtures are external prerequisites. The controller's existing test roles remained in place. No global credentials were rotated or published.

The harness invoked these commands in the fresh directory using the dedicated installation. These are historical arguments, not reusable database names.

```text
pg_dump --host 127.0.0.1 --port 5434 --username rm_test_backup --dbname resistmap_test_wp15_2bc9269bcfe64fcca7ffa4df1d891e28 --no-password --format custom --file history.dump
pg_restore --list history.dump
pg_restore --host 127.0.0.1 --port 5434 --username rm_test_migration --dbname resistmap_test_wp15_2d900f544b5f4fab899e609dca88408b --no-password --single-transaction --no-owner history.dump
```

All three exited 0. Dump took 0.254 s and restore took 0.3894 s. The harness restored in one transaction into the verified empty destination `resistmap_test_wp15_2d900f544b5f4fab899e609dca88408b`. Runtime and importer connections were withheld until all restored sessions were invalidated. Both disposable databases were removed by the harness after verifying their original identities. The archive remains restricted. No overwrite, off-site recovery, RTO or RPO claim.

## Independent comparisons before session changes

The cumulative dictionary test compared all 190 P0 fields, PostgreSQL types, collations and nullability across 24 tables. No optional table appeared. SHA-256 covered independently selected full rows including IDs, foreign keys, timestamps and original text. The harness sorted PostgreSQL JSONB row text, encoded the row tuples as JSON with Python defaults, then hashed the bytes. Each entry below matched on both sides. Raw values remain local.

| Domain table | Source rows | Restored rows | Matching SHA-256 |
|---|---:|---:|---|
| ast_observations | 12 | 12 | `e995ed050154c091b8d700cdd958815c0478af168fb7a01955abf449ba9b3292` |
| audit_events | 35 | 35 | `5de1b2f03bf327f1fb839c5cedd38ce05adeedfcae9f557077b477d213f16fce` |
| case_evidence | 4 | 4 | `638bbbc5257d8044a5dd49d112dc5e7ef805895adcee377206908cb9daaab646` |
| case_members | 1 | 1 | `870d6d6bedf547f7f720c96eb8ed8711201f40e2a8388a54c682243bbf981a2f` |
| data_quality_flags | 43 | 43 | `aed3049c589f11db7dec938a5a2a25a5258cf460d919891688ea5f21d2fc970e` |
| data_sources | 1 | 1 | `79df6ed1ed0af0fdafecbdcd0609463e76c9a12cfb33ba157da9a5312d448025` |
| dataset_releases | 3 | 3 | `a7466ef7539c5141bd82cf88d3ae25fad6d3f42c2d2ca1fa3c2562b3db19044e` |
| disclosure_decisions | 1 | 1 | `7d5ecadb91048709ddef8795cf82111c47ab2ccc50d8244a2804aba6b106cc0e` |
| dispute_notes | 2 | 2 | `f7cbaa7bd1b8b73b650ec99e1e6415ccb51b3363552b434428456dd6a8e694fd` |
| disputes | 1 | 1 | `fcc643eb59f33435389a7b53845206daea05c7803e6db64aba9f26d026089579` |
| genome_metadata | 4 | 4 | `9c9d4bf87ec740242bc924470f4551abd7486a63bc8a7231be37aee6f49afcc4` |
| identifier_claims | 25 | 25 | `03bb0ce828cc13e636f9c1ed6487bdf10de6a2fd2593bc105726e5dec0b74421` |
| identity_investigations | 2 | 2 | `c7be88c8613cdf951578207d69bf0cbc0b09e8687aaf69a5989510cfc8a94b5c` |
| identity_links | 5 | 5 | `94403252a5ef9539c55bc8aa8f8bbd0591627a991c6466de1d81f99bce236684` |
| import_runs | 3 | 3 | `4e357aafc786a929b97abe122782a11e3d9d19694352316ad23fbcccf96bfda5` |
| research_cases | 1 | 1 | `8688b68afe778929679e1589cdc1c5fbb7086c61a5acf13f935c7abb2844e4a3` |
| research_reports | 1 | 1 | `d59c5eaa70591a408cb0df6c905abf7808c506b80f73dbc23b7feddc626e636d` |
| review_evidence | 3 | 3 | `5bc7db255b014c9a2e65f906ec515922d16c4990ae4eee55f97992fdb970bbb4` |
| review_notes | 3 | 3 | `fbaea4109d4417aedf4a048e3d9550f145e441aebc42df5bf8f6baa9ff9c9c0e` |
| sessions | 4 | 4 | `9f77a64dd962e557cf9002671b5253cfde5bf638a8c96e17603409f013d7df56` |
| source_corrections | 1 | 1 | `a3ca514664ac364d6484990fe3f94bcd89043cbacd1efe89a45b921d849e83f2` |
| source_records | 20 | 20 | `575dd464f85944f7b55a788a05372b738af553587289ad53721d5afc12b4c7be` |
| usage_decisions | 11 | 11 | `d3d366f91044145721c50f7f3939df3f03e89226d0bc2b46f94db6e757233430` |
| users | 3 | 3 | `da128bfbb630d73398d32dd106c05f75dbe2bae8592e5ec8da1ee3ae9ea71166` |

| Catalog comparison | Each side | Matching SHA-256 |
|---|---:|---|
| constraints | 284 | `ce28d0792b4982bc558002347aadde076b6670ee2f5afa1efe653a019870b91d` |
| indexes | 74 | `e99c8cc9b0ff1d58b015ee7f3358fa0c6c8ca2ed20ff4463c7af3f4b84835fa4` |
| table_grants | 243 | `d4dee1c1e3d52b94a044bcb6fafa0e740091073f275dbc1de165f062690cb902` |
| column grants | 1344 | `d10d741955f7777ffdb62de1f3e570ff0b5ec5bea60d6b01c2caebf3ffc31327` |
| functions | 18 | `02538504ea1d18921229427e2a1b6b6e838abe5882d2e28fd6ab8788fcd5a1b2` |
| triggers | 11 | `bd07c63ebac867f0ce8e486b608921264c96c78499b9f95fc231c7c777d8b3d2` |

Two development rehearsals stopped at strict catalog text comparison. Only ck_disclosure_reasons and ck_identity_method differed in redundant grouping of AND clauses after parsing the dump. The frozen verifier compares PostgreSQL-formatted constraint definitions with table, name and validation status. All 284 matched. Neither the schema nor the predicates were edited.

The journey and equality checks preserved two repeated occurrences above distinct release/digest pairs, exact 562.5690 and 562.56900 text, import and projection lineage, flags, a candidate correction, revoked membership, active and removed attachments with distinct replacement identity, two investigations, revision and dissent, the original dispute links, denied decision and 35 audit events. The report snapshot independently recomputed to `a3c74d49947f0a7c96ce9dd63e652dc444f727a59c4858a72c068fddd87cf1a7` before and after recovery and on HTTP retrieval.

## Intentional differences after comparison

The migration owner revoked all 4 active restored sessions in one transaction and verified none remained active. The restored app returned ready 200, the previous synthetic session returned 401 on /auth/me and a new login returned 200. Archived case, three notes, one dispute and stale original report were retrieved with 200. A test-only SQLSTATE 53100 trigger on the destination produced explicit 500 with unchanged case count and a subsequent 201 after removal. No disk was filled. Subsequent logins, test writes, audits and the [workload](performance.json) affected only the scratch destination. The original source snapshot still matched after that work.

Before and after the rehearsal, full domain and revision fingerprints matched for resistmap_dev (`291488fbc4cce736edcaa1d56fb4a55c04799827ff756244213ff52f5e978c3f`) and resistmap_test (`453232fe7a2e8123e074db57e27492c5177ce5203713c31a619d201f10ecb311`). These are content checks, not comparisons of physical storage files. Recovery is demonstrated within this synthetic environment. Independent gate review is pending.
