# BA-05 — Draft Business Rules Catalogue

**ResistMap / BA-05** · v0.1 · 2026-11-05 · Desk analysis and draft decision modeling only · **Awaiting Product Owner review**.  BA-01–BA-04 are owner-approved in their agreed conditional scopes; BA-06 is **NOT STARTED**.


**Use:** A readable review summary of candidate research rules and unresolved institutional policy. The CSV is the authoritative data record **for this draft package**, NOT an approved business-policy source.

## A. Candidate evidence and identity review rules

| Rule_ID | Title | Rule_or_Distinction | Decision_Owner_or_Reviewer |
| --- | --- | --- | --- |
| CND-01 | Original AST retained | Keep original lab AST value separate from any researcher commentary. | Source laboratory; qualified microbiologist |
| CND-02 | No overwrite by review | Research reviewer opinion does not rewrite original AST submission. | Laboratory reporting authority |
| CND-03 | Provenance attached | A reviewable evidence item retains source, citation, release/time and origin context. | Data steward; researcher |
| CND-04 | Isolate not inferred from run | Multiple SRA runs must not automatically count as multiple biological isolates. | AI/Data; source steward |
| CND-05 | Ambiguous identifier status | Keep conflicting or non-unique isolate links visible and reviewable. | AI/Data; source curator |
| CND-06 | AST missing means no phenotype comparison | When valid phenotypic AST is absent, do not assert concordance between phenotype and genotype. | Qualified microbiologist |
| CND-07 | Genome absent means no genomic comparison | When eligible genomic evidence is absent, do not assert genotype–AST concordance. | Bioinformatics SME |
| CND-08 | MIC comparator preserved | Retain censored measurement comparator and units as reported, e.g. >32 vs 32 mg/L. | Laboratory AST SME |
| CND-09 | Do not reclassify source SIR by default | Retain submitted categorical AST; any derived category needs scoped expert-approved standard/version rule. | Microbiologist; source lab |
| CND-10 | Distinguish source vs derived categories | Where an alternative interpretation is proposed, label separately by author/method/version. | Qualified microbiologist |
| CND-11 | Eligibility of comparability is explicit | Before making any concordance/discordance comparison, verify biologic ID, drug, evidence type and valid interpretation context. | AI/Data + microbiologist |
| CND-12 | No implied cause of discordance | Discrepancy label is a request for review, not proof of biological explanation or lab error. | Qualified microbiologist |

## B. Candidate research review, permissions, revision and separation rules

| Rule_ID | Title | Rule_or_Distinction | Decision_Owner_or_Reviewer |
| --- | --- | --- | --- |
| CND-13 | Do not convert missing into negative | Unknown/missing AST or gene detection never automatically means susceptible or mechanism absent. | AI/Data + microbiologist |
| CND-14 | Insufficient evidence possible | Research disposition model should include insufficient evidence and not-comparable as distinct outcomes. | Research user + qualified reviewer |
| CND-15 | Attributed review | Every reviewer statement should be linked to a role, review context and source record. | PI; research governance |
| CND-16 | Review scope recorded | A qualified reviewer may review research interpretation only within assigned competence and authority. | Qualified reviewer; institution |
| CND-17 | Export permission separate from access | Permission to inspect a dataset is not automatically permission to export raw data or derived reports. | Rights holder; legal |
| CND-18 | Report evidence and uncertainty | Research report should identify source evidence, gaps, method versions and review limits. | Researcher; user testing |
| CND-19 | Corrections use source channel | Original source/lab record corrections are owned by authorized source process, not ResistMap reviewer. | Source laboratory; steward |
| CND-20 | Superseded evidence trace | If source changes, review conclusions referencing the older release should be marked for reassessment, not silently updated. | Source curator; research governance |
| CND-21 | Conflicting reviewers not auto-resolved | Conflicting research reviewer statements should preserve dissent until authorized policy resolves it. | PI; research governance; microbiologist |
| CND-22 | No automatic scientific signoff | Completing research flow does not equal qualified microbiology sign-off or formal laboratory approval. | Qualified microbiologist; lab |
| CND-23 | Controlled research case eligibility | Candidate case selection should be scoped by source rights, task purpose and qualified evidence readiness. | PI; data steward; Product Owner |
| CND-24 | No row-count generalization | Genome–antibiotic rows must not be treated as independent isolate count without audited granularity. | AI/Data |
| CND-25 | Source observation type explicit | A computed phenotype prediction or AMR annotation is not recast as a lab measurement. | AI/Data; source steward |
| CND-26 | Separate recorded date meanings | Collection, test, submit, and processing dates should not be conflated by default. | Source steward; AI/Data |
| CND-27 | Track B indicators need denominator | No resistance prevalence or early warning from undeduplicated genomes absent source population and comparable sampling. | Epidemiology SME |
| CND-28 | No claims without executed tests | No model accuracy, safety, reduction in errors or adoption claims from planned-only research. | Product Owner; research PI |
| CND-29 | Case outcome distinct from status | Unresolved, not comparable, eligible and reviewed must not be treated as synonymous case states. | Researcher; QA; qualified reviewer |
| CND-30 | Report purpose stated | Every output should state research context and not suggest actionable clinical treatment. | Product Owner; medical/legal |
| CND-31 | Sensitive-data use needs review | Processing patient-linked or institution-sensitive data should require applicable permissions and privacy/ethics clearance before a pilot. | Data controller; legal; ethics |
| CND-32 | Unknown critical factor not filled with default | Unknown isolate identity, method, standard, ownership or permission should stay explicit. | Responsible scope-specific authority |
| CND-33 | Reviewer escalation is not lab correction | A request for source clarification is a separate action from editing laboratory results. | Lab owner; researcher |
| CND-34 | Versioned external reference | If EUCAST or another external reference is cited, capture edition/effective period and scope. | Qualified microbiologist |

## C. Institutional questions that remain unapproved

| Rule_ID | Title | Decision_Owner_or_Reviewer | How_to_Verify_or_Approve |
| --- | --- | --- | --- |
| POL-01 | Research case authority | Actual PI / research institution | Institution research SOP, named accountable owner |
| POL-02 | Case eligibility rubric | Qualified microbiologist + PI + AI/Data | Approved case protocol and examples |
| POL-03 | Identity precedence | Source steward + AI/Data + microbiologist | Crosswalk audit and source-owner resolution |
| POL-04 | Duplicate/test repeat handling | Source laboratory + AI/Data | Documented dated study rule |
| POL-05 | AST standard selection | Qualified microbiologist + source laboratory | Written scoped lab/clinical methodology |
| POL-06 | Historical AST reinterpretation | Qualified microbiologist + lab reporting authority | Reviewed policy and signed examples |
| POL-07 | Discordance terminology | Qualified AMR reviewer + AI/Data | Adjudicated reference cases |
| POL-08 | Reviewer qualifications | PI / institution / professional governance | Named role delegation + competence scope |
| POL-09 | Reviewer conflict resolution | PI + institutional research governance | Written escalation and resolution/abstain policy |
| POL-10 | Lab source correction procedure | Laboratory director/quality governance | Actual lab SOP and signed corrections |
| POL-11 | Rights scope and permitted operations | Rights holder + institutional steward + counsel | Permission/contract by file + operation |
| POL-12 | Access roles and delegation | Data controller + security + institution | Role matrix and approved controls |
| POL-13 | Review/audit retention | Institution + privacy/legal | Jurisdiction/contract-specific policy |
| POL-14 | Scientific report signoff and publication | PI + institution + qualified microbiologist | Report policy, concrete use case, signoff chain |
| POL-15 | Reference data update policy | Scientific governance + data steward | Update/change policy and examples |
| POL-16 | Use case clinical boundary | Counsel/regulatory authority + institution | Intended-use/function legal opinion |
| POL-17 | Track B future signal governance | Epidemiology and public health governance | Authorized surveillance protocol |

## D. Quality of a rule statement

Each record retains: stable ID, applicability and scope; evidence source; owner/authority; status; expected response in a missing/conflict situation; linked decision; explicit verification evidence. There is **no authorized implementation behavior** in this catalogue; all `Implementation_Authorization=NO`.

## E. Decision/requirement boundary

Rule: “A source AST result retains its original meaning” is still a candidate governance behavior for the future research workflow. Requirements specifying how to persist original values, whether to support edit, API fields, error codes, acceptance thresholds, or screen designs belong to **BA-08 and System Design**, only after authorized rules. Here we express needs and decision conditions only.
