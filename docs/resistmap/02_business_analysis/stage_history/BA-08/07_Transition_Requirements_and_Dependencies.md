# BA-08 — Candidate transition conditions

> **Control notice — BA-08 v0.1 | 5 November 2026:** The Product Owner authorized **starting BA-08**, but has not approved this requirements package. Prior BA-01–BA-07 approvals were conditional documentary/desk analyses. Every listed BA-08 requirement is a **draft candidate**, even when it restates an approved scope boundary. No organism, antibiotic, AI model, source-join, real-world role, AST reinterpretation policy, database, API, UI or implementation scope is approved. **BA-09 has NOT started.**

Transition applies only if an option/change is explicitly authorized; this is not an operational plan.

## Candidate register

| ID | Requirement (draft) | Need | Status |
| --- | --- | --- | --- |
| TR-01 | If a change option is selected, an institution-specific reviewer SOP and escalation authority must be agreed before operational research use. | NEED-06;NEED-16 | DRAFT_TRANSITION_CONDITIONAL |
| TR-02 | If external data are onboarded, permitted operations, source lineage, sensitivity and responsible controllers must be documented before import or sharing. | NEED-07;NEED-18 | DRAFT_TRANSITION_CONDITIONAL |
| TR-03 | Before a comparative option pilot, establish O0 task procedure, case eligibility, ethical permissions, review rubric and prespecified measures. | NEED-11;NEED-12 | DRAFT_TRANSITION_CONDITIONAL |
| TR-04 | If a new workflow is introduced, target users and report recipients should receive validated guidance on evidence categories, uncertainty and intended research use. | NEED-09;NEED-14 | DRAFT_TRANSITION_CONDITIONAL |
| TR-05 | If adopted, source tool/reference changes and old-case reconstructions need an agreed owner and repeatable review/update protocol. | NEED-13;NEED-17 | DRAFT_TRANSITION_CONDITIONAL |
| TR-06 | A decision to build M1, integrate I1 or retain O0 requires a recorded comparison, approvals, operating owner and scope before downstream implementation is authorized. | NEED-12;NEED-15 | DRAFT_TRANSITION_CONDITIONAL |

## Requirement-level details

### TR-01 — Scientific review SOP handover

- **Draft statement:** If a change option is selected, an institution-specific reviewer SOP and escalation authority must be agreed before operational research use.
- **Why / needs:** Qualified review with attribution and unresolved disputes; Coverage of exceptions and cross-role handoffs (`NEED-06;NEED-16`)
- **Scope:** `CHANGE_CONDITIONAL`; **Status:** `DRAFT_TRANSITION_CONDITIONAL`
- **Evidence source IDs:** `SRC03;SRC06;SRC09;SRC11;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-06`; **Rule candidates:** `POL-08;POL-09`
- **Responsible validation:** PI; institution scientific policy owner
- **Proposed verification:** SOP review and walkthrough
- **Dependencies:** No institutional sponsor/authority
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### TR-02 — Permitted data onboarding

- **Draft statement:** If external data are onboarded, permitted operations, source lineage, sensitivity and responsible controllers must be documented before import or sharing.
- **Why / needs:** Permission-bounded access and use; Usable study case pool with lawful data basis (`NEED-07;NEED-18`)
- **Scope:** `CHANGE_CONDITIONAL`; **Status:** `DRAFT_TRANSITION_CONDITIONAL`
- **Evidence source IDs:** `SRC01;SRC07;SRC08;SRC09;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-01;FUT-08`; **Rule candidates:** `POL-11;CND-23`
- **Responsible validation:** Data steward; legal/privacy
- **Proposed verification:** Rights clearance checklist
- **Dependencies:** Permissions not confirmed
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### TR-03 — Baseline study preparation

- **Draft statement:** Before a comparative option pilot, establish O0 task procedure, case eligibility, ethical permissions, review rubric and prespecified measures.
- **Why / needs:** Efficient work without quality compromise; Evidence-based build versus no-build decision (`NEED-11;NEED-12`)
- **Scope:** `CHANGE_CONDITIONAL`; **Status:** `DRAFT_TRANSITION_CONDITIONAL`
- **Evidence source IDs:** `SRC01;SRC04;SRC05;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-09`; **Rule candidates:** `OWN-03`
- **Responsible validation:** Research study lead; PI
- **Proposed verification:** Approved study protocol
- **Dependencies:** No pilot authorization
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### TR-04 — Researcher training and labeling

- **Draft statement:** If a new workflow is introduced, target users and report recipients should receive validated guidance on evidence categories, uncertainty and intended research use.
- **Why / needs:** Evidence-review task clarity; Safe research-only communication (`NEED-09;NEED-14`)
- **Scope:** `CHANGE_CONDITIONAL`; **Status:** `DRAFT_TRANSITION_CONDITIONAL`
- **Evidence source IDs:** `SRC01;SRC03;SRC04;SRC06;SRC09;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-04;FUT-08`; **Rule candidates:** `CND-30`
- **Responsible validation:** PI; qualified domain reviewer
- **Proposed verification:** Observed training/comprehension validation
- **Dependencies:** Users, training owner TBD
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### TR-05 — Version change and correction handling

- **Draft statement:** If adopted, source tool/reference changes and old-case reconstructions need an agreed owner and repeatable review/update protocol.
- **Why / needs:** Unambiguous source corrections and version changes; Auditable evidence limitations and correction history (`NEED-13;NEED-17`)
- **Scope:** `CHANGE_CONDITIONAL`; **Status:** `DRAFT_TRANSITION_CONDITIONAL`
- **Evidence source IDs:** `SRC07;SRC09;SRC11;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-10`; **Rule candidates:** `POL-10;POL-15`
- **Responsible validation:** Source owners; AI/Data; institution
- **Proposed verification:** Version update tabletop test
- **Dependencies:** Policies/maintenance budget TBD
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`

### TR-06 — Deployment/no-build decision handover

- **Draft statement:** A decision to build M1, integrate I1 or retain O0 requires a recorded comparison, approvals, operating owner and scope before downstream implementation is authorized.
- **Why / needs:** Evidence-based build versus no-build decision; Viable organizational adoption and operations (`NEED-12;NEED-15`)
- **Scope:** `CHANGE_CONDITIONAL`; **Status:** `DRAFT_TRANSITION_CONDITIONAL`
- **Evidence source IDs:** `SRC01;SRC04;SRC13;SRC10;SRC19;SRC23`; **Future-state references:** `FUT-09`; **Rule candidates:** `OWN-02;OWN-03`
- **Responsible validation:** Product Owner; sponsor
- **Proposed verification:** Business-case option decision review
- **Dependencies:** No implemented solution selected
- **Acceptance scenarios:** `PENDING_SCENARIO_DETAIL_BA09`
