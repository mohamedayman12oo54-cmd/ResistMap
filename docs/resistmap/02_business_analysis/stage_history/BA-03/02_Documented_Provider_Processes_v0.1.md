# BA-03 | Documented Existing Provider Processes (NOT site-observed As-Is)

**Record:** RM-BA03-DOC-002 | **Version:** 0.1 | **Source classes:** official current tool guidance `E01–E09` (linked in `08_External_and_Project_Evidence_Index.md`); prior PD-04; project As-Is not observed.

## Reading convention

`D` = directly documented in the **specified provider's own scope**. `S` = our illustrative use of that capability across systems. `U` = unknown to ResistMap (even if another organization has already settled it). A *tool workflow* is not the current workflow of an actual institution. Availability of an export button does not establish contractual permission to redistribute its output.

## D1. NCBI deposited-phenotype discovery / cross-browser exploration

**Provider evidence:** E01 NCBI AST Browser Documentation; E02 AST Browser service; E11 GCP documentation. **Initiation:** someone searches deposited bacterial AST information; not a verified ResistMap user trigger.

| ID | Provider-native capability / behavior | Inputs / visible information | Result / boundary | Class |
|---|---|---|---|---|
| D1-01 | Search/filter AST by selectable fields including organisms, antibiotic, accession, phenotype and test metadata. | AST data submitted to BioSample for covered isolates. | Selected AST **rows**, often multiple per isolate. | D/E01 |
| D1-02 | Inspect submitted MIC/zone, phenotype and available testing context. | Antibiotic, MIC, disc diffusion, testing platform, standard and other fields where supplied. | **Submitted measured phenotype**, not computed genomic prediction. NCBI does not comprehensively validate submitter relationships/methods. | D/E01,E02 |
| D1-03 | Export tabular AST results in CSV or TSV. | Current filtered table, measurement signs for numeric MIC/zone values. | Data table with relevant `>`, `<`, `>=`, `<=`, `==` sign column when measurement included. Preserve it. | D/E01 |
| D1-04 | Cross-select to Isolates Browser / MicroBIGG-E to explore matching isolates and genetic elements. | Linked isolate records in Pathogen Detection. | Existing cross-browser genotype/phenotype exploratory linkage. | D/E01 |
| D1-05 | For external cloud analysis, NCBI describes AST/Isolates join on `target_acc`. | Cloud AST, isolates, MicroBIGG-E tables. | Provider-specific technical example; **not universal join policy** for all datasets and runs. | D/E11 |

**Unknown to us:** whether a particular researcher uses NCBI; how they manage downloaded evidence, scientific review, repeat accession problems, data sharing, local licensing or any institution-specific signoff.

**Error/rework possibilities to investigate (S/H):** missing standard, disagreement between AST and genomic determinants, phenotype records for an isolate without corresponding usable sequence, multiple AST rows per isolate, divergent original values, lost measurement sign on import. These are analytical tests, *not NCBI-reported frequencies*.

## D2. AMRFinderPlus genomic determinant identification

**Provider evidence:** E03 NCBI AMR resources / documentation; E12 NCBI Pathogen Detection help.

| ID | Provider-native capability | Boundary | Class |
|---|---|---|---|
| D2-01 | Analyze appropriate protein and/or assembled nucleotide sequences for acquired resistance genes. | Requires suitable sequence input and reference database/algorithm scope; not a laboratory AST result. | D/E03 |
| D2-02 | Identify known resistance-associated mutations for supported taxa. | Supported organisms and references matter; absence is not proof of susceptibility. | D/E03 |
| D2-03 | Assign specific gene symbols according to curated evidence and hierarchy; distinguish ambiguity from the nearest exact allele. | A reported determinant name has a defined evidence threshold; do not treat any near match as an exact functional inference. | D/E12 |
| D2-04 | Produce genomic annotation for qualified interpretation or downstream tables. | No native proof in this source of who owns review, how a given lab compares AST or how patient results are signed. | D/S |

**Synthesis, not documented institutional practice:** research staff may compare D2 output with a deposited AST record. The step where a qualified reviewer resolves disagreements is **not automatically part of AMRFinderPlus software operation**, nor was it observed in a ResistMap institution.

## D3. CARD / RGI sequence-based resistome analysis

**Provider evidence:** E04 CARD RGI official landing page.

| ID | Native capability | Boundary | Class |
|---|---|---|---|
| D3-01 | Submit supported assembled genome/nucleotide/protein material to the RGI web portal or run command line/Galaxy tool. | Web-portal limits and sequence types differ from CLI modes; use official versioned docs for exact scope. | D/E04 |
| D3-02 | Identify resistance-associated models/markers through reference homology and SNP logic. | Gene/determinant inference, not an observed in-vitro phenotype. | D/E04 |
| D3-03 | Investigate reported hits with reference/model and analysis version in context. | Cross-database naming and coverage thresholds can change; review rules not a published ResistMap policy. | D/S |

**Potential failure case (H):** mismatched versions or method settings make two genomic reports look contradictory. Requires concrete case evidence rather than assumed routine frequency.

## D4. Pathogenwatch hosted genome analysis / exploration

**Provider evidence:** E05 official website, E13 official FAQ / documentation.

| ID | Native capability | Boundary | Class |
|---|---|---|---|
| D4-01 | View publicly available genomes or upload permitted genomes/metadata as signed-in user. | Upload is a provider service action; exact user consent, confidentiality and local-source use permission require separate checking. | D/E05 |
| D4-02 | Obtain automated results such as typing, AMR predictions and genomic context where supported. | Organism support and pipeline/database versions are not universally equal. | D/E05 |
| D4-03 | Explore one-genome reports, public comparative context, clusters and selected metadata. | Research interpretation remains user/scientific responsibility; provider availability is not institutional validation. | D/E05 |
| D4-04 | Inspect/report genome quality and pipeline information using official documentation. | Public assemblies differ across historical sequencing/assembly pipelines; unusual results warrant quality investigation. | D/E13 |

**Do not claim:** ResistMap pioneered genome upload, annotation, report downloading, clustering, comparing samples or AMR prediction.

## D5. PHA4GE hAMRonization gene-detection output normalization

**Provider evidence:** E08 PHA4GE official AMR programme; E14 hAMRonization project documentation.

| ID | Native capability | Boundary | Class |
|---|---|---|---|
| D5-01 | Parse supported AMR determinant tool reports into a common output structure. | Parser expects particular tool/output versions; supported list and coverage are version-dependent. | D/E14 |
| D5-02 | Include tool metadata, run information and reference database version if available/required. | Standardized columns cannot recover missing, inconsistent or incorrect source facts. | D/E14 |
| D5-03 | Produce combined summaries across supported report types. | Normalization does not prove same-isolate AST linkage, method comparability or scientific adjudication. | D/E14 |

**Product counterfactual:** if D1/D2/D3/D5 plus a simple SOP meets the user need, **O0 is sufficient**. A custom parser/annotation aggregator should not be considered product value merely because it is buildable.

## D6. EUCAST laboratory interpretive context — authoritative standard, not one lab's routine

**Evidence:** E06 EUCAST breakpoint tables, E07 EUCAST S/I/R definitions and methodology. The clinical laboratory bears final susceptibility report responsibility for its actual reporting process.

| ID | Documented reference condition | Boundary | Class |
|---|---|---|---|
| D6-01 | Interpret tests using appropriate organism/agent/category reference and breakpoint version. | Current EUCAST 2026 tables do not establish which historical standard a submitting lab used. | D/E06,E07 |
| D6-02 | Recognize `S`, `I` = **Susceptible, increased exposure**, `R` under the EUCAST definitions in force since 2019. | `I` must not silently be relabeled resistant in a generic binary task. | D/E07 |
| D6-03 | Interpret MIC or standardized disk diffusion under appropriate laboratory methods/QC. | AST method/version and limits are context-dependent; only actual lab/authorized expert can confirm original test. | D/E06,E15 |
| D6-04 | Responsibility for the final susceptibility report lies with the clinical microbiology laboratory (EUCAST method guidance). | This is not a ResistMap authorization to release clinical reports or correct official AST. | D/E15 |

**Important:** scientific definitions cited here support **current-state boundary analysis**, not a final ResistMap policy, categorical mapping, drug or model selection (reserved for specialized sign-off and later BA steps).

## D7. WHONET / BacLink laboratory data exchange and analysis (Track B context only)

**Provider evidence:** E09 WHONET software page, E10 WHONET features & training center, E16 WHO reference laboratory guidance.

| ID | Native capability / standard context | Boundary | Class |
|---|---|---|---|
| D7-01 | Existing labs may collect AST results in their instruments, spreadsheets or LIS; BacLink supports import/conversion/code mapping from different formats. | Actual lab data export procedure, authorization, frequency and tools **unknown** for a ResistMap partner. | D/E10 |
| D7-02 | WHONET supports analysis/reporting and CLSI/EUCAST breakpoint editions described for WHONET 2026. | Standard support does not imply all institutions use same standard/version or appropriate method. | D/E09 |
| D7-03 | WHONET Automation Tool can process data, monitor for missing/duplicate inputs and trigger optional workflow/alert services. | Already-existing automation undermines generic early-warning novelty; it does not demonstrate valid national outbreak detection at a given site. | D/E09 |
| D7-04 | WHO GLASS/NRL descriptions assign separate national coordination/reference roles. | Not an agreement to participate in ResistMap or access national surveillance data. | D/E16 |

**Track B is deferred:** no demonstrated population denominators, deduplication/site/period definitions, alert reference event, approved escalation rule, false-alert tolerance or institutional surveillance authority. Do not merge D7 into isolate W-A or define automated outbreak action.

## Comparison matrix — what these providers document vs what remains open

Legend `D` documented in tool guidance; `P` possible via a tool or separate practice but **not evidence of complete per-case workflow**; `?` not established by the current evidence. Do not read `?` as 'cannot'.

| Research case activity | NCBI | Pathogenwatch | AMRFinderPlus/RGI | hAMRonization | O0 manual SOP |
|---|---|---|---|---|---|
| Locate isolate-source metadata and deposited AST | D | P/? | ? | ? | P |
| Inspect genomic resistance determinants | D linked view | D | D | D normalized calls | P |
| Preserve MIC measurement comparator and submitted standard | D if provided | ? | ? | ? | P |
| Assess identity, test and version comparability | P/? | P/? | ? | ? | P; must verify |
| Expert-signed research discordance disposition | ? | ? | ? | ? | P; policy unknown |
| Source-specific permitted research export | D feature, rights unknown | D feature, rights unknown | D local output | D output | P, subject to rights |
| Integrated user workflow in a real ResistMap pilot | **Not tested** | **Not tested** | **Not tested** | **Not tested** | **Not tested** |

## Next validation: show what users ACTUALLY do before showing them M1

For an authorized and legally permitted case, ask the operator to reenact the last real event, show tools/source evidence in order **without copying restricted material**, reconstruct handoffs/exception paths, and confirm with source lab + expert + data steward as appropriate. Compare against these provider workflows. A user may reveal an entirely different current method (e.g., a mature internal analysis pipeline). Preserve that reality instead of forcing it into D1–D7.
