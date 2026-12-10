# SD-09 Cross-Stage Findings, Coverage and Known Limitations

**Method:** SD-09 compiles and verifies documentary consistency. It does not independently run scientific experiments, interpret the original AST or approve missing authority. SD-08's 20 findings are preserved in the [unchanged source finding table](../03_controlled_registers/SD08_CROSS_STAGE_FINDINGS_20_UNCHANGED.csv).

## Known gap requiring an explicit new validation activity

- **Finding:** `AF-12` in SD-08, concerning `AD-10` (real researcher workflow and comprehension).
- **Reproducible result:** only **12 of 13** drivers have direct references in the 16 candidate SD-07 QS scenarios. `AD-10` does not; it appears in architectural reasoning and `AR-14` instead.
- **Implication:** a complete architecture diagram or traceability CSV does not show that intended researchers can reliably distinguish uncertain ID, raw AST, reviewer notes, source rights and disclosure limits.
- **Proposed, NOT APPLIED:** `SD09-PQ-01` adds a draft **researcher comprehension walkthrough** in a [separate register](../03_controlled_registers/SD09_PROPOSED_COVERAGE_ADDENDUM_NOT_APPLIED.csv). It is not `QS-17`, not added to SD-07, not approved and not executed. Gate closure still requires actual permitted tasks, authorizations and targets.

## Other external evidence still absent

1. Authenticated source rights, allowed processing, hosting/retention and recipient-specific distribution (AF-15).
2. Authoritative full ID strings, crosswalk validity and qualified specimen/AST links (AF-04/AF-15 context).
3. Source-lab/qualified microbiologist AST comparison and MIC normalization policy (AF-05).
4. Approved research task and O0/I1/M1 comparable evidence; actual user observations (AF-02/AF-14).
5. Genomic sequences/features/labels and validation for prediction, which is blocked anyway (AF-16).
6. Numeric quality and recovery targets, accepted data/process policies, cost/support ownership (AF-13).
7. Formal BA Cross-Stage Audit, a **separate** request and control (AF-17).
8. An actual implementation and test campaign, not performed (AF-19).

## Known source divergences intentionally **not** reconciled

- The proposal's October 2026 vision included predictive and surveillance capabilities; the later BA/SD source boundary makes them blocked/deferred. That is scope evolution, not license to implement original pitch text.
- The BA data audit notes historical derived label totals **66,984 vs 67,060** that remain irreconcilable; this compilation does not choose one.
- The 1,370 metadata collision groups and 1,282 unmatched AMR IDs / 21,991 AMR rows are source-frame counts, **not** verified counts of physical isolates or absent provider records.
- Some original requirements are classified using `DRAFT_OUTCOME_REQUIREMENT_NOT_VALIDATED`, others with other original draft/conditional status values; SD-09 preserves exact statuses, rather than overwriting all rows with one literal `DRAFT`.
- 151 original issues have mixed statuses; not all are open defects. 22 new issues and 21 requirement candidates are separate proposed additions.

## Review action

A future discrepancy is opened as a new versioned record: `Finding_ID`, source path/version, conflicting facts or missing evidence, effect on option/architecture/test, actual decision authority, decision status and downstream file impact. Never alter the source ZIP or silently resolve a biological question in software design.
