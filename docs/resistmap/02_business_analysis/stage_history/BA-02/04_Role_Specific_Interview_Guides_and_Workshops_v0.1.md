# BA-02 — Role-Specific Interview Guides & Conditional Workshops

**Status:** Ready-to-adapt guides; **NO interviews/workshops conducted**. Scripts are proposed examples, not claims a stakeholder said them.

## 0. Interviewer rules

Read actual work before introducing ResistMap; clarify if participant is discussing personal practice, institution policy, scientific interpretation or hypothesis. Never ask for patient information, access credentials or restricted documents. Get permissions/consent first (per `03_*` and `05_*`). Capture evidence tags and contradictions. Ask for counterexamples.

## A. Active AMR researcher / genomic analyst (first priority)

**Learning goal:** validate task existence and current O0 performance without proposing features.

1. What exact research question led you to compare genomic features with AST in your last completed case?
2. Who requested the task, and what decision depended on it?
3. Which source did you open first? Show the *order* of tools and checks if lawful.
4. Which identifiers did you use to confirm genome and AST belonged to the same isolate? What if two runs share one BioSample?
5. Where did you retrieve measurement units, testing method and interpretation standard, if at all?
6. Which steps are already supported by NCBI, Pathogenwatch, other software, scripts or checklists?
7. When did a missing field or disagreement force you to mark a case unresolved rather than assume a cause?
8. What did you write down so another scientist could reproduce it? Who read that record?
9. Describe a case where the existing approach worked perfectly; would another tool have been unwanted overhead?
10. Who can inspect, revise, approve and share your research conclusion, and where is that policy written?
11. What measurable improvement would matter to you **without sacrificing interpretive correctness**?
12. If the proposed new tool did nothing beyond your existing script plus template, would you still use it? Why?

**Output:** Task and O0 evidence, original claimed sources and role boundaries, no confirmed adoption requirement yet.

## B. Qualified AMR microbiologist / biological reviewer (independent essential gate)

**Learning goal:** identify actual scientific authority and unsafe interpretations.

1. What qualifications and institutional responsibilities make you authorized to interpret the proposed organism/drug context?
2. In a research comparison, which specific AST observations, versions and methods are necessary before a genotype–phenotype comparison is meaningful?
3. What does 'susceptible', 'susceptible increased exposure', 'resistant' or a censored MIC mean in the *specific* version/context? Do not adopt a universal conversion here.
4. Which missing metadata require 'cannot compare' instead of estimated phenotype?
5. When could the apparent disagreement be artefactual, biological, methodological, linked to different isolates, or inherently unresolved?
6. Is a resistance gene call by itself sufficient to infer observed susceptibility or treatment action? What exact caveats apply?
7. What would count as a scientifically unsupported but convincing-looking explanation or confidence claim?
8. What research dispositions are defensible and how should their uncertainty be worded?
9. Which judgments could you review as a qualified independent specialist, and which would need a separate lab report/signature owner?
10. What adverse test cases should be mandatory before broader scientific claims?
11. Who has authority to approve a study rubric and where must the approval scope/version be recorded?
12. Can the candidate research workflow be valid without any predictor (M1)? What new burden does M2 create?

**Output:** Scientific clarification + version/context-specific review *questions*. No automated classification policy, threshold, or sign-off unless actual future approved review occurs.

## C. AST laboratory scientist / lab reporting and quality policy owner

1. What are the source records, interpretation methods, testing instrument/protocol, and dated standards in the last permitted example?
2. Who enters data, checks QC, validates and formally signs a laboratory report?
3. Which fields can change after publication; how are corrections traceable?
4. How are repeats, duplicate isolate identifiers or method changes documented?
5. What is different between a *research review* note and an official AST result correction?
6. Which local SOP permits or forbids onward release of source observations?
7. If a genome conflicts with AST, what genuinely happens at this site—not what a generic paper suggests?
8. Who must approve a proposed research integration or report format, if considered later?

**Output:** Site-specific practice/policy only with source documents and authorized confirmation; otherwise `Reported/Unknown`.

## D. Dataset rights holder / institutional data steward / privacy gate

1. Who owns/controls original isolate metadata, genome-derived files, submitted AST and redistributed derived reports, respectively?
2. What precise license/consent/DUA governs the selected case files, and can we inspect a versioned copy?
3. Is use limited to noncommercial research; do restrictions differ for hosted display, local analysis, models, attribution and derived export?
4. What fields or combinations may identify patients, participants or sensitive institutions even when names are absent?
5. Are data allowed to cross institution or country boundaries? Under which approval?
6. Who may grant, revoke, audit, change and delete access; what are approved retention controls?
7. Which ethics/privacy/information-security reviews are required before outreach or a pilot?
8. What safe alternative exists if actual data cannot leave the institution?

**Output:** Use-specific permission mapping **only after authorized evidence**; not presumed in BA-02.

## E. PI / research lead / sponsor / budget owner

1. What research question justifies the case review? Who requested it and whose decision depends on the result?
2. Who is accountable for scientific interpretation, research output, training, and the approved study SOP?
3. How would you distinguish something the team *wants* from a binding policy or external scientific requirement?
4. What current O0 alternative achieves the same outcomes? When would you deliberately *not build*?
5. What budget and procurement processes, if any, could authorize adoption? Are you personally authorized to purchase or sponsor?
6. Who controls rights, ethics, patient protection, software deployment and access in your institution?
7. How would research success and harm be measured before comparison, and who adjudicates it independently?
8. What costs or staff roles would make the option unsustainable? Are any costs measured?
9. What evidence would lead you to reject M1, pivot to an integration, or remain with a notebook?
10. Can you validate the interview summary, and who else must review any policy claim?

**Output:** Study/organizational hypotheses; no buyer or commitment unless concrete authorized documentary confirmation.

## F. AI/Data engineering technical dependency interview — NOT BA policy assignment

1. Which raw data tables/identifiers are required to test same-isolate linking? What source/version records are available?
2. Which source standards, duplicate runs, incompatible labels or missing AST fields affect research interpretation?
3. What evidence would be sufficient to rerun the old 6,980-ID / 66,984-label summary and resolve the 21-run narrative discrepancy?
4. Which scientific choices require microbiologist approval rather than being made for computational convenience?
5. Are relevant legal/contract terms known for inputs and derived outputs? If not, who must check them?
6. What reproducibility/provenance metadata are needed at business level without dictating data schema or database design?
7. Which claims about the M2 model, accuracy or external generalization remain unsupported?
8. Which information do you need from BA-03/04/05 later, without requesting architecture decisions now?

**Output:** Dependency and evidence-needs register; not a model selection, design plan or independent scientific sign-off.

## G. Separate conditional Track B perspective (NOT part of first-slice M1)

1. Which surveillance decision was actually taken after observing a trend?
2. Who determined denominator, eligibility, repeat-isolate policy and reporting/AST comparability?
3. Was the event confirmed, escalated, revised or dismissed? Who was authorized?
4. Which WHONET/GLASS/site workflow was already in use, and how did it handle false signals?
5. Which NRL/NCC/public-health signoffs applied at that site?

**Output:** Future research questions only. No implication of validated early warning.

## H. Conditional cross-role validation workshop (planned, not convened)

**Objective:** reconcile *claims*, not force premature consensus. Participants, agenda and authority depend on a real permitted institution.

1. Display anonymized **summary of one authorized case** only, plus provenance status; avoid patient-linked inputs.
2. Ask operator to reconstruct steps *without product design*. Label reports vs observed evidence.
3. Ask source lab to identify data limitations; qualified reviewer to identify scientific interpretation boundaries.
4. Ask data steward which sharing/recording actions are permitted; policies override convenience.
5. Separate "who performs" from "who approves" and identify specific documents/owners for disagreements.
6. Invite a skeptical O0 user to describe a simpler workflow.
7. Record each unresolved conflict and whether it blocks BA-03 mapping, BA-04 data use, BA-05 rule, or BA-08 requirement.
8. Distribute only authorized minutes to actual participants for correction; preserve differing accounts.

## I. Participant readback template

> This summary records your description of a research task on [date] in your stated capacity of [role]. Please confirm **whether your description was captured accurately** and identify any errors. This does not request endorsement of ResistMap, agreement with the analyst's interpretations, or permission to share confidential data. Statements about institutional policy require separate confirmation from the designated policy owner.

**Not yet sent. No participant confirmation recorded.**
