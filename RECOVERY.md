# SQL-Mastery-SiriusCommerce recovery

SiriusCommerce is a SQL Server retail practice environment. database/001.sql and database/model.py describe the schema. generator/load.py and generator/load.sql populate synthetic data. The curriculum and assessment scripts validate learning materials.

## Source record for 2026-12-23

[SQL-Mastery-SiriusCommerce](https://github.com/Rohitk69992/SQL-Mastery-SiriusCommerce) on `main` at `b423180eda57e246c3d65b4f25c9eba325426456` is the inspected source before this guide. Source date 2026-12-19T09:59:04+05:30. A commit identifies source, not a last known passing build.

The audit used the remote tree. A corresponding working Git checkout was not verified. Private runtime settings and local-only progress remain unknown.

## Fresh Windows checkout

Install Git for Windows and PowerShell. Authenticate with an authorized account using Git Credential Manager. Install Python with the Windows launcher. Use 3.11 as a reconstruction baseline unless the project manifest specifies otherwise. Start in a new parent directory. Review storage and network requirements before fetching a full clone. Stop after any failed command.

```powershell
$source = "b423180eda57e246c3d65b4f25c9eba325426456"
git clone --branch main https://github.com/Rohitk69992/SQL-Mastery-SiriusCommerce.git SQL-Mastery-SiriusCommerce
if ($LASTEXITCODE) { throw "Clone failed" }
Set-Location SQL-Mastery-SiriusCommerce
git switch -c recovery-$($source.Substring(0,8)) $source
if ($LASTEXITCODE -or (git rev-parse HEAD) -ne $source) { throw "Source check failed" }
git status --short
```

## Dependencies and private inputs

GitHub language inventory includes Python, TSQL, PowerShell, JavaScript. Inspect `requirements.txt` for versions and build requirements. Do not commit recovered settings or data. Use a separate encrypted store for irreplaceable inputs. No external backup ID or validated restore was established.

Selected version constraints include `Faker==40.83.0`, `pyodbc==5.5.0`, `pytest==9.2.0`.

Configuration names found in settings or examples include `SIRIUS_BATCH`, `SIRIUS_INSTANCE`, `SIRIUS_SEED`, `SIRIUS_TIMEOUT`. Check defaults and required fields for your selected services.

Use SQL Server 17 Express, compatibility 170, SSMS 22, ODBC Driver 18 x64 and Windows authentication. The same logical database names can refer to different schemas on separate instances. Keep the instance name, logical file list, backup time and checksum with each backup. Preserve SiriusCommerce, Practice, Lab and any sandbox separately. Preserve local exercises, answer files, curriculum inputs, seed and assessment reports. Never point build.py or recovery.py at the only surviving copy.

## Restore or reconstruct

For approved backups, first inspect the backup on an isolated SQL Server with sqlcmd or SSMS. Use RESTORE HEADERONLY, RESTORE FILELISTONLY and RESTORE VERIFYONLY WITH CHECKSUM. Restore each full backup into a new instance with fresh physical paths for every logical file and no REPLACE option. Confirm DBCC CHECKDB, compatibility, table counts and row totals before testing. Preserve the original reference separately from exercises. Review recovery.py for its target allowlist before using its practice/lab workflow.

For a new synthetic corpus only, after confirming an empty disposable instance, set SIRIUS_INSTANCE to its local instance name, SIRIUS_SEED to the saved seed, SIRIUS_BATCH and SIRIUS_TIMEOUT per .env.example. The standard seed 731 report enumerates 62 tables. Compare every schema-qualified name and row count with reports/standard-731-SiriusCommerce.json. Check columns, constraints and row contents separately. A different 67-table implementation was observed under the same database name. Do not reconstruct it with this generator. The README documents python build.py small for the first build or python build.py standard for the full profile. Do not run these over a restored database. Review scripts/curriculum.py and scripts/practical_plan.py before allocating new assessment slots.

The phase 3 wave 01 report records 58 assessments through concept 29 and 1,856 validated questions. The curriculum slot count describes planning capacity. It does not establish that later questions exist.

## Rebuild the environment

Work in a new checkout. Review package scripts before installation. Use the same PowerShell session for the checks below.

```powershell
py -3.11 -m venv .recovery-venv
. .\.recovery-venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Checks and startup

Run schema changes and tests only after confirming a disposable target and a verified restore point. Run checks first.

```powershell
python scripts/check_curriculum.py
python scripts/check_practice.py
```

Continue with the following commands after resolving the prerequisites above.

```powershell
$env:SIRIUS_INSTANCE = Read-Host "Disposable local instance name"
sqlcmd -E -S ".\$env:SIRIUS_INSTANCE" -Q "SELECT name, compatibility_level FROM sys.databases"
python -m pytest -q
python audit.py
```

## Next development task

Reconcile the reference and practice schemas with tests/test_regression.py, then check the first uncovered assessment in curriculum against reports/phase3_wave01_final_report.md before generating additional questions.

## Verification and troubleshooting

PARTIALLY VERIFIED. The default branch, source object, tracked paths and available implementation were inspected. VERIFIED for scripts/check_curriculum.py and scripts/check_practice.py on the isolated source. A second run from a pinned clean checkout passed both static checks. The practice check reported 40 assessments and 1,008 practical tasks with five templates for review. The curriculum check reported 854 concepts, 2,020 dependencies and 65,364 slots. Live SQL regression, database restore and seed reproduction were not executed. All other installation, service, data recovery and test steps are DOCUMENTED BUT NOT EXECUTED. If a file is missing, compare git ls-tree -r --name-only HEAD with the expected path and check the private manifest. On version conflicts, compare the active runtime and dependency pins before changing any lockfile. Preserve the failing copy and diagnostic output privately.
