# Handoff — QA, Security Review and Research Evaluation

**Current status:** all source BA **32 acceptance scenarios unexecuted**, SD-07 **16 candidate quality scenarios unexecuted** and SD-08 **20 scenario-review intents unexecuted**. Documentary mapping ≠ test completion. No security, external integration, recovery, or field usability certification has happened.

## Essential classes of future checks — only after permissions and approved oracle

| Test concern | What a representative test must challenge | Who can supply the oracle |
|---|---|---|
| Rights stop | Denied source use or external report export stops processing/sharing | Rights holder / institution |
| Identity collision | Exact-text matches with multiple source contexts remain ambiguous | Source curator, bioinformatician |
| Incomplete AST | Missing method/standard, compound MIC and mixed phenotype produce qualified non-conclusion | Source lab, microbiologist |
| Source revision | Correction does not rewrite historical source and review provenance | Source authority, data steward |
| Source outage | Unavailable or timeout is not 'no record' or success | Provider semantics / engineering |
| Review disagreement | Two independent notes do not invent official scientific approval | Qualified reviewer policy |
| Report disclosure | Draft vs external recipient authority separately verified | Institution and legal |
| O0/I1/M1 choice | Matched permitted task cases; O0 can win, maintenance and uncertainty counted | Real users, Product Owner |
| Researcher comprehension | Can an actual user correctly recognize uncertainty and non-conclusion? (`AD-10`/`AF-12`) | Research participants, Product and QA |
| Security/recovery | Purpose-appropriate access, audit trail and authorized recovery with measured targets | Security / ops / institution |

## Evidence process

1. Identify the exact original BA requirement/scenario ID and current unapproved status.
2. Obtain genuine owner, sample purpose and rights, scientific reference answer, approved acceptance threshold and data handling protocol.
3. Version a test plan and actual evidence; distinguish executed/failed/skipped/blocked, reproducibility and independent adjudication.
4. Link results and defects back to requirement/architecture driver/source release. Report nonconclusion, not an invented pass.
5. Keep source scenarios intact; proposed AD-10 addition [is not applied or executed](../03_controlled_registers/SD09_PROPOSED_COVERAGE_ADDENDUM_NOT_APPLIED.csv).

**Current test result:** no actual tests were run during SD-09. Any future outcome needs a separate signed test execution record.
