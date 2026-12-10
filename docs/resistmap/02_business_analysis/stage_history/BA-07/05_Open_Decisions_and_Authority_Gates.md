# BA-07 — Decisions, Authority, Issue Escalation & Scope Gates

> **Status notice (5 November 2026):** BA-07 **analytical content is owner-approved conditionally**. These documents are the newly assembled archival package, which is **prepared for documentary review**. No user study, scientific validation, data permissions, software requirements, institutional To-Be, implementation approval or BA-08 work is implied. Historical “pending” wording in copied BA-06 sources refers to an earlier snapshot and is superseded by the current approval register.


## Approved, provisional and blocked decisions

| ID | Decision | Status | Authority | Boundary |
| --- | --- | --- | --- | --- |
| DEC-BA07-01 | Owner approval of BA-07 conditional desk-derived analysis | APPROVED_BY_OWNER_2026-11-05 | Product Owner | Approve analytical content, not final software, institution To-Be or BA-08 |
| DEC-BA07-02 | O0 must remain viable and able to win | APPROVED_DIRECTION | Product Owner | Do not create weaker O0 comparator |
| DEC-BA07-03 | I1 limited integration/SOP is candidate only | APPROVED_AS_OPTION_FOR_INVESTIGATION | Product Owner | Not an approved feature or integration scope |
| DEC-BA07-04 | M1 evidence-first is provisional | APPROVED_PROVISIONAL_DIRECTION | Product Owner | No final To-Be or MVP build approval |
| DEC-BA07-05 | M2 remains conditional on AI/Data and domain review | BLOCKED | AI/Data + qualified biological reviewer + PO scope | No prediction feature/model/labels approved |
| DEC-BA07-06 | Track B surveillance remains deferred | DEFERRED | Surveillance specialist + source owner + PO | No early-warning implementation claim |
| DEC-BA07-07 | BA-08 may start only after distinct owner approval | NOT_AUTHORIZED | Product Owner | Do not start BA-08 in this work |
| DEC-BA07-08 | Documentary release is separate from analytical approval | PREPARED_PENDING_DOCUMENT_REVIEW | Product Owner | Checksums/traceability verified; owner file acceptance not inferred |

## Non-delegable issue types

**Scientific interpretation:** Qualified microbiologist and original lab as appropriate; BA cannot define authoritative S/I/R transforms, MIC interpretation, genotype–phenotype conclusions or scientific signoff.

**Source identity and model:** AI/Data team and source-owner investigation, with scientific review; BA cannot sign off labels, splits, organism/antibiotic or external generalization.

**Access and privacy:** Data steward, rights holder, data controller and appropriate legal/institutional reviewers. Public availability alone is not a universal license for export/hosting.

**Institutional procedures:** A qualified role does not automatically own lab correction, PI approval, publication or report sharing rights.

**Product scope:** Product Owner can approve research direction and future-stage start, but not substitute for others' signoffs.

## BA-07 new issues — all open

| ID | Issue | Owner |
| --- | --- | --- |
| BA07-I01 | Real task fit of proposed To-Be is unverified | Product Owner; authorized researcher |
| BA07-I02 | Competent O0 SOP/Notebook baseline has not been demonstrated | Product Owner; qualified researcher |
| BA07-I03 | Residual gap warranting option I1 is unproven | Researcher; Product Owner |
| BA07-I04 | SOP/training as alternative causal explanation not tested | Study owner; researcher |
| BA07-I05 | Rights-cleared, identity-audited eligible case cohort is unavailable | Data steward; AI/Data; qualified microbiologist |
| BA07-I06 | Scientific case adjudication rubric lacks specialist approval | Qualified microbiologist; PI |
| BA07-I07 | Institutional scientific review and escalation powers are unverified | PI/institution; qualified reviewer |
| BA07-I08 | Case export and derivative report permissions remain unresolved | Rights holder; data controller; legal/privacy reviewer |
| BA07-I09 | Pre-registered benefit and harm thresholds are not approved | Product Owner; qualified scientist; study lead |
| BA07-I10 | End-to-end reviewer labor and operating cost not measured | Product Owner; sponsor; operations |
| BA07-I11 | Case selection/recruitment bias controls not agreed | Study lead; independent expert |
| BA07-I12 | Research-only report comprehension and misuse not tested | Qualified microbiologist; legal/privacy; reader |
| BA07-I13 | Reliability of source updates and external tool interfaces not assessed | AI/Data; software engineer; source owner |
| BA07-I14 | Explicit no-build/pivot and study-stop criteria not yet approved | Product Owner; study scientific reviewer |
| BA07-I15 | Institutional future-state sponsor and operating owner not confirmed | Institution; budget owner; PI |
| BA07-I16 | Separation of M2/Track B from M1 still requires downstream change control | Product Owner; AI/Data; scientific/surveillance lead |

## Historical carry-forward integrity

The source `BA06_APPROVED_REFERENCE_SNAPSHOTS/BA06_OPEN_ISSUES.csv` has **85 original rows**, copied byte-for-byte. `BA07_OPEN_ISSUES.csv` starts with those same 85 **field-identical** rows and appends 16 BA07 rows. No historic record or status was closed, reworded, deprioritized or silently cleared. Older source documents may still say BA-07 not started; this is a historical timestamp, superseded only by the owner's explicit messages and `BA_APPROVAL_PROGRESS.csv`.

## BA-08 hard stop

**NOT STARTED.** Do not derive baseline-ready requirements from BA-07 options, convert illustrative To-Be to policy, or start BA-08 without distinct explicit owner instruction. A verified ZIP is not consent to design/implementation.
