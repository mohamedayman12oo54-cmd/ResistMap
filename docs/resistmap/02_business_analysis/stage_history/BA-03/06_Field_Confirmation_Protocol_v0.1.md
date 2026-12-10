# BA-03 | Field Confirmation & Elicitation-to-As-Is Conversion Protocol

**Record:** RM-BA03-FIELD-006 | **Version:** 0.1 | **Status:** *future* approved-method candidate. **Nothing below was executed in BA-03.**

## 0. Authorization is a prerequisite, not an inferred consequence

Owner approval of BA-03 may accept *documentation*; it does **not** authorize contacting participants, displaying identifiable cases, transferring AST/genome records, capturing media, scraping portals, testing private workflows or beginning BA-04. Separate founder approval for outreach and any relevant site, participant, ethics, rights, privacy and security permissions must be obtained when applicable.

## 1. Aim and study unit

**Question:** What does a real AMR genomics researcher/bioinformatician actually do, with existing tools and SOPs, when asked to review a **permitted paired isolate-level genome + source AST research case**; which decisions, exception paths and handoffs are observed, and which actions are merely reported?

**Study unit:** one genuinely encountered, legally/ethically permitted last-real-task process instance, with attributable operator and authorized source context. This is *not* a trial of M1 and not a medical encounter. Additional counterexample instance: a task resolved effectively with O0. Site and participant count `TBD`; a single case cannot establish universal flow or prevalence.

## 2. Participant and permissions preflight (must be documented before field session)

| Check | Question / evidence required | Failure action |
|---|---|---|
| Owner authorization | Has Product Owner separately approved contact and task scope? | No contact without approval |
| Institution permissions | Has the actual study site approved participation and sharing of any examples? | No internal screenshots/files if not authorized |
| Ethics determination | Does intended activity require ethics review/consent, and who has authority? | Seek determination; do not self-exempt |
| Rights and data controller | What can be viewed, extracted, stored, quoted, redistributed or sent to tools? | Use public/synthetic substitute where permissible; otherwise stop |
| Patient/privacy screening | Could material identify a person or re-identify via small rare-context fields? | Remove or avoid data exposure; specialist review |
| Recording consent | Are interviews/capture permissible; is no-recording alternative offered? | Take minimally identifying notes only where permitted |
| Scientific expertise | Who is qualified to confirm interpretation vs original lab AST? | Don't seek a clinical/official determination from a BA interviewer |
| Data handling | Where will authorized evidence be stored, with access and retention approved? | Don't export/copy samples until approved |
| Source-of-truth | Are original source records available to the appropriate role without rights violation? | Mark unverified, no assumed source correction |

All above currently `NOT VERIFIED FOR ANY INSTITUTION`.

## 3. Neutral walkthrough script (before M1 is mentioned)

1. “Describe the most recent real research task in which you connected a bacterial genome or gene report with source laboratory AST. It's fine if your process doesn't do this or the case cannot be shared.”
2. “What prompted the work? What question did somebody need answered? Who requested it?”
3. “Show or narrate the actual tools and files *in the order used*; please exclude anything you're not authorized to show.”
4. “At the moment of finding the isolate, how did you establish linkage between identifiers, runs, BioSample and AST?”
5. “Which original AST fields, signs, methods, standards and versions did you have? What was missing?”
6. “What genomic source, assembly/read QC, tool and reference version did you use? What did the tool actually say?”
7. “Which candidate interpretations were not defensible? Did you ever stop with `unknown/not comparable`?”
8. “Did anyone else check, change or sign the scientific interpretation? Under what authority?”
9. “How did a correction/clarification happen, if at all? Can you show a non-sensitive recorded example?”
10. “How did you communicate/reproduce the final outcome; what could be shared and with whom?”
11. “Give an example where your current workflow worked well and didn't need a new tool.”
12. “Were there genuine problems, rework or long waits? Show measured context if recorded; do not estimate just to help our study.”
13. “If we have misrepresented any step or handoff, what would you change?”

**Contrary question:** “Does this entire joined-genome-and-AST review task actually occur in your role, or have we invented a task your team does not perform?” Document a negative answer as meaningful evidence.

## 4. What to record and what not to infer

| Category | Record | Never promote into |
|---|---|---|
| OBSERVED | Exactly what operator demonstrated on permitted existing tools with time/context. | Universal policy or another site's routine |
| REPORTED | What participant said happened previously, attributable to role/session and context. | Observed fact without corroboration |
| DOCUMENTED | Specific SOP or official reference, version, authority and applicability. | Owner-approved policy if source lacks authority |
| INTERPRETATION | BA analyst's model or gap hypothesis. | Verified business requirement |
| CONFLICT | Differing claims from two sources, including participant disagreement. | Majority-vote scientific conclusion |
| DECISION | Explicit approval from authorized owner, date and defined scope. | Permission in unrelated domains |
| UNKNOWN | Missing truth, unavailable source or uncertain right. | Assumed value to complete diagram |

Use `09_Real_Case_Walkthrough_Template.md` for the actual permitted session record; leave blank rather than fabricate participation.

## 5. Model confirmation technique

1. Label the scenario and participant role; only gather permitted detail.
2. Write an **ordered, attributed** sequence: trigger → source → action → decision → branch → handoff → end/stop.
3. Send/review the process summary with the participant when permitted; mark `participant confirmed report` rather than globally validated truth.
4. Triangulate source-dependent claims (actual lab method, submitted record, license or SOP) with the original competent owner.
5. Have a qualified reviewer examine interpretation-dependent branches; document whether their mandate is research, laboratory or clinical.
6. Record unresolved disagreement, source limitations, cases not accessible, exceptions and a no-build counterexample.
7. Create a **separate** institution/time-scoped `BA03-SITE-[id]` model with observed/confirmed status; never overwrite this synthetic S-model.
8. Reassess earlier Discovery and BA02 hypotheses and scope before any requirements derivation.

## 6. Optional O0 comparison protocol (separate validation, not BA-03 performance result)

- Preserve an authentic O0: NCBI/Pathogenwatch/gene tools + notebook/SOP where the participant actually uses them; allow legitimate aids.
- Define representative legally permitted paired cases, multiple exception categories, blinded or independent domain review if feasible, and *predeclared* outcome rubric.
- Measure scientific acceptability/truthful uncertainty, provenance completeness, time/effort, rework, workload and cost. No unapproved M1 result claims.
- M1 is **not implemented/tested in BA-03**, so report `not compared` instead of a fabricated win/loss.
- When O0 is adequate, the conclusion may be reuse, improve SOP, integration or no-build; owner must decide product direction using the real evidence.

## 7. Example source/role disagreement reconciliation

**Scenario:** participant describes using 'last year's breakpoint' but a lab official says a newer version was in effect. **Analyst action:** do not choose either and reclassify historical data. Preserve both attributed statements, review actual SOP/version effective dates and source test records with the authorized expert. Model this case as contested until that review occurs. A conflict here can affect BA-04 information needs, BA-05 business rules, BA-08 requirements, and M2 scientific policy.

## 8. Escalation/stop triggers

Immediately stop or narrow fieldwork for: unauthorized sensitive data exposure, inability to show permission, clinical decision requests, ambiguous participant consent, unknown third-party tool-upload rights, evidence of harmful/unvalidated conclusions, or pressure to edit an original laboratory record without authority. Record only safe metadata about the halt. Actual ethics, institutional policy and law require competent review.

## 9. Evidence sufficiency / quality gate

A candidate **site-specific** As-Is can be described as `PARTICIPANT_CONFIRMED` only when: an actual case and permitted source/context exist; operator's report is accurately confirmed; alternatives/exceptions are addressed; decision/policy claims are checked with their owners as needed; and retained evidence is lawfully handled. A **single confirmed site** does not establish all institutions. Reviewer, owner and source access remain potential blockers; it is acceptable to mark the model `UNVALIDATED`.

All sessions, consents, timings, owner confirmations, source AST methods and reviewer signoffs remain unexecuted/unknown as of 5 November 2026.
