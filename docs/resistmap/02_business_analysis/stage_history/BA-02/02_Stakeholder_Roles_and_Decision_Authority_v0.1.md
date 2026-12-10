# BA-02 — Stakeholder Roles, Authority Boundaries and Decision Escalation

**Version:** 0.1 | **Status:** Proposed role-to-evidence map, **NOT institution-validated RACI or access-control policy**.

## Legend

`TEAM-DOC` = person/functional role listed in October Proposal, responsibility not independently re-confirmed.  
`ROLE-HYP` = role hypothesis in approved Discovery, never a named consenting participant.  
`EXT-REF` = generic institutional function documented by WHO/NCBI in its specific setting.  
`OPEN` = actual person, policy and/or authority has not been verified.  
`BLOCKED` = cannot decide underlying policy or scientific meaning until required approval.  
These codes are **not** permission grants.

## 1. Known project personnel (Proposal, not actual clinical/institutional authorization)

| ID | Named contributor | Documented proposal remit | May contribute evidence to BA-02 | Not inferred |
|---|---|---|---|---|
| T-01 | Mohamed Aymen | Software engineering; dashboard/UX | Technical constraints and product presentation as proposed | Institution policy owner, clinical signatory, paying customer |
| T-02 | Mostafa Mohamed Attia | Software engineering; pipeline/backend | Data access paths, reproducibility *when independently performed* | Data license issuer, laboratory AST approval |
| T-03 | Mohamed Ragab Sayed | AI engineering; prediction/evaluation | Modeling feasibility questions, data splits/label issues for specialist review | Biologically validated label policy or clinical authority |
| T-04 | Mohamed Elmetwally | AI engineering; surveillance/explainability | Surveillance hypotheses and technical questions | NCC/NRL mandate or qualified public-health signatory |
| T-05 | Product Owner (named role, identity not established by file) | Owner-controlled scope and stage approvals as established in conversation | Direction/priority, outreach authorization and phase gates | Rights-holder permission, legal advice, biological sign-off |

No one in this table has been interviewed or explicitly accepted a new BA-02 assignment in this work.

## 2. External stakeholder perspectives — user/operator vs authority vs ownership

| ID | Perspective | Operational role to verify | Potential authority to verify (NOT granted) | Why included | Current status |
|---|---|---|---|---|---|
| S-01 | AMR genomic researcher | Investigate paired genome–AST case and communicate evidence | Study-interpretation scope under a real PI/SOP | First candidate task operator | ROLE-HYP / OPEN |
| S-02 | Bioinformatics analyst | Check accession linkage, sequence quality, annotations/versions | Technical pipeline sign-off *if designated* | Evidence provenance and failures | ROLE-HYP / OPEN |
| S-03 | Qualified AMR/clinical microbiologist | Interpret phenotype, resistance mechanisms and discordance | Scoped biological review; lab report approval only if designated | Critical independent safety/science perspective | ROLE-HYP / BLOCKED signoff |
| S-04 | Laboratory AST scientist | Explain MIC/zone, method, result entry and provenance | Correct source AST only per institutional SOP | Source observation owner candidate | ROLE-HYP / OPEN |
| S-05 | Sequencing / reference lab specialist | Contextualize assembly and method QA, rechecks | Lab quality role where established | Independent validation/escalation | ROLE-HYP + EXT-REF / OPEN |
| S-06 | Principal investigator / lab lead | Define research objectives and reviewer expectations | Study approval/eligibility and potential sponsorship | Policy and resource candidate | ROLE-HYP / OPEN |
| S-07 | Dataset rights holder | State legal permissions, licenses and derivative rights | Grants what they own and are authorized to license | Data-use hard gate | ROLE-HYP / OPEN |
| S-08 | Institutional data steward/controller | Identify appropriate processing/access and permissions | Controls local data governance only within mandate | Data-flow hard gate | ROLE-HYP / OPEN |
| S-09 | Ethics/IRB and research governance | Review activities with participants/data where required | Context-dependent authorization | Ethical recruitment and case-handling | ROLE-HYP / OPEN |
| S-10 | Privacy/legal/regulatory counsel | Determine applicable data and medical software obligations | Context-specific opinion/approval within remit | No assumed research exemption | ROLE-HYP / OPEN |
| S-11 | Quality / SOP owner | Define lab report correction, deviations and record integrity | Institution-delegated policy owner | Prevent false approval paths | ROLE-HYP / OPEN |
| S-12 | IT/security/LIMS owner | Evaluate local data flow and systems | Technical integration/security approval if designated | Institution-specific adoption barrier | ROLE-HYP / OPEN |
| S-13 | Finance/procurement/budget owner | Evaluate cost and procurement | Financial commitment when actually authorized | User != payer | ROLE-HYP / OPEN |
| S-14 | Independent scientific methods/QA reviewer | Independently evaluate interpretation or case rubric | Scientific or study-rubric review if scoped | Prevent circular self-scoring | ROLE-HYP / OPEN |
| S-15 | Surveillance analyst / epidemiologist | Review rates, case mix, denominator and trends | Surveillance methods under local remit | Track B only | ROLE-HYP / DEFERRED |
| S-16 | National reference laboratory personnel | Support network lab quality/resistance confirmation | National surveillance duties only where mandated | WHO GLASS context | EXT-REF / DEFERRED |
| S-17 | National coordinating centre/data focal point | Coordinate and submit national AMR data | Authorized national submission/reporting | WHO GLASS context, not M1 | EXT-REF / DEFERRED |
| S-18 | IPC / public-health response personnel | Evaluate epidemiological implications | Institutional/public-health action under real policy | Downstream Track B safety | ROLE-HYP / OUT OF FIRST SLICE |
| S-19 | Treating clinician | Patient treatment under clinical protocols | Clinical patient-care decisions | Explicit exclusion boundary | ROLE-HYP / OUT OF FIRST SLICE |
| S-20 | Student / trainee | Learning research methods | None assumed | Secondary segment only | ROLE-HYP / NOT FIRST PRIORITY |

## 3. Decision-right boundary matrix (investigation targets, NOT a RACI)

The following rows identify the **authority that must be established**; they do not award a person permission, set medical thresholds, or specify actual software roles.

| Decision ID | Decision question | Candidate evidence producer | Who must validate/authorize | Current disposition |
|---|---|---|---|---|
| DA-01 | Is this a real research use case and permitted cohort? | Researcher, PI | Actual PI/study owner plus data rights/governance as relevant | OPEN |
| DA-02 | Do isolate genome and AST belong to same comparable case? | Bioinformatician, lab/source steward | AI/Data and qualified biological reviewer on linkage/meaning | SCIENTIFIC RULE OPEN |
| DA-03 | Can a source AST record be corrected or superseded? | AST laboratory scientist | Actual lab SOP owner/reporting authority | OPEN; **NO AUTOMATIC OVERRIDE** |
| DA-04 | Which standards, method/version and MIC/S/I/R semantics apply? | Source lab, methodology documentation | Qualified microbiologist and AI/Data, source policy owner if institutional | BLOCKED |
| DA-05 | Can this case be described as discordant, uncertain or unresolved? | Researcher | Qualified AMR reviewer on scoped criteria; author of research output where permitted | BLOCKED for authoritative interpretation |
| DA-06 | Is genome/annotation QC acceptable? | Bioinformatics/AI/Data engineers | Qualified genomics/methodology reviewer; agreed study plan | OPEN |
| DA-07 | Can external team access/host/share/export these records? | Data steward | Rights holder + institutional controller + legal/privacy as applicable | BLOCKED UNTIL CLEARED |
| DA-08 | Can participant be recruited/interviewed or recorded? | Research team | Product Owner for outreach plus participant consent/institutional review where required | NOT AUTHORIZED IN BA-02 |
| DA-09 | Does a research record imply a clinical result? | Researcher, expert | Designated clinical/lab authority if clinical pathway separately approved | OUT OF SCOPE |
| DA-10 | What task outcome defines study success without harm? | User, qualified reviewer, methods team | Approved protocol owner, research lead/domain reviewer, Product Owner | OPEN (PD-08 metrics) |
| DA-11 | Which product path O0, M1 or M2 is selected? | BA/product researcher | Product Owner on product scope; expert signoff for scientific dependencies | M1 PROVISIONAL; M2 BLOCKED |
| DA-12 | Can an institution adopt/license/pay? | Potential PI and sponsor | Actual budget/procurement plus data/governance approvals | UNKNOWN |
| DA-13 | Does a time-series change authorize an alert or outbreak action? | Surveillance analyst | Local/National public-health authority, qualified epidemiological methods | DEFERRED / NOT APPROVED |
| DA-14 | Can technical AI target/model/split/predictive confidence be selected? | AI/Data engineers | AI/Data technical review, qualified microbiologist and Product Owner for scope effects | M2 BLOCKED |
| DA-15 | Can a BA gate / next lifecycle phase begin? | Product Owner | Product Owner explicit stage-specific instruction | BA-02 ONLY |
| DA-16 | Who may sign an institution's quality/research report? | Lab/report author | Actual institution-designated report signatory and SOP | UNKNOWN; no RBAC derived |

## 4. Rights, responsibility and clinical risk are separate control planes

- **Project governance:** Product Owner approves work direction, does not waive external permissions.
- **Scientific governance:** a qualified AMR reviewer and AI/Data specialists inspect scientific interpretations, not automatically patient-care or regulatory signatories.
- **Data governance:** dataset owners and controllers grant *specific* allowed uses/exports under applicable rules, not general assumption of 'open data'.
- **Institutional governance:** the laboratory, research host, IRB/ethics, security and privacy have their own actual policies; no institution is named as partner.
- **Clinical/public-health action:** outside M1. No automatic treatment, lab result correction, outbreak declaration or surveillance escalation.

## 5. When authority claims conflict

**Step 1** Preserve each attributed source, date and its permitted scope; never silently choose the story that best fits M1.  
**Step 2** Ask: is the difference about practice vs formal policy, research vs clinical output, or source measurements vs derived inference?  
**Step 3** Locate applicable SOP, data-use term, ethics decision, signed scientific method version or institutional mandate.  
**Step 4** Put dependent business rule and any export/action capability in `OPEN / BLOCKED`.  
**Step 5** Escalate *to the actual domain/policy/rights owner* and then the Product Owner for scope and change impact.  
**Step 6** Record signed/datable resolution and change traceability; never retroactively alter source evidence.

## 6. Source-backed vs project-specific mapping

WHO GLASS describes surveillance sites, national coordinating centres and reference laboratories; that supports the **existence of distinct national surveillance roles**, not their adoption of ResistMap (WHO pages linked in `06_SOURCE_AND_EVIDENCE_REGISTER.md`). NCBI explicitly does not comprehensively validate submitted AST method/value relationships, supporting separate source-lab and research-interpretation perspectives. IIBA promotes preparing, conducting and confirming stakeholder elicitation—not treating a draft interview guide as elicitation evidence. All actual authority assignments remain open.
