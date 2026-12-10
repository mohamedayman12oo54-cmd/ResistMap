# BA-03 | Quality Assurance, Open Items, Owner Decision Gate

**Record:** RM-BA03-QA-007 | **Version:** 0.1 | **Status:** desk-model review **prepared**, Product Owner **has not yet decided BA-03**. Current authorization extends **only to BA-03**, not BA-04.

## 1. Verification matrix

| Gate check | Result | Evidence / caveat |
|---|---|---|
| BA-02 conditional approval accurately transferred | PASS | Owner's newest explicit approval; earlier BA02 file headers are historical snapshots. |
| Official tool workflows separated from actual site practice | PASS | `01`, `02`, `03`; `D/S/H/U/O` classification. |
| Primary sources/URLs and claims mapped | PASS desk-level | `08_External_and_Project_Evidence_Index.md`; web retrieval does not authenticate institution workflows. |
| Documented phenotypic vs genomic inference separation | PASS | D1 vs D2/D3, `01` §5; NCBI/EUCAST/AMRFinderPlus. |
| Source rights and privacy not inferred | PASS | A02/A10, X16/X17; future field preflight. |
| Current-state process includes branches, stops, negative cases | PASS proposed | Mermaid M-A to M-E, exception X01–X24. |
| Competing current options including O0 represented fairly | PASS conceptually | `02`, `05`; no head-to-head task execution. |
| Clinical AST / lab authority not transferred to researcher/software | PASS | `01` §5, `02` D6 and candidate role boundaries. |
| Track B not folded into first-slice M1 | PASS | `02` D7 and `03` M-D. |
| Model/drug/organism/breakpoints/QC thresholds not invented | PASS | Unapproved, retained as unknown/blocked; no technical signoff. |
| Process stage/actor/exception traceability | PASS with analysis IDs | A01–A10, D1–D7, X01–X24, H01–H07, source IDs. |
| Site walkthrough observed or participant-confirmed | **NOT DONE** | No interviews, source transfers or actual case study carried out. |
| Institution-SOP / external science, legal or data signoff | **NOT DONE** | No named external partner or authorized reviewer. |
| Actual task burden, throughput, duration, cost and failure rates | **NOT MEASURED** | MET-01..MET-10 plan only. |
| M1 vs O0 empirical advantage validated | **NOT TESTED** | PD08 VAL-02 open. |
| BA-03 Product Owner signoff | **PENDING** | Decision requested at end of this stage, not assumed. |
| BA-04 work begun | **NO** | Explicit user gate preserved. |

## 2. Decision-ready findings vs pending empirical fieldwork

**Can be conditionally approved as a desk artifact:** documentation-grounded NCBI/AMR/Pathogenwatch/WHONET capability maps, hypothetical cross-tool research journey, exception/handoff challenge catalogue, independent sources/authority questions, field confirmation plan, no-build comparator and open decision owners.

**Cannot be approved as factual institution-level As-Is:** an actual lab's steps/SOP, individual access permissions, reviewer signature, clinical release, data export permission, measured delay/error rates, current tool preferences of actual researcher, or new software necessity.

## 3. Open blocker groups (inherited and BA-03 new)

| Issue family | Current condition | Decision owner / required evidence |
|---|---|---|
| Actual users/site/process | No permitted observed case, policy or source demonstrations | Research participants + authorized site; permitted walkthrough and attributed confirmation (`BA01-I01`, BA02 issues, `BA03-I01`) |
| Data access/rights/ethics | Source- and destination-specific permissions absent | Rights holder/controller/ethics/legal + Product Owner for external contact (`BA01-I05/I07`) |
| Identity, AST/genomic semantics | Unresolved join quality; MIC/standard and source quality under review | AI/Data + qualified microbiologist + source lab (`BA01-I03/I04/I06`) |
| Current O0 fit / value | No comparable outcome or measured work burden | Field study research lead, expert, Product Owner (`BA01-I02`, BA03-I06/I07) |
| Review decision authority | No actual institution SOP/report signatory | PI / lab quality / scientific authority, case-specific (`BA01-I12`) |
| Model M2 | Unvalidated model / dataset/evaluation | AI/Data and qualified domain reviewer; Product Owner scope decision |
| Track B | Separate, insufficient denominators, alert reference and authorization | Surveillance owner and specialist; **deferred** |
| Historical documentary caveats | PD07 archive provenance; video claims/length | Keep previous caveats, no false closure (`BA01-I10/I11`) |

`BA03_OPEN_ISSUES.csv` carries the **20 inherited unresolved issues** plus BA-03-specific questions, without changing earlier historical artifacts. If an underlying issue is later closed, record dated evidence and actual scope; do not just set the status to resolved.

## 4. Conditions for moving toward BA-04 (separate authorization required)

1. Product Owner explicitly accepts desk-based BA-03 **as conditional** with no site-validated As-Is claim.
2. Next BA-04 can investigate **candidate information concepts and source-of-truth questions** only; it must not label a dictionary or permission schema as externally approved without actual owners.
3. If research access becomes available, use BA02/BA03 field protocol with relevant permissions, then update/verify a separately scoped site model.
4. Continue to preserve M1 provisional, M2 blocked, Track B deferred, O0 alternative.
5. No automatic transition or beginning of BA-04 in this report. No model/clinical product build authorization.

## 5. Questions Product Owner needs to review now

- Is the distinction between *provider documentation* and *actual user workflow* sufficiently prominent?
- Do you want to keep the first-slice W-A as **a research question**, rather than force all labs into one flow?
- Are the exception paths and O0/no-build comparator adequate for future testing, with policy ownership explicitly unresolved?
- Can we accept BA-03 desk-model quality without claiming user interviews, rights clearance or domain signoff?

These are review questions, not a demand for new business information already available. **Recommended gate:** `BA-03 CONDITIONAL DESK-DERIVED CURRENT-STATE & EXISTING-WORKFLOW ANALYSIS — READY FOR OWNER REVIEW`. BA-04 remains NOT STARTED until separate explicit instruction.
