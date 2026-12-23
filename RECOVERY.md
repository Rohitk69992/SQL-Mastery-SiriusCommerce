# SQL-Mastery-SiriusCommerce — Complete Recovery & Archival Guide

**Archival date:** 2026-12-23
**Repository URL:** https://github.com/Rohitk69992/SQL-Mastery-SiriusCommerce
**Branch:** `main`
**Recoverable source commit (prior to archival doc/script update):** `404494e57e1835ed6b79f5d99bcc32c99bea991d` (code source `b423180eda57e246c3d65b4f25c9eba325426456`)
**Recovery script:** [`scripts/recover_siriuscommerce.ps1`](scripts/recover_siriuscommerce.ps1) (PowerShell 5.1 & 7+, non-destructive, idempotent)

> Existing `README.md` is preserved unchanged. No `.bak` files or database binaries are stored in Git.

## 1. Separate the reference databases

Compare schema-qualified table names, metadata counts, DDL, views, procedures, users and data hashes on each instance. Matching names and counts alone cannot establish interchangeability. Keep a fresh native backup of every user database until an isolated restore proves coverage.

The audited reference with 67 snake_case tables differs from the 62-table PascalCase baseline. The generator cannot reproduce that variant. Retain all practice and lab copies until their custom objects and rows have been compared. A sandbox without user tables can still contain other objects. Check stopped instances separately. Keep system databases under SQL Server administration.

## 2. Preserved Source & Curriculum Contents

This repository contains: `database/001.sql` (63 `CREATE TABLE` statements, 62 core PascalCase tables + staging/sandbox), `database/model.py`, `generator/load.py` & `generator/load.sql`, `curriculum/` (854 concepts, 2,020 dependencies, 65,364 slots), `practice/module_01_foundations/` (40 assessments, 1,008 practical tasks), `scripts/check_curriculum.py`, `scripts/check_practice.py`, `audit.py`, `build.py`, `recovery.py`, and `tests/test_regression.py`.

## 3. Prerequisites & Fresh Windows Recovery

- SQL Server 2025 / 17 Express (`SQLEXPRESS`, compatibility `170`), SSMS 22, `sqlcmd`, ODBC Driver 18 for SQL Server (x64), Windows authentication.
- Python 3.11 (`py -3.11`), Git for Windows, PowerShell 5.1 or 7.2+.

```powershell
$BackupDir = Read-Host "Approved backup directory"
$TargetDir = Read-Host "Parent directory"
git clone https://github.com/Rohitk69992/SQL-Mastery-SiriusCommerce.git (Join-Path $TargetDir "SQL-Mastery-SiriusCommerce")
if ($LASTEXITCODE) { throw "Clone failed" }
Set-Location (Join-Path $TargetDir "SQL-Mastery-SiriusCommerce")

.\scripts\recover_siriuscommerce.ps1 -Mode Check -BackupDir $BackupDir
.\scripts\recover_siriuscommerce.ps1 -Mode Bootstrap -ApproveInstall
.\scripts\recover_siriuscommerce.ps1 -Mode Verify -BackupDir $BackupDir
```

## 4. Backup and restore one database

Use a protected local directory on the SQL host, accessible to the service account. Run only with backup authorization. Enter a local named source instance and database. Repeat for every required database. The path must be new. Record the digest separately and compare it after copying.

~~~powershell
$instance = Read-Host 'Source instance name without host'
$db = Read-Host 'Source database'
if ($instance -notmatch '^[A-Za-z0-9_]+$' -or $db -notmatch '^[A-Za-z0-9_]+$') { throw 'Review identifiers' }
$server = "lpc:.\$instance"
$file = Join-Path $BackupDir ($instance+'-'+$db+'-'+[guid]::NewGuid().ToString('N')+'.bak')
if (!$BackupDir -or $file -match "['\r\n$]" -or (Test-Path -LiteralPath $file)) { throw 'Choose a fresh plain local path' }
sqlcmd -X -S $server -E -C -b -Q "BACKUP DATABASE [$db] TO DISK=N'$file' WITH COPY_ONLY, CHECKSUM; RESTORE VERIFYONLY FROM DISK=N'$file' WITH CHECKSUM;"
if ($LASTEXITCODE) { throw 'Preserve any partial set and investigate' }
Get-FileHash -LiteralPath $file -Algorithm SHA256
~~~

Use the next block only with isolated restore approval on a separate test instance. Verify source identity and the backup header before proceeding. The example supports exactly one data file and one log file. If there are more, stop and supply a fresh MOVE clause for every file. Never overwrite an existing target.

~~~powershell
$test = Read-Host 'Isolated local instance name'
if ($test -notmatch '^[A-Za-z0-9_]+$' -or $test -eq $instance) { throw 'Separate test instance required' }
$testServer = "lpc:.\$test"
$file = Read-Host 'Full protected backup path on test host'
$sha = Read-Host 'Trusted SHA-256'
if ($file -match "['\r\n$]" -or !$sha -or (Get-FileHash -LiteralPath $file).Hash -ne $sha) { throw 'Backup mismatch' }
sqlcmd -X -S $testServer -E -C -b -Q "RESTORE HEADERONLY FROM DISK=N'$file'; RESTORE FILELISTONLY FROM DISK=N'$file'; RESTORE VERIFYONLY FROM DISK=N'$file' WITH CHECKSUM;"
if ($LASTEXITCODE) { throw 'Inspect backup' }
$data = Read-Host 'Confirmed logical data name'
$log = Read-Host 'Confirmed logical log name'
$dir = Read-Host 'Existing isolated data directory'
$target = 'Rehearsal_'+[guid]::NewGuid().ToString('N')
$mdf = Join-Path $dir "$target.mdf"
$ldf = Join-Path $dir "$target.ldf"
if ($data -notmatch '^[\w -]+$' -or $log -notmatch '^[\w -]+$' -or $dir -match "['\r\n$]" -or (Test-Path -LiteralPath $mdf) -or (Test-Path -LiteralPath $ldf)) { throw 'Check names and boundaries' }
sqlcmd -X -S $testServer -E -C -b -Q "IF DB_ID(N'$target') IS NOT NULL THROW 50001, 'Existing target', 1; RESTORE DATABASE [$target] FROM DISK=N'$file' WITH MOVE N'$data' TO N'$mdf', MOVE N'$log' TO N'$ldf', CHECKSUM, RECOVERY; DBCC CHECKDB ([$target]) WITH NO_INFOMSGS;"
if ($LASTEXITCODE) { throw 'Verify the isolated instance before continuing' }
~~~

Connect in SSMS to the isolated target. Compare database objects, data hashes, compatibility level, role mappings and practice answers with the original. Configure development clients for the recovered instance and database using Windows authentication. Preserve the original backups.

## 5. Continue development

For an entirely separate disposable instance only, inspect the generator's database names and grant no access to live instances. Confirm SIRIUS_INSTANCE and SIRIUS_SEED (731 for the recorded baseline), batch and timeout settings. Run the small gate first. A standard build requires the matching small pass marker.

~~~powershell
.\.venv\Scripts\python.exe build.py small
if ($LASTEXITCODE) { throw 'Small gate failed' }
.\.venv\Scripts\python.exe build.py standard
~~~

Resume with reports/phase3_wave01_final_report.md, reconcile tests/test_regression.py and rerun both curriculum checks before adding assessments. There is no separate model or web server to start. The static checks and database metadata audit do not establish a full recovery. New backups and the restore commands above have not been executed.
