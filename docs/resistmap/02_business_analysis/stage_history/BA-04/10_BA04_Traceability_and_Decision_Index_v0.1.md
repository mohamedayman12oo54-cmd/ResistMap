# BA-04 — Traceability, Decision Ownership, and Change Propagation

## Cross-stage matrix

| Earlier evidence | BA-04 analytical output | Linked quality/open item | Decision owner | Downstream effect IF approved later |
|---|---|---|---|---|
| Proposal pp. 2–5; D00 M1 direction | INFO-04/06/09/10/15/16, model 02 | BA04-I01/I17 | Product Owner + research users + domain | May inform later BA-05 eligibility decisions and BA-08 requirements, not now |
| PD05 saved 6,980 vs labels, 76 count difference | 04 identity audit brief, Q02/Q03/Q14 | BA01-I04, BA04-I04/I05 | AI/Data + source steward | Prevent false M2 sample size and join requirements |
| NCBI AST disclaimer [W01/W02] | INFO-09..11; authority A01/A05 | BA04-I02/I03/I06 | Source lab + microbiologist | Source vs interpretation provenance and approved rules later |
| SRA hierarchy [W03/W15] | INFO-03..08; relationships R01..R04 | BA04-I01 | AI/Data + source curator | Shapes identity investigation, not primary keys |
| EUCAST/CLSI [W05..W07] | Fields F025..F035; 05 semantic boundary | BA04-I03/I08/I12 | Microbiology + source lab | No historical overwrite/policy until separately decided |
| CARD/RGI/hAMRonization [W09..W11/W16] | INFO-14/15, F037..F044 | BA04-I10 | Bioinformatics + scientific expert | Only evidence/provenance quality, not M2 clinical effectiveness |
| BA02 stakeholder rights map | INFO-02/18/19, authority A07/A08 | BA04-I07/I09/I11/I16 | Rights holder/controller/legal/PI | May gate future data transfer/export/retention access |
| BA03 As-Is source-derived | Case bundles and no assumption of real SOP | BA03-I01/I07/I12, BA04-I17 | Participants/PI/owner | Future task study and O0 comparison |
| WHO GLASS [W12] | INFO-22/23, R13, Q13 | BA04-I15 | Epidemiologist + data controller | Track B study only; no warning/clinical assumption |

## New acceptance does NOT supersede earlier approved constraints

- Documentary Discovery baseline is fixed history; M1 provisional, O0 mandatory competitor, M2 blocked. BA-04 doesn't amend original `DISC-DCR-001`.
- BA01/BA02/BA03 open items were copied to `BA04_OPEN_ISSUES.csv`; no data rights, medical policy, participant consent or scientific signoff granted.
- Every candidate field/relationship in BA-04 needs its own evidence/status review before it could become a requirement.

## Candidate change control, if new evidence appears

New source field/result → preserve original evidence/ref/version → identify which INFO/F/Q/ISSUE items change → ask data/source/domain/policy authority within mandate → update only linked analytical artifacts after decision → record Product Owner scope impact → notify downstream consumers **only after their phase has been authorized**.

## Data request traceability example (no real data)

`F029 MIC raw` → `INFO-10 AST measurement` → `W01 NCBI measurement fields / D05 censor risk` → `Q04 censor control` → `BA04-I02 open` → `Qualified lab + microbiologist + AI/Data to review` → **NOT an implemented parser or clinical rule**.

## Data decision accountability

**Product Owner:** authorizes BA gates, intended product research direction and major scope effects. **AI/Data:** validates data links, transformations and scientific computational methodology within its remit. **Microbiologist:** scientific susceptibility interpretation and candidate comparability. **Source lab:** owns original AST reporting/correction where authorized. **Rights holder/controller/legal:** rights and lawful processing/export. **Actual research participants/PI:** validate case information needs and scientific review roles. No one person's approval silently substitutes for another.
