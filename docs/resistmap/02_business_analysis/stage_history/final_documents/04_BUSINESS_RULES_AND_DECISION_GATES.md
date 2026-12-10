# Business Rules and Decisions — External Facts versus Candidate Policies

BA05 documented: 8 external scientific statements, 8 prior project scope boundaries, 34 candidate research process rules and 17 institutional-policy questions. **These are different authority classes, not 67 approved executable rules.**

## Candidate research handling
| Trigger / fact | Proposed research disposition | Required authority |
|---|---|---|
| Source rights absent/unknown | Do not make unpermitted use or export | Data steward/legal/rightsholder |
| Genome–AST source identity ambiguous | No automated verified pair or count of isolate | AI/Data source audit; domain review |
| MIC comparator/unit unknown or slash compound | Retain original, do not coerce to scalar | Source lab + qualified microbiologist |
| AST standard/year unavailable | Preserve the historical source report; do not silently remap S/I/R | Qualified microbiologist + source lab where appropriate |
| Genome determinant versus AST difference | Investigate; neither evidence type erases the other | Qualified research review |
| Two source records disagree | Maintain provenance, resolve only with documented authority | Source lab/data curator/reviewer |
| No qualified reviewer appointed | Do not assert signed scientific conclusion | Institution/PI/qualified reviewer |
| Report rights disallow sharing | Do not export or disclose | Rights holder and institutional authority |
| M2 features or labels absent | No model feasibility claim or prediction feature commitment | AI/Data + domain + Product Owner |

These are *candidate safety dispositions and questions*, not approved institutional procedures. EUCAST definition of `I` is standard/edition-specific; it cannot be automatically applied to every historic source without provenance.

## Newly raised rule candidates after source-file audit
- Preserve the exact original string for Genome IDs.
- Prevent automatic fuzzy/decimal/zero-trim joins.
- Do not auto-deduplicate 6,689 exact AMR rows without per-test/observational policy.
- Do not manufacture `Resistant Phenotype` for 100,617 measurement-only AMR rows.
- Do not treat a genome–drug row or a sequence run as an independent isolate by default.
- Make missingness, conflict and non-comparability visible instead of forcing a “resistant/susceptible” result.

These require a separate authority-backed review, requirements change approval and tests before any implementation decision. Preserve BA05 original business-rule register intact.

