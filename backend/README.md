# ResistMap backend

The backend runs locally on PostgreSQL 18 and Python 3.13 on Windows x64. Its 39 P0 operations cover health, session access, permitted evidence, research cases, identity diagnostics, reviews, disputes, internal reports, disclosure assessments, descriptive analytics, and restricted audit retrieval. Three conditional ML operations expose the disabled boundary. The 24 domain tables cover access, audit, evidence, research, identity, review, and output. Evidence ingestion runs offline. Real data, genomic findings, genuine ML, external disclosure, and non-loopback operation are disabled.

Run the following commands in PowerShell from `backend/`. Use the trusted installed CPython executable directly if the Python launcher has no registered installation.

## Locked environment

```powershell
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
& $python -I --version
& $python -I -m venv .venv
$run = '.\.venv\Scripts\python.exe'
& $run -I -m pip --isolated install --index-url https://pypi.org/simple --only-binary=:all: --require-hashes -r requirements.lock
& $run -I -m pip --isolated check
```

The lock includes exact runtime, test, migration, and verification versions and one verified official PyPI wheel hash per package for CPython 3.13 on Windows x64. The first tested interpreter was 3.13.2. A maintained 3.13 patch on the same platform should repeat the installation and verification suite before being recorded as compatible. No activation is required. For a verified offline wheelhouse containing the locked artifacts, replace the index argument with `--no-index --find-links <wheelhouse>`. Keep wheel caches under the untracked virtual environment.

## Dedicated PostgreSQL

The cluster uses the trusted PostgreSQL 18 native binaries from Program Files. It owns `%LOCALAPPDATA%\ResistMap\postgresql18\data` and separate `runtime\` and `logs\` subdirectories. The cluster is a user process with no system service and listens only on `127.0.0.1:5434` using SCRAM. The local Windows build was accepted for synthetic development. It is past vendor servicing.

```powershell
# Run init once, against the absent dedicated directory.
& $run -B -m app.cli.cluster init
& $run -B -m app.cli.cluster start
& $run -B -m app.cli.cluster verify
& $run -B -m app.cli.cluster provision
& $run -B -m app.cli.cluster migrate --profile dev
& $run -B -m app.cli.cluster migrate --profile test
```

The guard verifies the registered data path, owner identity, PostgreSQL system identifier, actual server address and port, and the loopback listener's PID and executable before administrative actions. Initialization refuses to overwrite an existing directory. Provisioning can be repeated and preserves database contents. If initialization fails after creating its directory, inspect the failure and retain the directory for review before attempting recovery. The command targets port 5434 explicitly. Resolve any conflict on that port before starting ResistMap.

For a running dedicated cluster initialized with the original WP-01 configuration, apply the R1 logging policy once:

```powershell
& $run -B -m app.cli.cluster harden-logging
& $run -B -m app.cli.cluster verify
```

The command verifies the live cluster and recognized configuration, replaces its configuration atomically, and reloads it. New clusters receive the policy during initialization. PostgreSQL keeps lifecycle and other LOG-level diagnostics with terse messages and parameter logging disabled. Ordinary SQL errors stay out of the server log because PostgreSQL can include input values in the primary error message. The application logs the request ID, status, and safe code for mapped dependency errors. The disposable test suite inspects a bounded server-log interval between synthetic diagnostic markers.

Each of `resistmap_dev` and the disposable `resistmap_test` has distinct migration, runtime, import, and backup credentials. The migration role owns the database and schema objects. Runtime can read access and evidence state, manage session rows within its grants, append audit events, and execute the restricted audit projection. Runtime has no evidence mutation, DDL, role escalation, audit history update, or audit deletion. The offline importer reads evidence, appends publication and projection rows, and updates only import terminal-state columns. Its fixed audit function appends constrained import and correction events. Its operator lookup returns a UUID for an eligible selected account. Backup has restricted read access to the installed tables. PUBLIC database and schema grants are revoked.

Provisioning generates the runtime database credentials and independent 32-byte CSRF keys and stores them in per-profile files under the restricted `runtime\` directory. `.env.example` documents the required fields. Keep credentials files and logs local. Use the guarded migration command instead of running Alembic directly.

## Start, verify, and stop

```powershell
& $run -B -m app.cli.serve --profile dev
```

From a second PowerShell window:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/v1/health/live
Invoke-RestMethod http://127.0.0.1:8000/api/v1/health/ready
```

Both responses are `{"status":"ok"}` with a current development migration. An unavailable database or incompatible schema revision yields a sanitized 503 on readiness. Liveness remains independent. A 400 with `Invalid host` means the request used a Host value outside the local allowlist. Use the loopback URL above. API diagnostics are safe structured logs. PostgreSQL startup diagnostics are in the dedicated restricted log directory.

Stop the foreground API using Ctrl+C in its terminal. Stop PostgreSQL using the guarded command, which checks the live identity before passing the exact ResistMap data directory to native `pg_ctl`.

```powershell
& $run -B -m app.cli.cluster stop
```

## Account operator and browser flow

Run the account CLI from the backend directory while the guarded cluster is running. The following is a synthetic account name example. Provision and reset prompt twice without echo. Passwords are 15–1024 characters. Username handling applies NFKC, trims surrounding whitespace, and case-folds, then accepts 1–100 letters a–z, digits, dots, underscores, or hyphens, starting with a letter or digit. Login and the limiter use the same key. Password whitespace and case are preserved.

```powershell
& $run -B -m app.cli.cluster verify
& $run -B -m app.cli.accounts --profile dev provision local-operator-example --role researcher
# Run the following only when the corresponding operation is intended.
& $run -B -m app.cli.accounts --profile dev reset local-operator-example
& $run -B -m app.cli.accounts --profile dev role local-operator-example --role admin
& $run -B -m app.cli.accounts --profile dev deactivate local-operator-example
```

The CLI uses the selected database's migration identity through the verified cluster connection. Password reset, role change, and deactivation revoke that account's sessions in the same transaction as the audit record. Login releases its initial lookup connection before Argon2id verification. It then acquires transaction advisory locks for the account and any presented prior session owner in ascending signed key order, rechecks account state, rotates the session, and commits the audit record. Logout rechecks session state under the same account lock before revocation. Later source and case operations must also perform their own resource checks and maintain their release/case lock order.

Start the backend with `& $run -B -m app.cli.serve --profile dev`. From a second PowerShell window, use the exact configured Origin and a cookie jar in memory. Run the login example against an active account. Keep the assigned response variables private.

```powershell
$origin = 'http://127.0.0.1:8000'
$base = "$origin/api/v1"
$account = Read-Host 'Provisioned username'
$secret = Read-Host 'Password' -AsSecureString
$credential = [pscredential]::new($account, $secret)
try {
    $body = @{username=$account; password=$credential.GetNetworkCredential().Password} | ConvertTo-Json -Compress
    $signedIn = Invoke-RestMethod "$base/auth/login" -Method Post -Headers @{Origin=$origin} -ContentType 'application/json; charset=utf-8' -Body $body -SessionVariable jar
    $current = Invoke-RestMethod "$base/auth/me" -WebSession $jar
    Invoke-RestMethod "$base/capabilities" -WebSession $jar
    Invoke-RestMethod "$base/models?limit=2&offset=0" -WebSession $jar
    $syntheticCase = [guid]::NewGuid()
    try {
        Invoke-RestMethod "$base/cases/$syntheticCase/predictions" -WebSession $jar
    } catch {
        "Predictions HTTP status: $([int]$_.Exception.Response.StatusCode)"
    }
    $null = Invoke-WebRequest "$base/auth/logout" -Method Post -WebSession $jar -Headers @{Origin=$origin; 'X-CSRF-Token'=$current.csrf_token}
} finally {
    Remove-Variable credential,secret,body,signedIn,current,jar -ErrorAction SilentlyContinue
}
```

The browser integration uses same-origin credentials. It keeps the CSRF token from login or me in memory and sends it as `X-CSRF-Token` on authenticated writes, along with the exact configured Origin. Local HTTP cookies are host-only, HttpOnly, SameSite=Lax, scoped to `/api/v1`, and valid for at most eight hours. HTTPS uses Secure cookies. Cross-origin credentialed CORS stays disabled. The actual frontend handoff remains pending.

Login limits count attempts admitted for password verification, regardless of outcome. Both sliding-window budgets must admit the request: five per normalized username and twenty per actual peer address in 60 seconds. Authenticated requests have a separate 120-per-user window. The single process evicts expired keys and rejects new buckets at 10,000 tracked keys. Restart clears the limiter. The request boundary reserves two of sixteen slots for health probes and bounds simultaneous password checks. Authentication success is committed before a cookie is issued or cleared.

The model registry returns an authenticated empty page. Prediction reads return 503 after path and pagination validation. Inference validates the Origin, current session, CSRF, request DTO, and If-Match before returning 503 for a valid envelope. These paths do not establish case membership or scientific eligibility. Optional storage and genuine ML remain disabled.

## Offline synthetic evidence

For an existing development database at `0001_foundation`, verify the dedicated cluster, take the restricted backup, then apply the forward migration. The backup command uses the development backup identity, stores the custom archive and digest record in the dedicated local `backups` folder, and verifies the archive listing. Use the exact accepted pre-migration base or candidate SHA. For an already migrated database, skip the one-time predecessor backup and use the verify or migration command as appropriate.

```powershell
& $run -B -m app.cli.cluster verify
& $run -B -m app.cli.evidence_backup --candidate 804d395672336ade850b7356861468b37cc25e3f
& $run -B -m app.cli.cluster migrate --profile dev
& $run -B -m app.cli.cluster migrate --profile test
```

An archive listing is a structural check. A recovery rehearsal requires an independently verified, newly provisioned disposable database and auth/session invalidation before serving it. Keep archives outside Git and preserve development data. The evidence revision is forward-only.

Select an existing active technical admin as the local operator. An operator with explicit authority can provision one through the account CLI above. Registration validates the pinned manifest and records release metadata and bounded grants without opening any CSV. The supplied namespace is project-authored and fictional. Set `--profile test` for the disposable workflow. Seeding development requires an explicit operator command.

```powershell
$actor = Read-Host 'Approved local operator username'
& $run -B -m app.cli.fixtures --profile test --actor $actor register crosswalk
& $run -B -m app.cli.import_data --profile test --actor $actor import crosswalk
# Exact replay returns the same receipt and marks it as replayed.
& $run -B -m app.cli.import_data --profile test --actor $actor import crosswalk
```

The other approved fixture keys are `genome` and `ast`. Each snapshot is pinned by file and manifest digest. Its exact UTF-8 CSV uses commas, the declared headers and mappings, and `\N` for null. Empty cells, literal `NA`, whitespace, quoted line breaks, and original identifier text are preserved. A doubled leading backslash escapes a literal leading backslash. The parser rejects BOM, invalid UTF-8, duplicate headers, row-shape mismatches, and values over the manifest bounds. The maximums are 65,536 bytes, 100 records, 16 columns, and 1,024 characters per cell. A logical row digest is SHA-256 over the compact UTF-8 JSON array of `[header, decoded cell]` pairs in manifest order. The file digest covers the original CSV bytes. Duplicate row digests retain separate occurrence IDs and ordinals.

Rights apply to the exact release, `engineering_demo` purpose, `internal_engineering` audience, and one operation. The fixture policy allows internal import, view, and analyze decisions. It does not grant export, inference, or additional retention. Missing, conflicting, expired, denied, or untrusted current decisions close access. A denied import reads zero protected CSV bytes. The operator can append a denial or an explicitly authorized replacement for an approved fixture:

```powershell
& $run -B -m app.cli.fixtures --profile test --actor $actor rights crosswalk import denied
& $run -B -m app.cli.fixtures --profile test --actor $actor rights crosswalk import allowed
```

The importer takes a session advisory lease for one release. Within each protected transaction it locks the selected operator account, then the applicable release rows in ascending UUID order. Rights changes use the same release locks. Publication checks rights again, inserts all occurrences and projections, completes the durable attempt, and writes the success audit before commit. An exact replay checks permission and the pinned bytes, then returns the prior success. A conflicting digest or parser version requires a separately approved new snapshot or derivation. The CLI emits a bounded failure code and request UUID. An authorized operator may inspect status, timestamps, or safe error codes in `import_runs` through the guarded dedicated database after checking the release scope. Repeat the same import to reconcile an abandoned attempt. A live lease returns `IMPORT_ACTIVE` and preserves the running attempt. No elapsed-time heuristic marks an attempt abandoned.

Candidate corrections link verified existing, permitted occurrences of the same kind. Use UUIDs from the appropriate synthetic release. Existing records remain intact, and a serialized graph constraint rejects cycles.

```powershell
$old = Read-Host 'Approved old synthetic record UUID'
$new = Read-Host 'Approved new synthetic record UUID'
& $run -B -m app.cli.import_data --profile test --actor $actor correction --old $old --new $new
```

## Permitted evidence explorer

Use one profile for the account, evidence import, and HTTP server. For an interactive smoke test in the disposable profile, start or verify the existing dedicated cluster and use an active technical admin to prepare the three approved fixtures. Start the API in its own PowerShell window.

```powershell
$run = '.\.venv\Scripts\python.exe'
& $run -B -m app.cli.cluster start
& $run -B -m app.cli.cluster verify
# Provision only if an approved test operator does not already exist.
& $run -B -m app.cli.accounts --profile test provision synthetic-operator --role admin
$actor = Read-Host 'Approved test operator username'
foreach ($fixture in 'genome', 'ast', 'crosswalk') {
    & $run -B -m app.cli.fixtures --profile test --actor $actor register $fixture
    & $run -B -m app.cli.import_data --profile test --actor $actor import $fixture
}
& $run -B -m app.cli.serve --profile test
```

From a second window, sign in as an active researcher or admin using the login and in-memory cookie jar above. Add these calls after login and before logout in that example. The release and record UUIDs come from permitted responses.

```powershell
$purpose = 'engineering_demo'
$sources = Invoke-RestMethod "$base/sources?purpose=$purpose&limit=1&offset=0" -WebSession $jar
$releases = Invoke-RestMethod "$base/releases?purpose=$purpose" -WebSession $jar
$astRelease = ($releases.items | Where-Object snapshot_key -eq 'ast-v1').id
if (!$astRelease) { throw 'The approved AST fixture is unavailable' }
$records = Invoke-RestMethod "$base/records?release_id=$astRelease&purpose=$purpose&record_kind=ast" -WebSession $jar
$record = $records.items[0].id
$detail = Invoke-RestMethod "$base/records/${record}?purpose=$purpose" -WebSession $jar
$label = [uri]::EscapeDataString('synthetic-agent-a')
$observations = Invoke-RestMethod "$base/ast-observations?release_id=$astRelease&purpose=$purpose&antibiotic_raw=$label&phenotype_raw=" -WebSession $jar
```

All five GETs require the cookie and `purpose=engineering_demo`. Pages use `limit` 1–100 (default 50) and `offset` 0–1,000,000 (default 0). Sources and releases sort by UUID, occurrences and AST observations by row ordinal then UUID. A permitted release with no matches returns an empty page. A missing, unpublished, or unpermitted release or record returns the same `404 NOT_FOUND` envelope. `has_more` is based on the next permitted result. The authorized set can change between page requests.

Record kinds are `genome`, `ast`, and `crosswalk`. The wire value `genome` maps to stored `genome_metadata`. Detail returns the original record, exact identifier claims, safe flags, and the applicable typed projection. Crosswalk detail has two null projections. A candidate correction appears only when both original occurrences are visible in the same authorization snapshot and the candidate has the project-authored reason. AST filters are exact and case-sensitive. An omitted filter applies no predicate, and an explicit empty value matches only a blank string. Dates reported by the source stay text. Decimal projections are JSON strings.

The HTTP runtime uses a read-only PostgreSQL repeatable-read transaction. Its first MVCC statement is the release authorization point. The snapshot fixes both evidence and rights for the response, including both sides of a correction. A revocation committed before this point takes effect on the request. A read that acquired its authorized snapshot first can finish from it. All five operations browse originals and require current internal view rights. The analyze grant is reserved for operations that perform analysis. No release row locks, privilege migration, or per-read audit inserts are needed.

## Research migration

Before upgrading an existing development database from `0002_evidence`, verify the dedicated cluster and take the restricted custom-format backup using the development backup identity. Record the SHA, archive inventory, and predecessor revision from the receipt. Keep the backup outside Git. Apply the same forward chain to the separate, provisioned disposable profile for integration tests.

```powershell
$run = '.\.venv\Scripts\python.exe'
& $run -B -m app.cli.cluster start
& $run -B -m app.cli.cluster verify
$candidate = (git rev-parse HEAD).Trim()
& $run -B -m app.cli.evidence_backup --revision 0002_evidence --candidate $candidate
if ($LASTEXITCODE -ne 0) { throw 'Pre-migration backup failed' }
& $run -B -m app.cli.cluster migrate --profile dev
& $run -B -m app.cli.cluster migrate --profile test
```

The backup command requires an exact predecessor revision. For a profile already migrated to `0003_research`, use the verify or migration command as appropriate. The archive inventory confirms it can be read. A restore rehearsal requires a newly provisioned and independently verified disposable database.

## Research cases and attachments

For the local checkpoint, provision a synthetic test account and prepare the pinned fixtures in the disposable profile using the preceding sections. Start `& $run -B -m app.cli.serve --profile test`. Sign in with the secure prompt and in-memory cookie jar from the account example. Run the case calls before that example signs out. Obtain a permitted `$record` UUID from the explorer in the same profile.

```powershell
Invoke-RestMethod "$base/cases?limit=50&offset=0" -WebSession $jar
$writeHeaders = @{Origin=$origin; 'X-CSRF-Token'=$current.csrf_token}
$payload = @{title='Synthetic case'; question='Review the original synthetic evidence'; purpose='engineering_demo'}
$created = Invoke-WebRequest "$base/cases" -Method Post -WebSession $jar -Headers $writeHeaders -ContentType 'application/json' -Body ($payload | ConvertTo-Json -Compress)
$caseId = ($created.Content | ConvertFrom-Json).id
$detail = Invoke-WebRequest "$base/cases/$caseId" -WebSession $jar
$etag = [string]($detail.Headers['ETag'] | Select-Object -First 1)
$attachHeaders = $writeHeaders + @{'If-Match'=$etag}
$reference = @{source_record_id=$record} | ConvertTo-Json -Compress
$attached = Invoke-WebRequest "$base/cases/$caseId/evidence" -Method Post -WebSession $jar -Headers $attachHeaders -ContentType 'application/json' -Body $reference
$newETag = [string]($attached.Headers['ETag'] | Select-Object -First 1)
Invoke-RestMethod "$base/cases/$caseId" -WebSession $jar
Invoke-RestMethod "$base/cases/$caseId/evidence?limit=50&offset=0" -WebSession $jar
```

Case creation returns version 1 and ETag `"1"`. A successful attachment returns the next committed ETag. Use the quoted ETag verbatim. After a lost response or 412, reload the case and permitted attachments and reconcile the stored reference before submitting another mutation. A missing If-Match returns 428, malformed or repeated values return 422, and a stale version returns 412. An active duplicate at the current version or a write to an archived case returns 409. A viewer write returns 403. A foreign case or unavailable evidence returns the same 404 as a missing resource. Revoked rights hide the active reference on reads while retaining its stored history.

Case scope requires ownership or active membership. An owner or contributor can attach to a draft case only when both current view and analyze grants apply. Membership does not itself grant source access. Writes acquire the existing account lock, then the relevant release row, then the case. The service rechecks current session, membership, publication, source rights, and version before committing the reference, version update, and success audit together.

Malformed ingress, invalid fields, rate limits, and version conflicts do not create rejection-audit writes. Applicable authorization denials and database failures use the separate bounded audit budget after rollback. Re-reads use a consistent read-only snapshot without acquiring the write locks.

## Identity migration

Before upgrading development from `0003_research`, use the restricted backup command and verify the archive listing and SHA-256 receipt. The migration adds the two identity tables and retains existing evidence and research data.

```powershell
$run = '.\.venv\Scripts\python.exe'
& $run -B -m app.cli.cluster start
& $run -B -m app.cli.cluster verify
$candidate = (git rev-parse HEAD).Trim()
$backupOutput = & $run -B -m app.cli.evidence_backup --revision 0003_research --candidate $candidate
if ($LASTEXITCODE -ne 0) { throw 'Pre-migration backup failed' }
$receipt = $backupOutput | Select-Object -Last 1 | ConvertFrom-Json
$backupRoot = Join-Path $env:LOCALAPPDATA 'ResistMap\postgresql18\backups'
$archive = Join-Path $backupRoot "$($receipt.archive_folder)\$($receipt.archive_name)"
if ($receipt.archive_listing -ne 'verified' -or
    (Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash -ne $receipt.sha256) {
    throw 'Backup verification failed'
}
& $run -B -m app.cli.cluster migrate --profile dev
& $run -B -m app.cli.cluster migrate --profile test
```

On an already upgraded profile, verify readiness against `0004_identity`. Readable archive inventory and a matching digest are backup checks. A restore rehearsal requires a separately verified new disposable database.

## Genome metadata and identity investigations

Use the disposable profile and the approved offline registrations and imports above. Start `& $run -B -m app.cli.serve --profile test` and sign in with the secure prompt and in-memory cookie jar from the account example. The genome endpoint returns individual published source occurrences with current view rights. Filters compare exact text with case and spaces preserved. An omitted filter applies no restriction. An explicit empty filter matches a blank value. Pages sort by row ordinal and UUID.

```powershell
$purpose = 'engineering_demo'
$releases = Invoke-RestMethod "$base/releases?purpose=$purpose" -WebSession $jar
$genome = ($releases.items | Where-Object snapshot_key -eq 'genome-v1').id
$genomes = Invoke-RestMethod "$base/genomes?release_id=$genome&purpose=$purpose&limit=50&offset=0" -WebSession $jar
$organism = [uri]::EscapeDataString('Synthetic organism A')
Invoke-RestMethod "$base/genomes?release_id=$genome&purpose=$purpose&organism_raw=$organism" -WebSession $jar
$headers = @{Origin=$origin; 'X-CSRF-Token'=$current.csrf_token}
$request = @{anchor_record_id=$genomes.items[0].record.id; scope_snapshot_ids=@($genome)}
$result = Invoke-RestMethod "$base/identity-investigations?purpose=$purpose" -Method Post -WebSession $jar -Headers $headers -ContentType 'application/json' -Body ($request | ConvertTo-Json -Compress)
$id = $result.id
Invoke-RestMethod "$base/identity-investigations/${id}?purpose=$purpose" -WebSession $jar
```

Both view and analyze grants must be current for the anchor and every requested release. The service stores the explicit scope in UUID order. It compares exact raw strings within the same reported namespace against distinct candidate records in that scope. Every pair retains its original claim IDs. Each automated link is suggested and points to its supporting original occurrence.

| Outcome | Meaning |
|---|---|
| `not_checked` | The anchor has no usable reported identifier claim. |
| `no_match_in_scope` | A complete authorized search found zero exact pairs. |
| `candidates_found` | All exact pairs lead to one other source occurrence. |
| `ambiguous` | Exact pairs lead to multiple competing source occurrences. |
| `unavailable` | A recorded technical diagnostic was unavailable. A capped search currently returns an error instead of creating an investigation. |

A cap overflow returns `422 SCOPE_TOO_BROAD` and saves no investigation or links. `404 NOT_FOUND` covers missing or unavailable resources and requests outside the creator's access. A `503 DEPENDENCY_UNAVAILABLE` means the service could not complete the request. Reload known investigations under current rights after recovery before deciding whether to submit a new diagnostic.

Only the creator can retrieve the stored investigation. Current rights must cover the anchor, every inspected release, and all original claim references. Revocation hides the entire historical result. Restored rights can reveal the same saved result. Exact matches and ambiguity describe technical evidence occurrences. Scientific verification remains gated.

## Case lifecycle and demo eligibility

On a development database at `0004_identity`, verify the dedicated cluster and the restricted backup before applying the privilege-only migration. The disposable profile uses the same forward chain. The migration adds column-level runtime UPDATE for title, question, and status. The domain schema retains 18 tables and 150 columns.

```powershell
$run = '.\.venv\Scripts\python.exe'
& $run -B -m app.cli.cluster verify
$candidate = (git rev-parse HEAD).Trim()
$backupOutput = & $run -B -m app.cli.evidence_backup --revision 0004_identity --candidate $candidate
if ($LASTEXITCODE -ne 0) { throw 'Pre-migration backup failed' }
$receipt = $backupOutput | Select-Object -Last 1 | ConvertFrom-Json
$backupRoot = Join-Path $env:LOCALAPPDATA 'ResistMap\postgresql18\backups'
$archive = Join-Path $backupRoot "$($receipt.archive_folder)\$($receipt.archive_name)"
if ($receipt.archive_listing -ne 'verified' -or
    (Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash -ne $receipt.sha256) {
    throw 'Backup verification failed'
}
& $run -B -m app.cli.cluster migrate --profile dev
& $run -B -m app.cli.cluster migrate --profile test
```

After signing in as the case owner via the secure prompt above, read the current case ETag and send it verbatim with the Origin and session-bound CSRF token. A valid patch contains at least one of title (1–200 characters), question (1–4000), or status (`archived`). Omitted fields keep their current values. Explicit null, extra fields, and an empty patch are invalid. A same-value patch increments the version once. Each successful mutation returns its committed ETag.

```powershell
$detail = Invoke-WebRequest "$base/cases/$caseId" -WebSession $jar
$etag = [string]($detail.Headers['ETag'] | Select-Object -First 1)
$headers = @{Origin=$origin; 'X-CSRF-Token'=$current.csrf_token; 'If-Match'=$etag}
$patch = @{title='Updated synthetic research case'} | ConvertTo-Json -Compress
$edited = Invoke-WebRequest "$base/cases/$caseId" -Method Patch -WebSession $jar -Headers $headers -ContentType 'application/json' -Body $patch
Invoke-RestMethod "$base/cases/$caseId/eligibility" -WebSession $jar
# Archive only when the case is ready for terminal read-only storage.
$headers['If-Match'] = [string]($edited.Headers['ETag'] | Select-Object -First 1)
$archived = Invoke-WebRequest "$base/cases/$caseId" -Method Patch -WebSession $jar -Headers $headers -ContentType 'application/json' -Body '{"status":"archived"}'
Invoke-RestMethod "$base/cases/$caseId/eligibility" -WebSession $jar
```

Archival preserves case details and historical references and closes metadata and attachment writes. Lifecycle mutations require current view and analyze grants for every active attached publication. The API returns a generic hidden-resource response when required rights are missing. If attachment changes invalidate the release lock set, the mutation returns `409 STATE_CONFLICT`. After a conflict or lost response, reload the case, its permitted attachments, and its ETag before deciding whether to send another mutation. Missing If-Match returns 428. A stale admissible mutation returns 412.

Eligibility uses one read-only snapshot of current case authorization, case version, publication and rights. Every response includes `scientific_approval: not_established` and ends its reason list with `SCIENTIFIC_APPROVAL_NOT_ESTABLISHED`.

| Condition in decision order | Status | Leading reason |
|---|---|---|
| Archived | `blocked` | `CASE_ARCHIVED` |
| Unsupported purpose | `blocked` | `PURPOSE_NOT_SUPPORTED` |
| Synthetic demo profile unavailable | `blocked` | `DEMO_PROFILE_UNAVAILABLE` |
| Draft without a currently permitted active reference | `unknown` | `INSUFFICIENT_PERMITTED_EVIDENCE` |
| Draft with a currently permitted active reference | `eligible_for_demo` | `DEMO_SCOPE_ONLY` |

The current runtime admits only `engineering_demo` and the synthetic demo profile. Eligibility covers the permitted subset and excludes removed or inaccessible references. It grants no scientific, clinical, export, genomic, surveillance, or ML authority. Future case mutation services must call the shared draft guard under their authorized case lock.

## Comparison and attributed reviews

WP-08 adds the forward-only `0006_reviews` revision. Rehearse and verify on the dedicated disposable profile before applying it to development. With other writers disconnected, use the restricted backup role through the existing backup command and independently verify the archive hash before migration. Set the candidate to the tested implementation commit.

```powershell
& $run -B -m app.cli.cluster verify
if ($LASTEXITCODE -ne 0) { throw 'Dedicated cluster verification failed' }
& $run -B -m app.cli.cluster migrate --profile test
if ($LASTEXITCODE -ne 0) { throw 'Test migration failed' }
$candidate = (git rev-parse HEAD).Trim()
$backupOutput = & $run -B -m app.cli.evidence_backup --revision 0005_case_lifecycle --candidate $candidate
if ($LASTEXITCODE -ne 0) { throw 'Restricted backup failed' }
$receipt = $backupOutput | Select-Object -Last 1 | ConvertFrom-Json
$backupRoot = Join-Path $env:LOCALAPPDATA 'ResistMap\postgresql18\backups'
$archive = Join-Path $backupRoot "$($receipt.archive_folder)\$($receipt.archive_name)"
if ($receipt.archive_listing -ne 'verified' -or
    (Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash -ne $receipt.sha256) {
    throw 'Backup verification failed'
}
& $run -B -m app.cli.cluster migrate --profile dev
if ($LASTEXITCODE -ne 0) { throw 'Development migration failed' }
```

Use the secure login prompt and in-memory session from the account example above. Use a draft synthetic case in the disposable profile. Resolve `$caseId` from your case and `$attachmentIds` from its permitted evidence list. Comparison requires 1–20 unique active case attachment IDs, encoded as repeated `attachment_id` keys. A mixed authorized and inaccessible selection returns a generic 404. AST results follow the selection order and carry original observations. Genome metadata and crosswalk selections have no AST projection. The comparison reports `comparability: not_determined`, `genomic_status: unavailable`, and disabled predictions.

```powershell
$attachments = Invoke-RestMethod "$base/cases/$caseId/evidence" -WebSession $jar
$attachmentIds = @($attachments.items | Select-Object -First 2 -ExpandProperty id)
if ($attachmentIds.Count -lt 1) { throw 'Select a case with permitted active evidence' }
$query = ($attachmentIds | ForEach-Object { 'attachment_id=' + [Uri]::EscapeDataString($_) }) -join '&'
Invoke-RestMethod "$base/cases/$caseId/comparison?$query" -WebSession $jar
Invoke-RestMethod "$base/cases/$caseId/notes?limit=50&offset=0" -WebSession $jar
```

The notes endpoint defaults to 50, accepts 1–100 per page and offsets from 0 to 1,000,000, and returns `has_more` for additional authorized history. Both reads order notes by creation time and UUID. Comparison includes up to 100 authorized historical note versions whose own evidence is nonempty and whose complete dependency chain is within the selection. `notes_truncated` reports excess relevant authorized versions. The notes endpoint also returns authorized case-level notes and retains references to historical attachments while current rights permit them. Both reads withhold a complete note and dependent revisions when current rights to any dependency are lost. Archived cases remain readable under the same scope.

Send all seven fields when creating an original note or revision. Supply explicit nulls for unset nullable fields. The body is 1–8,000 characters. Claimed capacity and uncertainty accept up to 200 and 4,000 characters respectively. Comparability, interpretation, and discordance notes require at least one evidence reference. Comment and non-conclusion notes can use an empty array. The array accepts at most 100 unique active case attachment UUIDs. The server attributes the note to the signed-in owner or contributor. Claimed capacity records a personal assertion. Only the author can revise a currently authorized chain tip of the same type. Historical and competing originals remain available under current rights.

```powershell
$detail = Invoke-WebRequest "$base/cases/$caseId" -WebSession $jar
$etag = [string]($detail.Headers['ETag'] | Select-Object -First 1)
$headers = @{Origin=$origin; 'X-CSRF-Token'=$current.csrf_token; 'If-Match'=$etag}
$draft = @{
    note_type='interpretation'; body='Synthetic observation for review'; claimed_capacity=$null
    comparability=$null; uncertainty=$null; supersedes_id=$null; case_evidence_ids=@($attachmentIds)
}
$original = Invoke-WebRequest "$base/cases/$caseId/notes" -Method Post -WebSession $jar -Headers $headers -ContentType 'application/json' -Body ($draft | ConvertTo-Json -Compress)
$draft.supersedes_id = ($original.Content | ConvertFrom-Json).id
$draft.body = 'Revised synthetic observation for review'
$headers['If-Match'] = [string]($original.Headers['ETag'] | Select-Object -First 1)
$revision = Invoke-WebRequest "$base/cases/$caseId/notes" -Method Post -WebSession $jar -Headers $headers -ContentType 'application/json' -Body ($draft | ConvertTo-Json -Compress)
```

Each successful append returns HTTP 201 and the committed case ETag. Missing, malformed, and stale preconditions produce 428, 422, and 412 respectively. A terminal archive or used revision tip produces 409. If a response is lost, reload the case and the authorized notes pages. Match the intended note by author, original text, evidence and predecessor, using the request ID to correlate a receipt where available. Confirm whether the mutation already committed before making a new request with a freshly retrieved ETag. Rights revocation can make prior notes invisible, so an ambiguous result may require authorized audit reconciliation. Workflow results carry engineering-demo observations and attributed claims. Scientific approval remains unestablished.

## Dispute history

WP-09 adds the forward-only `0007_disputes` revision. Verify the dedicated cluster and migrate the disposable test profile. Before migrating development from `0006_reviews`, take a restricted backup under the accepted backup identity and verify the archive inventory and independent SHA-256. Run these commands from `backend`, setting the candidate to the tested implementation SHA.

```powershell
$run = (Resolve-Path '.\.venv\Scripts\python.exe').Path
& $run -B -m app.cli.cluster verify
if ($LASTEXITCODE -ne 0) { throw 'Dedicated cluster verification failed' }
& $run -B -m app.cli.cluster migrate --profile test
if ($LASTEXITCODE -ne 0) { throw 'Test migration failed' }
$candidate = (git rev-parse HEAD).Trim()
$backupOutput = & $run -B -m app.cli.evidence_backup --revision 0006_reviews --candidate $candidate
if ($LASTEXITCODE -ne 0) { throw 'Restricted backup failed' }
$receipt = $backupOutput | Select-Object -Last 1 | ConvertFrom-Json
$backupRoot = Join-Path $env:LOCALAPPDATA 'ResistMap\postgresql18\backups'
$archive = Join-Path $backupRoot "$($receipt.archive_folder)\$($receipt.archive_name)"
if ($receipt.archive_listing -ne 'verified' -or
    (Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash -ne $receipt.sha256) {
    throw 'Backup verification failed'
}
& $run -B -m app.cli.cluster migrate --profile dev
if ($LASTEXITCODE -ne 0) { throw 'Development migration failed' }
```

Use the approved synthetic fixture registration and import commands above with `--profile test`. Start `& $run -B -m app.cli.serve --profile test`, sign in through the secure prompt and in-memory session, and follow the preceding notes example to create an original and a revision. Their distinct IDs remain eligible while both exact note versions and their full historical dependency chains are currently authorized.

```powershell
$history = Invoke-RestMethod "$base/cases/$caseId/notes?limit=50&offset=0" -WebSession $jar
$originalId = ($original.Content | ConvertFrom-Json).id
$revisionId = ($revision.Content | ConvertFrom-Json).id
$detail = Invoke-WebRequest "$base/cases/$caseId" -WebSession $jar
$etag = [string]($detail.Headers['ETag'] | Select-Object -First 1)
$headers = @{Origin=$origin; 'X-CSRF-Token'=$current.csrf_token; 'If-Match'=$etag}
$draftDispute = @{reason='Synthetic disagreement for review'; note_ids=@($originalId,$revisionId)}
$response = Invoke-WebRequest "$base/cases/$caseId/disputes" -Method Post -WebSession $jar -Headers $headers -ContentType 'application/json' -Body ($draftDispute | ConvertTo-Json -Compress)
$committedETag = [string]($response.Headers['ETag'] | Select-Object -First 1)
Invoke-RestMethod "$base/cases/$caseId/disputes?limit=50&offset=0" -WebSession $jar
```

An owner or active contributor can create a dispute with a reason of 1–4,000 characters and 2–100 unique note-version UUIDs. A successful creation returns 201 and the new committed case ETag. The server derives the opener, records the initial and only supported status `open`, and returns the exact note IDs in ascending UUID order. Later note revisions leave those links intact. A valid dispute records an attributed disagreement and provides no scientific resolution or signoff.

Owners, contributors, and viewers can list current authorized disputes in ascending `opened_at,id` order. The page takes `limit` from 1 to 100 and `offset` from 0 to 1,000,000. `has_more` applies to authorized rows. A hidden note or predecessor dependency withholds the entire dispute before pagination. A later restoration of current rights can make the unchanged history readable again. Archived cases allow authorized reads and reject writes.

If the reply is lost or the server returns 412, reload the case and page the authorized disputes. Match the opener, reason, exact note IDs, and request correlation where available. Determine whether the original write committed before issuing another write with a fresh ETag. A deliberate write using the new version can create another disagreement with the same note IDs. If a rights change makes reconciliation ambiguous, use authorized audit correlation.

The focused checks run with:

```powershell
& $run -B -m pytest -q -s -p no:cacheprovider tests/contract/test_baseline.py tests/integration/test_dispute_schema.py tests/integration/test_disputes.py tests/integration/test_dispute_transactions.py
```

## Internal reports and disclosure assessments

WP-10 adds the forward-only `0008_output` migration. From `backend`, verify the dedicated PostgreSQL target, upgrade the disposable test profile, and rehearse the migration chain through the focused schema tests. Before upgrading development from `0007_disputes`, take a restricted backup and verify the archive inventory and independent SHA-256.

```powershell
$run = (Resolve-Path '.\.venv\Scripts\python.exe').Path
& $run -B -m app.cli.cluster verify
if ($LASTEXITCODE -ne 0) { throw 'Dedicated cluster verification failed' }
& $run -B -m app.cli.cluster migrate --profile test
if ($LASTEXITCODE -ne 0) { throw 'Test migration failed' }
$candidate = (git rev-parse HEAD).Trim() # Set this to the verified implementation SHA if HEAD adds evidence only.
$backup = & $run -B -m app.cli.evidence_backup --revision 0007_disputes --candidate $candidate
if ($LASTEXITCODE -ne 0) { throw 'Restricted backup failed' }
$receipt = $backup | Select-Object -Last 1 | ConvertFrom-Json
$backupRoot = Join-Path $env:LOCALAPPDATA 'ResistMap\postgresql18\backups'
$archive = Join-Path $backupRoot "$($receipt.archive_folder)\$($receipt.archive_name)"
if ($receipt.archive_listing -ne 'verified' -or
    (Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash -ne $receipt.sha256) {
    throw 'Backup verification failed'
}
& $run -B -m app.cli.cluster migrate --profile dev
if ($LASTEXITCODE -ne 0) { throw 'Development migration failed' }
```

Use the approved offline synthetic fixture commands, test profile, and secure session example above. Follow the case, notes, and dispute examples to build an authorized draft case. An active owner or contributor can capture a report with a **bodyless** POST. The server captures the current version and returns the same ETag. An owner can record a disclosure assessment without If-Match. Neither operation changes the case version or timestamp.

```powershell
$detail = Invoke-WebRequest "$base/cases/$caseId" -WebSession $jar
$etag = [string]($detail.Headers['ETag'] | Select-Object -First 1)
$headers = @{Origin=$origin; 'X-CSRF-Token'=$current.csrf_token; 'If-Match'=$etag}
$response = Invoke-WebRequest "$base/cases/$caseId/reports" -Method Post -WebSession $jar -Headers $headers
$draft = $response.Content | ConvertFrom-Json
Invoke-RestMethod "$base/cases/$caseId/reports?limit=50&offset=0" -WebSession $jar
Invoke-RestMethod "$base/cases/$caseId/reports/$($draft.id)" -WebSession $jar
$assessor = @{Origin=$origin; 'X-CSRF-Token'=$current.csrf_token}
$intent = @{purpose='research_distribution'; audience='external'} | ConvertTo-Json -Compress
Invoke-RestMethod "$base/cases/$caseId/reports/$($draft.id)/disclosure-assessments" -Method Post -WebSession $jar -Headers $assessor -ContentType 'application/json' -Body $intent
```

The immutable snapshot includes authorized active attachments, authorized historical notes and disputes, necessary historical attachment references, exact source and release references, and fixed limitations. A permitted candidate correction can contribute both exact source endpoints when one is attached to the case. A report may include creator-only identity links whose endpoints are attached, with the full authorized investigation scope. Another case member must have access to every dependency to receive a report. Reads verify current rights, case and identity scope, and snapshot integrity. A hidden dependency withholds the entire report. Rights restoration can recover the original snapshot.

The digest is SHA-256 over the `1.0.0` manifest serialized as compact UTF-8 JSON with sorted keys, UUID arrays, and limitations. Read-time staleness and disclosure status are outside the hash. A changed case version or a newly applicable authorized correction touching a captured attachment source makes a report stale without rewriting it. Hidden correction counterparts have no effect on the returned stale flag. Local bounds are 128 references and 16 KiB per manifest, 128 candidate manifests per list authorization pass, and 32,768 relationship edges per batched verification query. Overflows fail closed with `422 SCOPE_TOO_BROAD`. Within these bounds, list pagination uses authorized rows ordered by descending creation time and ascending UUID.

An authorized assessment returns HTTP 201 with `status: denied` under the disabled disclosure policy. A revoked or inaccessible report returns generic 404 without an assessment. The operation records current internal view/analyze decision IDs as its private basis. Report `disclosure_status` stays `not_authorized`. The API has no export or delivery operation. Archived cases permit authorized reads and reject new reports and assessments.

After a 412 or a lost report response, reload the case and the authorized report pages. Check the report ID, digest, timestamp, and the request correlation when available before submitting another capture. The same current ETag can create a separate draft. An uncertain assessment conveys no authority to share. Reconcile through authorized operator or audit evidence when available. The canonical API has no assessment-history endpoint.

```powershell
& $run -B -m pytest -q -s -p no:cacheprovider tests/contract/test_baseline.py tests/integration/test_output_schema.py tests/integration/test_reports.py tests/integration/test_disclosure.py tests/integration/test_output_transactions.py tests/integration/test_output_recovery.py tests/integration/test_research_journey.py
```

## Dashboard overview

Use the dedicated PostgreSQL test profile and the existing secure sign-in example. The overview selects one approved synthetic release and requires current view and analyze rights for `engineering_demo`.

```powershell
$run = (Resolve-Path '.\.venv\Scripts\python.exe').Path
& $run -B -m app.cli.cluster verify
$actor = 'synthetic-operator' # Existing authorized operator in the disposable profile
& $run -B -m app.cli.fixtures --profile test --actor $actor register ast
& $run -B -m app.cli.import_data --profile test --actor $actor import ast
& $run -B -m app.cli.serve --profile test
```

In the signed-in client shell, choose the release UUID from the permitted releases list and pass it with the exact purpose:

```powershell
$available = Invoke-RestMethod "$base/releases?purpose=engineering_demo" -WebSession $jar
$available.items | Select-Object id, source_kind, snapshot_key
$releaseId = '<selected-release-uuid>'
Invoke-RestMethod "$base/analytics/overview?release_id=$releaseId&purpose=engineering_demo" -WebSession $jar
```

The response gives `release_id`, `source_kind`, `source_row_count`, `genome_metadata_row_count`, `ast_row_count`, `crosswalk_row_count`, `flagged_source_row_count`, and `limitations`. The three kind counts sum to the source-row count. Every stored source occurrence contributes once, including duplicates. A source occurrence with several quality flags contributes once to the flagged-source-row count, and remains in the denominator. These values describe synthetic engineering data and do not establish biological isolate counts or scientific conclusions.

A permitted empty publication returns 200 with zero counts. A missing or inaccessible release returns a generic 404. Consumers should omit percentages when the denominator is zero.

Stop the manually started test HTTP process before running the suite. The focused overview, workload, contract, and research journey checks run with:

```powershell
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider tests/integration/test_overview.py tests/integration/test_overview_workload.py tests/integration/test_research_journey.py tests/contract/test_baseline.py
```

## WP-12 membership and evidence history

Revision `0009_case_actions` adds two scoped database functions. The runtime still has no direct member insert/update or attachment update grants. No table or column changes. From `backend`, stop any development API process. On an existing WP-11 installation, run the following with the implementation checked out. Use the development backup block only once, while development is at `0008_output`.

```powershell
$run = (Resolve-Path '.\.venv\Scripts\python.exe').Path
& $run -B -m app.cli.cluster migrate --profile test
if ($LASTEXITCODE) { throw 'Test migration failed' }
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider tests/integration/test_membership.py tests/integration/test_detach.py tests/contract/test_baseline.py tests/integration/test_research_journey.py tests/integration/test_evidence_schema.py tests/integration/test_case_evidence.py::test_research_schema_constraints_and_runtime_grants
if ($LASTEXITCODE) { throw 'Focused tests failed' }
$candidate = (git rev-parse HEAD).Trim()
$backup = & $run -B -m app.cli.evidence_backup --revision 0008_output --candidate $candidate
if ($LASTEXITCODE -ne 0) { throw 'Restricted backup failed' }
$receipt = $backup | Select-Object -Last 1 | ConvertFrom-Json
$backupRoot = Join-Path $env:LOCALAPPDATA 'ResistMap\postgresql18\backups'
$archive = Join-Path $backupRoot "$($receipt.archive_folder)\$($receipt.archive_name)"
if ($receipt.archive_listing -ne 'verified' -or
    (Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash -ne $receipt.sha256) {
    throw 'Backup verification failed'
}
$receipt | Select-Object revision,sha256,archive_listing | ConvertTo-Json
& $run -B -m app.cli.cluster migrate --profile dev
if ($LASTEXITCODE -ne 0) { throw 'Development migration failed' }
```

### Manage a draft case

Use the signed-in owner session above. Supply an existing case UUID and a known active technical user UUID. The owner is implicit. The API has no user directory. The following PowerShell examples illustrate the HTTP workflows covered by the integration tests.

```powershell
$caseUrl = "$base/cases/$caseId"
$memberUrl = "$caseUrl/members/$userId"
$detail = Invoke-WebRequest $caseUrl -WebSession $jar
$write = @{Origin=$origin; 'X-CSRF-Token'=$current.csrf_token; 'If-Match'=[string]$detail.Headers['ETag']}
Invoke-RestMethod "$caseUrl/members?limit=50&offset=0" -WebSession $jar
# Add, repeat without change, promote, then demote.
foreach ($level in 'viewer','viewer','contributor','viewer') {
    $result = Invoke-WebRequest $memberUrl -Method Put -WebSession $jar -Headers $write -ContentType 'application/json' -Body (@{access_level=$level} | ConvertTo-Json)
    $write['If-Match'] = [string]$result.Headers['ETag']
}
$result = Invoke-WebRequest $memberUrl -Method Delete -WebSession $jar -Headers $write
$write['If-Match'] = [string]$result.Headers['ETag']
$result = Invoke-WebRequest $memberUrl -Method Put -WebSession $jar -Headers $write -ContentType 'application/json' -Body '{"access_level":"contributor"}'
$write['If-Match'] = [string]$result.Headers['ETag']
```

The list includes revoked rows, ordered by assignment time then user UUID. A role change keeps the current assignment time and actor. Revocation timestamps the row and ends case access. Reactivation starts a new assignment interval on the same row. A current identical PUT or repeated revocation preserves the timestamp, audit history and version. A missing membership on DELETE gives 404. Membership never changes the global role or release rights.

### Detach and reattach

Select an active occurrence from the permitted list. Save its source UUID before removal.

```powershell
$page = Invoke-RestMethod "$caseUrl/evidence" -WebSession $jar
$item = $page.items | Where-Object id -eq $attachmentId
if (!$item) { throw 'Select an active attachment from the current page' }
$result = Invoke-WebRequest "$caseUrl/evidence/$attachmentId" -Method Delete -WebSession $jar -Headers $write
$write['If-Match'] = [string]$result.Headers['ETag']
$result = Invoke-WebRequest "$caseUrl/evidence" -Method Post -WebSession $jar -Headers $write -ContentType 'application/json' -Body (@{source_record_id=$item.source_record_id} | ConvertTo-Json)
$write['If-Match'] = [string]$result.Headers['ETag']
($result.Content | ConvertFrom-Json).id
```

Both DELETE operations return an empty 204 with the case ETag. A detached occurrence leaves active views and cannot be removed twice. Reattachment creates another UUID. Historical notes, disputes and snapshots retain their original references. An earlier report becomes stale as the case version advances, with the original digest unchanged. New reports can include a detached occurrence via a historical note as well as the active replacement. Current rights still govern retrieval.

Archived cases permit authorized reads only. Each actual change advances the version once. Use the quoted ETag unchanged. Missing or stale versions return 428 or 412. After a lost response or conflict, reload case detail and the relevant list, reconcile the stored state, then decide whether a further write is needed. Never automatically replay a mutation.

## WP-13 exact search and descriptive distributions

Use the existing signed-in client session and the UUID of one published synthetic AST release from the releases list. The examples use the same parameters as the HTTP integration tests.

```powershell
$scope = "release_id=$releaseId&purpose=engineering_demo"
$raw = [uri]::EscapeDataString('562.5690')
$claims = Invoke-RestMethod "$base/identifiers?$scope&namespace=fictional-genome&raw_value=$raw&limit=1&offset=0" -WebSession $jar
$claims.items
$claims.has_more
Invoke-RestMethod "$base/analytics/ast-distribution?$scope&group_by=phenotype_raw" -WebSession $jar
Invoke-RestMethod "$base/analytics/ast-distribution?$scope&group_by=method_raw&antibiotic_raw=synthetic-agent-a" -WebSession $jar
Invoke-RestMethod "$base/analytics/quality-distribution?$scope" -WebSession $jar
```

Supply both namespace (up to 100 characters) and raw_value (up to 2000) as exact URL-encoded strings. Preserve spaces, case, Unicode and trailing zeros. Each result is a candidate claim occurrence. Equal values do not establish biological identity. The AST fixture returns ten claims for `562.5690` and two for `562.56900`. Results sort by source row ordinal, source UUID, field name in C collation, claim ordinal and claim UUID. Limit defaults to 50 (1–100), offset to 0 (0–1000000). Advance offset by the page size while has_more is true. An available release without matches returns an empty page.

Search uses the browsing policy. Distributions require current view and analyze rights. An unavailable release returns 404. Each response describes one release. AST accepts phenotype_raw, antibiotic_raw or method_raw. The optional antibiotic_raw filter compares exact text. Omitting it selects all AST occurrences. Supplying `&antibiotic_raw=` selects only empty strings. Counts retain duplicates and sum to the filtered denominator. Raw groups sort in C order with null first and the empty string separate. These synthetic labels do not establish clinical interpretation or prevalence.

Quality uses rule_code. The denominator includes unflagged rows. A row counts once per rule across versions and may contribute to several different rules. Group sums can exceed the denominator. An empty applicable scope returns zero with no groups. Both distributions allow 200 groups. More groups give HTTP 422 SCOPE_TOO_BROAD without partial results.

Run from backend with the dedicated test database available and the synthetic namespace free.

```powershell
$run = '.\.venv\Scripts\python.exe'
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider tests/integration/test_identifier_search.py tests/integration/test_distributions.py tests/contract/test_baseline.py
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider tests/integration/test_distribution_workload.py
```

The workload prints separate one-client and five-client latency, Python CPU, working-set and pool measurements. See [WP-13 verification](../docs/evidence/WP-13-verification.md) for the measured scope and limitations.

## WP-14 restricted audit retrieval

The database revision is `0010_audit_read`. It adds one bounded technical read function and leaves the nine earlier migrations and the existing table grants unchanged. For an existing WP-13 installation at `0009_case_actions`, stop any manual API process. From backend, run the controller and test checks first. Only run the development backup and migration block while development is at the predecessor revision.

```powershell
$run = '.\.venv\Scripts\python.exe'
& $run -B -m app.cli.cluster start
if ($LASTEXITCODE) { throw 'Dedicated cluster unavailable' }
& $run -B -m app.cli.cluster migrate --profile test
if ($LASTEXITCODE) { throw 'Test migration failed' }
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider tests/integration/test_audit.py tests/contract/test_baseline.py tests/integration/test_research_journey.py tests/integration/test_evidence_schema.py tests/integration/test_foundation.py tests/integration/test_orm_metadata.py tests/integration/test_membership.py tests/integration/test_detach.py tests/integration/test_output_recovery.py
if ($LASTEXITCODE) { throw 'Focused tests failed' }
$candidate = (git rev-parse HEAD).Trim()
$backup = & $run -B -m app.cli.evidence_backup --revision 0009_case_actions --candidate $candidate
if ($LASTEXITCODE) { throw 'Restricted backup failed' }
$receipt = $backup | Select-Object -Last 1 | ConvertFrom-Json
$backupRoot = Join-Path $env:LOCALAPPDATA 'ResistMap\postgresql18\backups'
$archive = Join-Path $backupRoot "$($receipt.archive_folder)\$($receipt.archive_name)"
if ($receipt.archive_listing -ne 'verified' -or $receipt.candidate -ne $candidate -or
    $receipt.revision -ne '0009_case_actions' -or
    (Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash -ne $receipt.sha256) {
    throw 'Backup verification failed'
}
$receipt | Select-Object revision,sha256,archive_listing,candidate | ConvertTo-Json
& $run -B -m app.cli.cluster migrate --profile dev
if ($LASTEXITCODE) { throw 'Development migration failed' }
```

Use the existing account CLI and secure sign-in example above with an authorized technical admin. Before logout, use the same in-memory session and API base URL. No body or additional filters are allocated.

```powershell
$page = Invoke-RestMethod "$base/audit-events?limit=50&offset=0" -WebSession $jar
$page.items | Select-Object id,actor_id,action,resource_type,resource_id,outcome,request_id,created_at
if ($page.has_more) {
    $next = $page.offset + $page.limit
    Invoke-RestMethod "$base/audit-events?limit=50&offset=$next" -WebSession $jar
}
```

The response has items, limit, offset and has_more. Limit defaults to 50 (1–100), offset to zero (0–1000000). Events sort by created_at descending then UUID descending. Each request sees a consistent snapshot. New events between page requests may move offsets. Refresh from zero for a current view.

The technical projection includes only registered action and resource-type pairs. It preserves original event times, outcomes (success, denied or failed), nullable actor UUIDs and UUID-form correlation IDs. Other correlation values become null. All resource IDs are null because technical administration alone does not authorize the referenced objects. The function never returns raw metadata. New event categories require explicit projection review. A researcher receives 403 and an unauthenticated request receives 401.

Reads do not create further events. Existing successful writes still commit with their audit event. Failed and denied operations retain the existing separate best-effort recording policy.

[Core coverage](../docs/evidence/p0_coverage.json) records the 39 implemented P0 operations and the three disabled conditional P1 declarations. With the dedicated test database running, verify the committed snapshot using the following command. Omit `--check` only when intentionally regenerating the WP-14 evidence.

```powershell
& $run -B -m tools.p0_coverage --check
```

See [WP-14 verification](../docs/evidence/WP-14-verification.md) for migration evidence and outstanding release obligations. Archive listing and checksum verification do not exercise a restore.

## Verification

```powershell
& $run -B -m pytest -q -s -p no:cacheprovider
& $run -I -B -m openapi_spec_validator contracts/BE-06_OpenAPI_Baseline.json
& $run -I -B -m pip_audit --strict --no-deps --disable-pip -r requirements.lock --progress-spinner off
```

The full suite requires the provisioned disposable test database at `0010_audit_read`. It includes controlled dedicated restarts, evidence replay, the native case, lifecycle, dispute, Output and identity checkpoints, the critical research journey, and the OPS-22 review and dashboard workloads. Run it with the API port free, with no active development session on that cluster, and with the pinned fixture namespace absent from the disposable database. Tests seed and remove their own synthetic fixtures. For a DB-free run use `pytest tests/unit tests/contract` through the same Python executable. Contract tests verify semantic validity, exact canonical Git bytes, and the generated 39-P0 and three-disabled-P1 subset.

With the API port free and no active development session, the lifecycle verifier starts its own API process and briefly stops **only** the guarded ResistMap cluster. Run it separately from the suite.

```powershell
& $run -B -m tools.verify_lifecycle --restart-dedicated
```

The verifier exercises HTTP liveness and readiness through the outage, then verifies a synthetic persistence marker and readiness recovery. It inserts and removes the marker in the disposable test database. Keep the cluster running for subsequent development or use the guarded stop command above.

The foundation tests do not establish full-Core or integrated release readiness. Consumer reconciliation, full authentication, real-data and ML authority gates, and later security, backup/restore, and acceptance obligations retain their assigned scope.

## WP-15 Track A operator handoff

This is an API-only, local synthetic demonstrator. Use the approved Windows x64 CPython 3.13.2 interpreter and the existing dedicated PostgreSQL 18.4 installation at 127.0.0.1 port 5434. The rehearsal assumes an already provisioned controller, restricted runtime directory and test roles. It does not install PostgreSQL or reprovision accounts. Use an exclusive maintenance window. The tests stop and restart this cluster and use the established disposable test profile. Never use an unrelated database or expose the scratch application.

These commands were exercised from backend. The working .venv supplies the approved interpreter and existing wheelhouse. Use a fresh untracked directory on repeat. Do not overwrite a previous environment.

```powershell
$run = '.\.venv\Scripts\python.exe'
if (Test-Path .local/wp15) { throw 'Choose a new directory' }
& $run -I -m venv .local/wp15
$run = '.\.local\wp15\Scripts\python.exe'
& $run -V
& $run -I -m pip --isolated install --no-index --find-links .venv/wheelhouse --only-binary=:all: --require-hashes -r requirements.lock
& $run -I -m pip --isolated check
& $run -B -m app.cli.cluster start
& $run -B -m tools.p0_coverage --check
& $run -B -m tools.release_contract
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider tests/unit/test_probe_wp15.py tests/contract tests/integration/test_capabilities.py tests/integration/test_evidence_schema.py tests/integration/test_research_journey.py
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider tests/integration/recovery_wp15.py
```

Stop on nonzero exit. The contract writer captures generated.json under .local/&lt;commit&gt; and refreshes [contract_diff.json](../docs/evidence/contract_diff.json). Use a clean committed backend. The explicit [recovery test](tests/integration/recovery_wp15.py) is separate from default collection. It creates an isolated template0 source, uses Alembic upgrade head with the existing test profile, registers and imports only approved genome, AST and crosswalk fixtures, and runs [the ordinary journey](tests/integration/test_research_journey.py). FastAPI lifespan starts under TestClient. Ready is checked at GET /api/v1/health/ready. The native lifecycle tests in the complete suite also launch the actual loopback HTTP service and check liveness, readiness, outage and recovery.

The explicit test runs pg_dump with the backup role, lists and verifies the archive, restores through the migration owner into a second empty database, verifies schema and history, and revokes every restored session before runtime access. It checks an old login is unusable, signs in again, reads history, simulates a failed database write and runs the [workload](tests/integration/workload_wp15.py). Scratch databases are dropped after identity checks. Retain the new receipt, listing and dump only in the controller's restricted backups directory. Do not run the historical archive commands against a working profile. Only the rehearsal's in-memory CSRF keys are fresh. Shared server credentials remain unchanged.

For the complete regression set $receipt to the fresh folder just reported. The example below refuses to overwrite an existing XML file. Stop only a cluster you started after the tests complete.

```powershell
$receipt = Read-Host 'New rehearsal folder name'
if ($receipt -notmatch '^wp15-[a-z0-9_]+
& $run -B -m app.cli.cluster stop
```

Read the [verification index](../docs/evidence/WP-15-verification.md), [recovery record](../docs/evidence/recovery.md), [timings](../docs/evidence/performance.json), [scenario ledger](../docs/evidence/acceptance_status.csv) and [remaining obligations](../docs/evidence/outstanding_obligations.json) together. A passing suite does not clear the release gates. F-WP10-001, independent assessment, shared ML boundary verification and formal acceptance remain outstanding. No actual consumer, real data, genuine ML, external disclosure, clinical use or scientific approval is established.
) { throw 'Unexpected folder' }
$xml = "$env:LOCALAPPDATA\ResistMap\postgresql18\backups\$receipt\full.xml"
if (Test-Path $xml) { throw 'Existing result' }
& $run -B -m pytest -q -s --tb=short -p no:cacheprovider --junitxml="$xml"
& $run -B -m app.cli.cluster stop
```

Read the [verification index](../docs/evidence/WP-15-verification.md), [recovery record](../docs/evidence/recovery.md), [timings](../docs/evidence/performance.json), [scenario ledger](../docs/evidence/acceptance_status.csv) and [remaining obligations](../docs/evidence/outstanding_obligations.json) together. A passing suite does not clear the release gates. F-WP10-001, independent assessment, shared ML boundary verification and formal acceptance remain outstanding. No actual consumer, real data, genuine ML, external disclosure, clinical use or scientific approval is established.
