# BA-05 — Rule Layers: External Scientific Meaning vs Product Decisions

**ResistMap / BA-05** · v0.1 · 2026-11-05 · Desk analysis and draft decision modeling only · **Awaiting Product Owner review**.  BA-01–BA-04 are owner-approved in their agreed conditional scopes; BA-06 is **NOT STARTED**.


## Why rules must remain layered

A laboratory AST result, a genomic resistance marker, an institution's operating policy, and the product's own research-use restriction have different evidence and authority. The `BUSINESS_RULE_REGISTER.csv` has a distinct layer and evidence status to prevent accidental promotion.

## External evidence, limited to its actual scope

| Rule_ID | Title | Applicability | Status |
| --- | --- | --- | --- |
| EXT-01 | Phenotypic AST is submitted laboratory evidence | NCBI Pathogen Detection AST; analogous datasets require own checks | DOCUMENTED_EXTERNAL_ONLY |
| EXT-02 | AST row is a test result | NCBI AST Browser | DOCUMENTED_EXTERNAL_ONLY |
| EXT-03 | EUCAST I defined as increased exposure | Only EUCAST source records within applicable editions | DOCUMENTED_EXTERNAL_ONLY |
| EXT-04 | Versioned breakpoints | EUCAST context only | DOCUMENTED_EXTERNAL_ONLY |
| EXT-05 | EUCAST I/R aggregation warning | EUCAST 2019+ categories | DOCUMENTED_EXTERNAL_ONLY |
| EXT-06 | AMRFinder findings are not automatically phenotype | NCBI tool/data descriptions | DOCUMENTED_EXTERNAL_ONLY |
| EXT-07 | Submitted AST method not guaranteed valid | NCBI AST Browser | DOCUMENTED_EXTERNAL_ONLY |
| EXT-08 | GLASS has target population and method | WHO GLASS-AMR | DOCUMENTED_EXTERNAL_ONLY |

**Key version warning:** EUCAST's June 24–Dec 31 2026 **v16.1** may inform current research, but cannot automatically redefine AST labels recorded under an earlier EUCAST edition, CLSI or an unknown standard. The category `I` in EUCAST 2019+ is *susceptible, increased exposure*, not resistant. EUCAST itself advises against aggregating I and R. [W03;W04] This is a sourced external standard statement, not an approved interpretation algorithm for a named ResistMap sample.

## Project-approved planning constraints

| Rule_ID | Title | Status | Decision_Owner_or_Reviewer |
| --- | --- | --- | --- |
| OWN-01 | Research support only | OWNER_APPROVED_SCOPE_ONLY | Product Owner |
| OWN-02 | M1 is provisional | OWNER_APPROVED_SCOPE_ONLY | Product Owner |
| OWN-03 | O0 comparator mandatory | OWNER_APPROVED_SCOPE_ONLY | Product Owner |
| OWN-04 | M2 blocked by technical/scientific review | OWNER_APPROVED_SCOPE_ONLY | Product Owner; AI/Data; microbiologist |
| OWN-05 | Track B separate and deferred | OWNER_APPROVED_SCOPE_ONLY | Product Owner; epidemiology SME |
| OWN-06 | Conditional go to validation only | OWNER_APPROVED_SCOPE_ONLY | Product Owner |
| OWN-07 | Data permissions remain unresolved | OWNER_APPROVED_SCOPE_ONLY | Source rights holder; institution; legal |
| OWN-08 | Unvalidated evidence is not policy | OWNER_APPROVED_SCOPE_ONLY | Product Owner |

The original Proposal's core predictive idea remains historically important even though M1 is now the **provisional** scope for validation; see DCR-001 in the Discovery controls. Product approval cannot substitute for a qualified microbiologist, data owner or laboratory director.

## Candidate research rule evaluation

All `CND-*` are **PROPOSED_NOT_APPROVED**. They can become baseline candidate requirements later only after actual case/task evidence, research-policy decisions, scientific verification, and owner approval of scope. A rule written as “should” in analysis does not authorize engineering to implement it.

## Institutional policy gaps

All `POL-*` are **TBD_NOT_ESTABLISHED**. They describe missing decisions (e.g. review signatory, dispute procedure, standard precedence, licence scope) rather than fictional policies. There is no default RACI, no universal seniority-based tie-break, and no assumed lab agreement.

## Claim strength ladder

`Documented external` ≠ `applies to this isolate` ≠ `approved by source institution` ≠ `implemented and tested` ≠ `clinically validated`. When evidence changes, update every linked decision, exception, acceptance scenario and source record, not only the rule's wording.
