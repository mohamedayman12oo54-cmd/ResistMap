# BE-02 — Architecture Style and Technology Stack
Date: 2026-12-05 | Updated: 2026-12-06 | Status: accepted with conditions | BE-DEC-002 accepted 2026-12-06

## 1. Context and constraints
BE-DEC-001 accepted with conditions: M1 engineering demonstrator and bounded exploratory phenotypic ML. Synthetic labelled fixtures by default; no real data use/disclosure or inference without permission and applicable scientific/runtime approval. No M2, Track B, clinical use or institutional implementation GO. Drivers AD-01–13 and BE-AD-01–04 in BE-01 remain unchanged. SD v2.0 explicitly leaves physical stack open and prefers lightweight modular single application if M1 is selected. Frontend code/consumer contract, backend repository and deployment host are not available for verification. Workload/concurrency/SLA unmeasured. Deadline 2026-12-07 is a constraint, not a tested delivery guarantee.

## 2. Candidate architecture
| Option | Benefits | Costs / decision |
|---|---|---|
| Traditional layered monolith | Fast setup, local transactions | Technical layers alone do not protect domain ownership; viable but not preferred |
| Modular monolith with lightweight layers | Local transactions, clear ownership, one deployable API | Boundary discipline required; preferred |
| Microservices | Independent deployment/scaling | Unjustified network, security, data and operational complexity; defer |

One API application, one relational database; optional local non-network model runner is a failure boundary, not an independent public service. Routes -> application services -> ORM/query functions -> database. Explicit module APIs; no cross-module direct writes, cyclic dependencies or generic repository scaffolding. Cross-module invariants enforced in service transaction and DB where expressible. Internal module and table ownership finalized BE-03/04. No full DDD, event sourcing, CQRS, message broker, Redis or Kubernetes absent measured need.

## 3. Technology evaluation
| Concern | Candidates | Proposed choice / tradeoff |
|---|---|---|
| Language | Python / TypeScript / C# | Python, reuses existing ecosystem; API Python 3.12 provisional, select exact supported patch after preflight. ML environment independent. TS/C# require an additional Python runtime and transport if selected; viable if existing repo mandates them. |
| Framework | FastAPI / Django+DRF / Flask | FastAPI for typed API/OpenAPI and small API-first app. Django+DRF brings valuable integrated auth/admin/migrations but not required by known scope; revisit if existing Django repo or team advantage demonstrated. Flask requires more assembly. |
| Validation/contract | Pydantic v2 / custom validation | Pydantic v2, explicit request/response models; strict opaque IDs; no scientific coercion. REST JSON, provisional /api/v1; FE reconcile before freeze. |
| Database | PostgreSQL / SQLite / document database | PostgreSQL 16 supported patch candidate (or existing supported team version after verification); one DB, relational constraints/transactions. SQLite viable for single-user smoke demo but not interchangeable acceptance target; no automatic fallback. Document database adds complexity to linked observations/reviews. |
| Data access | SQLAlchemy 2.x sync / async / raw SQL | SQLAlchemy 2.x synchronous Session per request/use case with psycopg 3; parameterized aggregate SQL when needed. Avoid async complexity until measured. Blocking work runs outside event loop. |
| Schema evolution | Alembic / manual DDL / create_all | Alembic reviewed migrations, run explicitly, not concurrent on API startup. |
| Runtime | Uvicorn | One API worker initially, no reload on delivery. Bounded request bodies, queries and ML concurrency. |
| Authentication | Server-side session / JWT / external IdP | Proposed opaque revocable session, hashed token at rest, Argon2id password hashing, HttpOnly SameSite cookie, Secure under HTTPS, CSRF defense for writes; local seeded demo accounts, no default shared passwords, no public signup. Exact browser transport pending FE origin verification. If separate origins, explicit CORS allowlist and credentials policy; no wildcard. No scientific authority granted by app role. |
| Data processing | Offline CLI / web uploads / queue | Explicit offline import command with standard csv, staged validation and transactional publication, source hash/version and idempotency; pandas only where necessary; preserve original values, no automatic live imports. |
| Tests | pytest + HTTPX/TestClient | Unit and API tests, migrations and integration against PostgreSQL; fake adapter only for tests, not demo scientific output. |
| Configuration | env settings / secret manager | pydantic-settings/env, example file without secrets, no secrets committed. |
| Logging/health | Python logging + endpoints | Structured sanitized logs, request ID, liveness independent of model, readiness checks DB/schema; separate ML capability state. |
| Deployment | Native / Compose / orchestration | Local-first single host. Compose API+PostgreSQL named persistent volume if supported, otherwise native venv+existing/local PostgreSQL. No public DB port or cloud exposure by default; migrations/import explicit; restart/restore tests. |
| Dependency reproducibility | unpinned / lock | Pin tested exact dependency versions and Python patch at preflight; separate core and optional ML locks, never blindly latest. |

No numerical scoring claimed. Prioritize integrity, scientific fidelity, access boundaries, rapid delivery, reproducibility and reversibility; team familiarity and actual host support are unknown. No production code or installations performed.

## 4. Optional ML integration
Static source: enchanced model/02_Model_Selection.ipynb and other_ast_data.csv. Notebook selects ast__ columns with >=50 nonmissing training rows, refit produces 31 columns; uses missing literal + OneHotEncoder(handle_unknown='ignore'), refits Logistic Regression and Random Forest; bundle keys feature_columns, models, missing_value, fallback_class. Notebook metadata reports Python 3.14.6, not proof of serialization environment or package versions. Artifact SHA-256 8f82e3f98cf7dda8047b4da0838ece5c05733258b51b7843f7d9c33276c817c3 (identity only, not trust or rights). No deserialization performed. Obtain original package versions, trusted origin, permitted usage, independent validation context, actual bundle contract and smoke result before enablement.

Proposed: core API stays runnable without ML dependencies. Adapter defaults disabled. If separately approved, fixed local runner command in isolated compatible Python environment, nonprivileged OS identity/isolated container where supported, no DB credentials, no network by default, read-only approved artifact, bounded payload/output, timeout and concurrency (one inference initially). A subprocess is a crash/dependency boundary, NOT a security sandbox by itself; no untrusted joblib load. JSON over stdin/stdout; no shell, user-supplied paths or arbitrary model uploads. One request/one process initially; measure startup cost and revisit persistent worker only if needed. No DB transaction held during model computation. API validates request and runner response; stores separate attributed prediction only on success; unavailable/insufficient input/timeout is explicit, never fallback class. Accept only exact approved feature vocabulary and supported per-feature categories, reject unknown and target Ceftazidime as input, all missing is not inferable; scientific minimum evidence/eligibility unresolved. Model scores not calibrated confidence. Default model candidate Logistic Regression subject to approval; Random Forest evaluation metadata only unless separately selected. Model crash must not crash API; process cleanup/timeouts tested. Disabled or unavailable is an honest release state, not evidence of inference delivered.

## 5. Architectural verification / preflight gates
- Inspect actual repo, frontend API client/origin/auth conventions, supported host/OS, Python and package manager, Docker/Compose or native PostgreSQL availability. Do not assume team expertise or Docker installed.
- Confirm supported API runtime, install reproducible dependencies on approved environment, boot API, migrate empty PostgreSQL and restart preserving fixtures; verify DB constraints and query behavior. No work here executed.
- Verify model provenance/rights, exact training dependencies, runner isolation and trusted synthetic smoke, fail/timeout and unsupported-input tests; do not enable until approvals. If blocked, keep P0 system independent.
- Verify browser integration/CORS/CSRF, authorization including export denial, raw source fidelity and bounded queries. Numeric workload targets provisional until measured.
- FE wire contracts are provisional until BE-04 and real consumer verification. If repo or host conflicts with proposal, reopen BE-DEC-002 rather than silently switching.

## 6. Decision bundle BE-DEC-002 (accepted with conditions 2026-12-06)
B: Python/FastAPI/Pydantic + synchronous SQLAlchemy 2/psycopg 3 + Alembic/PostgreSQL; one API with domain modules, optional local isolated ML runner; local-first deployment; exact versions and auth transport preflight conditional. Alternatives: A simple layered app (less domain structure), C networked services (extra operational complexity), D Django/DRF modular alternative if concrete integration or team evidence warrants. Product Owner engineering approval does not authorize real data, ML or implementation GO. Product Owner explicitly selected B on 2026-12-06. Proceed to BE-03 domain/DB architecture; retain final contract and runtime validation gates.

## 7. Sources
- BE-01_Scope_and_Drivers.md and BE_Decision_Register.md
- System Design v2.0 consolidated Markdown, especially §§1, 4, 12; documentary conditional status and no physical stack approval.
- Backend Architecture Skill: SKILL.md, 01-core/decision-making-principles.md, 03-templates/technology-evaluation-matrix.md; decision discipline and scenario validation.
- Enhanced model notebook and CSV as above, static inspection only.
- Official reference checks 2026-12-05: https://fastapi.tiangolo.com/features/ ; https://docs.sqlalchemy.org/en/20/orm/session_basics.html ; https://alembic.sqlalchemy.org/en/latest/ ; https://www.postgresql.org/docs/16/ddl-constraints.html ; https://www.sqlite.org/whentouse.html ; https://scikit-learn.org/stable/model_persistence.html ; https://docs.docker.com/reference/compose-file/volumes/ ; https://docs.djangoproject.com/en/5.2/topics/auth/customizing/ . These establish tool capabilities, not project benchmarks or compatibility.
