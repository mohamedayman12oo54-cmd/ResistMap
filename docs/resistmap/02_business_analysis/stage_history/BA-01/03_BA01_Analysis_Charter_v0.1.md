# ResistMap — BA-01 Analysis Charter & Working Agreement

**Record ID:** `RM-BA01-CHR-001` | **Version:** `0.1` | **Date:** 2026-11-05  
**Owner-controlled status:** Draft for BA-01 owner review; no BA-02 progress authorized yet.

## Mission

Turn the approved **documentary** Product Discovery evidence into an accountable, evidence-traceable Business Analysis investigation of the real research task, its actors and authority, current alternatives, data meanings, conditions, decisions, acceptable outcomes and future requirements — **without** making clinical/AI/legal decisions outside BA authority.

### Central decision for this phase

What *research-task change*, if any, is justified for which genuine users given their current workflow and O0 alternatives; what business needs, rules and obligations can be defensibly specified and handed to System Design after appropriate validation and owner approval?

### Immediate BA-01 decision

Do we have a clear, limited, trustworthy intake and analysis plan to begin structured stakeholder/authority discovery without treating M1 as an approved build?

## Analysis scope

**In scope now:** Research-only P-A isolate case review, current-state investigation and O0 comparison; provisional M1 as an option; relevant source data rights, stakeholder authority and domain/technical dependencies; decision and exception analysis; business-level requirements when supported; validation and traceability governance.

**Adjacent / not assumed in first working slice:** Clinical/reference laboratory workflows; institutional integration; adoption/fees; research ethics and hosting approvals; model-specific scientific policy; Track B longitudinal research (separate hypothesis). BA may log dependencies and investigate feasibility with appropriate authority but cannot automatically absorb these as current MVP requirements.

**Out of scope for current BA authorization:** Selecting/training an AMR predictor, clinical decision support, treatment selection, replacing AST, real-time outbreaks/alerts, final product architecture, data-store/API/stack, source redistributions, outreach without owner's permission, procurement, production deployment, or System Design kickoff.

## Evidence vocabulary and authority

Use `Documented`, `Observed`, `Reported`, `Interpretation`, `Hypothesis`, `Assumption`, `Unknown`, `Decision`, `Blocked`, `Superseded`. For material claims record where and when supported, context, counterevidence, limitations, and decision owner. **A well-written requirement is not a validated need**; user/domain confirmation remains necessary.

- **Product Owner:** controls phase progression and product scope/value priorities; must not sign away domain/legal/rights gates.
- **Users and institutional authorities:** provide evidence on real tasks, who performs or approves, policy and data rights.
- **Qualified microbiologist / science reviewer:** determines scientifically valid interpretation and any legitimate limits.
- **AI/Data engineering:** evaluates linkage, dataset eligibility, labels, baselines, model choices and related technical feasibility.
- **Data rights / legal / privacy:** grant or assess actual use-specific permission; not assumed from open web availability.

## Research ethics / data handling

Do not upload, transmit, publish or ingest patient-linked or restricted lab data under the assumption of authorization. Real task walk-throughs and participant recordings require appropriate consent/clearance. Use synthetic or published examples when permission is not established, and mark them as such. A research-only label is not a clinical/legal exemption. No unreviewed predictor or confidence number can be declared a meaningful medical conclusion.

## Required analysis-quality gates (adapted from Skill)

1. **Intake:** distinguish actual evidence from desk hypotheses and proposal claims.
2. **Authority:** map performer, reviewer, approver, owner, budget holder and data controller independently.
3. **Current state:** include actual exceptions, denials, duplicates, unknowns and failed comparisons.
4. **Needs & future state:** differentiate problem, effect, need, option and design feature.
5. **Requirements:** source/owner, verifiability, acceptance method, negative cases, dependencies and status.
6. **Quality:** security/privacy, provenance, reproducibility, scientific caution and cost as scenarios with measures **only when evidenced/approved**.
7. **Traceability:** maintain many-to-many source → need → requirement → rule → scenario / test; flag orphan and unsupported items.
8. **Change control:** when new evidence contradicts Discovery, record proposal, impacted decisions and required owner/expert review, never rewrite original files.
9. **Handoff:** list what System Design may rely on vs what must not be guessed; BA baseline cannot confer implementation rights.

## Practical working rhythm

- Work one BA gate to a documented evidence-bounded result, including source register, open issues and QA.
- Prefer qualified independent evidence and counterexamples; no fictional interview, market size, savings or threshold.
- Present decision rationale, owner, limits, and exactly which next gate may start.
- Advance **only** on explicit Product Owner instruction; keep conditional/blocked status even after step approval.
- After BA-11, conduct a distinct final cross-stage audit and final baseline approval before System Design.

## BA-01 exit recommendation

BA-01 documentation is ready to be reviewed, but **not yet approved**. Acceptance allows BA-02 stakeholder-and-authority investigation; it does **not** authorize user outreach, scientific data downloads, clinical deployment, requirements baseline, M1 implementation or M2 progression.
