# WP-15 Track A release report

## Current Track B disposition

[Consolidated verification](WP-15-Track-B-verification.md) records B0-01 acceptance and [the current thirteen-group summary](track_b/remaining_obligations.md). B1-01 and B1-03 evidence is consolidated. OPS-11 remains partial. Specialist decisions, all six integrated boundary cases and final owner disposition remain outstanding. The [execution summary](track_b/track_b_execution_summary.json) supplements the original register without changing scenario classifications.

## Decision for the coordinator

**READY_FOR_COORDINATOR_REVIEW** for the verification candidate. **NO-GO** for a full Core release. The Core functional implementation is complete. Track A is partial against the original requirements. The permitted local verification produced useful evidence, but no approval follows from this submission. Full WP-15 acceptance remains outstanding.

[WP-15-A1](WP-15-A1-integration-reconciliation.md) verified the reconciled implementation `d713105d0f222a062d8aa818293e8389b12ca9e0` with 446 tests passed. The coordinator accepted D-006 engineering evidence within its original scope. [The coordinator closed A1](WP-15-A1-acceptance.md) after the owner merge. D-012 integration review is accepted. Its final release decision remains outstanding. See the [Track B plan](track_b/track_b_plan.md).

The original tested implementation is `70fd768130f10ce8f0e3277d359dc6742de3499b` on resistmap/wp-15, based on `20516b1e005ee5fc6b949cb2b11826d9dff2d63a`. The later main merge `6a592766aeb824292042c9c3a6be8da9b594f145` adds only seven files under ml. The A1 tree includes these files separately from the Core runtime. No model artifact was used.

## Evidence disposition

| Scope | PASS | PARTIAL | FAIL | NOT_RUN | BLOCKED | Not applicable | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ordinary Core | 39 | 21 | 0 | 0 | 0 | 0 | 60 |
| Mandatory ML boundary | 0 | 0 | 0 | 0 | 6 | 0 | 6 |
| All mandatory | 39 | 21 | 0 | 0 | 6 | 0 | 66 |
| Conditional | 0 | 0 | 0 | 2 | 2 | 3 | 7 |
| All scenarios | 39 | 21 | 0 | 2 | 8 | 3 | 73 |

The 39 passing scenario records and 39 P0 operations are different inventories. PASS means the mapped assertions have supporting technical evidence. Counts exclude no mandatory scenarios. No new failed scenario was observed. Prior F-WP10-001 remains open and affected evidence remains partial. [The ledger](acceptance_status.csv) retains the original procedures, oracles and mappings. [The obligation register](outstanding_obligations.json) contains 13 groups. Twelve remain open, including conditional dependencies and approval decisions.

## Gate review

| Gate | Evidence | Remaining decision |
|---|---|---|
| RG-03 | End-to-end synthetic journey through attributed review, dispute, report, denial and dashboard | NOT_CLEARED. F-WP10-001 and formal S2/M3 review pending |
| RG-04 | 39 implemented P0, 24 domain tables and 190 fields | NOT_CLEARED. Requires predecessor and full applicable operation acceptance, including D-003 to D-005 |
| RG-05 | Producer contracts, real PostgreSQL suite, restore and local reproduction, bounded workload | NOT_CLEARED. 27 mandatory scenarios remain partial or blocked. Specialist evidence and independent review required |

The original [release gates](../resistmap/05_backend_implementation_plan/IP-04_Release_Gate_Register.csv) and [twelve authority decisions](../resistmap/05_backend_implementation_plan/IP-04_Authority_Gates_Unchanged.csv) remain unchanged. No actual researcher study or comparison of O0/I1/M1 workflows, costs, comprehension or domain acceptance was performed. OPS-28 and OPS-29 are NOT_RUN. API-22 and OPS-23 require an actual frontend and are BLOCKED. DB-17, API-19 and OPS-21 are conditional on a separately authorized genuine ML extension.

The profile is API_ONLY_LOCAL_SYNTHETIC. Real-data processing, genuine ML and external disclosure remain disabled. Genomic findings are unavailable and surveillance is out of scope. No scientific interpretation, clinical use, institutional signoff, production release or integrated product is approved. Only the owner may approve a more limited demonstration after reevaluating the gates. No release tag, merge into main or WP-16 work is part of this candidate.

See the [verification index](WP-15-verification.md) for exact commands, timings, limitations and evidence hashes and [the operator handoff](../../backend/README.md#wp-15-track-a-operator-handoff) for reproduction.
