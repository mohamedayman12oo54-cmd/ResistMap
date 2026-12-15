# ResistMap integration review

**Release decision — NO-GO.** This review grants no owner approvals. [Launch guide](LOCAL_EXECUTION_GUIDE.md) · [Operation matrix](IMPLEMENTATION_TRACEABILITY_MATRIX.csv) · [Work packages](WORK_PACKAGES.csv) · [Gates](RELEASE_GATES.csv)

## Starting point

Branch main at bc2fef852c18eacadcb0406162774ca9efab8832. The initial working tree had 143 status entries and an empty index. Existing local feature branches were preserved. The GitHub query returned no open PRs for the configured origin. No new commit, PR, push or merge. Prior and new work overlap in uncommitted frontend files. This evidence describes the working tree, not a clean checkout of HEAD.

## Backend and contract

Both copies of BE-06 version 0.5.0 matched after normalizing line endings. The backend file matched the committed documentation blob byte for byte. The generated schema test compares the 39 P0 operations and 3 conditional operations in the disabled subset, including response contracts. The matrix covers 42 registered operations. This checks generated schemas, not live database behavior. The repository contains 17 plan entries and 73 acceptance scenarios. No scenario is newly signed off by this review.

## Frontend and persistence

Accounts mode uses the local Node service. Its registration, decision, password change and workspace persistence routes are extensions outside BE-06. Local case records use a versioned workspace document. The UI now checks the owner returned with that document, cancels superseded reads and clears protected content on navigation until new session checks finish. The local lab is an office exercise. Account records, static office documents and simulated team roles do not establish scientific evidence or shared authorization.

Core mode selects the original API proxy. It reads the baseline session shape without inventing approval status or local folders. Identity and capability reads use the common client. Core mode provides a limited profile screen. It does not connect the full dashboard, local account registration, case editing, reporting or audit history to the canonical operations. The UI cannot establish email delivery or recovery.

## Execution evidence

- [Python](backend-qa.txt) records 37 selected contract, configuration and database-failure tests. The historic 446-test result in [release evidence](../../evidence/release_report.md) belongs to a different revision.
- [Local page tests](test-pages.txt) exercised registration, review, onboarding, write conflict, expired session, sign-in, case persistence, document classification and profile checks. Rendering 51 route shells includes unavailable and empty states. No complete visual, accessibility or real-browser certification.
- [Core client tests](test-contract.txt) use a local HTTP fixture with a temporary port. They check session shape, identity mismatch, logout, malformed responses, session expiry, service failure and capabilities. No live Core login is claimed.
- Live Accounts check on 5173 returned SQLite ready. A researcher login, workspace owner match, profile capability version Accounts 1.0 and logout were exercised. The existing account had 11 folders. The check made no workspace edits.
- Both TypeScript/Vite builds succeeded. [Source lint](lint2.txt) excludes generated bundles. Accounts build took 39 seconds and Core build took 23 seconds in this run. Build duration is machine dependent. No throughput, latency percentile, load, accessibility or penetration certification was performed.

## Database, data and scientific boundaries

Dedicated PostgreSQL readiness on 5434 returned no response. The guarded start and verification could not establish exclusive listener ownership. The FastAPI ready probe on 8000 timed out. No database recreation, migration, evidence import or rollback was performed. No live Core data or end-to-end scientific experiment was verified. File presence alone does not establish provenance, model validity or authorization. No scientific model was loaded, run or validated. Genomic analysis remains unavailable. No new model or genomic readiness claim is made.

## Remaining work and release gates

The original cluster owner must resolve the dedicated instance identity and readiness before Core integration can be rechecked. Core session and capability behavior still need live confirmation. Full canonical UI coverage, database regression, accessibility, operational testing, recovery delivery and independent review remain open. The nine planning gate entries are snapshots. Historical decisions remain under [Track B](../../evidence/track_b/remaining_obligations.md). OPS-11, independent decisions and final owner approval remain outstanding. No release or scientific activation is authorized by the local results.
