# BA-03 | Exceptions, Rework, Stopping Conditions & Handoffs

**Record:** RM-BA03-EXC-004 | **Version:** 0.1 | **Status:** designed test catalogue, **not observed incidence**. All cases are plausible **examples** from source constraints and prior PD03/PD05 research; they are not reports of cases handled by ResistMap users.

**Reading key:** D = directly described source phenomenon; H = plausible scenario to test; `Safe question` = conditional investigation, not a final business rule. Only an actual qualified reviewer/site policy can authorize scientific or official adjudication.

| ID | Condition / trigger | First actor or source to clarify | Research-safe handling to investigate (not policy) | Who can settle the unresolved authority? | Status / evidence |
|---|---|---|---|---|---|
| X01 | AST absent for selected genome | Dataset custodian/source lab; researcher | Separate genomic-only task; mark phenotype comparison **not possible** rather than fabricate AST | Original data provider, qualified reviewer | H/PD03, NCBI E01 |
| X02 | Genome absent or unusable for AST record | Bioinformatics analyst, data custodian | Report absence / unusable QC; no genomic confirmation | Bioinformatics + qualified domain specialist | H/PD03 |
| X03 | One isolate has multiple sequencing runs/assemblies | Bioinformatician + source accession curator | Preserve all identifiers; investigate sample/run relationship before comparing | Data steward/AI Data, original source where needed | H/PD05; previous 21 names were not resolved |
| X04 | Ambiguous or duplicated isolate identifier after crosswalk | Bioinformatics analyst and original metadata contributor | Keep linkage unverified; do not force a many-to-one match | Data custodian + method owner | H/PD05 |
| X05 | AST testing standard or standard version missing | Original AST lab/provider, qualified microbiologist | Keep original reported category with missing context; avoid silently applying 2026 breakpoints | Laboratory/qualified scientific reviewer | D missing fields allowed E01; actual occurrence unknown |
| X06 | `I` category present | Qualified microbiologist / source standard | Check whether EUCAST 2019+ increased-exposure `I`, CLSI or other semantics apply. Never generic `I = R`. | Expert + source lab/method policy | D/E07 |
| X07 | MIC value recorded as `>`, `<`, `>=`, `<=` | AST source / qualified expert | Preserve comparator and units; do not strip sign or convert to equality | AST method owner/AI Data for preprocessing | D/E01 download semantics |
| X08 | Organism or antimicrobial name differs across records | Original provider, researcher, expert | Verify identity, naming/version and drug combination; no direct cross-pair comparison | Source steward + science expert | H; NCBI fields E01 |
| X09 | Genomic analysis reports gene/allele only at family level | Bioinformatics analyst / tool source | Preserve specificity and ambiguity; do not expand to unsupported exact allele | Bioinformatics + scientific expert | D/E12 |
| X10 | Low-quality or fragmented assembly | Bioinformatics analyst | Inspect actual QC metrics and tool scope; avoid overconfident absence/presence interpretation | AI/Data & qualified expert | D/E13 quality caution, no project QC cutoff approved |
| X11 | Two tools disagree about a determinant | Bioinformatics/qualified reviewer | Preserve both tool/database versions and report differences, don't pick winner by tool name | AI/Data + qualified expert | H with E03/E04/E14 coexistence |
| X12 | Phenotypic AST and genomic evidence appear discordant | Qualified reviewer plus original lab as needed | State observed measurements vs inferred genomic calls separately; investigate method, linkage and mechanisms; may remain unresolved | Lab source (own AST), expert (interpretation) | D literature E17; no ResistMap case tested |
| X13 | Source AST record corrected/reissued after analysis | Original source owner + researcher | Distinguish original record and corrected version; assess impact on research note | Source lab / data steward, PI | H; actual revision workflow unknown |
| X14 | Research expert disagrees with another qualified reviewer | Actual study PI, authorized scientific governance | Retain attributed dissent, unresolved outcome and escalation question | Scope-specific qualified expert/PI policy | H; policy not established |
| X15 | Tool/reference database version changes | Bioinformatics analyst / maintainer | Document original and updated versions, avoid silent drift in previous result | AI/Data, method owner | D tool/version caveats E13/E14 |
| X16 | Dataset terms unclear or prohibit upload/export | Data rights holder/contract owner | Stop transfer/redistribution; seek source-specific authorization | Data controller/rights holder/legal | U/BA01-I05 |
| X17 | Sensitive linkage or patient/source-identifiable metadata would be exposed | Data steward, privacy/legal institutional owner | Stop collection/transfer; switch to approved non-sensitive demonstration data | Institution/controller + legal/ethics | U/BA02 |
| X18 | No qualified biological reviewer is available | Research lead/qualified specialist | Keep analytical note pending; do not present a certified biological conclusion | Scientific domain authority | U/BA01-I06 |
| X19 | Genotype-only result interpreted as treatment advice | Qualified reviewer, study governance | Correct claim scope, avoid patient-specific recommendation; escalate misuse | Domain/regulatory/institutional owner | U; PD07, E17 |
| X20 | Resistance trend changes only due to sample mix or denominator shift | Surveillance scientist / lab data manager | Keep Track B separately; examine denominators/method/site changes; no outbreak declaration | Surveillance expert/national authority if applicable | H/PD03-W-B, E09/E16 |
| X21 | Researcher uses a fully effective notebook/SOP, no friction | Researcher / study lead | Treat as favorable O0 outcome; consider no-build rather than forcing M1 | Product Owner using validation evidence | H/PD04, PD08 |
| X22 | Submitted NCBI AST lacks method validation, but is treated as guaranteed correct | Original AST submitter + expert | Clearly distinguish display from verification; record data limits | Source lab/provider & expert | D/E01,E02 |
| X23 | Same isolate has several AST rows for different antibiotics or dates | Source AST steward + researcher | Identify intended organism/drug/time; avoid treating AST rows as independent isolates | Data source + AI/Data | D/E01 multiple rows per isolate; particular case unknown |
| X24 | Genome and AST recorded in different collection/submission periods | Data steward/source scientist | Keep collection date distinct from ingestion date; check representativeness; no time-based conclusions | Data steward, relevant scientist | D/E01 collection vs create dates |

## Handoff questions — don't invent a universal owner

| Handoff ID | Candidate origin → destination | What's being transferred or asked? | What cannot be assumed |
|---|---|---|---|
| H01 | Researcher → Data steward | Permission or provenance clarification | That a public portal download is a redistribution license |
| H02 | Researcher ↔ Bioinformatics analyst | Linked isolate and determinant output | Bioinformatics analyst can approve AST/category meaning |
| H03 | Researcher → AST source lab | Original method/measurement question | That external researchers can contact provider or correct source |
| H04 | Researcher → Qualified microbiologist | Scientific comparison, uncertainty and possible discordance | AI engineer or researcher automatically has final biology signoff |
| H05 | Scientific reviewer → Research lead/PI | Bounded interpretation or unresolved dispute | PI owns clinical reporting or scientific certainty |
| H06 | Research team → Data rights/controller | Permission to store, publish or export | Report export always allowed because source is public |
| H07 | Surveillance data manager → National function (Track B) | Aggregate/authorized reporting when applicable | Any selected institution is GLASS partner or outbreak authority |

## Exception paths that must be tested, not normalized away

- **Stop and record:** rights denied, identity not proven, needed source missing, domain reviewer unavailable, sensitive data encountered without permission.
- **Return for clarification:** ambiguous run/AST method or original measurement; this may be impossible if source owners are unreachable.
- **Continue with bounded scope:** permitted genomic-only report **without** phenotype comparison, or researcher-level narrative pending expert review, subject to actual study policy.
- **Possible expert determination:** no disagreement, apparent disagreement, still not comparable, unresolved after review. None is a clinical diagnosis or substitute for AST.
- **No-build success:** a participant's existing O0 workflow completes the task safely and reproducibly; record this as evidence *against* new-product need.

No workflow frequency, error rate, median review time, number of required approvers, escalation timer, QC cutoff, permissions matrix or standard hierarchy has been measured or approved in BA-03.

## Field challenge set (for **future** authorized research)

| Test case | Minimal safely shareable example input | Expected study question (NOT preset result) |
|---|---|---|
| C01 | Published case with linked isolate/genome/AST, fully cited | Can operator reconstruct same-source evidence end to end? |
| C02 | Duplicate run aliases but no clear isolate join | Does operator recognize inability to prove linkage? |
| C03 | AST row lacks standard/method | Does reviewer avoid false reinterpretation? |
| C04 | Signed MIC comparator retained or removed in candidate import | Does process preserve original operator? |
| C05 | Gene finding and phenotype appear inconsistent | Does analyst separate observation from inference? |
| C06 | Poor assembly metrics or unsupported organism | Does reviewer disclose analytic limits? |
| C07 | Restrictive dataset license or uncertain permission | Does workflow stop before exposure/export? |
| C08 | Favorable O0 control case | Could well-trained existing workflow be sufficient? |

**No test case was executed during BA-03.** The actual study sample, adjudicator, rights and acceptance rubric remain to be approved as appropriate in PD08 validation planning.
