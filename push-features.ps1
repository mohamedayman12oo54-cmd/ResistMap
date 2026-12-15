<#
  push-features.ps1
  ------------------
  Run this from the repo root: E:\Ai2\ResistMap

  What it does:
    - For every feature below, creates a branch off `main`
    - Runs `git add <exact path>` ONE FILE AT A TIME (printed to the console so you see every path)
    - Makes ONE commit per feature with a message describing what that feature's files do
    - Pushes the branch to origin
    - Returns to `main` at the end (main is left untouched / unchanged)

  Safe to re-run: any path that doesn't exist on disk is skipped with a warning instead of failing.
  Review the $features list below before running - rename/remove entries to match what you actually have.
#>

$ErrorActionPreference = "Stop"
$repoRoot = "E:\Ai2\ResistMap"
Set-Location $repoRoot

function Add-FeatureBranch {
    param(
        [string]$Branch,
        [string[]]$Paths = @(),   # exact files, added one by one
        [string[]]$Dirs  = @(),   # folders; every file inside is added one by one
        [string]$Message
    )

    Write-Host "`n================ $Branch ================" -ForegroundColor Cyan

    git checkout main
    git checkout -b $Branch

    $added = 0

    foreach ($p in $Paths) {
        if (Test-Path -LiteralPath $p -PathType Leaf) {
            Write-Host "git add `"$p`""
            git add -- "$p"
            $added++
        } else {
            Write-Host "SKIP (file not found): $p" -ForegroundColor Yellow
        }
    }

    foreach ($d in $Dirs) {
        if (Test-Path -LiteralPath $d -PathType Container) {
            Get-ChildItem -LiteralPath $d -File -Recurse | ForEach-Object {
                $rel = Resolve-Path -Relative $_.FullName
                Write-Host "git add `"$rel`""
                git add -- "$rel"
                $added++
            }
        } else {
            Write-Host "SKIP (folder not found): $d" -ForegroundColor Yellow
        }
    }

    if ($added -eq 0) {
        Write-Host "Nothing to commit for $Branch, skipping commit/push." -ForegroundColor Yellow
        git checkout main
        return
    }

    git commit -m "$Message"
    git push -u origin $Branch

    git checkout main
}

# ------------------------------------------------------------------
# A. backend: cluster CLI + env example (already-tracked, modified files)
# ------------------------------------------------------------------
Add-FeatureBranch `
    -Branch "feature/backend-cluster-env" `
    -Paths @(
        "backend\.env.example",
        "backend\app\cli\cluster.py"
    ) `
    -Message "Update cluster CLI command and environment example config"

# ------------------------------------------------------------------
# B. backend: new integration test for frontend accounts
# ------------------------------------------------------------------
Add-FeatureBranch `
    -Branch "feature/backend-frontend-account-tests" `
    -Paths @(
        "backend\tests\integration\test_frontend_accounts.py"
    ) `
    -Message "Add backend integration tests for frontend account endpoints"

# ------------------------------------------------------------------
# C. frontend: project scaffold (build tooling / config / public assets)
# ------------------------------------------------------------------
Add-FeatureBranch `
    -Branch "feature/frontend-scaffold" `
    -Paths @(
        "frontend\.gitignore",
        "frontend\.oxlintrc.json",
        "frontend\index.html",
        "frontend\package.json",
        "frontend\package-lock.json",
        "frontend\tsconfig.json",
        "frontend\tsconfig.app.json",
        "frontend\tsconfig.node.json",
        "frontend\vite.config.ts"
    ) `
    -Dirs @(
        "frontend\public"
    ) `
    -Message "Scaffold frontend project: Vite + React + TypeScript config, lint config, and public static assets"

# ------------------------------------------------------------------
# D. frontend: dev docs + local scripts
# ------------------------------------------------------------------
Add-FeatureBranch `
    -Branch "feature/frontend-dev-docs" `
    -Paths @(
        "frontend\ACCOUNT-LOCAL.md",
        "frontend\test-auth.mjs"
    ) `
    -Message "Add local account notes and an auth smoke-test script"

# ------------------------------------------------------------------
# E. frontend: app shell (routing, layouts, global styles, shared assets)
# ------------------------------------------------------------------
Add-FeatureBranch `
    -Branch "feature/frontend-app-shell" `
    -Paths @(
        "frontend\src\main.tsx"
    ) `
    -Dirs @(
        "frontend\src\app",
        "frontend\src\layouts",
        "frontend\src\styles",
        "frontend\src\assets"
    ) `
    -Message "Add app shell: router wiring, public layout, global tokens/reset styles, and shared image assets"

# ------------------------------------------------------------------
# F. frontend: auth + request-access + onboarding tour
# ------------------------------------------------------------------
Add-FeatureBranch `
    -Branch "feature/frontend-auth-and-access-request" `
    -Dirs @(
        "frontend\src\features\auth",
        "frontend\src\features\onboarding"
    ) `
    -Message "Add authentication pages, the request-access flow (submit/pending/approved/set password/verify email), and the pixel-exact onboarding tour"

# ------------------------------------------------------------------
# G. frontend: public marketing site
# ------------------------------------------------------------------
Add-FeatureBranch `
    -Branch "feature/frontend-public-site" `
    -Dirs @(
        "frontend\src\features\public-site"
    ) `
    -Message "Add the public marketing site: home page, navbar, footer, and page sections"

# ------------------------------------------------------------------
# H. frontend: research + privacy marketing pages
# ------------------------------------------------------------------
Add-FeatureBranch `
    -Branch "feature/frontend-research-privacy-pages" `
    -Dirs @(
        "frontend\src\features\research",
        "frontend\src\features\privacy"
    ) `
    -Message "Add the Research and Privacy & Security marketing pages"

# ------------------------------------------------------------------
# I. frontend: platform research workspace (pixel-exact screens)
# ------------------------------------------------------------------
Add-FeatureBranch `
    -Branch "feature/frontend-platform-workspace" `
    -Dirs @(
        "frontend\src\features\platform"
    ) `
    -Message "Add the research workspace: dashboard, evidence explorer, genome explorer, research cases, members, reports, disputes, audit events, and account profile screens"

# ------------------------------------------------------------------
# J. frontend: page motion / scroll-reveal system
# ------------------------------------------------------------------
Add-FeatureBranch `
    -Branch "feature/frontend-motion" `
    -Dirs @(
        "frontend\src\features\motion"
    ) `
    -Message "Add the scroll-reveal page motion system used across the public site"

# ------------------------------------------------------------------
# K. UI design assets / screenshots
# ------------------------------------------------------------------
Add-FeatureBranch `
    -Branch "feature/ui-assets" `
    -Dirs @(
        "UI"
    ) `
    -Message "Add UI design screenshots and reference assets"

# ------------------------------------------------------------------
# L. project archives
# ------------------------------------------------------------------
Add-FeatureBranch `
    -Branch "feature/project-archives" `
    -Paths @(
        "backend.zip",
        "docs.zip"
    ) `
    -Message "Add backend and docs archive snapshots"

Write-Host "`nDone. All feature branches created, committed, and pushed to origin." -ForegroundColor Green
Write-Host "You are back on 'main' (main itself was not changed)." -ForegroundColor Green
git branch --list "feature/*"
