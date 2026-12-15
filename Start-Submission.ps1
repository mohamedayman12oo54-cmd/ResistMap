$ErrorActionPreference = 'Stop'
$backend = Join-Path $PSScriptRoot 'backend'
$frontend = Join-Path $PSScriptRoot 'frontend'
$python = Join-Path $backend '.venv\Scripts\python.exe'
$env:LOCALAPPDATA = [Environment]::GetFolderPath('LocalApplicationData')
function Test-CoreReady([string]$BaseUrl) {
    try {
        $response = Invoke-RestMethod "$BaseUrl/api/v1/health/ready" -TimeoutSec 5
        return $response.status -eq 'ok' -and $null -eq $response.accounts
    } catch { return $false }
}
if (-not (Test-CoreReady 'http://127.0.0.1:8000')) {
    Push-Location -LiteralPath $backend
    try {
        & $python -B -m app.cli.cluster start
        if ($LASTEXITCODE -ne 0) { throw 'Dedicated PostgreSQL startup or identity verification failed.' }
        & $python -B -m app.cli.cluster verify
        if ($LASTEXITCODE -ne 0) { throw 'Dedicated PostgreSQL verification failed.' }
        Start-Process -FilePath $python -ArgumentList '-B','-m','app.cli.serve','--profile','dev' -WorkingDirectory $backend -WindowStyle Hidden | Out-Null
    } finally { Pop-Location }
    $deadline = (Get-Date).AddSeconds(30)
    while (-not (Test-CoreReady 'http://127.0.0.1:8000')) {
        if ((Get-Date) -gt $deadline) { throw 'FastAPI readiness failed on port 8000.' }
        Start-Sleep -Seconds 1
    }
}
if (Test-CoreReady 'http://127.0.0.1:5173') {
    Write-Output 'Original FastAPI workspace ready at http://127.0.0.1:5173/'
    return
}
Push-Location -LiteralPath $frontend
try {
    & npm.cmd run dev:core -- --port 5173
    if ($LASTEXITCODE -ne 0) { throw 'Startup failed. Review the reported error. No processes were stopped.' }
} finally {
    Pop-Location
}
