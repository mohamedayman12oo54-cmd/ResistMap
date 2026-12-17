# Restored dashboard

## Run the local Windows demo

Use Windows x64, CPython 3.13, Node.js 24.15 or later in the Node 24 line, and PostgreSQL 18 binaries. The launcher looks for PostgreSQL under Program Files and also supports the binaries bundled under `runtime/pgsql/bin` in a portable copy. Keep port 5434 free for the demo database.

From the repository root, prepare the Python environments and build the Core frontend once.

```powershell
py.exe -3.13 -m venv backend\.venv
& .\backend\.venv\Scripts\python.exe -I -m pip --isolated install --only-binary=:all: --require-hashes -r backend\requirements.lock
py.exe -3.13 -m venv backend\.venv-ml
& .\backend\.venv-ml\Scripts\python.exe -I -m pip --isolated install -r backend\ml_runner\requirements-ml.txt
Push-Location frontend
npm.cmd ci
npm.cmd run build:core
Pop-Location
.\START.cmd
```

Open [the demo sign-in page](http://127.0.0.1:8000/#/login) and sign in as `demo-researcher`. On the first run the launcher creates a dedicated local database, applies the migrations, and imports the pinned synthetic releases. It prints the location of the generated password file. Later runs reuse the same database and account.

The launcher uses the model file already checked into `ml/results` and verifies its SHA-256 before loading it. If you already have a compatible model environment, pass its executable with `--model-python`. Use `--no-browser` to keep startup in the terminal.

```powershell
.\START.cmd --model-python 'C:\path\to\model-env\Scripts\python.exe'
```

From a second PowerShell window, run `.\CHECK.cmd` to verify sign-in, seeded evidence, model inference, and the historical evaluation report. To try a saved prediction in the browser, create a Research Case and open **AI Research Lab → New Prediction → Load synthetic example → Run Prediction**. The result appears under **Results** and **History** for that case.

Run `.\STOP.cmd` or press Ctrl+C in the start window to stop the demo. The launcher keeps its PostgreSQL cluster under `%LOCALAPPDATA%\ResistMapDemo\ResistMap\postgresql18`. The app and database listen on loopback only.

The restored PostgreSQL dashboard uses the original pink header, navigation rail, illustrations, fixed layout and reduced-motion-aware animations. It reads authorized sources, releases, records, genomes, identifier searches, analytics and research cases through the existing API. Case creation, editing, comments and archiving use session credentials, CSRF and current case versions. The original account workspace remains available through the separate default Vite mode.

The primary AI workspace has Overview, New Prediction, Results, Performance and History pages. New Prediction uses the existing case prediction API and persists actual model outputs to PostgreSQL. A synthetic example button fills the model's 31 AST input fields for an engineering test. The separate three-scenario smoke-test endpoint remains available for compatibility.

The launcher explicitly enables the existing trusted model runtime in its local development process. The default backend settings remain disabled. The isolated worker loads the hash-verified artifact once, with a 60-second startup budget and the existing 15-second inference deadline. The worker is terminated on execution failure or application shutdown. Authentication, CSRF, case permissions, ETags, audit logging and post-execution authorization remain in the case prediction path.

Performance displays the supplied historical evaluation CSVs and an observed-versus-predicted confusion matrix. This is reported exploratory evaluation. Explanation documents and laboratory observations are shown only when available, and no clinical validation or automatic scientific comparability is claimed.

The workspace uses normal page scrolling with a sticky header and navigation rail. Evidence tables show selected flat columns and open full metadata separately. Horizontal table scrolling does not capture vertical page scrolling.

Access-request review remains part of the existing account workspace. PostgreSQL accounts and SQLite accounts use separate sessions and are not interchangeable.
