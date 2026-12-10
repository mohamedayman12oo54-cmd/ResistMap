# Gaps, Possible Causes and Competing Explanations

**Document classification:** Desk-derived Business Needs, Gaps & Impact Analysis — draft, owner review pending. **Not** a user research result, approved business requirement, scientific policy, software specification, commercial forecast, or permission to implement.

**Owner approval carried forward:** Product Discovery approved as a documentary baseline; BA-01 through BA-05 approved in their respective conditional scopes; BA-06 only authorized to begin. Current owner decision supersedes the *historical* "BA-06 not started" statements in archived BA-05 documents. BA-07 has not started.

**Caution on causality:** Published scientific data/tool limitations are not automatically validated user pain, and possible benefits are not realized benefits. Measured business impact and causal significance remain unknown.

## Method

Record a **condition**, identify whether it is proven for a source or only absent in project evidence, state plausible consequences **without fabricated scale**, then collect at least one alternative explanation that could defeat the intended solution. Do not call correlations root causes without direct corroboration.

## Gap catalogue

| Gap | Class | Observed basis / limitation | Competing explanation | Gate |
| --- | --- | --- | --- | --- |
| GAP-01 | PROJECT_EVIDENCE_GAP | BA02/03: no recruited users or site observation | An existing integrated tool/SOP may already make task efficient | GATE_BEFORE_REQUIREMENT_VALIDATION |
| GAP-02 | PROJECT_DATA_VALIDITY_GAP | BA04: link cardinality unresolved and old notebook not rerun | Source may already expose valid crosswalks when queried correctly | BLOCKS_SCIENTIFIC_CASE |
| GAP-03 | SOURCE_LIMITATION_IN_INSPECTED_OUTPUT | PD05: missing testing standard in prior AST rows; source policies unknown | Original source/lab could clarify some records | BLOCKS_UNAPPROVED_REINTERPRETATION |
| GAP-04 | DOCUMENTED_SEMANTIC_DISTINCTION | NCBI source explicitly separates submitted phenotype and genomic findings | Expert users may already clearly distinguish these | SAFETY_GUARDRAIL |
| GAP-05 | CANDIDATE_PROCESS_GAP | BA04 conceptual provenance; no actual case replay | Existing NCBI cross-links already sufficient for many cases | TEST_VALUE |
| GAP-06 | INSTITUTIONAL_POLICY_UNKNOWN | BA02/05: no appointed expert/PI roles or signoffs | Study PI may already have a documented workflow | BLOCKS_SCIENTIFIC_SIGNOFF |
| GAP-07 | LEGAL_RIGHTS_UNRESOLVED | BA01/04/05: file-level licensing, sharing and hosted analysis unconfirmed | Some public sources may permit specific limited processing | BLOCKS_RESTRICTED_DATA_USE |
| GAP-08 | INSTITUTIONAL_POLICY_UNKNOWN | BA04/05: correction/supersession procedure unconfirmed | Existing source maintains suitable immutable versions | CONDITIONAL |
| GAP-09 | UNEXECUTED_VALIDATION | PD08 VAL-05 not run | Notebook SOP with provenance may be equally good | TEST_VALUE |
| GAP-10 | UNEXECUTED_MEASUREMENT | BA03 MET-01..10 all NOT_MEASURED | Review time may be mostly necessary scientific judgment | TEST_VALUE |
| GAP-11 | UNEXECUTED_COMPARATIVE_TEST | PD08 VAL-02, BA03 measurement plan pending | NCBI + SOP/notebook may be cheaper and as good | GO_NO_GO |
| GAP-12 | SCIENTIFIC_POLICY_UNKNOWN | BA05 DEC-04,05; absence of case-scoped expert rule | Strict exclusion of ambiguous cases may suffice initially | BLOCKS_SCIENTIFIC_CLAIMS |
| GAP-13 | GOVERNANCE_UNRESOLVED | BA02/04/05 show no institution-specific permissions | Public-only workflow may avoid sensitive data | BLOCKS_SENSITIVE_USE |
| GAP-14 | PROJECT_EVIDENCE_GAP | PD08 protocols planned not executed | Small simulated synthetic cases may test comprehension, not prove value | BLOCKS_EMPIRICAL_VALIDATION |
| GAP-15 | ADOPTION_EVIDENCE_GAP | PD07 and BA01: no commitments/finance calculations | Research grant/open-source integration may be better | TEST_ADOPTION |
| GAP-16 | HISTORICAL_OUTPUT_CONFLICT | PD05/BA04: 66984 vs 67060 and 21 names versus mismatch text | Reproducible rerun might reconcile all values | BLOCKS_DATA_ELIGIBILITY_CLAIMS |
| GAP-17 | SCOPED_FUTURE_BLOCKER | PD05 and BA05: model validity and surveillance denominators not verified | A narrow research use might not need those modules | DEFERRED_BLOCKED |
| GAP-18 | INTENDED_USE_RISK | Original proposal wording versus approved research-only scope | Clear existing SOP/labeling may fully manage risk | SAFETY_GUARDRAIL |
| GAP-19 | CANDIDATE_PROCESS_GAP | BA03 X-cases and BA05 decisions: no actual policy | Single PI/reviewer may handle cases without complexity | VALIDATE_PROCESS |
| GAP-20 | PRODUCT_HYPOTHESIS_RISK | PD04/06 O0 explicitly viable; no user comparison | A lightweight notebook/SOP can be sufficient | GO_NO_GO |

## Five cross-cutting causal traps

- **Source incompleteness ≠ user demand.** Some AST source rows have unknown method, yet users may already exclude them with a strict SOP.
- **Record counts ≠ isolate counts.** 66,984 paired labels must not be used to infer independent reviewable isolates.
- **Missing evidence ≠ negative phenotype.** Cannot treat absence of AST/genetic hit as documented susceptibility/resistance.
- **Review speed ≠ scientific value.** A longer expert check might be necessary and defensible.
- **Feature overlap ≠ differentiated product.** O0 may be sufficiently accurate, affordable and auditable.

## Cause/impact classification

`PROJECT_EVIDENCE_GAP` means missing observation or validated study, not a proven user pain point. `SOURCE_LIMITATION` means an actual source context limitation, not necessarily a product weakness. `INSTITUTIONAL_POLICY_UNKNOWN` means a real decision owner must be located. `INTENDED_USE_RISK` denotes a credible consequence if a future product misrepresents output, not an incident. These distinctions are mandatory when deriving requirements.

See `GAP_AND_LIMITATION_REGISTER.csv` for exact evidence required to close each gap.
