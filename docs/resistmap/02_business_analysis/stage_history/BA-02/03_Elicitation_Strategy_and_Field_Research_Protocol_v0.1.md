# BA-02 — Elicitation Strategy, Consent and Research Protocol

**ID:** `RM-BA02-EL-001` | **Version:** 0.1 | **State:** Prepared only; **NO sessions conducted, no recruitment/consent obtained**.

## 1. Why elicitation rather than immediate requirements?

The Discovery confirms only a desk-derived *problem class and candidate task*. It does not establish whose daily job is unsolved, whether O0 is sufficient, or who is authorized to confirm interpretation, permissions and purchase. The first task is to **understand legitimate work**, not validate a preferred app pitch. This protocol is aligned with [IIBA elicitation tasks](https://www.iiba.org/knowledgehub/the-business-analysis-standard/5-applying-business-analysis-tasks/5-3-business-analysis-knowledge-areas/elicitation-and-collaboration/): prepare, conduct, confirm, communicate, manage collaboration. It does **not** imply IIBA endorsement of ResistMap or an executed study.

## 2. Research questions and falsification conditions

| QID | Non-leading question | Roles to triangulate | Evidence that could disconfirm our assumption | Trace |
|---|---|---|---|---|
| EQ-01 | Is paired-genome–AST evidence review a genuine recurring research task? | Active researcher/bioinformatician; PI | Rarely performed or no meaningful downstream decision | PD-03 JTBD-A1; H01; VAL-01 |
| EQ-02 | What did the last *actual* O0 workflow accomplish and fail? | Researcher; analyst | Existing NCBI/scripts/SOP already sufficient | PD-04; H01/H06 |
| EQ-03 | Which identifiers and raw sources are used, and where do they diverge? | Bioinformatician; lab/source steward | Sources unavailable or no valid same-isolate mapping | PD-05; H04; VAL-03 |
| EQ-04 | Who decides biological meaning; when must result remain unresolved? | Qualified microbiologist; researcher | Proposed comparison scientifically unsound | PD-03; H05; VAL-04 |
| EQ-05 | Who owns edits to original AST, labels or laboratory report? | AST scientist; lab SOP/reporting owner | Researcher cannot modify authoritative record | BA01-I12; DA-03 |
| EQ-06 | Who permits data viewing, processing, transfer, export? | Data steward/controller; rights holder; legal | Research case cannot be shared/hosted | PD-07; H09 |
| EQ-07 | Who starts, reviews and signs a research report? | Researcher; PI; science reviewer | Multiple handoffs/indeterminate owner | BA-03 dependent |
| EQ-08 | Does someone control a real adoption budget? | PI; finance/procurement; operations | No available buyer, costs or sponsor | PD-07; H07/H08 |
| EQ-09 | What is a harmful/overconfident conclusion? | Qualified microbiologist; independent reviewer | M1 falsely reassures or induces inappropriate action | H02/H10; VAL-09 |
| EQ-10 | Do roles and authority change by organization/jurisdiction? | PI; institution policy owner | No transferable universal RACI | BA01-I12 |
| EQ-11 | What would make no-build or integration preferable? | Experienced O0 operator; PI | Reliable current method meets need with lower burden | PD-06 O0; H06 |
| EQ-12 | Are Track B tasks operationally distinct? | Surveillance role, **separate investigation only** | Role/data/denominator too different to reuse P-A | PD-03 W-B; H12 |

No conversion, adoption or clinical performance targets are specified until an authorized research lead and domain reviewer pre-agree the plan.

## 3. Candidate participant inclusion and recruitment strategy (not an executed sample)

**Purposeful, contrasting roles—not invented market representativeness:**
- A primary participant should genuinely work with **paired** isolate genome (or derived calls) and source laboratory AST in research; familiarity with at least one O0 tool is desirable, not proof of product need.
- Seek operators of both relatively mature and fragmented workflows, including someone who believes their existing notebook/SOP is adequate.
- Separate evidence producer (AST/lab) from biological reviewer even when one participant plausibly covers both; check the actual scope of expertise.
- Interview a researcher/PI only for decisions in their mandate. Confirm any data rights separately with steward/controller/rights holder.
- Institutional representatives and procurement/IT quality specialists are conditional on a specific authorized future site; do not hunt contacts or claim partner status.
- Track B interviews are only a *future independently authorized* activity, not mandatory for BA-02 closure.

**Sample size:** `TBD by study purpose and evidence saturation`; no numeric quota is justified by the source material. Recruitment and outreach require explicit Product Owner approval; participants must be free to decline. Any human-subjects/ethics reviews and institution rules must be checked by authorized reviewers before activity.

## 4. Proposed sequence — preparation ≠ execution

| Stage | Planned method | Goal | Required approval/gate | Output if executed later |
|---|---|---|---|---|
| E0 | Desk review, candidate institution eligibility & permissions check | Choose legal and useful fieldwork | Product Owner before outreach; institutional ethics/rights as relevant | Permission record and recruit profile |
| E1 | Neutral 1:1 actual-case walkthrough, no product pitch first | Learn genuine trigger, O0 workflow, exception, decision and value | Participant consent; source data permission | Attributed participant report; observed vs reported tags |
| E2 | Source-data / quality-context review | Understand AST source and accession handoffs | Data steward/source lab; permitted case only | Provenance/authority questions, not reprocessed dataset |
| E3 | Qualified AMR science challenge | Test interpretation and indeterminate states | Competent named reviewer; scoped role and safe cases | Expert commentary with uncertainty, date and signoff status |
| E4 | PI/governance/buyer decision interview | Understand research oversight, adoption, budget/control | Actual role confirmation; organizational permission | Institution-dependent role and decision map |
| E5 | Independent contrasting O0 walkthrough, then M1 concept | Expose non-build sufficiency and possible incremental value | Fair comparison protocol; method owner | Comparative observations, *not* scored M1 benefit without VAL-02 |
| E6 | Participant confirmation & conflict reconciliation | Correct our capture, preserve dissent | Participant may review their summary, policy owner approves policy | Confirmed/revised notes and unresolved conflicts |

No person was approached. No representative sample, session, focus group, consent or compensation was obtained or offered in BA-02.

## 5. Interview structure for a real-case walkthrough

**Opening (neutral, before showing M1):** "Describe the last research case where you compared a bacterial isolate's genomic evidence and laboratory AST. You can omit any information you are not permitted to disclose." If they don't perform it, record that and pivot to their actual work rather than force the hypothetical scenario.

1. Trigger and outcome — who requested the work, why, and what counted as done?
2. Actual O0 sequence — tools, files, notebooks, spreadsheets, websites, SOPs and informal messages *in real order*.
3. Isolate/AST identity — accession, organism, antibiotic, sample provenance, repeat runs and duplicates; what was missing?
4. Context — original AST result/method/units/standard/version where known; what did they refuse to infer?
5. Genomic evidence — source genome, QC, genes/variants, annotation tool/reference/version; don't convert this directly into phenotype.
6. Interpretation — what was compared, who interpreted, what was indeterminate, was there disagreement?
7. Handoffs — who had to answer, approve or correct something; how did they know that authority existed?
8. Consequences — delays, rework, risks, safety concerns, reproducibility; ask for actual examples, not guessed frequencies.
9. Counterexamples — case where O0 was fast and correct; case where an automatic flag would be misleading.
10. Permissions — what could they show/transfer/export, under what policy?
11. Alternative solution — would a better SOP, training, metadata checklist or integration avoid new software?
12. Closure — what evidence would they need to change their mind; who else should confirm facts?

**After As-Is account is captured**, a clearly labeled *M1 concept* may be discussed if expressly included in the separately approved session protocol. Do not claim interest equals willingness-to-pay or approval.

## 6. Participant and data-protection controls

**Before contacting**: record prospective purpose, gate authorization, approved invitation/consent text, ethics determination if applicable, expected data types, institution policy, storage/retention plan and responsible custodian. None of these are currently approved by an institution.

**During**: no real patient name, specimen or patient ID, record number, precise traceable location, unapproved screenshots, raw genomic/AST lab extracts or recordings uploaded into chat, email or third-party tool. Prefer participant's on-device walkthrough without copying, or a duly permitted published/synthetic case. Some metadata combinations remain re-identifiable even without names. Obtain specific agreement for any recording and preserve a no-recording option.

**After**: keep raw quotes/records separately and minimally with access controls; record participant role rather than name in distributable BA package; confirm important quotes and interpretations; restrict onward distribution per permission. Any proposed retention period is `TBD` for a real institution, not a requirement invented by BA.

**Stop conditions**: participant lacks valid authorization to show case; sensitive identifiable information appears without permission; conflicts indicate potential clinical action; dataset license disallows requested use; reviewer is not qualified for requested interpretation; owner approval absent. Log safe aggregate research question; do not persist restricted details.

## 7. Evidence capture template / how to confirm findings

Each session produces *separate* records: **Participant report** (their recollection, verbatim where permitted), **Observation** (actually seen), **Analyst interpretation** (our synthesis), **Counterevidence** (what disagrees), **Policy evidence** (document/owner verified) and **Follow-up** (decision holder and required action). Record source ID/version/date and whether the source can be shared.

Template fields (also in `08_SESSION_CAPTURE_TEMPLATE.md`): session ID; objective; consent/ethics permission reference; role; task eligibility; last real case date/context; permitted evidence; sources/tools in user order; triggers/end state; exception; decision/action owner; rights question; outcome/impact basis; contrary case; status labels; unanswered questions; readback/confirmation status; change to hypotheses O0/M1; safety stop.

**Three distinct check types:**
1. *Participant confirmation* — "You captured what I said accurately"; not endorsement of all facts.
2. *Source triangulation* — document/log/other participant supports or contradicts; not authority if source lacks mandate.
3. *Authorized sign-off* — the actual scientific/data/organizational owner signs scope and conditions; BA cannot substitute.

## 8. Bias, validity and conflict controls

- Avoid founder-led product pitches before discussing actual tasks (solution priming).
- Recruit contrary experiences, not just people pleased by the idea.
- Ask for the **most recent**, a **successful O0** and a **problematic** example, when lawfully possible.
- Separate participant skills and site maturity; do not conflate time savings with faster but less correct review.
- Do not show fabricated model prediction probabilities or confident resistance labels as evidence.
- Record missing source fields and the real choice "not comparable/unresolved".
- When a science expert disagrees with a researcher, preserve both claims and request qualified adjudication; don't vote by headcount.
- Do not generalize beyond enrolled role/site/context. No targeted quantitative confidence or prevalence is claimed.

## 9. BA-03 preparedness after BA-02 approval

**Possible BA-03 input:** Evidence plan and roles are clear enough to map a **desk-derived candidate As-Is** with explicit hypothetical status, even if actual case permissions are not yet available. A **validated current state** needs real permitted task evidence or authoritative SOP plus appropriate confirmation. If permissions/user access remain unavailable, BA-03 must not invent observed durations, handoffs, or policies; those parts remain open.

**Owner-controlled gate:** Acceptance of this protocol is *not* approval to conduct E1–E6, contact institutions, or start BA-03. Separate, explicit authorization required for each material external action and for starting BA-03.

## 10. Protocol trace

`PD03-W-A / JTBD-A1..A3` → `EQ-01..EQ-11` → `E1..E6` → possible BA-03 current-state evidence.  
`PD08-H01/H04/H05/H06/H07/H09/H10` → VAL-01/03/04/06/09 (not executed).  
`BA01-I01..I12` → Authority/Priority/Permission question register.  
`PD06-O0/M1/M2; DISC-DCR-001` → keep O0 and M1 as options, M2 blocked.
