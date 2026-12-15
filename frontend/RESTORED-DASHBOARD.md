# Restored dashboard

From `E:\Ai2\ResistMap`, run `Start-Project.cmd` in Windows PowerShell. The launcher uses the existing separate model environment and starts the original FastAPI application with an authenticated synthetic test extension on port 8002. The full dashboard runs at http://127.0.0.1:5176/#/dashboard. The AI lab runs at http://127.0.0.1:5176/#/ai-lab.

Run `Start-Project.cmd --ai-only` to start or check only the AI test API and its database dependency. It reuses the existing server when it is ready and does not launch another frontend.

The default model environment is the locally tested interpreter under `%USERPROFILE%\Documents\Codex\2026-12-14\uhd\work\model-smoke-venv`. To use another prepared environment, pass its absolute Python executable path as the first argument to `Start-Project.cmd`. The dependency list is in `backend/ml_runner/requirements-synthetic.txt`.

The restored PostgreSQL dashboard uses the original pink header, navigation rail, illustrations, fixed layout and reduced-motion-aware animations. It reads authorized sources, releases, records, genomes, identifier searches, analytics and research cases through the existing API. Case creation, editing, comments and archiving use session credentials, CSRF and current case versions. The original account workspace remains available through the separate default Vite mode.

The primary AI workspace has Overview, New Prediction, Results, Performance and History pages. New Prediction uses the existing case prediction API and persists actual model outputs to PostgreSQL. A synthetic example button fills the model's 31 AST input fields for an engineering test. The separate three-scenario smoke-test endpoint remains available for compatibility.

The launcher explicitly enables the existing trusted model runtime in its local development process. The default backend settings remain disabled. The isolated worker loads the hash-verified artifact once, with a 60-second startup budget and the existing 15-second inference deadline. The worker is terminated on execution failure or application shutdown. Authentication, CSRF, case permissions, ETags, audit logging and post-execution authorization remain in the case prediction path.

Performance displays the supplied historical evaluation CSVs and an observed-versus-predicted confusion matrix. This is reported exploratory evaluation. Explanation documents and laboratory observations are shown only when available, and no clinical validation or automatic scientific comparability is claimed.

The workspace uses normal page scrolling with a sticky header and navigation rail. Evidence tables show selected flat columns and open full metadata separately. Horizontal table scrolling does not capture vertical page scrolling.

Access-request review remains part of the existing account workspace. PostgreSQL accounts and SQLite accounts use separate sessions and are not interchangeable.
