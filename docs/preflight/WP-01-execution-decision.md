# WP-01 execution decision

The owner accepted coordinator-reviewed WP-00 and replaced its execution HOLD with a conditional authorization for WP-01. The authorized workspace is `C:\Users\SKY TOP\Projects\ResistMap` and the integration branch is `main`. The GitHub comparison confirmed remote main at the accepted DOC-00 merge, `61f1c7433603d93ccdd7fc03ffe779eec3e40f79`. The authorized writer works on `resistmap/wp-01`, with coordinator review and owner-controlled merge.

| Owner decision | Verification in WP-01 |
|---|---|
| Use the current Windows host for local development | Windows 10 Pro 20H2 remains an accepted local development limitation. Hardware requirements were not added. The first package-install attempt raised a memory error. Bounded wheel downloads and hash-verified local installation recovered successfully. |
| Use isolated Python 3.13 from official PyPI | Trusted Python 3.13.2 directly executed. The Windows x64 lock was resolved against PyPI. The fresh project environment was installed with 74 wheel hashes and passed `pip check`. |
| Use a dedicated native PostgreSQL 18 cluster | The PostgreSQL 18.4 binaries were reused. The independent cluster was initialized in a restricted LocalAppData directory and verified at `127.0.0.1:5434` with SCRAM. Live system identifier, data directory, listener, process executable, and the two database identities were checked. |
| Use OpenAPI 3.1 semantic verification | The byte-identical API 0.5.0 contract passes openapi-spec-validator. Generated schema tests cover the two implemented operations. |
| Build the synthetic Core foundation | Local synthetic-only configuration is enforced. Genuine ML, real data, and external disclosure stay disabled. |
| Proceed without fixed scheduling inputs | The owner retains scheduling and approved execution with this decision. Mandatory verification remains in scope. |

WP-01 authorization covers its implementation, local provisioning, testing, commits and feature-branch publication. Acceptance is for the coordinator and owner. RG-01 includes WP-02 and remains uncleared.
