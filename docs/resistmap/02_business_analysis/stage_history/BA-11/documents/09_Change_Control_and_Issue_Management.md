# BA-11 — Change, Issue and Audit Governance

## Source record preservation
- **151** BA10 issues have been copied byte-for-byte to `registers/BA11_OPEN_ISSUES_INHERITED_UNCHANGED.csv`.
- **39** BA09 proposals have been copied byte-for-byte to `registers/BA11_CHANGE_PROPOSALS_UNAPPLIED_UNCHANGED.csv`.
- **66** requirement source statements are copied without editing under `immutable_reference_registers/BA08_REQUIREMENTS_REGISTER.csv`.
- The BA10 **1,560** trace edges are copied byte-for-byte to a BA11 convenience register, and no claim of scientific validity follows from them.

The BA10 issue register contains distinct statuses: `BLOCKED` (16), `BLOCKED FOR DATA TRANSFER` (1), `BLOCKED_FOR_DATA_SHARING` (1), `BLOCKED_FOR_DATA_USE` (1), `BLOCKED_FOR_EXPORT` (1), `BLOCKED_FOR_INTERPRETATION` (1), `BLOCKED_FOR_JOIN_POLICY` (1), `BLOCKED_FOR_M2` (1), `BLOCKED_FOR_SCIENCE_CLAIMS` (1), `BLOCKED_FOR_SENSITIVE_PROCESSING` (1), `BLOCKED_WHERE_APPLICABLE` (1), `DEFERRED` (2), `NOT EXECUTED` (1), `OPEN` (99), `OPEN / NOT AUTHORIZED` (1), `OPEN_DOCUMENTARY` (1), `OPEN_REVIEW_OR_BLOCKED` (20), `UNKNOWN` (1). The numbers reflect the exact original `Status` column; do not rename all 151 as a literal `OPEN` status or mark them closed.

## Change lifecycle proposal (not institutional policy)
1. Record change with source and requester.
2. Distinguish correction to *document text* from a change in actual scientific/business policy.
3. Link original item IDs and original hash/version.
4. Assess rights/clinical/safety/science/role/option and acceptance impacts.
5. Obtain the **correct** authority's explicit decision; if unavailable, hold.
6. Publish a new version and record what it supersedes.
7. Re-evaluate affected needs, options, requirements, acceptance, reports, data contracts and downstream documentation as appropriate.
8. Keep historical source readable and immutable.

### Example: proposed AST classification reinterpretation
A proposal to interpret historical `I` labels cannot be approved merely as an FR text edit. It may affect source measurement meaning (BA04), scientific rule owners (BA05), gap/value rationale (BA06), options (BA07), requirements/AC/QR (BA08), verification and users (BA09), trace and priority (BA10), and this handoff. Qualified original policy context and the correct institution/lab/domain authorization are mandatory before any acceptance. No such change was made in BA11.

### Change impact on option selection
If O0 wins, M1-only requirement candidates become unnecessary for that release; they are not deleted without an owner-reviewed decision record. If M1 later wins, FR-25...FR-28 must still be evaluated for proper governance/process classification rather than being smuggled into a system feature backlog.

## Important distinction
A **documentation quality PASS** is not a `Closed` scientific issue; a **stage approved** label is not proof that tests executed or rights are granted. Preserve both axes independently.
