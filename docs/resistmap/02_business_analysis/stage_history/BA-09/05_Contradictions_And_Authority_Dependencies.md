# Potential conflicts and decision dependencies

> **BA-09 control notice | 5 November 2026.** BA-08 was approved by the Product Owner **as conditional desk-derived draft requirements**. BA-09 was separately authorized **for documentary verification and validation planning**. No stakeholder interviews, medical/lab/domain approvals, technical assessment, data-permission audit, benchmark or acceptance execution occurred here. BA-10 is **NOT STARTED**; implementation is **NOT AUTHORIZED**. Source BA08 snapshots remain unchanged.


These are **analytical tensions**, not proof that the source requirements contradict or that reviewers disagreed.

## CX-01 — Case eligibility vs authorization
**Related:** `BR-04` versus `FR-02;FR-19;TR-02`.  **Triage:** HIGH.
If a case can be described with incomplete rights, clarify the strict distinction between recording a hypothetical case and ingesting/processing/exporting data.
**Requires:** `RIGHTS_OWNER_DECISION`. **Status:** Open.

## CX-02 — Not-comparable vs discordance
**Related:** `BR-03` versus `FR-13;FR-14;QR-04`.  **Triage:** HIGH.
Cannot describe genotype/AST discordance as meaningful if source linkage or comparability is unresolved.
**Requires:** `MICROBIOLOGIST_RUBRIC`. **Status:** Open.

## CX-03 — Original AST vs derived interpretation
**Related:** `SR-03` versus `FR-07;FR-08;FR-09;FR-10`.  **Triage:** HIGH.
Source historical S/I/R/MIC observations must remain independent of any modern interpretation; separate provenance to avoid overwrite.
**Requires:** `LAB_SCIENTIFIC_POLICY`. **Status:** Open.

## CX-04 — Review status vs institution signoff
**Related:** `SR-05` versus `FR-16;FR-17;FR-29;QR-06`.  **Triage:** HIGH.
A reviewed or disputed research note must not imply formal laboratory/institutional signoff.
**Requires:** `INSTITUTION_AUTHORITY`. **Status:** Open.

## CX-05 — Viewing vs sharing / derived rights
**Related:** `BR-07` versus `FR-19;FR-20;QR-05`.  **Triage:** HIGH.
Read permissions must not imply external transfer or report redistribution.
**Requires:** `DATA_RIGHTS_DECISION`. **Status:** Open.

## CX-06 — Source correction vs historical case
**Related:** `BR-08` versus `FR-21;FR-22;QR-10;TR-05`.  **Triage:** MEDIUM.
Changing a reference/version could make old interpretation stale; preserve history and define re-review.
**Requires:** `SOURCE_CORRECTION_POLICY`. **Status:** Open.

## CX-07 — Neutral option decision vs FR category
**Related:** `BR-06` versus `FR-25;FR-26;FR-27;FR-28;TR-06`.  **Triage:** HIGH.
Option-governance entries under FR could be misread as M1 requirements; retain O0/no-build.
**Requires:** `PRODUCT_OWNER_CATEGORY_REVIEW`. **Status:** Open.

## CX-08 — Research-only statement vs audience understanding
**Related:** `BR-01` versus `SR-09;FR-20;QR-09;TR-04`.  **Triage:** HIGH.
A visible disclaimer cannot alone prove clinical-use risk is controlled.
**Requires:** `LEGAL_SCIENCE_READER_STUDY`. **Status:** Open.

## CX-09 — BioSample-run-assembly identity
**Related:** `SR-02` versus `FR-05;FR-06;QR-03`.  **Triage:** HIGH.
Multiple sequencing runs are not independent isolates; any one-to-one relationship requires demonstrated evidence.
**Requires:** `AI_DATA_DOMAIN_AUDIT`. **Status:** Open.

## CX-10 — Efficiency vs scientific quality
**Related:** `BR-06` versus `QR-07;QR-08;FR-27`.  **Triage:** HIGH.
Faster review or lower operating cost must never trump unsupported scientific claims or data-rights breaches.
**Requires:** `OWNER_DOMAIN_VETO_RULE`. **Status:** Open.
