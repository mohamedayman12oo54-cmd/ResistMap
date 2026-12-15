param(
    [Parameter(Mandatory=$true)][string]$ModelPython,
    [switch]$ServerOnly
)
$ErrorActionPreference = 'Stop'
if (-not [IO.Path]::IsPathRooted($ModelPython) -or [IO.Path]::GetFullPath($ModelPython) -ne $ModelPython -or -not (Test-Path -LiteralPath $ModelPython -PathType Leaf)) {
    throw 'Provide the absolute Python executable path for the tested ML environment.'
}
$backend = Join-Path $PSScriptRoot 'backend'
$frontend = Join-Path $PSScriptRoot 'frontend'
$python = Join-Path $backend '.venv\Scripts\python.exe'
$env:LOCALAPPDATA = [Environment]::GetFolderPath('LocalApplicationData')
function Test-SyntheticApiReady {
    try { return (Invoke-RestMethod 'http://127.0.0.1:8002/api/v1/health/ready' -TimeoutSec 3).status -eq 'ok' }
    catch { return $false }
}
if (-not (Test-SyntheticApiReady)) {
    Push-Location -LiteralPath $backend
    try {
        & $python -B -m app.cli.cluster start
        if ($LASTEXITCODE -ne 0) { throw 'PostgreSQL startup or identity verification failed.' }
        Start-Process -FilePath $python -WorkingDirectory $backend -WindowStyle Hidden -ArgumentList @('-B','-m','app.cli.synthetic_workspace','--enable-ml','--model-python',('"'+$ModelPython+'"')) | Out-Null
    } finally { Pop-Location }
    $deadline = (Get-Date).AddSeconds(30)
    while (-not (Test-SyntheticApiReady)) {
        if ((Get-Date) -gt $deadline) { throw 'Synthetic API readiness failed on port 8002.' }
        Start-Sleep -Seconds 1
    }
}
if ($ServerOnly) {
    Write-Output 'AI research API available at http://127.0.0.1:8002/'
    return
}
try {
    $response = Invoke-RestMethod 'http://127.0.0.1:5176/api/v1/health/ready' -TimeoutSec 3
    if ($response.status -eq 'ok' -and $null -eq $response.accounts) {
        Write-Output 'AI research workspace available at http://127.0.0.1:5176/#/ai-lab'
        return
    }
} catch {}
$env:RESISTMAP_CORE_API_PORT = '8002'
Push-Location -LiteralPath $frontend
try {
    & npm.cmd run dev:core -- --port 5176 --bypass-lock
    if ($LASTEXITCODE -ne 0) { throw 'Synthetic frontend startup failed.' }
} finally { Pop-Location }
