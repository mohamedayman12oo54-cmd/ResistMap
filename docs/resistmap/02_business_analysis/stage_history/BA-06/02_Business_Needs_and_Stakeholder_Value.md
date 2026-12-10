# Business Needs & Stakeholder Value — Candidate Register

**Document classification:** Desk-derived Business Needs, Gaps & Impact Analysis — draft, owner review pending. **Not** a user research result, approved business requirement, scientific policy, software specification, commercial forecast, or permission to implement.

**Owner approval carried forward:** Product Discovery approved as a documentary baseline; BA-01 through BA-05 approved in their respective conditional scopes; BA-06 only authorized to begin. Current owner decision supersedes the *historical* "BA-06 not started" statements in archived BA-05 documents. BA-07 has not started.

**Caution on causality:** Published scientific data/tool limitations are not automatically validated user pain, and possible benefits are not realized benefits. Measured business impact and causal significance remain unknown.

## What is a need here?

A **need** states an affected stakeholder's desired research outcome independent of any screen or technology. A **gap** describes why that outcome may be difficult or unverified. A **requirement** will only follow later when authority, evidence and intended change are appropriate. `NEED-xx` is NOT a `BR-xx` requirement ID.

## Research-first beneficiaries and competing interests

- **Researcher** seeks reliable access to evidence and a defensible conclusion; not necessarily a new dashboard.
- **Bioinformatician** needs evidence of sample/run linkage, source version and uncertainty, not permission to redefine AST.
- **Microbiology reviewer** needs scientifically comparable context and explicit 'cannot conclude' paths; expert effort may legitimately increase quality.
- **Original laboratory** owns the measurement/correction within its policies, not the platform.
- **PI/Research lead** seeks reputable reproducible outputs and may determine study policy only within actual authorization.
- **Data rights holder/controller** is responsible for specific permissions, not for approving predictions.
- **Sponsor/budget owner** may optimize effort and cost; value is unknown until a real owner is identified.
- **Downstream public/clinical reader** must not mistake research outputs for validated clinical advice.

## Full catalogue summary

| Need | Business need (not feature) | Evidence reference | Status | Owner/validator candidate |
| --- | --- | --- | --- | --- |
| NEED-01 | Traceable multi-source case evidence | SRC01;SRC04;SRC14 | HYPOTHESIS_SUPPORTED_BY_TOOL_CONTEXT | Research participants + qualified reviewer |
| NEED-02 | Reliable isolate-to-AST/genome identity | SRC07;SRC08;SRC14 | DOCUMENTED_DATA_RISK_UNVERIFIED_IN_CASES | AI/Data + data steward + biological reviewer |
| NEED-03 | Distinguish phenotype, genotype and derived claims | SRC07;SRC09;SRC14 | DOCUMENTED_SOURCE_DISTINCTION | Qualified microbiologist + AI/Data |
| NEED-04 | Preserve original AST/MIC context | SRC07;SRC09;SRC15;SRC16 | DOCUMENTED_SCIENTIFIC_CONTEXT_NEED | Laboratory authority + microbiologist |
| NEED-05 | Explicit scientific uncertainty and non-comparability | SRC09;SRC13 | CANDIDATE_NEED | Qualified reviewer + research lead |
| NEED-06 | Qualified review with attribution and unresolved disputes | SRC03;SRC09;SRC11 | CANDIDATE_NEED_AUTHORITY_UNCONFIRMED | PI + qualified reviewer + lab where applicable |
| NEED-07 | Permission-bounded access and use | SRC01;SRC07;SRC09 | DOCUMENTED_GOVERNANCE_DEPENDENCY | Rights holder/controller + legal/privacy |
| NEED-08 | Reproducible research interpretation | SRC01;SRC13 | CANDIDATE_VALUE_UNPROVEN | Research reviewer + dataset steward |
| NEED-09 | Evidence-review task clarity | SRC03;SRC04;SRC06 | UNVALIDATED_USER_NEED | Authorized researchers + PO |
| NEED-10 | Defensible research-case eligibility | SRC11;SRC13 | CANDIDATE_NEED | PI + scientific reviewer + rights holder |
| NEED-11 | Efficient work without quality compromise | SRC05;SRC13 | UNTESTED_VALUE_HYPOTHESIS | Researchers + independent evaluator + PO |
| NEED-12 | Evidence-based build versus no-build decision | SRC01;SRC04;SRC13 | APPROVED_COMPARATOR_UNTESTED | Product Owner informed by users and domain reviewer |
| NEED-13 | Unambiguous source corrections and version changes | SRC07;SRC09;SRC11 | CANDIDATE_NEED | Source lab/data steward + PI |
| NEED-14 | Safe research-only communication | SRC01;SRC09;SRC13 | APPROVED_PROJECT_BOUNDARY | PO + microbiologist + regulatory/legal as applicable |
| NEED-15 | Viable organizational adoption and operations | SRC01;SRC13 | UNTESTED_ADOPTION_HYPOTHESIS | Institution/budget owner + engineering + PO |
| NEED-16 | Coverage of exceptions and cross-role handoffs | SRC06;SRC09 | HYPOTHETICAL_PROCESS_NEED | Actual actors and policy owners |
| NEED-17 | Auditable evidence limitations and correction history | SRC07;SRC09 | CANDIDATE_NEED | Data owner + reviewer + privacy/legal |
| NEED-18 | Usable study case pool with lawful data basis | SRC08;SRC13 | PROJECT_EVIDENCE_GAP | AI/Data + data steward + qualified reviewer |
| NEED-19 | Scientific predictive reliability if M2 reconsidered | SRC01;SRC08;SRC13 | FUTURE_CONDITIONAL_M2_BLOCKED | AI/Data + qualified microbiologist + PO |
| NEED-20 | Surveillance representativeness if Track B reconsidered | SRC01;SRC17 | FUTURE_DEFERRED_TRACK_B | Surveillance epidemiologist + institutional data owner |

See `BUSINESS_NEEDS_REGISTER.csv` for full linked gaps, outcomes, rationales, validations and statuses. **18 research context/validation needs + 2 future-scoped scientific needs do not equal 20 approved solution requirements.**

## Three explicit counterexamples

1. "We need a dashboard to track resistance" -> **NOT a need**; future Track B must first justify representative, comparable surveillance data [NEED-20 deferred].
2. "We need an AI model" -> **NOT an approved business need**; M2 blocked by data, domain and predictive validation [NEED-19].
3. "Researchers currently spend hours reconciling AST data" -> **NOT documented as actual ResistMap user evidence**; test as HYP-01 and MET-09/10 without inventing time.
