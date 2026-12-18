# Setup, rebuild and recovery

## Local installation

The deployed system is ready. See [SSMS settings](../README.md) and [machine assessment](../reports/environment_assessment.md). On a fresh computer provision an authorized local SQL Server 2022 or later instance at compatibility 160 or above with shared memory, Windows Authentication, Microsoft ODBC Driver 18 x64, sqlcmd, SSMS 22, Python 3.11 and Git. This deployment was tested on SQL Server 17 Express. Database creation, protected backup folders and restore require an authorized administrator. No automatic system installation is performed.

Run commands from the repository in PowerShell. Use Python in the isolated environment. The following is for a fresh checkout with unused target names only.

    python -m venv .venv
    .\.venv\Scripts\python -m pip install -r requirements.txt
    New-Item -ItemType Directory -Force runtime
    icacls runtime /inheritance:r /grant:r "$([System.Security.Principal.WindowsIdentity]::GetCurrent().Name):(OI)(CI)F" '*S-1-5-18:(OI)(CI)F'
    .\.venv\Scripts\python build.py small *> runtime/small.log
    .\.venv\Scripts\python build.py standard *> runtime/standard.log
    .\.venv\Scripts\python recovery.py backup
    .\.venv\Scripts\python recovery.py restore SiriusCommercePractice
    .\.venv\Scripts\python recovery.py restore SiriusCommerceLab

Check exit status after each step. Environment variables in .env.example are optional process settings, not a file parser. Default seed 731, batch 2000, statement timeout 600 seconds, 15-second lock timeout, 10-second login timeout. SIRIUS_INSTANCE is a local named instance, default SQLEXPRESS02. Do not point this project at SQLEXPRESS03. No password is needed. Use separate checkouts and fresh isolated instances for alternate standard datasets, since reports and the active backup pointer belong to one installation. Small verification uses the configured seed twice and the next seed once. It replaces only marked Small and Check test databases. The standard loader verifies a fingerprint of the small-tested code and seed.

| Profile | Target | Customers | Products | Orders | Events | Selection |
|---|---:|---:|---:|---:|---:|---|
| Small | 50k–100k | 1,667 | 333 | 5,000 | 8,333 | build.py small |
| Standard | 3–5M | 100,000 | 20,000 | 300,000 | 500,000 | build.py standard |
| Large | 10M+ | 300,000 | 60,000 | 900,000 | 1,500,000 | build.py large |

Large is an alternative fresh build. Its arithmetic, key ranges, row source and hash path were tested without persisting all facts. Standard uses about 1.14 GiB allocated per database including log, plus a dedicated full backup, temporary load space and tempdb. Reserve at least 8 GiB free on the project and SQL storage volumes for standard, 25 GiB for large. The script checks the workspace drive. This installation uses C for both. Actual peak memory and tempdb consumption were not profiled. Stop on errors. Scripts append stage evidence to runtime/build.log and reports. If validation was interrupted after a complete load, confirm the matching runtime/load.json and database marker, then use build.py finish on the still-writable target. An incomplete standard load must be inspected and archived by its administrator or replaced by a fresh build on a separate instance. No script drops the reference database.

## Reset and backup

Close connections to the disposable database first. Each reset discards all work in that copy. The following commands are independent.

    .\.venv\Scripts\python recovery.py reset SiriusCommercePractice --discard-practice-changes
    .\.venv\Scripts\python recovery.py reset SiriusCommerceLab --discard-practice-changes

The reset tool verifies the full backup with checksums and checks the database marker, backup header, logical files and target before dropping a disposable copy. Restore uses fresh physical paths and DBCC CHECKDB. A reset interrupted after the drop can be resumed with restore for the missing target. No forced disconnections or WITH REPLACE. The full isolation test resets both copies and is intended only for initial verification of a pristine standard deployment.

    .\.venv\Scripts\python recovery.py verify-isolation --discard-practice-changes

Use recovery.py backup to create another unique COPY_ONLY full backup and refresh runtime/backup.txt. The current verified backup on SQLEXPRESS02 is SiriusCommerce_e1469cbe432e4271b34f89733c956feb.bak in the engine default Backup directory. If the baseline is missing, use the following command. It refuses an occupied target. Backup verification and restore were exercised on disposable copies, with the reference kept in place.

    .\.venv\Scripts\python recovery.py restore SiriusCommerce --file SiriusCommerce_e1469cbe432e4271b34f89733c956feb.bak

The backups are local and do not protect against disk loss. No point-in-time recovery is available under SIMPLE. Retain the verified backup, do not commit it, and use only trusted engine-managed backups. A local sysadmin can override READ_ONLY or drop a database. The read-only setting protects ordinary exercises. It cannot defend against an administrator or separate installer.

## Verification and documentation

    .\.venv\Scripts\python -m pytest -q
    .\.venv\Scripts\python audit.py
    .\.venv\Scripts\python document.py
    npm.cmd install --prefix runtime --ignore-scripts --no-audit --no-fund @viz-js/viz@3.32.0
    node scripts/render.mjs

Node and the locally installed Graphviz renderer are optional for diagram regeneration. Tests use the sealed standard dataset, saved small evidence and existing writable copies. They do not reset work. Per-table counts are in reports. The SQL file can be regenerated from the ordered batches of database.model.ddl joined by a newline, GO and another newline. Changes require another small gate.
