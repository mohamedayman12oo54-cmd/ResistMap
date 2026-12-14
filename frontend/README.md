<<<<<<< Updated upstream
# Restricted academic demonstration

The approved frontend source and build are still required. The backend currently serves API routes only. Use the [0.5.0 contract](../backend/contracts/BE-06_OpenAPI_Baseline.json) and [working API examples](../backend/README.md). Limit access to the approved local audience and synthetic data.

## Operator startup

Run in PowerShell from the repository root on the prepared Windows demo machine. Use the dedicated PostgreSQL cluster on 127.0.0.1 port 5434. Skip start if already running. Stop on any error.

```powershell
Set-Location backend
$run = '.\.local\wp15\Scripts\python.exe'
& $run -B -m app.cli.cluster start
& $run -B -m app.cli.cluster verify
# First private handoff only. Set a new password of at least 15 characters at the hidden prompts.
& $run -B -m app.cli.accounts --profile dev reset demo-researcher
& $run -B -m app.cli.serve --profile dev
```

The local dev database already contains the three pinned releases and a draft named **Academic demo - synthetic review**. The setup operator is inactive. The researcher's initial password was randomly generated in memory and discarded. Reset revokes prior sessions. Do not commit credentials or send them to a hosted client.

Check `http://127.0.0.1:8000/api/v1/health/live` and `/api/v1/health/ready` for HTTP 200. Use a local API client until the approved consumer can serve its assets and API under one approved origin. A separate browser port is cross-origin. Do not enable CORS, bind to the LAN, tunnel the service or publish this profile. Sign out, stop the server with Ctrl+C and run `& $run -B -m app.cli.cluster stop` when no other ResistMap session is active.

## Consumer sequence

Use relative paths under `/api/v1`, same-origin cookies and JSON bodies. The browser supplies Origin. Keep CSRF in memory and send it as `X-CSRF-Token` on authenticated writes.

1. POST `/auth/login` with username and password. GET `/auth/me` restores the current user and token. GET `/capabilities` controls visibility. Keep prediction, genomic findings and disclosure controls unavailable.
2. GET `/releases?purpose=engineering_demo`. Select the returned ID for `ast-v1`. Pass `purpose=engineering_demo&release_id=<id>` to GET `/analytics/overview` and `/records`. Read `/records/{id}?purpose=engineering_demo`. Respect `has_more`.
3. GET `/cases` to reopen the draft or POST `/cases` with title, question and purpose `engineering_demo`. GET `/cases/{id}` and retain its quoted ETag. For each POST to `/cases/{id}/evidence`, send `{"source_record_id":"<record UUID>"}` and the ETag verbatim as `If-Match`. Replace it with the response ETag after every write.
4. GET `/cases/{id}/comparison` with one repeated `attachment_id` per selection. Use attachment UUIDs from the case evidence list. Show the returned observations without inferring comparability.
5. POST `/cases/{id}/notes` with If-Match and all seven fields. Example body follows.

```json
{"note_type":"comment","body":"Reviewed the fictional records.","claimed_capacity":null,"comparability":null,"uncertainty":null,"supersedes_id":null,"case_evidence_ids":["<attachment UUID>"]}
```

Reload notes and comparison to show attribution. On 409, 412 or a lost write response, refresh the case, ETag and affected lists before deciding whether to resubmit. On 401 clear local session state. POST `/auth/logout` without a body and clear the token after 204.
=======
# React + TypeScript + Vite

This template provides a minimal setup to get React working in Vite with HMR and some Oxlint rules.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Oxc](https://oxc.rs)
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/)

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).

## Expanding the Oxlint configuration

If you are developing a production application, we recommend enabling type-aware lint rules by installing `tsrs` and editing `.oxlintrc.json`:

```json
{
  "$schema": "./node_modules/oxlint/configuration_schema.json",
  "plugins": ["react", "typescript", "oxc"],
  "options": {
    "typeAware": true
  },
  "rules": {
    "react/rules-of-hooks": "error",
    "react/only-export-components": ["warn", { "allowConstantExport": true }]
  }
}
```

See the [Oxlint rules documentation](https://oxc.rs/docs/guide/usage/linter/rules) for the full list of rules and categories.
>>>>>>> Stashed changes
