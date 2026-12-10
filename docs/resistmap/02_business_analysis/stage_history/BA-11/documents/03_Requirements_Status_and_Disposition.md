# BA-11 — Requirements Readiness and Disposition

## Freeze point: 66 original draft items
**BUSINESS: 8**, **STAKEHOLDER: 11**, **FUNCTIONAL: 29**, **QUALITY: 12**, **TRANSITION: 6**. All 66 are `NOT_APPROVED_FOR_IMPLEMENTATION` in their canonical BA08 register.

- **Option scope:** 31 neutral, 25 conditional M1-only, four evaluation-process candidates currently filed under the functional category, six change-conditional transition items.
- **BA09:** 39 of the 66 recommend revision and 27 are provisionally clear *with caveats*, not validated.
- **BA10:** 28 W0, 20 W1, 16 W2, two W3 *review sequencing* records; **zero** approved product priorities.

### Required correction boundary

**FR-25…FR-28** are option-comparison / no-build governance candidates, not proof of system functionality. BA09 recommends a category clarification, but no approval was given to edit the originals. Do not move or rename them until their 39 total change proposals are decided individually.

**37 non-FR requirements** have no linked detailed BA08 acceptance scenario (`PENDING_SCENARIO_DETAIL_BA09` is a literal marker). BA09 proposed further checks; these are not formally accepted test criteria.

**12 QR items** lack approved numeric thresholds and observed baselines. Do not invent latency, coverage, success rate, reviewer time or scientific-error targets.

### Per-requirement receiving rule
`registers/BA11_REQUIREMENTS_HANDOFF_STATUS.csv` has one row per source ID preserving category, exact source status, BA09 review, BA10 readiness wave, pending changes, scope, and named authority to confirm. This is a **read-only interpretive overlay**; use `immutable_reference_registers/BA08_REQUIREMENTS_REGISTER.csv` for the source wording.

### Candidate implementation dependency logic

```mermaid
flowchart TD
 A[Approved research framing] --> B[Unvalidated needs and option hypotheses]
 B --> C[66 draft requirements]
 C --> D[BA09 corrections and real validation]
 D --> E{Rights, science, authority, value and option gates passed?}
 E -- No --> F[Keep provisional or blocked]
 E -- Yes --> G[Separate owner implementation scope decision]
 G --> H[Separate System Design authorization]
```

The displayed diagram describes dependencies, **not** an approved implementation process.

### What must not happen
- Generate an SRS or solution backlog with 66 mandatory feature commitments.
- Create a database/API/UI/model list out of the BA04 conceptual objects or BA08 proposed functional wording.
- Retrospectively change BA08 requirements to match suggested BA09 edits.
- Treat testing plans or candidate AC as executed quality assurance.
- Select M1 by interpreting W0/W1/W2/W3 as development sprints.
