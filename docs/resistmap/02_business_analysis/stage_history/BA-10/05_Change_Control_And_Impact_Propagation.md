# BA-10 — Change Control, Versioning and Impact Propagation

## Control the 39 BA09 proposals without applying them
`BA10_CHANGE_INBOX.csv` carries all 39 change proposals verbatim in their source columns, with a separate BA10 status and dependency fields. `historical_source_snapshots/BA09_DRAFT_CHANGE_PROPOSALS.csv` is byte-identical to the prior BA09 file. **No BA08 requirement wording has been modified.**

## Proposed change decision path (future process, NOT executed)
1. Identify change trigger and original baseline/version; do not silently edit draft.
2. Confirm type: editorial clarity, rule meaning, authority, scope, data, safety or transition.
3. Identify requestor, decision rights and evidence needed.
4. Map upstream supporting Need/Source/Rule and affected options; check legitimacy of source.
5. Trace downstream to AC, UC, QR, test rubric, governance gate, research claims and potential technical architecture.
6. Assess scientific safety, rights, scope, cost, value, risk, reversibility and negative cases.
7. Obtain authorized decisions (`ACCEPT`, `REJECT`, `DEFER`, `RETURN_FOR_EVIDENCE`) **after real review**.
8. Only after approvals: create explicit revised artifact version, preserve old text, update all affected trace rows and issue states.
9. Communicate to affected roles and review any invalidated downstream decision/test.

No decisions have been taken for the 39 changes; the status is `PENDING_OWNER_AND_SPECIALIST_REVIEW_NOT_APPLIED`.

## Change impact examples
- AST standard revision: must revisit original values, label meaning, source-version references, scientific rubric and safety tests. Never silently reinterpret historical `I`.
- Rights/license change: may prevent processing, storage and export; impacts current or planned datasets and reports, not just UI wording.
- New isolate crosswalk issue: may invalidate sample independence and subsequent comparative performance results.
- O0 meeting user needs: may eliminate M1-only implementation requirements rather than moving them to a later sprint.
- Reviewer policy changes: affect signatures, delegation, dispute and audit states.
- New research evidence: can require revising the underlying need and preferred option rather than patching a single requirement.

Eight hypothetical propagation examples are in `BA10_CHANGE_PROPAGATION_CASES.csv`. They are not actual incidents or approved governance rules.

## Version policy proposal
Suggested label syntax `BA10-CR-001`, `REQ-BR-02-v0.2-DRAFT`, or an owner-issued versioning scheme. The project is not currently operating under a signed configuration-management process; these examples do not create one. Maintain original requirement ID when meaning is preserved; create/retire IDs when meaning materially changes and link with explicit supersedes/replaces relationships.
