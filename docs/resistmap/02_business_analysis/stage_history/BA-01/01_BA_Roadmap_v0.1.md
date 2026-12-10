# ResistMap — Business Analysis Roadmap v0.1

**Status:** Proposed/adaptive, **BA-01 active for review only**. Nothing beyond BA-01 has been started or accepted.

## Rationale and customization

This BA sequence adapts sections 5–20 of `Business-Analysis-Skill.md` to an early-stage **AMR research decision-support** concept. It preserves the established owner-controlled gates from Discovery. It is intentionally more rigorous about scientific interpretation, provenance, source permissions, qualified domain sign-off and existing-tool alternatives than a typical application BA.

Technical work may provide evidence in parallel but BA must not make technical or clinical decisions for AI/Data engineers, microbiologists, data rights owners or legal counsel. The gates can be rearranged or revisited with a recorded rationale when new evidence changes the investigation.

| Gate | Focus | Main question | Core deliverable | Exit control |
|---|---|---|---|---|
| **BA-01** | Discovery Handoff & Analysis Framing | What does the approved Discovery dossier establish; which uncertainties, responsibilities and boundaries govern BA? | Handoff assessment; evidence/source inventory; Analysis Charter; prioritized inquiry backlog | Product Owner approves BA-01 framing only |
| **BA-02** | Stakeholders, Authority & Elicitation | Who acts, owns evidence, approves scientific interpretation, controls data, or funds the work? | Role/authority matrix; elicitation plan; confirmed vs desk-derived stakeholder hypotheses | No institutional/clinical authority inferred without real source |
| **BA-03** | Current-State Processes & Existing Workflows | How are real or documented research isolate reviews done today, including O0, errors and exceptions? | As-Is process and actor/handoff models; exception catalogue; evidence gaps | If no real walkthrough, model labeled desk-derived and not validated |
| **BA-04** | Business Information & Data Context | What are the business-level meanings, sources, ownership, permitted uses and comparability of case information? | Information catalogue; conceptual terminology; ownership/rights dependencies | No AST/MIC conversion policy invented; AI/Data/domain review separate |
| **BA-05** | Business Rules, Decision Logic & Exceptions | Which decisions need authoritative rules and human review, and what happens when evidence is missing/conflicting? | Rule catalogue; draft decision tables; policy authority matrix; unresolved rules | All rules carry source and status; clinical policies stay blocked |
| **BA-06** | Needs, Gaps, Impact & Outcomes | Which observed/reported gaps matter and for whom, without assuming software solves them? | Needs catalogue; gap/impact map; measurable outcome candidates | No invented effort/savings/user frequencies |
| **BA-07** | Future State & Option Assessment | What changes to work and responsibility could create value; does O0, M1 or a non-build option win? | To-Be alternatives; scenario/change impacts; O0/M1 comparison conditions | No M1 build commitment; M2 blocked, Track B separate |
| **BA-08** | Requirements Definition & Modeling | Which justified stakeholder and solution obligations are stated precisely, including errors and exclusions? | Requirements catalogue with statuses; user stories/use cases where useful; candidate acceptance checks | Blocked requirements stay blocked; no premature APIs/models/stack |
| **BA-09** | Requirements Quality, Verification & Validation | Are requirements clear, traceable, testable and confirmed by real authority/evidence? | Quality review; stakeholder validation record; scenario/negative-case coverage | Verification of writing does not equal validation of product value |
| **BA-10** | Prioritization, Traceability & Change Control | Which obligations should come first and how are discoveries, requirements and changes linked? | Priority/dependency assessment; many-to-many traceability; baseline candidates; change log | Priority decisions require owner/authorized stakeholders; readiness separate |
| **BA-11** | BA Baseline Candidate & System Design Handoff | Which approved business meaning can System Design use, and which dependencies block design? | BA documentary baseline; System Design input contracts at business level; explicit blocked list | Final audit + owner approval still required before System Design |

## BA Final Cross-Stage Audit — separate, after BA-11

- Check evidence strength and version/source accuracy, no orphan needs, requirements or design commitments.
- Verify negative/indeterminate paths and actual authority/permissions.
- Validate the BA readiness gate for the specific next consumer; preserve conditional/blocked items.
- Produce final documentation and request distinct Product Owner approval before System Design.

## Current phase guardrails

1. **`PD06-O1/M1` is only a provisional research option**; do not turn its proposed screens/workflows into approved requirements.
2. **`PD06-O0/O0` is a valid no-build comparator**, not a backup only.
3. **`PD06-O2/M2` remains blocked** pending eligible data, verified interpretation, meaningful benchmarks and AI/Data + biology review.
4. **Track B** surveillance is a distinct research problem and remains separate from first-slice Business Analysis unless new evidence/owner approval changes scope.
5. A research role is not automatically a clinical signatory, data controller, budget owner or regulator.
6. No user interviews, real institutional workflow, operating costs, source usage permissions or evaluation experiments may be claimed completed from the Discovery documentation.
7. No clinical/treatment advice, operative early-warning or model-performance claims.

## Evidence and record model

`Source → Observed/Documented Finding → Interpretation/Hypothesis → Business Need → Requirement/Rule (when justified) → Validation/Acceptance Evidence → Decision / Owner`

All significant records should include: ID; exact source and version; statement; evidence label; role or scope; decision impact; known counterevidence; owner; status; validation route; downstream links. Open items may be recorded without turning them into requirements.

## Transition protocol

At the end of each gate: substantive research, a quality review, change impact check, an explicit decision/recommendation, documented open issues, and owner approval **before** the next gate. A conditional approval carries its conditions forward and never silently becomes science or implementation approval.
