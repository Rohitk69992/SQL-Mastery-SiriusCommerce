<#
.SYNOPSIS
    Non-destructive, idempotent recovery helper for SQL-Mastery-SiriusCommerce (PS 5.1 & 7+).
.DESCRIPTION
    Checks Python 3.11, sqlcmd, ODBC Driver 18, optional .bak archive presence/SHA-256,
    and runs static curriculum/practice validators in -Mode Verify.
    Never modifies, drops, or overwrites any SQL Server database.
#>
[CmdletBinding()]
param(
    [ValidateSet("Check", "Bootstrap", "Verify")]
    [string]$Mode = "Check",

    [string]$SqlInstance = "",
    [string]$BackupDir = "",

    [switch]$ApproveInstall
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path

function Test-Tool([string]$Name) {
    $cmd = Get-Command $Name -ErrorAction SilentlyContinue
    if ($cmd) { return $cmd.Source }
    return $null
}

function Add-Check([string]$Item, [bool]$Ok, [string]$Detail) {
    $status = if ($Ok) { "OK" } else { "MISSING/WARN" }
    Write-Host ("[{0}] {1} -- {2}" -f $status, $Item, $Detail)
}

Write-Host "=== SQL-Mastery-SiriusCommerce Recovery Helper ==="
Write-Host "RepoRoot : $RepoRoot"
Write-Host "Branch   : $((git -C $RepoRoot rev-parse --abbrev-ref HEAD 2>$null | Out-String).Trim())"
Write-Host "Commit   : $((git -C $RepoRoot rev-parse HEAD 2>$null | Out-String).Trim())"
Write-Host "Mode     : $Mode"

Add-Check "git" ($null -ne (Test-Tool "git")) ($(if (Test-Tool "git") { Test-Tool "git" } else { "Install Git for Windows" }))
$hasPy311 = $false
if (Test-Tool "py") {
    $v = (& py -3.11 --version 2>&1 | Out-String).Trim()
    if ($LASTEXITCODE -eq 0) { $hasPy311 = $true }
    Add-Check "py -3.11" $hasPy311 $v
} else {
    Add-Check "py launcher" $false "Install Python 3.11"
}
Add-Check "sqlcmd" ($null -ne (Test-Tool "sqlcmd")) ($(if (Test-Tool "sqlcmd") { Test-Tool "sqlcmd" } else { "Install SQL Server Command Line Utilities" }))

$odbc = Get-OdbcDriver -Name "*ODBC Driver 18 for SQL Server*" -ErrorAction SilentlyContinue
Add-Check "ODBC Driver 18" ($null -ne $odbc) ($(if ($odbc) { ($odbc | Select-Object -First 1 -ExpandProperty Name) } else { "Install ODBC Driver 18 for SQL Server (x64)" }))

if ($SqlInstance) {
    if (Test-Tool "sqlcmd") {
        $res = (& sqlcmd -S $SqlInstance -E -C -h -1 -W -Q "SET NOCOUNT ON; SELECT name + ':' + CAST(compatibility_level AS varchar(10)) FROM sys.databases WHERE database_id > 4 ORDER BY name;" 2>&1 | Out-String).Trim()
        Add-Check "SQL Instance ($SqlInstance)" ($LASTEXITCODE -eq 0) ($res -replace "\r?\n", ", ")
    }
} else {
    Write-Host "[INFO] Pass -SqlInstance localhost\SQLEXPRESS_NEW to probe an isolated SQL Server instance."
}

if ($BackupDir -and (Test-Path -LiteralPath $BackupDir -PathType Container)) {
    $baks = @(Get-ChildItem -LiteralPath $BackupDir -Filter "*.bak" -File)
    Add-Check "BackupDir (*.bak)" ($baks.Count -gt 0) "Found $($baks.Count) .bak file(s)"
    foreach ($b in $baks) {
        if ($Mode -eq "Verify") {
            $h = (Get-FileHash -LiteralPath $b.FullName -Algorithm SHA256).Hash.ToLower()
            Write-Host "  SHA256 $($b.Name): $h ($($b.Length) bytes)"
        } else {
            Write-Host "  FILE   $($b.Name) ($($b.Length) bytes)"
        }
    }
}

Write-Host ""
Write-Host "[IMPORTANT] SQLEXPRESS03::SiriusCommerce (67 snake_case tables, 6,773,094 rows) is NOT"
Write-Host "            reproducible from database/001.sql (62 PascalCase tables). Restore it from backup!"

if ($Mode -eq "Bootstrap") {
    if (-not $ApproveInstall) {
        Write-Host "DRY-RUN: Pass -ApproveInstall to create .venv and install requirements.txt."
        exit 0
    }
    $venv = Join-Path $RepoRoot ".venv"
    if (-not (Test-Path -LiteralPath $venv)) {
        if (-not $hasPy311) { throw "Python 3.11 required" }
        & py -3.11 -m venv $venv
        if ($LASTEXITCODE -ne 0) { throw "venv creation failed" }
    }
    $pyExe = Join-Path $venv "Scripts\python.exe"
    & $pyExe -m pip install -r (Join-Path $RepoRoot "requirements.txt")
    if ($LASTEXITCODE -ne 0) { throw "pip install failed" }
    Write-Host "Bootstrap complete. Run -Mode Verify to execute static curriculum checks."
}

if ($Mode -eq "Verify") {
    $pyExe = if (Test-Path -LiteralPath (Join-Path $RepoRoot ".venv\Scripts\python.exe")) {
        Join-Path $RepoRoot ".venv\Scripts\python.exe"
    } else { "python" }
    Push-Location $RepoRoot
    try {
        & $pyExe scripts/check_curriculum.py
        if ($LASTEXITCODE -ne 0) { throw "check_curriculum.py failed" }
        & $pyExe scripts/check_practice.py
        if ($LASTEXITCODE -ne 0) { throw "check_practice.py failed" }
    } finally {
        Pop-Location
    }
}

exit 0
