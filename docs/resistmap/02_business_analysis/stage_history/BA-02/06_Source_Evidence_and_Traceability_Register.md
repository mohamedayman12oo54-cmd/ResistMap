# BA-02 — Source, Evidence and Traceability Register

**Version:** 0.1 | **Evidence access:** Sources below were actually inspected in this stage, or inspected through the existing approved Discovery historical dossier; no restricted datasets or user interviews reviewed.

## A. Project-governing sources

| ID | Source / section | Basis of BA-02 use | Reliability boundary |
|---|---|---|---|
| SRC-01 | Product Owner approval message of 2026-11-05 | BA-01 approved; BA-02 authorized; BA-03 locked | Owner controls project gates, not science/legal/institution |
| SRC-02 | `/mnt/data/Business-Analysis-Skill.md` v1.0.0 §§3.1, 8, 9, 16, 18, 22–24 | Role, authority, elicitation preparation, confirmation and governance discipline | Method guidance, not project stakeholder validation |
| SRC-03 | `/mnt/data/ResistMap_Proposal.pdf` Oct 2026 pp.1,3,6 | Four listed team people; proposed audiences; Track A/Track B roles | Historical proposal intent, not active stakeholder contracts or implementation |
| SRC-04 | Approved `ResistMap_Final_Product_Discovery_Documentation_v1.0_RC1.zip`: `documents/01_MASTER_DISCOVERY_BASELINE.md`, `03_USERS_WORKFLOWS_AND_JTBD.md`, `08_VALIDATION_AND_DECISION_PLAN.md`, `09_DECISIONS_APPROVALS_AND_AUTHORITY.md`, `10_RISKS_AND_OPEN_DECISIONS.md` | Conditional M1/O0/M2/Track B; desk-derived roles; unexecuted validation; prior constraints | Master file contains historical draft header; **later owner approval supersedes it**, no original rewritten |
| SRC-05 | `/mnt/data/ResistMap_PD03_Target_Users_Research_Workflows_v0.1.md` §§4–16 | Candidate roles U01–U12, A1/A2/B1/A3 segments, research elicitation protocol | Source itself predates conditional approval, contains historical pending banner; not observed users |
| SRC-06 | `ResistMap_Business_Analysis_Kickoff_v0.1.zip`: BA-01 Handoff, Charter, Roadmap, `OPEN_ISSUES_AND_DEPENDENCIES.csv` | Governing BA scope; open issues I01–I12; required approval gates | BA-01 historically drafted, now explicitly approved by owner; no interviews occurred |
| SRC-07 | Reviewed Documentation Corrections v0.2 / `DISC-DCR-001` | Provisional M1 differs from prediction-core original Proposal | Document-control decision, not engineering approval |

## B. Independent official / method references verified in BA-02

| ID | Primary source and URL | What it supports | What it cannot prove |
|---|---|---|---|
| EXT-01 | IIBA, [Elicitation and Collaboration](https://www.iiba.org/knowledgehub/the-business-analysis-standard/5-applying-business-analysis-tasks/5-3-business-analysis-knowledge-areas/elicitation-and-collaboration/) | Prepare, conduct, confirm and communicate stakeholder information | No ResistMap interviews or real role policy |
| EXT-02 | IIBA, [Business Analysis tasks and context](https://www.iiba.org/knowledgehub/business-analysis-standard/4-tasks-and-knowledge-areas/introducing-business-analysis-tasks/) | Adaptive ordering and interaction of tasks | No universal '11 steps' requirement; our roadmap is project-specific |
| EXT-03 | WHO, [GLASS national coordination capacity](https://www.who.int/data/gho/data/themes/topics/global-antimicrobial-resistance-surveillance-system-glass/national-antimicrobial-resistance-amr-surveillance-systems-coordination-capacity/) | Generic national surveillance sites, NCC and NRL distinct mandates | No Egyptian-site or ResistMap-specific staffing/authority; Track B is separate |
| EXT-04 | WHO, [GLASS Guidance for National Reference Laboratories](https://www.who.int/publications/i/item/9789240010581) | Technical reference roles, laboratory standards, quality/confirmation support | No certified reviewer appointed to ResistMap |
| EXT-05 | NCBI, [AST Browser documentation](https://www.ncbi.nlm.nih.gov/pathogens/docs/ast/) | AST submitter/source field limitations and linked genomic data are distinct | NCBI does not certify a given user's lab result or transfer source authority |
| EXT-06 | WHO, [GLASS overview](https://www.who.int/initiatives/glass/) | Surveillance needs clinical/epidemiological/population context | No operational ResistMap early warning validation |

**Verification context:** Consulted on 2026-11-05; online source wording/version may change. Use original URLs, dated copies where legally permitted, and retest source details before an institutional pilot or normative policy requirement.

## C. Evidence-to-question map

| Finding | Evidence | Status | BA-02 investigative consequence | Downstream gate |
|---|---|---|---|---|
| BA02-F01 Research operator is plausible first task perspective | SRC-04/05 | Desk hypothesis | EQ-01/02; recruit actual qualified operator later | BA-03 needs actual As-Is evidence |
| BA02-F02 Independent biology reviewer is essential | SRC-04/05, EXT-04 | Domain role inference; unsigned | EQ-04; scope and qualifications | BA-04/05 scientific rules blocked |
| BA02-F03 AST source/data owner and research reviewer differ | SRC-05, EXT-05 | Source-grounded general role distinction | EQ-03/05/06 | BA-04 source/rule ownership |
| BA02-F04 Data and privacy rights must be specifically cleared | SRC-04/06 | Open governing constraint | EQ-06 and permission gates | Source use blocked |
| BA02-F05 PI is not proven buyer | SRC-04/05 | Hypothesis | EQ-07/08 | BA-06/07 value and adoption |
| BA02-F06 O0 may already solve research task | SRC-04/05/06; EXT-05 | Open comparative hypothesis | EQ-02/11; recruit skeptical O0 operator | BA-07 options; VAL-02 unexecuted |
| BA02-F07 Track B national/site roles distinct | SRC-05; EXT-03/04/06 | External-role evidence, application hypothesis | EQ-12 only as separate future research | Not M1 requirement |
| BA02-F08 Formal clinical, data and science rights cannot be inferred from job title | SRC-02/04/06 | Governance rule of analysis | Authority questions DA-01..DA-16 | BA-05/08 may not invent rules |

## D. Conflicts and historical-status policy

- The frozen RC1 Master contains historical text 'not final-approved, BA not started'; **subsequent Product Owner approvals explicitly superseded that status**. Archive remains intact. See `BA-01` source hierarchy.
- PD-03 text initially says 'not approved'; later explicit owner acceptance makes it conditionally approved, not field-validated.
- The original Proposal's prediction-core differs from `M1` as provisional first-slice option; this is controlled by `DISC-DCR-001`, not a silent rewrite.
- Do not treat NCBI submitted AST, WHO generic role guidance or external AMR reference standards as an institution-specific authorization matrix.
- `BA01-I01..I12` remain open as relevant; statuses are not closed by this desk audit.

## E. Traceability chain, not yet requirements

`SRC-04/05/06 → BA02-F01..F08 → EQ-01..EQ-12 / DA-01..DA-16 → future session evidence & owner confirmations → BA-03 candidate As-Is → BA-04 data/rules → BA-08 requirements only when justified.`

**No `BR-` business rule or `FR-` functional requirement has been baselined at this step.**
