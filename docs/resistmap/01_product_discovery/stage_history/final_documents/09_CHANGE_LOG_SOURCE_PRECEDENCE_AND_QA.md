# Discovery Documentary Release Governance, Source Precedence and QA

## Document release lineage
1. `v1.0-RC1`: Original Discovery documentary baseline (Product Owner conditionally approved), preserved byte-identical as source archive.
2. `v1.1-RC2`: Post-AI/Data file audit candidate (17 amended documents), preserved unchanged as a source release; this candidate did not receive an independent sign-off in the preceding dialogue.
3. `v1.2 FINAL DOCUMENTARY`: Current compiled release; new `final_documents/` governs current wording and handoff. It does not overwrite historical RC1/RC2 evidence.

## Change classifications
- **Observed-in-file:** measured source-row counts, field completeness, collision counts, text crosswalk behavior.
- **Reproduced numeric historical metric:** six structure-only source-frame totals.
- **Not reproduced:** 66,984 derived labels and 67,060 alternate matrix records, plus the unexplained 76 difference.
- **Interpretation/hypothesis:** likely lossy conversion of Genome ID; cause not technically proven.
- **Decision restricted:** hold on data joins and no automatic label/model decisions, not an independently approved institutional data policy.

## Data rights and sensitivity
The raw CSVs are not embedded in this handoff package; their source bytes remain in the original uploaded ZIP. Documenting statistics does not grant rights to redistribute host/clinical information or repurpose source records.

## Audit nature and limits
- CRC/source-archive checks and SHA256/release QA verify digital integrity only.
- Workbook and CSV counts are supported by generated data-audit evidence; no claim of new live lab, stakeholder or field validation.
- Proposed delta issue and requirement files remain independent; no retroactive approvals or unacknowledged transformation of stage records.
- **Formal Final BA Cross-Stage Audit has not been executed** in this release; documentary package QA is not the same gate.

## Support files
- `source_archives/AI_Data_Evidence_Audit_v0.1.zip` contains audit scripts, generated counts, exception review queues and source file hashes.
- `preserved_rc2/` has the 17 amended PD documents and original registers; `source_archives/` has original RC1 and RC2 ZIPs.
- `SHA256_MANIFEST.csv` proves every package file except this manifest/QA metadata.

