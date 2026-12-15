param([ValidateSet('Accounts','Core')][string]$Mode='Accounts',[switch]$CheckOnly)
$ErrorActionPreference='Stop'
Push-Location $PSScriptRoot
try {
    $major = [int](& node -p "process.versions.node.split('.')[0]")
    if ($major -lt 24) { throw 'Use the tested Node 24 environment.' }
    if (!(Test-Path node_modules/vite/bin/vite.js)) {throw 'Frontend dependencies missing. Run npm.cmd ci with Vite stopped.'}
    function Read-ResistMapHealth([int]$Port) {
        try { return Invoke-RestMethod -Uri "http://127.0.0.1:$Port/api/v1/health/ready" -TimeoutSec 4 }
        catch { return $null }
    }
    if ($Mode -eq 'Core') {
        Push-Location ../backend
        try {
            & ./.venv/Scripts/python.exe -B -m app.cli.cluster verify
            if ($LASTEXITCODE) {throw 'Dedicated PostgreSQL verification failed. No database changes attempted.'}
        } finally {Pop-Location}
        $api = Read-ResistMapHealth 8000
        if ($api.status -ne 'ok' -or $api.accounts) {throw 'FastAPI is not ready. Follow the Core startup guide.'}
    } elseif (!(Test-Path "$env:USERPROFILE\Documents\Codex\ResistMap-Accounts\accounts.sqlite")) {
        throw 'Existing Accounts database required. Check the Windows profile and local execution guide.'
    }
    $health=Read-ResistMapHealth 5173
    if ($health) {
        if ($health.status -ne 'ok' -or (($health.accounts -eq 'sqlite') -ne ($Mode -eq 'Accounts'))) {throw 'Another mode is running on 5173. Stop it from its own console before switching.'}
        Write-Output "$Mode ready at http://127.0.0.1:5173/#/login"
        return
    }
    if ($CheckOnly) {throw 'Frontend not running on 5173.'}
    if ($Mode -eq 'Core') { & npm.cmd run dev:core } else { & npm.cmd run dev }
    if ($LASTEXITCODE) {throw 'Frontend failed to start.'}
} finally {Pop-Location}
