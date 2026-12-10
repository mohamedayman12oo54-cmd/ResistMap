# ResistMap | BA-03 — Current-State Processes & Existing Workflows

**Record:** RM-BA03-ASSESS-001 | **Version:** 0.1 | **Date:** 2026-11-05 (Africa/Cairo)  
**Stage:** BA-03 desk process analysis **prepared for Product Owner review**; BA-03 has **not yet been approved**.  
**Approval input:** Product Owner explicitly conditionally approved BA-02 and authorized BA-03 *only*. BA-04 remains **NOT STARTED**.

## Executive outcome

**The available sources establish real capabilities and documented workflows inside existing AMR services, but they do not establish a single observed current-state workflow at any particular ResistMap user laboratory or research institution.** This package therefore distinguishes: 

- **D — Documented provider behavior:** a process step described by NCBI, CARD, Pathogenwatch, EUCAST, WHONET or PHA4GE, scoped strictly to what that provider says.
- **S — Desk synthesis:** an analyst-composed reference journey assembled from several sources, *not* a site-approved SOP or actually witnessed process.
- **H — Hypothesis:** possible manual activity, friction or handoff; only field observation, attributable participant confirmation, actual SOP or other valid evidence can support it.
- **U — Unknown / blocked:** site-specific rule, access right, timing, volume, ownership or technical/scientific decision unavailable and deliberately left open.
- **O — Observed at target site:** none. **Zero** authorized walkthroughs, live institution cases, actual users, lab/SOP inspections or measured workflow metrics were conducted in BA-03.

**Recommended stage disposition:** BA-03 can be **conditionally accepted as a documented-tool current-state map and an evidence-bounded research-process hypothesis**, not validated site-specific As-Is. Keep the original approved direction: **O0 existing tools + notebook/SOP**, **provisional M1 evidence-first**, **blocked M2 prediction**, and **deferred independent Track B**. No product advantage or implementation need has been demonstrated.

## 1. What question BA-03 answers

> "What work can be documented today for finding and interpreting a bacterial isolate's laboratory AST and genomic AMR evidence, which decisions and handoffs appear in a plausible research review, what breaks under realistic exceptions, and exactly which steps need real-world confirmation?"

The next useful BA decision is whether **there is a sufficiently understandable candidate workflow and field-evidence protocol to move from identifying stakeholders to defining information semantics at BA-04**. A BA-03 documentary pass does not validate demand or transfer unresolved laboratory policy to our team.

### In scope

1. Tool-native current capabilities and boundaries for NCBI Pathogen Detection AST/Isolates, CARD/RGI, AMRFinderPlus, Pathogenwatch, hAMRonization.
2. A source-linked, **illustrative** isolate research evidence-review journey (PD03-W-A) using O0 alternatives, actors, inputs/outputs and failure paths.
3. A separate context map for a **possible** laboratory / source-phenotype production workflow; no clinical deployment.
4. A separate documented WHONET/BacLink surveillance-data flow with Track B kept out of first-slice scope.
5. Exception handling, actor handoffs, outcome/state vocabulary proposals, source traceability, planned fieldwork and quality checks.

### Out of scope / forbidden inference

- BA-04's definitive data and information glossary/catalogue; BA-05's approved business rules; BA-08 requirements or use-case commitments.
- Any final taxonomy or approval policy for *S/I/R*, MIC censor handling, genotype–phenotype classification, drugs, species, QC thresholds, identity joins or clinical reporting.
- Contacting participants, visiting laboratories, receiving restricted records, conducting tests, measuring timings, or interpreting patient cases. Those actions need separate authorization and applicable rights/ethics review.
- Re-executing the original feasibility notebook, asserting novel ML predictions, model performance, outbreak detection, hospital implementation, regulatory or commercial clearance.
- Describing the synthetic composite journey as an observed, universal or institution-approved As-Is process.

## 2. Input chain and decision hierarchy

| Ref | Input actually consulted | Scoped contribution | Status |
|---|---|---|---|
| P0 | `ResistMap_Proposal.pdf` pp. 1–7 | Original product intent and team role proposals; Track A/B distinction | Documented project proposal, *not actual operations* |
| PD03 | `ResistMap_PD03_Target_Users_Research_Workflows_v0.1.md` §§6–10 | Hypothetical W-A, conditional lab W-L and deferred W-B | Approved Discovery desk hypothesis |
| PD04 | `ResistMap_PD04_Existing_Solutions_Competitive_Landscape_v0.1.md` §§2–5 | Competitor O0 workflows and no-build possibility | Approved competitor desk review |
| PD05 | `ResistMap_PD05_Data_Scientific_AI_Feasibility_v0.1.md` | Saved-output data constraints, source/phenotype quality uncertainties | Conditionally approved, not independently rerun |
| PD06/08 | PD-06 direction and PD-08 validation design | O0 comparator; provisional M1, blocked M2; no validation executed | Approved as conditional options/plan |
| BA01 | `02_BA01_Discovery_Handoff_Review_v0.1.md`, BA-01 charter/issues | Handoff, authority, 12 unresolved issues | BA-01 approved |
| BA02 | `01_BA02_...`, `02_Stakeholder_...`, `03_Elicitation_...`, open register | Candidate roles, no site-approved authority, no interviews | BA-02 approved as conditional desk plan |
| EXT | `08_External_and_Project_Evidence_Index.md` E01–E11 | Current provider/standard-specific workflows | External official text at its scoped level |

**Authority rule:** explicit Product Owner project direction > current approved documentary baseline > historical draft status. **Scientific, laboratory, institutional and legal authority are not transferred by Product Owner approval.**

## 3. Current-state families — avoid conflation

| Process family | Source-backed work that exists today | User/site status | Product implication |
|---|---|---|---|
| `D1` Search/retrieve deposited isolate AST | NCBI AST Browser: query/filter AST rows, export columns including signed MIC values and cross-browser select isolate/genomic context. | **Documented provider capabilities**, not target users' practice. | Simple genotype/AST linkage is not new. |
| `D2` Genome annotation/AMR evidence production | AMRFinderPlus finds known resistance determinants in suitable sequence data; RGI analyzes sequences with CARD reference models. | Tools exist; no project-specific pipeline execution verified. | Genomic finding must be kept distinct from observed AST. |
| `D3` Hosted genomic investigation | Pathogenwatch: upload supported sequence/metadata; interpret generated results; browse/download reports, compare with public context. | Service capability; target organization usage unknown. | Competes directly with many proposed exploration screens. |
| `D4` Normalize multi-tool annotations | PHA4GE hAMRonization: parse tool reports to common specification; summarized reports; version/field limitations. | Software documentation, not local deployment. | A unified table alone is not a defensible new-product need. |
| `D5` Laboratory AST production/release | EUCAST documents phenotypic test methods, breakpoints and responsibility for final laboratory susceptibility report. | Standard-level roles, **not** actual lab SOP. | ResistMap research comparison must not replace lab reporting or original AST truth. |
| `D6` Lab data exchange & surveillance analysis | WHONET/BacLink supports import/code mapping, analysis, surveillance exports/automation in documented tool scope. | Tool docs, no actual partner site or setup. | Track B can't claim generic novelty; not conflated with W-A. |
| `S-A` Composite researcher case review | Link ID → verify AST context → verify genome output → assess comparability → reviewer disposition → reproducible permitted summary. | **Analytical synthesis only.** Not witnessed anywhere as one continuous flow. | Candidate to test versus O0, never a requirements baseline. |

The providers may have additional functionality; any absence from a documentation excerpt is **not** proof that the provider lacks that capability.

## 4. Candidate first-slice reference workflow `S-A` (NOT observed As-Is)

| Step | Actor *candidate* | Inputs/reference systems | Activity / decision question | Output *candidate* | Status | Evidence |
|---|---|---|---|---|---|---|
| `A01` Research case framing | AMR researcher / PI | Research question, authorized cohort | What isolate, organism/drug and scientific question are actually under review? | Scoped case intent | S | PD03-WA01 |
| `A02` Permission and eligibility check | Dataset steward / researcher, depending on actual rights | Published accession/terms or institutional permission | Can this exact data/case be accessed, retained, compared and shared for this purpose? | Eligible or blocked case | S/U | BA02, PD07; no rights cleared |
| `A03` Isolate & source discovery | Researcher / bioinformatician | NCBI AST/Isolates/BioSample or approved local files | Identify AST records, isolate accession, genome links, project/source IDs. | Candidate identity chain, with unresolved links | D/S | E01/E02 |
| `A04` Linkage interrogation | Bioinformatician / data owner as appropriate | BioSample, isolate/genome/run IDs | Is it the *same isolate* and sample context? Are duplicate runs or joins ambiguous? | Verified/ambiguous/not-linked evidence note | S/U | PD03/PD05; no specific join rule approved |
| `A05` Phenotypic evidence inspection | Researcher + lab AST expert if available | Original MIC/zone/category, measurement signs, test method/standard/version | Can AST values be understood *without silently relabeling*? | Source-true phenotype context and missingness | D/S/U | E01/E06/E07 |
| `A06` Genomic evidence inspection | Bioinformatics analyst | Assembly/reads, QC output, determinant calls, tool/database version | What does the genome analysis actually report, and where are limits? | Annotated evidence and limits | D/S/U | E03/E04/E05 |
| `A07` Scientific comparability review | Qualified AMR reviewer | A03–A06 evidence | Is scientific comparison supported for this isolate/drug/test/version? | Candidate comparable/not comparable/unknown status | **H/U** | PD03, BA02; policy not signed |
| `A08` Explain differences cautiously | Researcher + qualified reviewer | Source AST, genotype, contextual caveats | Where do statements align, differ, or remain unknowable? | Reasoned note, potential follow-up to original source | **H/U** | E08; no actual case adjudicated |
| `A09` Review and disposition | Actual authorized research or science reviewer | Full traceable evidence and local research process | Who may write/confirm what type of research disposition? | Proposed review disposition + owner | **H/U** | BA02 authority remains open |
| `A10` Communicate permitted research findings | Researcher / PI / data controller | Evidence snapshot and permission scope | Can the report be reproduced/shared; is the audience research-only? | Permitted bounded research packet, or withheld | **H/U** | PD03/PD07/BA02 |

**Important:** `A01..A10` express analytic *candidate checks*, not mandated sequence, software screens, state machine, institutional SOP, or validated process requirements. Some teams may begin at genomic results, others with an AST record; many cases stop before comparison. Actual sequencing and phenotypic testing may not happen in the same institution or time window.

### Where the original proposal differs

The October proposal placed **prediction** in Track A core and charts/alerts in Track B; conditional Discovery approvals introduced a *provisional evidence-first M1* without claiming that a new predictor is necessary or scientifically validated. The BA-03 composite excludes model training/prediction and real-time outbreak response, preserving `DISC-DCR-001`. This is a **scope-conditional investigation**, not a change to the frozen original proposal.

## 5. Five concrete process boundaries

1. **Original AST vs research interpretation:** NCBI displays user-submitted phenotype; its browser does not make NCBI the testing lab or the original results' scientific validator (E01). A research comparison must not edit source observations.
2. **Genomic determinant vs resistance phenotype:** an AMRFinderPlus/RGI finding is a genomic analysis result, not necessarily an assay-observed S/I/R category (E03/E04; PD05).
3. **Lab report vs research note:** EUCAST assigns responsibility for the final susceptibility report to the clinical laboratory (E07). Who may sign any *research* note or officially release lab results depends on actual institution policy, still unknown.
4. **Dataset download vs use permission:** browser export/download does not settle license, source/upstream rights or institution policy for ResistMap's proposed use. A02/A10 remain conditionally blocked.
5. **Isolate evidence vs population surveillance:** WHONET trend/alert features and WHO GLASS/NRL national functions differ from case-level research evidence review; no Track B metrics, denominator or response pathway is approved.

## 6. Candidate outputs and closures — states are hypotheses, not a workflow requirement

For analysis we propose descriptive *evidence dispositions* and **do not** assert a specific system state machine: `source identified`, `identity ambiguous`, `insufficient source AST context`, `genomic evidence incomplete`, `scientific comparison not supported`, `reviewable candidate`, `expert review pending`, `research note documented`, `case withheld because rights unknown`. A researcher may abandon or revisit any candidate stage. We do **not** give a clinician-facing `Resistant` or `Susceptible` final verdict on this basis.

Unknown policy areas requiring future BA-05 decision owners: eligibility, acceptable provenance, actual authority to label review complete, conflict reconciliation, allowed export/disclosure, data-retention scope, case reopening, handling historic standards, MIC censor/units, standard hierarchy. These are **questions**, not agreed rules.

## 7. As-Is variation and exceptions are the central research target

The `04_Exception_and_Handoff_Catalogue_v0.1.md` records materially different cases: no AST, duplicate accession, multiple sequencing runs, incomplete testing standard, censored MIC, organism/drug inconsistency, low-quality assembly, tool disagreement, misleading categorical conversion, apparent discordance, source corrections, unknown rights, conflicting reviewer opinions, and data/time nonrepresentativeness. In every case the analytic principle is **do not fabricate missing evidence or an authoritative conclusion**.

Actual prevalence of any exception is **unknown**. Their appearance in a test catalogue does not mean they occurred in a ResistMap participant's case.

## 8. What could be measured in a real As-Is walkthrough (not measured today)

- End-to-end researcher effort and elapsed time, **separately**; time spent on interpretation vs data hunting; number of handoffs and requests for clarification; source fields that cannot be recovered; any rework; proportion of cases legitimately unresolvable; completeness of provenance required by an expert; reproducibility from an independently reviewed record; permission denials; and workload to maintain the existing O0 notebooks/SOP.
- Pair any M1 comparison with the **same eligible cases** and *prespecified domain-reviewed scientific outcome rubric*. A speed-only win is not adequate; erroneous confidence is a critical adverse outcome. All targets, sample sizes and thresholds: `TBD by study owner`.
- Use the capture template and confirmation protocol in `06_Field_Confirmation_Protocol_v0.1.md`. No survey, observation, benchmarking or timing has yet taken place.

## 9. Findings, confidence and claim controls

| Finding ID | Claim | Evidence class | Confidence for that scope | Invalid extrapolation |
|---|---|---|---|---|
| `BA03-F01` | NCBI AST Browser exposes submitter AST plus genomic cross-browser links. | D/E01 | High for provider feature | User workflow universally starts in NCBI. |
| `BA03-F02` | Submitter AST metadata/methods are not comprehensively validated by NCBI. | D/E01 | High for NCBI warning | Every AST value is inaccurate. |
| `BA03-F03` | EUCAST distinguishes S/I/R and has changing breakpoint versions. | D/E06 | High | Universal retrospective S/I/R reinterpretation is allowed. |
| `BA03-F04` | AMRFinderPlus and CARD/RGI can identify AMR-related genomic evidence. | D/E03/E04 | High | Genotype output is a validated patient-level AST replacement. |
| `BA03-F05` | Pathogenwatch already supports upload, genomic AMR interpretation and exploration. | D/E05 | High | It necessarily solves or fails every review need. |
| `BA03-F06` | hAMRonization standardizes outputs from multiple tools. | D/E08 | High | Unified reports alone are a unique ResistMap capability. |
| `BA03-F07` | WHONET/BacLink already supports lab-import/surveillance analysis and some automation. | D/E09 | High | Track B is novel or ready to implement. |
| `BA03-F08` | A10-step research-review chain could help structure inquiry. | S/PD03 | **Low for actual user behavior** | Confirmed institutional SOP or mandatory UI flow. |
| `BA03-F09` | Research users may face provenance/discordance handoff friction. | H/PD03, E10 | **Unvalidated for target users** | Proven demand or time savings. |
| `BA03-F10` | No real site process, review authority or throughput has been confirmed. | Project evidence inventory | High negative finding in inspected sources | Proof that no research institution has such a workflow. |

## 10. Recommended BA-03 decision and downstream boundaries

**Accept conditionally** a *documented-provider current-state review* plus a *research-process hypothesis*. Reconfirm O0 as meaningful alternative. **Do not approve** actual site As-Is, institution policy, workflow roles or timing, scientific decision rules, requirements, or validated M1 advantage. The next stage, **BA-04 Business Information & Data Context**, is NOT authorized by writing or owner approval of BA-03 alone; it needs the Product Owner's separate explicit instruction.

If owner requests further BA-03: choose one authorized, non-sensitive actual case with the BA-02 protocol, confirm participant roles and permissions, record all exceptions and divergent process variants, then reissue BA-03 with reported/observed/site-specific confirmation rather than generic synthesis. **The act of approving BA-03 does not itself authorize contact or restricted data processing.**

## 11. Change/approval log

- `2026-11-05`: BA-02 explicitly accepted conditionally; BA-03 desk review authorized. This document authored as **draft pending owner review**. No external persons approached and no science/license/legal sign-off obtained.
- `BA-04`: not begun; current-state output includes source fields only as *observed existing-tool inputs* and investigation questions, not a definitive information model.
