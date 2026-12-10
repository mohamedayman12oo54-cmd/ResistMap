# BA-10 — Bidirectional Traceability & Coverage Audit

## Inspectable chain
Source/observation → Gap → Candidate Need → Business/Stakeholder/Quality Requirement → Rule or decision → Candidate Functional/Transition/Option study → Acceptance/Use Case/Validation → Future authorized design/test.

This is a **many-to-many and conditional** chain. Not every valid source implies that a need is validated; not every candidate requirement should become a system capability.

## Checks actually executed
1. Compared all 66 requirement IDs in BA08 source and BA09 review; IDs agree.
2. Tested references from the BA08 trace matrix against BA06 Need/Gap/Outcome/Metric, BA07 Future, BA05 Rule and BA08 Source/Acceptance registries.
3. Compared matching reference sets in BA08 Requirements Register versus BA08 Requirements Traceability.
4. Generated 1560 independently inspectable edge records and 66 per-requirement audit rows.
5. Reversed requirement-to-need coverage over all 20 needs; 18 have at least one BA08 reference, while NEED-19 (M2) and NEED-20 (Track B) have none by intended scope exclusion.
6. Verified the 39 BA09 proposed changes reference existing original requirement IDs.
7. Preserved the BA09 acceptance audit distinction: 29 FR have linked draft AC entries, while 37 other items do not have a linked detailed AC in the BA08 source register. This is a coverage/planning gap, not proof that the requirement is invalid.

### Structural result
**0** missing-target / BA08 source-trace mismatch anomalies in the inspected link fields. See `BA10_CROSS_REFERENCE_ANOMALIES.csv`. This structural result does not establish evidence validity, accepted thresholds, domain compliance, test execution, or correct categorization.

## Known semantic caveats
- The BA08 source list contains `SRC` references used to trace project history. Presence confirms a reference exists, not that its factual claim is independently correct.
- The BA05 rule catalogue mixes external scientific distinctions, approved project scope, provisional candidate rules and unknown institutional policies. Reference presence does not approve a policy.
- `PENDING_SCENARIO_DETAIL_BA09` is a literal planning marker, NOT an AC identifier; it was excluded from acceptance edge counts.
- 10 BA09 conflicts are **potential tensions/dependencies** (not established contradictions) and remain unresolved.
- 39 BA09 wording/classification changes are proposals; the baseline has NOT been silently edited.
- M1-specific requirement links should not be considered applicable to O0 or I1 unless the option is selected and requirements are explicitly reviewed for that option.

## Reverse analysis questions for decision owners
- For each `NEED-01–NEED-18`, does a real user verify the problem and value, and what happens if O0 meets it? (No interview yet.)
- Are `NEED-19` and `NEED-20` explicitly excluded from BA08 by design? **Yes**; do not treat absence as a defect or silently add M2/Track B.
- For any requirement with no scientific reviewer, cost, acceptance threshold or policy, what evidence and owner will be required before baseline?
- After approving a BA09 change, which AC/UC/metric/rule/readiness/governance views must change? See `BA10_CHANGE_IMPACT_REGISTER.csv`.

## Limitations
No raw dataset rerun, no real-user consultation, no domain-authorized requirement evaluation, and no comparison experiment were executed here. Accordingly, `trace exists` is not `requirement accepted`.
