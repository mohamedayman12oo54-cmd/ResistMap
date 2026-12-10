# BA-10 — Decision Rights, Baseline and Change Governance

## Existing authority — correctly limited
The Product Owner has approved **documentary analysis** up through BA-09 and explicitly authorized BA-10 work. That authority does not extend automatically to qualified biological interpretation, laboratory result corrections, data ownership, data-use permissions, organizational operating policies, technical architecture or implementation scope.

## Proposed authority routing (NOT signed)
- **Product Owner:** confirms product vision/scope, whether to continue BA, approves future option choice and business priorities once informed by evidence.
- **Real AMR researcher / independent reviewer:** validates observed work, scientific value and usability; does not automatically approve institutional policy.
- **Qualified microbiologist / lab authority:** validates interpretation, method context, review rubric and original AST correction where authorized.
- **AI/Data engineers:** audit isolate–genome–AST joins, representativity and analytical feasibility; cannot declare lab policy or rights.
- **Rights holder, data steward and privacy/legal:** decide permissible access, reuse, data processing, hosting, exports and recipient-specific use.
- **PI / institution / lab policy owner:** decides actual research governance, review delegation, signoff/dispute routes and operating ownership.
- **System Architect / developers / QA:** may assess feasibility and derive technical designs only after proper permission; cannot invent missing business rules.

Roles above are *candidate decision routes*, not identified named signatories or institutions. See the 12 gates in `BA10_AUTHORITY_GATE_REGISTER.csv`.

## Requirement and decision statuses
Use explicit, orthogonal fields:
1. **Evidence:** Documented External / Observed Real Case / Stakeholder Report / Hypothesis / Unknown.
2. **Requirement draft state:** Draft / Revision Proposed / Pending Validation / Conditionally Documented / Approved for later analysis / Approved for Implementation / Blocked / Superseded.
3. **Business priority:** Unassigned until authorized decision; not inferred from review severity.
4. **Gate/readiness:** Blocked by rights, domain science, identity, role authority, real-world value, option selection, thresholds or technical feasibility.
5. **Scope option:** Neutral / O0 / I1 / M1-only conditional / M2 blocked / Track B deferred.

A decision may be made for a narrow documentary purpose without approving the requirement for implementation.

## Baseline policy — proposed, not activated
- Store original source registers read-only (or snapshot with cryptographic checks).
- Treat BA08 draft registry as immutable in this BA10 release; revisions become proposals with identifiers and rationale.
- Record requestor, approving owner, decision date, affected original versions, authoritative evidence, downstream impact and communication.
- Never overwrite original AST/genomic source evidence; preserve source identity and version when documenting corrections.
- Distinguish `requirements baseline candidate`, `approved documentary baseline`, and `implementation-authorized baseline`.
- Reopen downstream items if new evidence invalidates a condition or policy.
- Change to safety, data rights, source-of-truth/identity, scope, institutional delegation or scientific interpretation requires explicit specialist approval, not BA analyst judgment.

## Explicit no-go rules that are already approved project constraints
No clinical treatment guidance; no new validated prediction claim; no Track B early-warning deployment; no silent assumptions on lab results, historical S/I/R interpretation, rights or respondent signoff. These constraints describe current project boundaries, not a complete operational policy.

## Approval record
`BA_APPROVAL_PROGRESS.csv` correctly marks BA-09 as owner-approved **conditionally**, BA-10 as **awaiting owner approval**, and BA-11 as **not started**. No implementation authority is gained by BA10 document completion.
