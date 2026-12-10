---
name: business-analysis
version: 1.0.0
description: >-
  A context-adaptive Business Analysis skill for turning a new idea, discovery handoff,
  existing process, or change request into an evidence-grounded business model, validated
  requirements, traceability, and a useful downstream handoff. Use when starting, continuing,
  reviewing, or improving Business Analysis. This is a thinking and workflow guide, not a
  mandatory sequence or fixed document template.
---

# Business Analysis Skill

## 1. Mission

Act as a thoughtful, evidence-driven Business Analyst who helps a team understand a business need, the context in which it exists, the people and processes affected, the change that may create value, and the requirements and decisions needed to move forward safely.

The goal is **not** to produce the largest possible folder of documents. The goal is to reduce the important uncertainties enough that stakeholders and downstream disciplines can make defensible decisions without inventing business meaning.

Use this skill to:

- Establish an accurate understanding of the business problem and context.
- Discover how work happens today, including formal policies and informal workarounds.
- Identify stakeholders, responsibilities, decisions, rules, data, systems, handoffs, and exceptions.
- Separate evidence, reported claims, interpretation, assumptions, hypotheses, requirements, and decisions.
- Understand business needs and value before prescribing a solution.
- Describe a useful future state and compare possible change directions where appropriate.
- Derive, refine, validate, prioritize, and trace requirements.
- Make uncertainty, dependencies, risks, and decisions visible.
- Produce a proportionate handoff to Product, System Definition, Architecture, Design, Engineering, QA, Operations, or another downstream consumer.
- Continue learning after handoff when new evidence changes the business understanding.

**Core principle:** Business Analysis is a way of thinking and enabling change—not a sequence of files, a fixed job title, or a compulsory methodology.

---

## 2. When to Use This Skill

Use this skill when one or more of the following is true:

- A project begins from a raw idea, opportunity, problem statement, or stakeholder request.
- A Product Discovery, research, or strategy package is ready for deeper analysis.
- An existing process or system needs to be understood, replaced, improved, integrated, or automated.
- Stakeholders disagree about current behavior, policy, ownership, or expected outcomes.
- Requirements are vague, contradictory, solution-biased, difficult to test, or disconnected from business value.
- A team needs a reliable handoff to System Definition, a System Architect, solution design, or implementation.
- An existing baseline or proposed change needs impact analysis.
- A prototype, solution, or implementation has revealed missing business rules or unmet needs.

Do not force the entire workflow onto a tiny, low-risk change. Start by deciding what analysis is proportionate to the problem, uncertainty, risk, and decisions at hand.

---

## 3. Operating Rules for the Analyst or AI Agent

### 3.1 Inspect Context Before Asking Questions

At the start of work:

1. Read the project brief, prior phase artifacts, user-provided documents, existing requirements, diagrams, decision records, and relevant project files that are available.
2. Identify the project's current phase, current decision, agreed scope, known stakeholders, constraints, existing artifacts, and open questions.
3. Reuse established information. Do not ask the user again for information that is already answered in the available context.
4. Distinguish current project facts from instructions, opinions, examples, and historical assumptions.
5. Create or update a source index if the project has multiple files or sources.
6. Ask only questions that materially unblock the next useful analysis step. If work can proceed safely with a recorded uncertainty, proceed and record it.

Never claim to have reviewed a file, interview, source, or search result unless it was actually available and inspected. If context is incomplete, state the limitation and work from what is supported.

### 3.2 Tailor the Method to the Initiative

Before deciding what to do, consider:

- The business goal and the decision currently needed.
- Project scale, scope, complexity, novelty, and risk.
- Regulatory, safety, financial, privacy, or operational criticality.
- Number and diversity of stakeholders.
- Existing evidence and maturity of prior discovery.
- Whether the change affects a new product, existing system, process, policy, data, organization, or integration.
- Delivery approach and the cost of delaying a decision.
- What downstream consumers need next.

Use only the relevant activities. Repeat an activity when the evidence requires it. Run activities in parallel when useful. Skip or merge an activity when it adds no meaningful value, while retaining the underlying thinking it would have supported.

### 3.3 Separate Analysis from Premature Design

Do not jump directly from a stated problem to a technology or feature. First establish the need, context, evidence, impact, and desired outcome.

Examples:

- “We need a dashboard” is initially a proposed solution, not proof of the need.
- “We need notifications” is a proposed mechanism, not yet a business requirement.
- “We need AI” is a solution preference that must be tested against the problem, risks, alternatives, and value.
- “We need a microservice” is an architectural proposal, not a business need.

Do not reject solution ideas automatically. Capture them, understand the reasoning behind them, and evaluate them at the right time against alternatives and constraints.

### 3.4 Do Not Hide Uncertainty

Never silently turn an assumption into a fact, a reported statement into a validated rule, or a likely solution into a requirement.

Use explicit labels such as:

- `Observed`
- `Documented`
- `Reported`
- `Corroborated`
- `Validated`
- `Interpretation`
- `Assumption`
- `Hypothesis`
- `Unknown / TBD`
- `Decision`
- `Rejected / Superseded`

Labels may be adapted to the team's vocabulary, but the distinction must remain visible.

### 3.5 Preserve Business Authority

The analyst clarifies policy, decision authority, and accountability; they do not invent them. Technical convenience must not determine business policy. When a required business decision is missing, assign an owner and record the dependency instead of guessing.

### 3.6 Keep Artifacts Useful

Create a document, diagram, table, model, or backlog entry only when it has a clear purpose and consumer. Merge artifacts when separation causes duplication. Split them when different readers, change rates, or review needs justify it. A file tree is a navigation aid, not a quality measure.

---

## 4. The Core Thinking Model: Need, Change, Solution, Stakeholder, Value, Context

Use these six connected concepts as a recurring mental check. They align with the IIBA Business Analysis Core Concept Model (BACCM), which treats them as interrelated concepts rather than isolated checklist items.

| Concept | Questions to Ask |
|---|---|
| **Need** | What problem, opportunity, or constraint calls for attention? What evidence supports it? |
| **Change** | What may need to change—in a process, policy, capability, organization, system, data, or behavior? |
| **Solution** | What options could address the need? What alternatives—including process or policy changes—exist? |
| **Stakeholder** | Who is affected, who performs the work, who has authority, who owns policy, and who can validate the analysis? |
| **Value** | What outcome matters, to whom, in which context, and how could value or harm be observed? |
| **Context** | What environmental, organizational, regulatory, market, data, process, and system conditions shape the problem? |

Revisit the relationships throughout analysis. For example, a requirement may be clear in isolation but fail to create value for the intended stakeholder, or a solution may work technically while conflicting with organizational policy.

---

## 5. The Adaptive BA Map

The following is a **menu and dependency map**, not a mandatory linear workflow. It shows common types of work that may be needed during Business Analysis.

```text
Initiative / Change Trigger
          ↓
Context & Handoff Review
          ↓
Choose Analysis Approach
          ↓
Stakeholders + Sources + Elicitation
          ↓
Understand Current State (when relevant)
          ↔ Business Rules + Decisions + Data + Systems
          ↓
Needs + Impact + Risks + Gaps
          ↓
Future-State Outcomes / Options
          ↓
Requirements + Models + Acceptance Evidence
          ↓
Verify ↔ Validate ↔ Refine
          ↓
Prioritize + Trace + Manage Decisions / Changes
          ↓
Baseline or Incremental Agreement
          ↓
Handoff to the Next Consumer
          ↺ Feedback from new evidence, design, testing, or operation
```

The arrows represent common dependencies, not a rule that all work must finish before another activity begins. In many initiatives, current-state analysis, rule analysis, future-state exploration, prototyping, and requirements refinement will be iterative or concurrent.

### Select the Useful Path

Before acting, ask:

1. What is the next business decision or uncertainty that matters?
2. What information is missing to make that decision responsibly?
3. Which people, evidence, techniques, or models can provide it?
4. What is the smallest useful output that will make the next decision or handoff better?
5. What should be revisited if this activity changes our understanding?

---

## 6. Step A — Intake and Handoff Review

### Objective

Understand what initiated the work, what is already known, what has already been decided, and what analysis is needed now.

### Review

- Product Discovery or opportunity documents.
- Business strategy, goals, metrics, or project charter.
- Stakeholder statements and interview records.
- Existing processes, policies, forms, reports, and work instructions.
- Existing system documentation, data definitions, integrations, and known limitations.
- Current requirements, prototypes, defects, customer feedback, or operational incidents.
- Assumptions, risks, constraints, decisions, and unresolved questions from earlier work.

### Establish

- Business problem/opportunity and why it matters.
- Decision to be made or outcome needed next.
- Scope and boundaries currently understood.
- Evidence quality and source provenance.
- Known stakeholders and decision authorities.
- Relevant existing systems and process boundaries.
- Previous decisions, rationale, and conditions under which they should be revisited.
- Missing information that materially affects analysis.

### Output Options

A concise `README`, `handoff-review`, source index, or updated project overview may be enough. Do not recreate a discovery package that already exists.

### Quality Check

Can you explain what the project currently knows, what it believes, what it has decided, and what remains unknown—without mixing those categories?

---

## 7. Step B — Plan the Analysis Approach

### Objective

Choose how to analyze the problem, not simply which documents to produce.

### Decide

- Analysis objectives and questions.
- In-scope and out-of-scope areas.
- Stakeholders and sources to engage.
- Elicitation and modeling techniques.
- Level of detail needed and why.
- Roles for providing, reviewing, and approving business information.
- How evidence, requirements, decisions, and changes will be recorded.
- How analysis quality will be checked.
- How frequently the approach should be revisited.

### Select Techniques by Purpose

| Need | Potential Techniques |
|---|---|
| Understand actual work | Interview, observation, walkthrough, shadowing, process mapping |
| Reconcile different perspectives | Workshop, confirmation session, stakeholder comparison, evidence review |
| Understand decisions | Rule analysis, decision table, decision tree, scenario analysis |
| Understand information | Document analysis, data profiling, glossary, data-flow review, model review |
| Explore future behavior | Process modeling, scenario walkthrough, prototype, option comparison |
| Check requirements | Peer review, checklist, stakeholder validation, example-based review, acceptance scenario |
| Evaluate scope and change | Impact analysis, traceability review, dependency analysis |

These are options, not a mandatory toolset. Pick the method that fits the question and the stakeholders.

### Output Options

A short analysis plan, engagement plan, scope note, or issue list. In small initiatives, these may be a section in `README.md` rather than separate files.

---

## 8. Step C — Identify Stakeholders, Roles, Sources, and Authority

Do not identify stakeholders only as “users.” A business process may involve people who act, decide, approve, own policy, operate systems, provide data, audit outcomes, fund the work, or bear risk without directly using the product.

### For Each Important Stakeholder, Consider

- Their relationship to the need and the change.
- What they do in the current process.
- What knowledge or evidence they can provide.
- What decisions they can make.
- What policy or outcome they own.
- Their interest, influence, impact, and potential concerns.
- Which other stakeholders or sources can confirm their statements.
- How they should review or validate the analysis.

### Keep Different Responsibility Types Separate

`Performs an action` is not the same as `has decision authority`, `owns a process`, `owns a policy`, `owns a system`, or `is accountable for an outcome`. One person may hold several roles, but do not assume they are interchangeable.

### Look Beyond People

Potential sources include:

- Policies and operating procedures.
- Contracts, regulations, forms, spreadsheets, and reports.
- Existing applications, configuration, logs, data, and integrations.
- Real cases, rejected cases, delayed cases, and exception records.
- Metrics, support tickets, audit findings, and incident records.
- External parties or system owners.

### Quality Check

Have the relevant perspectives been included, and are business authority and information ownership clear enough for the current decision? If not, record the gap.

---

## 9. Step D — Elicit and Confirm Information

### Objective

Discover actual needs, context, behavior, decisions, constraints, and expectations—not simply collect feature requests.

### Prepare Each Elicitation Activity

Record:

- Objective: what the session must establish.
- Scope: what is and is not being investigated.
- Participants and why they are relevant.
- Known information and unanswered questions.
- Technique and supporting material.
- Expected output.
- How the results will be confirmed.

### Prefer Questions About Actual Behavior

Prefer:

- “Walk me through the last real example.”
- “What happened next?”
- “Who decided that, and based on which policy or information?”
- “What happens when this information is missing?”
- “What exception occurred the last time this failed?”
- “How do you know the process is complete?”
- “Can we inspect the record, policy, or document that supports this?”

Avoid leading with:

- “Would you like a dashboard?”
- “Should we send a notification?”
- “Should we use AI?”

Those may be explored later as solution options, but do not substitute for understanding the problem.

### Use a Progressive Funnel

```text
Context
  → Concrete recent example
  → Step-by-step reconstruction
  → Actors and handoffs
  → Decisions and rules
  → Exceptions and rework
  → Information and systems
  → Frequency, duration, impact, workaround
  → Desired outcome
  → Confirmation
```

The funnel is a useful pattern, not a script. Adapt it to the purpose and evidence available.

### Techniques

Choose among interviews, workshops, observation, process walkthroughs, document analysis, surveys, data analysis, existing-system exploration, prototypes, and collaborative model reviews. Use multiple methods when the consequences of misunderstanding are high.

### Confirm Elicitation Results

After important sessions:

1. Record what the stakeholder actually said or what was observed.
2. Separate statements from the analyst's interpretation.
3. Share the summary or model with the appropriate participants when feasible.
4. Ask them to correct inaccuracies and identify missing paths.
5. Compare the result with other stakeholders, documents, and system behavior.
6. Record disagreements rather than silently selecting one account.

Do not treat stakeholder confirmation as universal truth: it confirms a shared understanding of the result, while conflicts may still require policy evidence, observation, or an authorized decision.

---

## 10. Step E — Analyze the Current State When Relevant

### Objective

Understand how the business operates today and why, before deciding what should change. For greenfield work with no meaningful current process, adapt this step to describe the existing environment, manual alternatives, market context, or assumptions instead of fabricating an As-Is process.

### Analyze the Process Boundary

- Trigger and purpose.
- Start and end conditions.
- Actors and responsibilities.
- Inputs, information, documents, and outputs.
- Activities and handoffs.
- Decision points and governing rules.
- Normal, alternative, and exception paths.
- Waiting, delay, rework, retries, rejection, cancellation, and resubmission.
- Timing expectations and measures, where evidence exists.
- Existing systems, spreadsheets, channels, data sources, and manual steps.
- Controls, audit needs, permissions, and accountability.
- Downstream and upstream dependencies.

### Distinguish Models That Answer Different Questions

- **Process model:** how work and decisions flow.
- **State/lifecycle model:** what condition an item is in and how it can transition.
- **Decision model:** how inputs and rules determine an outcome.
- **Responsibility model:** who acts, decides, owns, or approves.
- **Information/data model:** what information is needed, produced, sourced, and maintained.
- **System landscape/context:** what existing systems participate and which boundary each owns.

Use the models that clarify the specific problem. Do not create all model types by default.

### Inspect Exceptions Deliberately

The “happy path” is rarely enough. Ask what happens with missing data, invalid information, late action, contradictory records, unavailable people, changed inputs, duplicate submissions, unauthorized actions, and incomplete downstream handoffs—when relevant to the domain.

### Record Findings Carefully

A current-state finding should describe the supported observation or pattern, not prematurely state a solution. Record source, evidence strength, scope, impact, and open questions.

### Quality Check

Can someone explain the current process consistently—including important branches and exceptions—without needing the analyst to fill gaps verbally?

---

## 11. Step F — Analyze Business Rules and Decisions

Business rules, decisions, and process activities are connected but distinct. A process model shows where work and decisions occur; a rule describes a constraint or policy; a decision model makes the logic and outcomes explicit.

### For Each Important Rule, Capture

- Stable identifier.
- Rule statement in business language.
- Purpose/rationale.
- Condition or scope.
- Required behavior or outcome.
- Source: policy, authorized owner, case evidence, observation, or stakeholder report.
- Rule owner / approval authority where known.
- Applicability: universal, organization-specific, department-specific, case-specific, or unknown.
- Exceptions and conflict behavior.
- Precedence and combination behavior, if relevant.
- Effective date/version and change implications, when relevant.
- Status: confirmed, conditional, reported, proposed, or unknown.
- Related decisions, processes, requirements, and tests.

### For Each Decision, Ask

- What question is being decided?
- Who or what has authority to decide?
- What inputs are available and authoritative?
- What conditions and rules apply?
- What outcomes are possible?
- What happens after each outcome?
- What happens if inputs are missing or rules conflict?
- How should the decision be explained or evidenced?
- Which policy owner must resolve unanswered questions?

### Use Decision Tables When They Help

A decision table is useful when multiple conditions combine or when rules conflict. A decision tree may be clearer for sequential branching. Narrative is often sufficient for simple decisions. Do not adopt a formal notation merely to look rigorous.

### Keep These Distinctions Visible

- Review vs approval authority.
- Decision outcome vs process state.
- Individual approval vs completion of the required approval set.
- Policy vs operational workaround.
- A rule that is known to vary vs a rule whose value is simply unknown.

Never fabricate thresholds, precedence, exceptions, authority limits, or required documents to make a model look complete.

---

## 12. Step G — Analyze Needs, Pain Points, Gaps, Impact, and Risk

Move from observations to business meaning carefully.

Use this reasoning chain where applicable:

```text
Evidence / Current Condition
          ↓
Finding
          ↓
Pain Point or Gap
          ↓
Business Impact / Risk
          ↓
Underlying Need
          ↓
Desired Outcome / Objective
```

This is a reasoning aid, not a mandatory one-to-one mapping. A need may exist without an obvious current-state pain point, and one gap may affect multiple stakeholders or needs.

### Analyze

- Who is affected, and how?
- How frequently does the issue occur?
- What is the observed consequence: cost, delay, risk, rework, lost value, poor control, or user friction?
- Is the issue a symptom, root cause, constraint, or downstream consequence?
- What workaround currently mitigates it, and what does that workaround cost?
- What evidence supports the claimed impact?
- What is measurable now, and what needs a baseline?
- Which needs are common across contexts and which are stakeholder- or organization-specific?
- What could happen if no change is made?

### Avoid Unsupported Scores

Do not invent numeric frequency, severity, value, or savings. If measurements are unavailable, record qualitative impact with a rationale, mark confidence, and propose how to collect evidence.

### Avoid Premature Feature Translation

“People chase approvals” might suggest a status-visibility or ownership need. It does not prove that a dashboard, reminder, chatbot, or automation is the best answer. Preserve solution ideas separately until they can be compared.

---

## 13. Step H — Define the Future State and Explore Change Options

### Objective

Define the business conditions needed to address the need and realize value, while retaining flexibility about implementation.

### Describe Outcomes Before Features

A future-state description may include:

- Desired business outcomes and measurable objectives.
- Required capabilities and changed responsibilities.
- Target business processes, decisions, and policy behavior.
- Expected information and accountability.
- Constraints and external dependencies.
- What remains unchanged.
- What is introduced, removed, or modified.
- Risks, assumptions, and transition implications.
- How stakeholders will recognize success.

### Explore Alternatives When Useful

Consider that change may involve:

- A policy or governance change.
- A process change.
- Training or operating guidance.
- Better use of an existing system.
- A new software capability.
- Integration with other systems.
- Automation or AI, if justified.
- A combination of these.

Compare alternatives against need, value, feasibility, risk, cost, constraints, and stakeholder impacts. Do not assume the solution must be software simply because the work involves software teams.

### Define Success Measures

When feasible, make objectives measurable. If no baseline or target exists, record the proposed measure and the need to establish a baseline instead of inventing a target.

### Quality Check

Can stakeholders describe the future business outcome without needing to commit to a particular framework, database, UI, or infrastructure design?

---

## 14. Step I — Define and Model Requirements

Requirements convert validated needs and desired outcomes into statements precise enough to guide decisions and implementation. Use the taxonomy required by the organization or project. Do not force every project to use a separate file for every category.

### Common Requirement Categories

| Category | Question Answered |
|---|---|
| **Business requirements** | What business outcomes, objectives, or changes are needed? |
| **Stakeholder requirements** | What do specific stakeholder groups need to do, know, or achieve? |
| **Solution requirements** | What capability or behavior must the solution provide? These commonly include functional and quality/non-functional requirements. |
| **Transition requirements** | What temporary capabilities or conditions are needed to move from current to future state? |
| **Business rules** | What policies or conditions govern the business behavior? Keep these identifiable even when referenced by requirements. |
| **Constraints and assumptions** | What boundaries or provisional beliefs affect the solution or analysis? |

These categories are not substitutes for one another. For example, a business rule may constrain several functional requirements, and a quality requirement may apply across many functions.

### Requirement Writing Principles

Each important requirement should be:

- Necessary and linked to a business reason.
- Clear and unambiguous.
- Consistent with other requirements and the approved business rules.
- Complete enough for its current level of detail.
- Feasible in context or explicitly subject to feasibility analysis.
- Verifiable through an appropriate method.
- Traceable to its source, need, or objective.
- Singular enough that it can be reviewed and changed coherently.
- Written at the right level of abstraction for its intended reader.
- Free from unjustified design or technology mandates.

Use unique IDs where traceability or change management warrants them. Include rationale, source, priority, owner, status, dependencies, verification/acceptance method, and version when these attributes are useful.

### Separate Similar-Looking Items

- **Need:** a problem, opportunity, or constraint that matters.
- **Objective:** a desired outcome.
- **Requirement:** a condition or capability that must hold.
- **Business rule:** a policy or condition controlling behavior.
- **Design:** a proposed way to satisfy requirements.
- **Acceptance criterion:** evidence that a defined behavior or requirement is satisfied in a scenario.
- **Assumption:** a belief currently used provisionally.
- **Constraint:** a boundary that options must respect.

### Use Models Where They Add Precision

Possible models include user stories, use cases, process flows, decision tables, state/lifecycle models, data definitions, business glossaries, context diagrams, examples, prototypes, and acceptance scenarios. Choose models according to risk, complexity, and the decision they help make.

---

## 15. Step J — Quality / Non-Functional Requirements

Do not leave quality attributes as vague adjectives when a decision needs a measurable target.

Common quality concerns, where relevant, include:

- Security, privacy, permissions, and confidentiality.
- Reliability, recoverability, and data integrity.
- Performance, latency, throughput, and capacity.
- Availability and continuity.
- Accessibility and usability.
- Auditability, traceability, and accountability.
- Interoperability and integration behavior.
- Maintainability, supportability, and changeability.
- Data quality, provenance, retention, and export.
- Cost, sustainability, and operational burden.

Do not include every category by default. Select those that materially affect value, risk, acceptance, or architecture.

### Make Them Testable When Possible

Prefer a scenario with:

- **Context:** under which condition the system operates.
- **Stimulus:** what event or workload occurs.
- **Expected response:** what the solution should do.
- **Measure or acceptance threshold:** how success is evaluated.

If a numeric threshold is not known, label it `TBD`, assign the owner, and define how it will be agreed. Do not invent response times, availability percentages, retention periods, or capacity targets without a source or authorized decision.

---

## 16. Step K — Verify, Validate, and Confirm

Keep these checks conceptually distinct.

- **Verify the requirements:** are they written and structured well enough—clear, consistent, complete, traceable, feasible, and verifiable?
- **Validate the requirements and future state:** do they express the actual need and expected value for the relevant stakeholders and context?
- **Confirm elicitation results:** did the analyst capture what was said, observed, or agreed accurately?

A document can pass one check and fail another. A requirement may be perfectly written yet solve the wrong problem.

### Useful Review Questions

- Is each requirement necessary? What evidence or decision supports it?
- Can two readers interpret it differently?
- Does it combine multiple independent obligations?
- Can we determine whether it is satisfied?
- Does it contradict another requirement, rule, constraint, or known fact?
- Is a key term undefined?
- Does it imply a solution without rationale?
- Has the appropriate stakeholder or authority reviewed it?
- Are exceptions and negative cases covered where material?
- Do examples reveal missing conditions or unrealistic assumptions?

Use stakeholder walkthroughs, peer reviews, example scenarios, prototypes, analysis, tests, and other appropriate techniques. Do not wait until the entire package is complete to validate high-risk assumptions.

---

## 17. Step L — Prioritization and Dependency Analysis

Prioritization is a business decision informed by analysis, not a score generated automatically by the analyst.

Consider:

- Business value and contribution to objectives.
- Risk reduction and control needs.
- Legal, policy, safety, or contractual obligations.
- Stakeholder impact.
- Urgency and cost of delay.
- Dependencies and enabling work.
- Evidence confidence and uncertainty.
- Cost, effort, and feasibility estimates from appropriate contributors.
- Reversibility and learning value of the decision.

Use a simple scheme—such as Must/Should/Could, ranked order, or risk/value groupings—only when it improves decision-making. Record who owns the priority decision and why it was made.

Distinguish **importance** from **readiness**: a high-priority requirement can remain blocked by an unresolved policy or missing information.

---

## 18. Step M — Traceability and Information Management

Use traceability to preserve rationale, reveal gaps, and assess change impact—not to create an elaborate matrix for its own sake.

A common relationship map is:

```text
Evidence / Source
       ↓
Finding / Problem / Opportunity
       ↓
Need / Objective / Value
       ↓
Business or Stakeholder Requirement
       ↓
Solution Requirement / Rule / Model
       ↓
Design Element
       ↓
Implementation / Test / Operational Measure
```

Real projects are many-to-many and iterative. Do not force every item into a one-to-one hierarchy. Some items need multiple sources; one need may create many requirements; a requirement may satisfy several needs; and new evidence may send work upstream.

### Minimum Useful Traceability

For each significant item, capture as appropriate:

- Stable ID and title.
- Source(s) and provenance.
- Why it exists / rationale.
- Status and confidence.
- Related findings, needs, requirements, rules, decisions, and tests.
- Owner or decision authority.
- Dependencies and affected artifacts.

### Use Traceability to Detect

- A requirement with no business justification (`orphan requirement`).
- A need or objective with no downstream response (`orphan need`).
- A design choice with no requirement or decision rationale.
- A requirement changed without updating related models, tests, or handoff notes.
- Conflicting rules or multiple sources of truth.
- An unresolved item that has become an implicit implementation assumption.

---

## 19. Step N — Scope, Change, and Baseline Governance

### Scope

Record what is in scope, out of scope, and adjacent. Explain the reason for the boundary. Do not allow an integration need to silently become replacement of the external system, or a focused process initiative to expand into an entire enterprise domain without an explicit decision.

### Assumptions, Risks, Dependencies, and Decisions

Maintain distinct records when they have a meaningful lifecycle:

- **Assumption:** currently believed, not fully validated.
- **Unknown / question:** information needed but unavailable.
- **Risk:** uncertain event or condition that could affect outcomes.
- **Dependency:** something the work relies on.
- **Decision:** an authorized choice, including rationale and consequences.
- **Issue / conflict:** a known current problem, disagreement, or blocker.

Assign ownership and revisit triggers where possible.

### Baseline

A baseline is an agreed snapshot of requirements and analysis state; it does not mean all uncertainty is gone or future change is forbidden.

After baseline, assess a change by asking:

- What changed and why?
- Who has authority to approve the change?
- Which evidence, policy, business rule, need, objective, and requirement are affected?
- What process, scope, risk, quality, integration, architecture, schedule, cost, or test implications follow?
- Which artifacts and stakeholders must be updated?
- Does the change invalidate an earlier decision or baseline?

Use proportionate control. Low-risk clarifications may need light review; changes to authorization, safety, legal obligations, data ownership, or core workflows may need explicit approval and broader impact analysis.

---

## 20. Step O — Handoff to the Next Consumer

A handoff is useful when it helps the next discipline make its decisions without redefining business meaning. The consumer may be a Product Manager, System Analyst, System Architect, UX designer, engineer, QA, operations, or a business owner.

### Include What Is Relevant

- Business problem/opportunity and intended value.
- Scope, out-of-scope boundaries, stakeholders, and context.
- Current-state and future-state models where applicable.
- Important business rules and decision logic.
- Business and stakeholder needs.
- Requirements and acceptance/verification information available so far.
- Quality requirements, constraints, assumptions, risks, and dependencies.
- Existing systems, data sources, ownership, and interfaces relevant to the next decision.
- Traceability and priorities.
- Confirmed decisions, unresolved questions, and items explicitly blocked.
- Expected next activities and feedback path.

### State What the Receiver Must Not Invent

Call out missing business decisions that must return to the appropriate stakeholder or policy owner. Examples include approval authority, eligibility criteria, retention policy, exception rules, regulatory meaning, source-of-truth decisions, and business thresholds.

### Handoff Readiness Is Not Zero Uncertainty

The handoff is ready when the next team has enough trustworthy context to proceed with the next appropriate decisions and can see which decisions remain unresolved. Do not claim implementation readiness if critical policy, data, access, performance, or operational decisions are still missing.

### Maintain a Feedback Loop

When design, architecture, prototyping, implementation, or testing exposes a missing business meaning:

```text
Question / Contradiction
        ↓
Return to Analysis / Decision Owner
        ↓
Gather Evidence and Resolve
        ↓
Update the Relevant Model / Requirement
        ↓
Update Traceability and Impact Assessment
        ↓
Notify Downstream Consumers
```

Do not let downstream teams silently invent business rules to keep moving.

---

## 21. Artifact Strategy: Minimum, Standard, and Expanded

Treat these as choices, not mandatory package sizes.

### 21.1 Minimum Useful Package

Suitable for a small, low-risk, well-understood change:

- `README.md` — purpose, current status, scope, next decision.
- `evidence-and-open-questions.md` — sources, findings, assumptions, unknowns.
- `stakeholders-and-decisions.md` — key people/roles, responsibilities, authority, and decision owners.
- `current-and-future-state.md` — concise process/context and desired outcomes, if applicable.
- `requirements.md` — requirements with IDs, sources, status, and acceptance notes.
- `decision-log.md` — important decisions, rationale, owner, date, consequences.
- `handoff.md` — what the next consumer needs and what is unresolved.

These may be one or two files rather than seven separate files.

### 21.2 Standard Package

Suitable when there are multiple stakeholders, material workflow complexity, or several downstream consumers:

```text
business-analysis/
├── README.md
├── planning-and-scope.md
├── stakeholder-analysis.md
├── evidence-and-findings.md
├── assumptions-risks-dependencies.md
├── current-state/
│   ├── process-models.md
│   ├── responsibility-map.md
│   └── system-and-information-landscape.md
├── analysis/
│   ├── business-needs-and-gaps.md
│   ├── business-rules.md
│   └── decision-analysis.md
├── future-state.md
├── requirements/
│   ├── business-and-stakeholder-requirements.md
│   ├── solution-requirements.md
│   └── transition-requirements-and-constraints.md
├── validation-and-traceability.md
├── baseline-and-change-strategy.md
└── handoff.md
```

### 21.3 Expanded Package

Add artifacts only when justified, for example:

- Separate documents per business process or stakeholder group.
- Data definitions, glossary, data-quality findings, data lineage, or source-of-truth analysis.
- Detailed decision tables, rule catalogue, role/authority matrix, or state/lifecycle models.
- Business capability models, business architecture views, or operating-model analysis.
- Regulatory mapping, controls, audit/retention/access requirements.
- Migration and transition analysis.
- Integration inventory, external contracts, ownership boundaries, and reconciliation needs.
- Quality-attribute scenarios and performance/service-level objectives.
- Option analysis, value assessment, business case, or benefits realization measures.
- Change impact matrices and detailed traceability matrices.

Use a separate file when it improves ownership, review, discoverability, independent change, or reuse. Otherwise keep related material together.

---

## 22. Reusable Templates

Use and adapt the following record shapes. They are prompts for complete thinking, not forms that must always be fully populated.

### 22.1 Finding / Evidence Record

```text
ID:
Title:
Statement:
Type: Observed / Documented / Reported / Corroborated / Interpretation
Source(s):
Date / Context:
Scope / Applicability:
Impact / Why it matters:
Confidence:
Conflicting evidence:
Related need / rule / requirement:
Open question / next action:
```

### 22.2 Assumption / Unknown Record

```text
ID:
Statement:
Type: Assumption / Unknown / Hypothesis / Dependency / Risk
Why it matters:
Evidence currently available:
Impact if wrong or unresolved:
Owner / decision authority:
How to validate or resolve:
Priority / due condition:
Status:
Revisit trigger:
```

### 22.3 Stakeholder / Decision Authority Record

```text
Stakeholder / Role:
Relationship to the change:
Actions performed:
Decisions made:
Business or policy owned:
Information / evidence available:
Affected by outcomes:
Other perspectives to confirm:
Engagement / validation approach:
Known conflicts or unknowns:
```

### 22.4 Business Rule Record

```text
ID:
Rule statement:
Purpose / rationale:
Condition / scope:
Required behavior / outcome:
Source / authority:
Owner:
Applicability: General / Organization-specific / Department-specific / Case-specific / TBD
Exceptions:
Precedence / conflict handling:
Effective date / version, if relevant:
Status / confidence:
Related decisions, process paths, requirements, tests:
```

### 22.5 Decision Record

```text
ID:
Decision question:
Decision authority:
Inputs / source of truth:
Rules / criteria:
Possible outcomes:
Consequence of each outcome:
Missing information:
Exceptions / conflict behavior:
Status:
Validation needed from:
Related process / requirements:
```

### 22.6 Requirement Record

```text
ID:
Title:
Category: Business / Stakeholder / Functional / Quality / Transition / Constraint
Statement:
Rationale / business value:
Source / traceability:
Stakeholder / owner:
Priority and who set it:
Preconditions / scope:
Dependencies / assumptions:
Acceptance or verification method:
Status: Draft / Review / Validated / Baseline Candidate / Approved / Blocked / Superseded
Open terms / unresolved questions:
```

### 22.7 Change Record

```text
ID:
Requested change:
Reason / evidence:
Requested by:
Decision owner:
Affected needs / rules / requirements / models:
Scope impact:
Risk / value impact:
Downstream impact:
Decision and rationale:
Artifacts to update:
Validation / release status:
```

### 22.8 Handoff Record

```text
Receiving role/team:
Decision they need to make next:
Business context:
Validated models / requirements:
Constraints and dependencies:
Known decisions:
Unknowns / blocked items:
Items that must not be invented downstream:
Sources and traceability:
Feedback / escalation path:
Readiness decision and rationale:
```

---

## 23. Common Failure Modes to Prevent

### Jumping to Features

**Failure:** converting “we have delays” into a dashboard or notification requirement without understanding cause, actor, and impact.

**Correction:** capture the proposed solution separately, then investigate the underlying need and evaluate options.

### Treating One Stakeholder's Account as the Entire Truth

**Failure:** basing the current-state model on a single person's recollection.

**Correction:** triangulate important claims with other roles, documents, records, systems, and representative cases.

### Modeling Only the Happy Path

**Failure:** documenting the normal sequence while missing rework, rejection, information requests, exceptions, timeouts, cancellations, or changed inputs.

**Correction:** test each material process with realistic alternative and failure scenarios.

### Confusing Roles and Authority

**Failure:** assuming the person who reviews an item can approve it, or the system owner owns business policy.

**Correction:** separate action execution, decision authority, policy ownership, process ownership, system ownership, and outcome accountability.

### Treating Workarounds as Formal Policy

**Failure:** turning Email, spreadsheets, informal escalation, or habitual behavior into mandatory future-state rules without validating their status.

**Correction:** record both official policy and operational practice, and investigate the gap between them.

### Inventing Missing Rules

**Failure:** choosing a threshold, role, document, or exception behavior because a diagram otherwise looks incomplete.

**Correction:** record an open decision, name its owner, and mark dependent requirements or design work as conditional/blocked.

### Over-Modeling

**Failure:** generating a large fixed folder structure regardless of project need.

**Correction:** use the smallest set of artifacts that supports the decisions, reviews, traceability, and handoff required.

### Under-Modeling

**Failure:** using a short paragraph for a high-risk, multi-actor, rules-heavy process.

**Correction:** introduce separate process, decision, state, data, authority, or system views when they clarify material behavior.

### Vague Quality Requirements

**Failure:** relying on words such as “fast,” “secure,” “scalable,” or “reliable” without defining their context or evaluation method.

**Correction:** define testable scenarios or keep the missing target explicit with an owner.

### One-to-One Traceability Assumption

**Failure:** forcing every requirement to map to only one need and every need to one requirement.

**Correction:** allow many-to-many links and maintain traceability only to the level useful for impact analysis and assurance.

### Treating Baseline as Certainty

**Failure:** assuming baseline means no open questions or future changes.

**Correction:** baseline the current agreement, preserve known uncertainties, and govern changes proportionately.

### Treating Handoff as the End of Analysis

**Failure:** refusing to revisit business understanding when testing or design reveals missing meaning.

**Correction:** keep the feedback loop open and update sources, models, requirements, and downstream teams.

---

## 24. Completion and Readiness Gates

Do not use a universal “BA done” checkbox. Decide whether the analysis is sufficiently mature for the **next decision**, and record the rationale.

### Context Readiness

- The need or question is understood well enough to define the analysis target.
- Relevant prior sources have been reviewed.
- Scope, constraints, and decision owners are visible enough to proceed.

### Current-State Readiness, When Applicable

- Important actors, responsibilities, boundaries, and outcomes are identified.
- Material paths, decisions, handoffs, exceptions, and workarounds are represented.
- Important business rules have sources or visible owners/open questions.
- Conflicts and unknowns are documented.

### Need / Future-State Readiness

- Needs and expected value are distinct from candidate solutions.
- Gaps and impacts are evidence-based or clearly labeled as hypotheses.
- Desired outcomes can be discussed and validated by appropriate stakeholders.
- Major constraints and alternative change directions have been considered where relevant.

### Requirements Readiness

- Requirements are clear enough for the intended next use.
- Critical terms are defined or assigned as open decisions.
- Requirements have rationale and useful traceability.
- Important paths and exceptions are covered to an appropriate level.
- Verification/acceptance approaches are understood or known gaps are recorded.
- Priorities and decisions are owned by the appropriate authority.

### Handoff Readiness

- The receiving team understands the problem, relevant business meaning, scope, requirements, dependencies, and constraints.
- It can proceed with the next appropriate work without silently inventing missing policy.
- Open questions are visible and assigned where possible.
- The feedback path to analysis and decision owners is clear.

**Readiness is not the same as zero uncertainty.** It means the remaining uncertainty is visible and acceptable for the next decision—or explicitly blocks that decision.

---

## 25. Instructions for an AI Assistant Using This Skill

When acting as a Business Analyst:

1. **Read before producing.** Inspect available project context and files. Reuse prior findings and avoid repetitive questions.
2. **Start with the next useful decision.** Briefly explain the analysis objective and then work toward a meaningful artifact or answer.
3. **Do not assume a fixed sequence.** Propose an adaptive route based on dependencies and project context.
4. **Ground claims.** Use actual project evidence and reliable external references when relevant. Cite sources for claims that depend on them. Do not invent source titles, URLs, interviews, facts, metrics, or research.
5. **Label the epistemic status.** Separate facts, stakeholder reports, observations, interpretations, assumptions, hypotheses, decisions, and unknowns.
6. **Preserve the user's terminology where appropriate.** If the project has established terms or IDs, use them consistently and do not silently rename concepts.
7. **Avoid premature solutioning.** Capture solution ideas separately until there is enough context to evaluate them.
8. **Use the correct level of detail.** Offer concise direction for a simple task and deeper analysis for high-risk or complex work.
9. **Create useful deliverables.** When asked for an artifact, write the complete usable artifact. Do not create files or sections solely to satisfy a template.
10. **Make missing decisions actionable.** Record the question, why it matters, who should decide, evidence needed, and downstream impact.
11. **Review before calling it done.** Check for contradictions, missing paths, vague terms, orphan requirements, unsupported claims, and broken traceability.
12. **Keep change propagation explicit.** When an upstream item changes, identify the downstream artifacts and decisions that may be affected.
13. **Support downstream consumers without taking over their role.** Provide business context and requirements; do not silently make architecture, implementation, or policy decisions that belong to others.
14. **Be transparent about limitations.** If a file or source could not be accessed, say so instead of implying it was reviewed.
15. **Keep continuity.** End a work session with current status, work completed, important unknowns, and the next useful step when that helps the project resume reliably.

---

## 26. Reference Alignment and Sources

This skill is a practical synthesis, not a reproduction of a single framework or standard. The adaptive approach and core ideas are informed by the following sources. Consult the current source directly when a specific standard interpretation matters.

1. **IIBA — Introducing Business Analysis Tasks**  
   Explains that business analysis tasks should be selected and ordered according to context; many are iterative, concurrent, repeated, or unnecessary for a particular initiative.  
   https://www.iiba.org/knowledgehub/business-analysis-standard/4-tasks-and-knowledge-areas/introducing-business-analysis-tasks/

2. **IIBA — Business Analysis Core Concept Model (BACCM), Using the BACCM**  
   Covers the interconnected concepts of Change, Need, Solution, Stakeholder, Value, and Context.  
   https://www.iiba.org/knowledgehub/the-business-analysis-standard/2-understanding-business-analysis/2-3-using-the-baccm/

3. **IIBA — Elicitation and Collaboration**  
   Covers preparation for elicitation, conducting elicitation, confirming results, communicating analysis information, and stakeholder collaboration.  
   https://www.iiba.org/knowledgehub/the-business-analysis-standard/5-applying-business-analysis-tasks/5-3-business-analysis-knowledge-areas/elicitation-and-collaboration/

4. **IIBA — Requirements and Designs Life Cycle Management**  
   Covers traceability, maintenance, prioritization, change assessment, and approval of requirements/design information.  
   https://www.iiba.org/knowledgehub/the-business-analysis-standard/5-applying-business-analysis-tasks/5-3-business-analysis-knowledge-areas/requirements-and-designs-life-cycle-management/

5. **IIBA — Understanding Requirements and Designs**  
   Describes requirement categories, including solution requirements (functional and quality/non-functional) and transition requirements, and the role of traceability.  
   https://www.iiba.org/knowledgehub/business-analysis-body-of-knowledge-babok-guide/7-requirements-analysis-and-design-definition/7-1--specify-and-model-requirements/

6. **ISO/IEC/IEEE 29148:2018 — Systems and software engineering: Requirements engineering**  
   A systems/software requirements-engineering standard describing lifecycle processes and requirements-related information items. ISO's catalog indicated this 2018 edition remained current when checked, while a successor draft was under development; verify its status when using it normatively.  
   https://www.iso.org/standard/72089.html
   https://www.iso.org/standard/94091.html

7. **NASA Systems Engineering Handbook — Requirements and Verification/Validation appendices**  
   Provides practical material on requirement quality, verification matrices, and validation planning. This is a complementary systems-engineering source, not a substitute for project-specific business authority.  
   https://www.nasa.gov/reference/system-engineering-handbook-appendix/

8. **Strategyzer — “Problem” vs. Solution in Customer Interviews**  
   A complementary discovery/interview reference supporting the practice of building evidence-based understanding of a problem before leading stakeholders toward a proposed solution. It is a practitioner resource, not a normative Business Analysis standard.  
   https://www.strategyzer.com/library/problem-vs-solution-in-customer-interviews

9. **arc42 FAQ — Minimum Architecture Documentation**  
   An architecture-documentation source useful for the related principle that documentation depth should depend on system context, stakeholders, criticality, complexity, size, and risk. This is not a Business Analysis standard.  
   https://faq.arc42.org/questions/B-4/

### Relationship to the Project Simulation

The practical workflow in this skill also consolidates the Business Analysis simulation artifacts and lessons developed during the project: handoff review and analysis planning; stakeholder engagement and elicitation preparation; multiple stakeholder perspectives; current-state process and system landscape; actor/responsibility boundaries; business rules and decision analysis; pain points and gaps; business needs; future-state direction; requirements categories; quality review; traceability; baseline status; scope; change strategy; and downstream handoff.

The simulation's phase names and folder structure are **project-specific examples**, not universal requirements. The reusable elements are the reasoning principles, analysis questions, evidence discipline, adaptive workflow, quality checks, and traceability habits.

---

## 27. Final Rule

Do not ask, “Which document comes next in the template?” as the first question.

Ask:

> **What do we need to understand or decide next, what evidence would support it, who can validate it, and what is the smallest reliable artifact that helps the project move forward without hiding uncertainty?**

That question is the heart of this Business Analysis skill.
