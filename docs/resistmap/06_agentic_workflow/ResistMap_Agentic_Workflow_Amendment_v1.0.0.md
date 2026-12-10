# ResistMap — Agentic Implementation Workflow Amendment v1.0.0

**Recorded:** 2026-12-10 (Africa/Cairo)  
**Decision:** AIW-DEC-001-R1 — Owner-directed single-agent-per-package execution with coordinator review.  
**Status:** Owner-directed workflow changes accepted; repository inspection and implementation authorization remain separate.

## 1. Supersession and scope

This amendment supersedes the second-agent review requirement, alternating assignment mandate, and multi-agent WP-00 analysis steps in the historical `ResistMap_Agentic_Workflow.zip` v0.1.0. The historical archive is retained unchanged. Read the final Backend Architecture and Backend Implementation Plan as the technical baselines; this explicit process amendment supersedes any requirement in those documents for a second coding-agent review. Independent coordinator review remains mandatory; it is not a claim of a second coding agent or an independent runtime test. The 17 packages, 54 tasks, 73 scenarios, 9 release gates, dependencies, security/integrity criteria, and independent real-data/ML gates are not reduced. No execution result or authority gate is granted by this amendment.

## 2. Revised deadline

Owner states delivery has moved to next Tuesday: 2026-12-15, Africa/Cairo. Exact submission time and available engineering capacity are not yet confirmed. The previous 2026-12-07 deadline is historical. Retain the protected final verification window (at least 25% of available engineering time, or more when necessary). No guaranteed completion estimate.

## 3. One package, one coding agent

- The coordinator prepares one English prompt covering the entire authorized WP and all its tasks/subtasks, dependencies, file boundaries, tests, acceptance criteria, Git targets and stop conditions. A package may contain sequential internal subtasks; no separate prompt per subtask is required.
- The owner selects Codex OR Claude Code for that package. No mandatory alternation, no second-agent review. One authorized writer at a time.
- The selected agent implements, tests, self-reviews, corrects its own issues, and reports actual evidence. It stops only on a genuine blocker requiring permission, a material design conflict or a safety/authorization boundary. No automatic installation, migration, network action or push outside the explicit scope.
- The owner shares the final agent response, GitHub PR URL and exact base/candidate SHA. The coordinator reviews accessible actual source/diff, test evidence, contracts, migrations and relevant risks. If access or mandatory evidence is missing, request the smallest missing artifact or mark HOLD; do not pretend review occurred or equate self-reported tests with independently executed tests.
- ACCEPT means eligible for owner-approved merge; REWORK means return one consolidated correction prompt to the same agent only when material findings require it; HOLD means resolve an actual blocker. Cosmetic issues may be documented without rework when they do not violate acceptance criteria. Re-review any material fix at the new candidate SHA. Owner merges, checks integration HEAD and authorizes the next WP. No extra coding agent run is required.

## 4. Existing repository and fork workflow

Owner reports an existing repository containing the AI engineer's work. Do not assume its structure, quality, contents, owner, license, branch or readiness before inspection. Accept the authorized invitation; identify actual permission level and original repository URL. Repository admin is distinct from organization owner; no transfer or organization-wide privileges are required merely for backend development. Fork into the authorized owner workspace only if repository policy and team authorization permit. Keep visibility restrictions, existing AI files and history, and record upstream/default branch/base SHA. Do not expose credentials, restricted data or model artifacts. Preserve non-default branches if they contain relevant work; ask the AI engineer where the current work lives before selecting default-only fork.

Proposed target: fork as the backend integration workspace, its existing default branch as the stable baseline (or an existing approved integration branch), one `resistmap/wp-XX` branch per implementation package. PR base must explicitly point to the intended fork and integration branch, not upstream by accident. Upstream merge, visibility change, destructive actions or repository transfer require separate owner approval. Use non-destructive moves/refactors, preserve AI interfaces and behavior with regression checks; no blind rewrite, model execution or deletion. Record changes in PR evidence. Final names depend on WP-00 inspection.

## 5. WP-00 immediate action (no code changes)

1. Owner accepts invitation, creates authorized fork if allowed, and shares non-secret links to upstream and fork. If forking is unavailable, share the upstream link and restriction; do not create a public or detached copy as a workaround.
2. Coordinator inspects actual GitHub tree/branches/commits/manifests/tests read-only if access exists. If private access is unavailable, obtain connector access or sanitized tree/diff evidence. No GitHub mutations by coordinator without explicit authorization.
3. One WP-00 preflight packet, if needed, covers all T-00.01–03 and PF-01–15: local workspace, host/tool versions, dependency and PostgreSQL feasibility, frontend integration constraints, deadline/capacity, and permissions. Do not install/start services, load Joblib or modify code during read-only WP-00. No redundant second-agent run. Review findings and explicitly clear RG-00 only with evidence and permission for WP-01.

## 6. Current status

- Architecture and Implementation Plan accepted as documented.
- Workflow revised per owner request. Exact repository URL, access, fork, local host, cutoff hour and capacity pending.
- Existing AI work reported by owner, not yet independently inspected.
- WP-00 intake is next; no code, repository mutation, agent execution or runtime validation performed by this amendment.
- Full Core requires 39 P0 operations, 24 core tables and 66 mandatory scenarios plus all release conditions; genuine ML remains separately gated. No unverified runtime claims.
