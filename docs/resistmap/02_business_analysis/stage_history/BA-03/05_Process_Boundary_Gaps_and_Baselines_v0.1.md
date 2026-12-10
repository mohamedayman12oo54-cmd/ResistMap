# BA-03 | Process Boundaries, Possible Gaps and Measurement Plan

**Record:** RM-BA03-GAP-005 | **Version:** 0.1. This analysis is not BA-06 validated gap/impact assessment, nor an approved M1 feature list. It records *questions emerging from current-state documentation* for field investigation.

## 1. Need vs observable tool capability vs candidate friction

| ID | Documented current capability | Possible uncovered work / uncertainty | What would DISPROVE a new platform need? | Field verification route |
|---|---|---|---|---|
| G01 | NCBI filters/downloads AST and links to genomic isolate records. | Whether a particular investigator must manually reconstruct precise accession identities or context. | Existing NCBI workflow plus a small saved query meets identity traceability. | Observe same researcher with permitted real case in O0. |
| G02 | NCBI displays submitted methods/standard fields when provided, without full source validation. | Whether reviewers need a reusable source-quality and comparability note. | Their existing SOP already requires and stores this safely. | Obtain SOP/protocol and source-validated case, with permissions. |
| G03 | AMRFinderPlus, CARD/RGI, Pathogenwatch produce/inspect AMR-related genomic evidence. | Whether switching across outputs consumes undue effort or causes scientific misunderstanding. | Existing tool report meets scientific review need at lower burden. | Tool-task walkthrough and qualified expert audit. |
| G04 | hAMRonization already normalizes outputs of many tools. | Whether extra per-case identity + AST + judgment traceability is needed. | Harmonized output + spreadsheet/notes is sufficient. | Compare with O0 using same cases and metrics. |
| G05 | Researcher can write notes in documents/notebooks as an O0 pattern. | Whether reports lose provenance or reviewer disposition between people. | Their current notebook records all necessary evidence reproducibly. | Independent reconstruction on prior approved research note. |
| G06 | EUCAST supplies method and category interpretation conventions. | Whether mismatched historic versions and ambiguous labels create real rework. | Actual cases have complete, internally standardized testing methods. | Scientist and original AST source review, no guessed prevalence. |
| G07 | WHONET/BacLink already handles many surveillance import and analysis tasks. | Whether Track B has any demonstrable separate unmet task. | WHONET with institution SOP handles it appropriately. | **Deferred**; not part of current first-slice study. |

Avoid comparing a hypothetical polished M1 against an intentionally broken O0. Use authentic existing workflows and permit training, SOP clarification or simple integration as legitimate **non-build** solutions.

## 2. Process variants that may invalidate a single canonical As-Is

- `V01` Investigator starts from accession + measured phenotype in NCBI.
- `V02` Investigator begins with locally sequenced genome and calls, later searches for source AST.
- `V03` Research group has an institutional LIMS and published scientific SOP; it may never use NCBI Browser as its operating surface.
- `V04` Literature-only analysis has published summary data but no permitted isolate-level paired records.
- `V05` Third-party repository provides genotype features but no reliable phenotypic linkage.
- `V06` Lab performs phenotypic testing but sequencing is outsourced or not done.
- `V07` National surveillance analyst uses WHONET/GLASS context; **different objective and population**, not merged into first-slice W-A.

Each is a **proposed variant for field sampling**, not a confirmed ResistMap user's routine. BA-04 must not assume all variants share identifiers/data shape or retention rules.

## 3. Metrics definitions to pre-register when actual observation is authorized

| Metric ID | Operational question | Candidate measurement | Pitfall/owner |
|---|---|---|---|
| MET-01 | How much investigator work is spent recovering evidence? | Total active research time (work-only minutes) by activity, separate from elapsed waiting. | Measurement protocol + observer to define start/end; **no observed value**. |
| MET-02 | How much calendar latency comes from handoffs? | Elapsed time from first case request to bounded research conclusion, with pauses categorized. | Time source, time zone and participant consent; **no SLA**. |
| MET-03 | How often is a task interrupted due to unavailable data? | Count and categories of missing original AST/method/run identity on eligible cases. | Denominator/eligibility defined by domain lead, not all rows. |
| MET-04 | How many external help/clarification steps occur? | Number and type of source/reviewer handoffs and responses. | Must not imply every lab can be contacted. |
| MET-05 | Is the evidence chain independently reconstructable? | Independent reviewer attempts to trace source IDs/versions and reach a *bounded* compatible interpretation. | Qualified reviewer and predefined rubric needed. |
| MET-06 | Does the workflow yield scientifically defensible conclusions? | Pre-specified case-rubric assessment for no unsupported confident assertions. | Cannot trade scientific error against speed. |
| MET-07 | How often must a case remain unresolved? | Cases classified `not comparable/insufficient` divided by prespecified eligible reviewed cases. | This may be the scientifically correct outcome, not necessarily a failure. |
| MET-08 | Is an alternative enough without new software? | Same-case O0 vs potential M1 outcome: safety, provenance, user burden and maintainability. | Blind/fair task design and negative controls; **not executed**. |
| MET-09 | What does it cost to finish a review? | Research labour, required expert time, compute/storage and support per completed case. | Monetary rates and platform bills not established. |
| MET-10 | Are output permissions actually clear? | Proportion of candidate data sources with approved, use-specific rights and export decision. | Rights review required before moving restricted data. |

No metric target, threshold, workload or sample size is set here. Values remain `TBD`, with authority: research lead + qualified reviewer + Product Owner for product study, AI/Data for relevant technical methodology, institutional/privacy rights owners for access.

## 4. Practical as-is investigation priorities (qualitative)

1. **Safety/legal eligibility first**: source access, participant consent, permitted outputs and case type.
2. **Identity and comparability next**: wrong joins and missing AST context make downstream interpretations invalid regardless of UI.
3. **Qualified interpretation**: who can explain discordance and how uncertainty is written.
4. **Actual friction and no-build alternative**: ask if the task happens and O0 already serves it adequately.
5. **Efficiency and cost** only after scientific error controls and identical case definitions.

This priority is an **investigation order**, not an owner-approved software backlog or requirements MoSCoW priority.

## 5. Clear separation from future BA steps

- **BA-04:** Define business information objects, source-of-truth map and data semantics **after authorization**; BA-03 listed existing source inputs only.
- **BA-05:** Resolve institutional and scientific business-rule questions with actual authority; BA-03 identified branch points only.
- **BA-06:** Assess validated needs/gaps and impacts; BA-03 gaps remain hypotheses.
- **BA-07:** Compare future-state O0/M1 options using evidence; BA-03 is not a To-Be design.
- **BA-08/09:** Write and validate real requirements; no BA-03 row is itself a functional/NFR requirement or acceptance criterion.

## 6. Risks of premature commitment

- A single screenshot-driven process becomes fictitious official lab procedure.
- A researcher role is mistaken for the laboratory signatory or data controller.
- Missing MIC comparator or interpretation version is silently corrected by an imported current default.
- A gene call is treated as laboratory phenotype or treatment guidance.
- A new app is mandated although NCBI + notebook + expert SOP is sufficient.
- Track B alerts are included because WHONET supports alerts, without denominator, false-positive burden or mandate.
- Costs or elapsed delays are invented from tool descriptions rather than field observation.

**Control:** Keep every candidate step as `S/H`; open issue ID, evidence requested and authority; no automatic promotion to validated rules or implementation scope.
