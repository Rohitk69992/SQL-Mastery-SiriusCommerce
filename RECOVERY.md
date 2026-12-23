# SQL-Mastery-SiriusCommerce — Complete Recovery & Archival Guide

**Archival date:** 2026-12-23
**Repository URL:** https://github.com/Rohitk69992/SQL-Mastery-SiriusCommerce
**Branch:** `main`
**Recoverable source commit (prior to archival doc/script update):** `404494e57e1835ed6b79f5d99bcc32c99bea991d` (code source `b423180eda57e246c3d65b4f25c9eba325426456`)
**Recovery script:** [`scripts/recover_siriuscommerce.ps1`](scripts/recover_siriuscommerce.ps1) (PowerShell 5.1 & 7+, non-destructive, idempotent)

> Existing `README.md` is preserved unchanged. No `.bak` files or database binaries are stored in Git.

## 1. Live SQL Server 9-Database Forensic Audit (2026-12-23)

All 9 user databases across both running SQL Server 17 Express (`17.0.1000.7`, compatibility `170`) instances were compared table-by-table:

| Instance | Database | Tables | Total Rows | Relationship to Repo / Regeneration | Backup Required? |
|---|---|---|---|---|---|
| `SQLEXPRESS02` | `MyDatabase` | 2 (`dbo.customers`, `dbo.orders`) | 9 | Course exercise DB (SQL ultimate course `L25`) | **Yes** (small `.bak` or course script) |
| `SQLEXPRESS02` | `SalesDB` | 5 (`Sales.*`) | 35 | Course exercise DB (SQL ultimate course `L25`) | **Yes** (small `.bak` or course script) |
| `SQLEXPRESS02` | `SiriusCommerce` | 62 (PascalCase) | 4,936,135 | Matches `database/001.sql` (`seed 731`) | **Yes** (preserve exact snapshot; generator takes time) |
| `SQLEXPRESS02` | `SiriusCommerceLab` | 62 (PascalCase) | 4,936,135 | Exact schema & row-count match to `SQLEXPRESS02::SiriusCommerce` | Optional (clonable from `SQLEXPRESS02::SiriusCommerce.bak` unless custom views/procs exist) |
| `SQLEXPRESS02` | `SiriusCommercePractice` | 62 (PascalCase) | 4,936,135 | Exact schema & row-count match to `SQLEXPRESS02::SiriusCommerce` | Optional (clonable unless custom state exists) |
| **`SQLEXPRESS03`** | **`SiriusCommerce`** | **67 (`snake_case`)** | **6,773,094** | **UNIQUE DIFFERENT SCHEMA — CANNOT be rebuilt from `database/001.sql`!** | **CRITICAL — MANDATORY `.bak`!** |
| `SQLEXPRESS03` | `SiriusCommerce_Sandbox` | 0 | 0 | Empty database | No (empty) |
| `SQLEXPRESS03` | `SiriusCommerceLab` | 62 (PascalCase) | 4,936,135 | Exact schema & row-count match to `SQLEXPRESS02::SiriusCommerce` | Optional (clonable) |
| `SQLEXPRESS03` | `SiriusCommercePractice` | 62 (PascalCase) | 4,936,135 | Exact schema & row-count match to `SQLEXPRESS02::SiriusCommerce` | Optional (clonable) |

Two additional SQL Server services (`MSSQL$SQLEXPRESS` and `MSSQL$SQLEXPRESS01`) were **Stopped** and were not queried. Verify their contents before uninstalling SQL Server.

## 2. Preserved Source & Curriculum Contents

This repository contains: `database/001.sql` (63 `CREATE TABLE` statements, 62 core PascalCase tables + staging/sandbox), `database/model.py`, `generator/load.py` & `generator/load.sql`, `curriculum/` (854 concepts, 2,020 dependencies, 65,364 slots), `practice/module_01_foundations/` (40 assessments, 1,008 practical tasks), `scripts/check_curriculum.py`, `scripts/check_practice.py`, `audit.py`, `build.py`, `recovery.py`, and `tests/test_regression.py`.

## 3. Prerequisites & Fresh Windows Recovery

- SQL Server 2025 / 17 Express (`SQLEXPRESS`, compatibility `170`), SSMS 22, `sqlcmd`, ODBC Driver 18 for SQL Server (x64), Windows authentication.
- Python 3.11 (`py -3.11`), Git for Windows, PowerShell 5.1 or 7.2+.

```powershell
$TargetDir = Read-Host "Parent directory"
git clone https://github.com/Rohitk69992/SQL-Mastery-SiriusCommerce.git (Join-Path $TargetDir "SQL-Mastery-SiriusCommerce")
Set-Location (Join-Path $TargetDir "SQL-Mastery-SiriusCommerce")

.\scripts\recover_siriuscommerce.ps1 -Mode Check -BackupDir "<APPROVED_BAK_DIR>"
.\scripts\recover_siriuscommerce.ps1 -Mode Bootstrap -ApproveInstall
.\scripts\recover_siriuscommerce.ps1 -Mode Verify -BackupDir "<APPROVED_BAK_DIR>"
```

## 4. Database Backup & Restoration Commands (Never Delete `.mdf`/`.ldf` Directly!)

```powershell
# Backup (run only to an approved protected volume accessible to the SQL Server service account)
sqlcmd -S "localhost\SQLEXPRESS03" -E -C -b -Q "BACKUP DATABASE [SiriusCommerce] TO DISK = N'<VAULT>\SQLEXPRESS03_SiriusCommerce.bak' WITH COPY_ONLY, CHECKSUM, COMPRESSION, INIT; RESTORE VERIFYONLY FROM DISK = N'<VAULT>\SQLEXPRESS03_SiriusCommerce.bak' WITH CHECKSUM;"

# Inspect logical names before restoring onto a fresh instance
sqlcmd -S "localhost\<NEW_INSTANCE>" -E -C -Q "RESTORE FILELISTONLY FROM DISK = N'<VAULT>\SQLEXPRESS03_SiriusCommerce.bak';"

# Restore with fresh physical paths (never use WITH REPLACE over an active DB)
sqlcmd -S "localhost\<NEW_INSTANCE>" -E -C -b -Q "RESTORE DATABASE [SiriusCommerce_SnakeCase] FROM DISK = N'<VAULT>\SQLEXPRESS03_SiriusCommerce.bak' WITH MOVE '<LOGICAL_DATA>' TO N'<NEW_DATA_DIR>\SiriusCommerce_SnakeCase.mdf', MOVE '<LOGICAL_LOG>' TO N'<NEW_DATA_DIR>\SiriusCommerce_SnakeCase_log.ldf', CHECKSUM, STATS = 10; DBCC CHECKDB ([SiriusCommerce_SnakeCase]) WITH NO_INFOMSGS;"
```

Only to build a **brand-new empty 62-table PascalCase** synthetic instance (never against a restored DB): set `SIRIUS_INSTANCE`, `SIRIUS_SEED=731`, `SIRIUS_BATCH`, `SIRIUS_TIMEOUT`, then run `python build.py small` or `python build.py standard`.

## 5. Next Task & Verification Status

- **Next task:** Take and externally verify `COPY_ONLY` compressed `.bak` backups of `SQLEXPRESS03::SiriusCommerce`, `SQLEXPRESS02::SiriusCommerce`, `MyDatabase`, and `SalesDB`; reconcile `tests/test_regression.py` and continue curriculum generation after `reports/phase3_wave01_final_report.md`.
- **Verification status (2026-12-23):** Live table-by-table row-count audit **VERIFIED**; `check_curriculum.py` and `check_practice.py` previously **VERIFIED** on clean checkout. Native `.bak` backups and isolated restores **NOT YET EXECUTED** (awaiting approved backup destination).
