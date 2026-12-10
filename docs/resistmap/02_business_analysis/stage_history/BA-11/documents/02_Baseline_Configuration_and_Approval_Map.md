# BA-11 — Configuration Baseline & Approval Map

## What “baseline” means here
A governed snapshot of the state of evidence, analyses, assumptions, draft requirements, and approvals; **not** a claim of implementation readiness. Never infer `Approved for analysis` ⇒ `Approved for implementation`.

### Canonical historical source versus overlay
- `source_archives/` contains original ZIP files for the Discovery final package and BA-01…BA-10. Each is a byte-identical source snapshot with a SHA256.
- `immutable_reference_registers/` contains byte-identical CSV snapshots of 23 crucial registers, including BA08 requirements, BA09 corrections, BA10 issues/trace.
- `registers/BA11_APPROVAL_AND_STAGE_CONTROL.csv` is the **only new stage-authority overlay**. It records the current owner's BA10 approval and BA11 start authorization and explicitly marks BA11 owner review pending. It does **not** retroactively edit BA10 or any older file.
- All BA11-specific registers and documents are new candidate handoff analyses.

### Approved distinctions
| Type | Source | Control disposition |
|---|---|---|
| Problem and product intent | Discovery | Documentary baseline approved, hypotheses remain |
| As-Is reference processes | BA03 | Desk-derived, not institutional fact |
| Data and semantics | BA04 | Conceptual, no approved Data Schema/AI joins |
| Business rules and decision tables | BA05 | Candidate operational rules; institutional policies TBD |
| Needs, gaps and value | BA06 | Hypothesized/not measured |
| O0/I1/M1 future-state options | BA07 | Comparative directions; no chosen implementation |
| Requirement specifications | BA08 | 66 **DRAFT** candidates |
| Requirements documentary quality review | BA09 | 39 suggested changes / 27 retained with caveats; 0 external validations |
| Audit and prioritization planning | BA10 | Structural trace checked; review waves not business rank |
| Cross-stage handoff packet | BA11 | **Proposed** until Product Owner signs off |

### Inheritance and change management
The exact CSV records of the **151 BA10 issues**, **39 BA09 proposals**, and **66 BA08 requirements** are preserved without modification. All original BA10 issue statuses (including OPEN/BLOCKED/DEFERRED and any other original value) remain distinct. None is marked closed by creation of this package. `BA11_CONFIGURATION_BASELINE_REGISTER.csv` is the control index and `BA11_SOURCE_INVENTORY.csv` provides hashes and paths.

### Control of later changes
Any future decision must specify original item ID/version, evidence, named authority, decision date, consequence, impacted business need/rule/requirement/acceptance/option, and the new artifact/version. A Product Owner can approve the documentary content while an institutional or domain policy still remains unapproved. Audit original BA08 rows rather than quietly editing them.

### Owner signoff fields
In `13_Owner_Signoff_and_Release_Control.md` all BA11 signoff fields remain blank until the Product Owner acts. No System Architect/AI/Data/microbiologist/legal receiver has been claimed to have accepted this document.
