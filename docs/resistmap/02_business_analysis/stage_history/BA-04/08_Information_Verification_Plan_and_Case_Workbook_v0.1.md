# BA-04 — Information Verification Plan and Safe Case Worksheet

**Purpose:** convert the conceptual information list into falsifiable evidence collection. **No testing has been performed.** Do not conduct participant interviews or download/re-upload licensed/private records without appropriate permissions.

## Verification steps in dependency order

1. **Choose a lawful test context** (source/file/purpose/recipient, with evidence of permitted use) before copying any case-level record into a new environment.
2. **Inspect exact source documentation:** field definitions, raw encoding, export instructions, source type (measured vs predicted), report standard/version. This is not data inspection until actual tables are available.
3. **Construct an identity crosswalk**: source isolate → BioSample/SRA/assembly where present → original AST, preserving unsupported associations.
4. **Profile units and meaning**: separate observation channels, raw values, operators, standard/version, unknown and conflicting data. Do not group different denominators.
5. **Trace a complete or deliberately incomplete research case** with links to original evidence and no invented missing data.
6. **Request review from source owner/AST scientist and qualified AMR reviewer**; identify what they can confirm and what remains outside their authority.
7. **Check information use/export** separately from scientific eligibility before external sharing, display or case transfer.
8. **Check whether information is actually needed by a real user task**, not whether a column can be collected. Compare O0 with candidate M1 only under a separate approved study protocol.

## Synthetic case worksheet — illustration only

| Field | Synthetic value | Issue to detect |
|---|---|---|
| Case | `DEMO-ONLY-001` | Not an actual patient, isolate or available dataset row |
| Source isolate | `SRC-EXAMPLE-X` | Namespace and source release missing |
| Sequencing | `Run-A; Run-B` | Multiple runs ≠ two isolates |
| AST MIC | `>32 mg/L` | Right-censored measurement; exact MIC unknown |
| AST category | `I` | Interpretation regime, version and date not supplied |
| Genomic hit | `illustrative-gene-X` | No real method/release/reference evidence |
| Reviewer status | `INSUFFICIENT_EVIDENCE (candidate wording)` | No actual reviewer or approved disposition logic |
| Source export right | `UNVERIFIED` | No permission to share actual source rows |

**This worksheet deliberately cannot generate a scientific case conclusion**. It is useful for asking a future reviewer which missing fields matter and how O0/M1 should expose uncertainty.

## Information questions for elicitation (future BA-02 protocol reuse)

- What exact original evidence does the specialist inspect in their last eligible review case? Is it measured AST, a submitted category, gene call or model inference?
- Which identifiers prove the data came from the *same biological isolate*? What happens with repeated tests, multiple runs or relabeled samples?
- Which fields and versions were available at decision time? Which were inferred or assumed? Who made that assumption?
- When a review says 'discordant', what does that mean scientifically and what authority approves the conclusion?
- What is the earliest point at which the missing standard, source rights or genome quality makes a result unusable?
- What may be quoted or copied into the review report? Who approves that recipient and version?
- What existing tool/SOP already solves this information need, and what information is still missing?

## Exit evidence (future; none supplied now)

A lawful representative source manifest; precise per-field availability and missingness; approved isolate/linkage mapping decisions; annotated AST unit/category source rules; qualified expert-reviewed case; documented permissible report/transfer fields; reproducible transformation log; direct user task confirmation. Without evidence, each field remains `PROPOSED`, `UNKNOWN`, `BLOCKED`, or `DEFERRED` as recorded.
