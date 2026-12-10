# BA-05 — AST/MIC/Genotype Scientific Policy Boundaries

**ResistMap / BA-05** · v0.1 · 2026-11-05 · Desk analysis and draft decision modeling only · **Awaiting Product Owner review**.  BA-01–BA-04 are owner-approved in their agreed conditional scopes; BA-06 is **NOT STARTED**.


## Three different truth sources

1. **Laboratory test observation:** source AST measure, including value qualifier and unit, plus original submitted label. Its status derives from the source/lab; a research tool doesn't supersede it.
2. **Genomic finding:** method-, database- and quality-dependent detected gene or mutation. It is not a direct susceptibility experiment. NCBI AST explicitly states phenotype and genotype are different evidence channels [W01;W07].
3. **Research interpretation or future prediction:** a derived analysis with author, qualification, method, uncertainty and limitations. A trained prediction model is **M2 BLOCKED**, not a candidate that BA can unilaterally pick.

## Scope-sensitive scientific guidance

- EUCAST 2019+: `I` is *susceptible, increased exposure* and the organization discourages conflating I with R [W03]. The original category of a record from an unknown standard cannot be rewritten using that rule.
- EUCAST's versioned breakpoint reference (v16.1 as of Nov 2026 [W04]) is not proof of the edition used when a historic AST was generated.
- An MIC comparator is an observed censoring distinction (`>32` vs `32`, `<0.5` vs `0.5`); proposed normalization or category conversion requires a source-method- and species–drug-scoped scientific policy.
- Repeated isolates and linked AST may produce multiple potential observations; a reference isolate count and laboratory test count are not exchangeable [W01].

## Approval package for any derived AST category (not available today)

| Required evidence | Needed authority | Status |
|---|---|---|
| Exact sample / isolate identity and source chain | Source steward + AI/Data | NOT VERIFIED |
| Original test, method, MIC comparator and units | Original laboratory / source | NOT VERIFIED |
| Applicable standard + edition / effective period | Qualified microbiologist / lab | NOT APPROVED |
| Organism–drug applicability, QC and exceptions | Qualified microbiologist / lab | NOT APPROVED |
| Versioned derived mapping and negative cases | AI/Data + qualified microbiologist | NOT APPROVED |
| Review by actual institutional policy owner | Lab / research PI as applicable | NOT OBTAINED |
| Authorised use/export rights for exact dataset | Rights holder/controller/legal | NOT OBTAINED |

## Expert rules caution

EUCAST publishes **Expert Rules** [W06]. Their existence must not be confused with authorization for ResistMap to run them over every source dataset, override a historical result, or issue clinical reporting advice. Actual applicability, versions, edge cases and person authorized to interpret remain open.

## Historical dataset audit outstanding

The saved exploratory notebook numbers (6,980 IDs, 66,984 genome–drug labels, 67,060 reconstructed source entries) are historical, **not rerun**. The 76-entry difference, and the notebook note about 21 SRA mismatches versus multi-run names, need independent reproducible audit before scientific rule evaluation or M2 labels.
