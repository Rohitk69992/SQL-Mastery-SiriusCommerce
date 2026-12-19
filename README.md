# SQL Mastery · Sirius Commerce

A local SQL Server practice environment built around a fictional international retailer. Trace a checkout through its order lines, payment attempts, shipments and refunds, or explore staffing, inventory and application events. Practise writing T-SQL independently, checking business grain and explaining edge cases.

**[Start practising](START_HERE.md)** · [All practical challenges](practice/module_01_foundations/practice_index.md) · [Optional theory](reference/optional_theory/README.md) · [Dictionary](docs/dictionary.md)

## Start on an existing installation

Every practical challenge requires executable T-SQL. Write your own solution in SSMS. Begin with SELECT and supplied values, then work with the original tables. Basic problems introduce one action. Intermediate problems combine requirements. Advanced problems require independent decisions. Edge cases test the result under ties, missing inputs, duplicates and boundary values. Sample 10–20 exercises per concept and keep the rest for revision.

### Connect in SSMS 22

| Setting | Example for a local named instance |
|---|---|
| Server type | Database Engine |
| Server | lpc:.\SQLEXPRESS02 |
| Authentication | Windows Authentication |
| Encryption | Mandatory |
| Trust server certificate | Only for this local shared-memory endpoint |
| Database | SiriusCommerce |

Replace SQLEXPRESS02 with the local project instance you provisioned. Check the active editor's database dropdown before executing. In Object Explorer expand **Databases → SiriusCommerce → Tables**. A database name belongs in the connection selector. A table in the dictionary has a schema and object name. The optional [SSMS launcher](scripts/open_ssms.ps1) checks the project marker and read-only state before opening the connection diagnostic.

| Database | Purpose |
|---|---|
| SiriusCommerce | Read-only reference for all Wave 1 exercises |
| SiriusCommercePractice | Independent writable copy for later modification exercises |
| SiriusCommerceLab | Disposable copy for isolated schema work |

## Database architecture

The standard snapshot contains **4,936,135 synthetic rows**, 62 tables across 12 schemas, 225 constraints including 77 foreign keys, and [56 documented edge scenarios](docs/edge_manifest.md). The three databases start from the same snapshot. Monetary values are in USD except quoted exchange rates. Timestamps without an offset use UTC. Sales lines preserve historical terms, payment events have their own grain and full and partial shipments use different allocation rules.

[Open the full ER diagram](docs/commerce.svg) · [Relationships and cardinalities](docs/relationships.md) · [Architecture and business definitions](docs/architecture.md) · [Build evidence](reports/final_completion_report.md)

![Sirius Commerce entity relationships](docs/commerce.svg)

## Curriculum and practice

The [complete practical roadmap](curriculum/learning_sequence.md) contains **854 practical concepts** in 22 modules. [Nine orientation topics](curriculum/optional_concepts.json) remain optional. The [coverage matrix](curriculum/database_coverage_matrix.csv) separates existing capabilities from future setup requirements.

| Content | Sets | Questions | Status |
|---|---:|---:|---|
| Foundations and retrieval | 40 | 1,008 | Generated and SQL-verified |
| Future work | 1,769 | 64,356 | Reserved, subject to evidence |
| Practical course | 1,809 | 65,364 | Released plus planned |

Wave 1 includes 20 individual sets, 18 mixed reviews, a module assessment and an advanced revisit. The 482 optional reference cards are excluded from these figures. [Question metadata](practice/module_01_foundations/questions.jsonl) supports private practice logs. See the [verification report](reports/phase3_1_final_report.md) for limits.

The [manifest](curriculum/assessment_manifest.json) schedules cumulative blocks at powers of two from 2 to 512 practical topics. Overlapping end-of-module remainders with identical memberships share a review. Later modules add spaced recall and cross-module practice. [Allocation details](curriculum/curriculum_summary.md) and [old-to-new mapping](curriculum/practical_migration.json) preserve the history.

## Reproduce the environment

Skip installation if the reference database already exists. The tested stack is Windows, SQL Server 17 Express at compatibility 170, SSMS 22, Microsoft ODBC Driver 18 x64, sqlcmd, Python 3.11, pyodbc, Faker, pytest and Git. Use an authorized local named instance with shared memory and Windows Authentication. Provision database creation, backup directory and restore access before starting. Reserve at least 8 GiB for standard or 25 GiB for large on the relevant volumes.

Clone the repository into a fresh directory. Run the following in PowerShell from its root. The instance setting takes only the local instance name. Match the SSMS server to it. Settings from [.env.example](.env.example) are process variables and are not loaded automatically.

    $env:SIRIUS_INSTANCE = "SQLEXPRESS02"
    $env:SIRIUS_SEED = "731"
    $env:SIRIUS_BATCH = "2000"
    $env:SIRIUS_TIMEOUT = "600"
    python -m venv .venv
    .\.venv\Scripts\python -m pip install -r requirements.txt
    New-Item -ItemType Directory -Force runtime
    icacls runtime /inheritance:r /grant:r "$([System.Security.Principal.WindowsIdentity]::GetCurrent().Name):(OI)(CI)F" '*S-1-5-18:(OI)(CI)F'

### Generate a dataset

Use unused project database names on an isolated installation. The small build recreates marked disposable test copies. Stop on any failed command. Review the logs before proceeding. Keep the tested seed and generation code unchanged between the small gate and the full build.

    .\.venv\Scripts\python build.py small *> runtime/small.log
    .\.venv\Scripts\python build.py standard *> runtime/standard.log

| Profile | Planned size | Use |
|---|---:|---|
| Small | 50–100 thousand | Check determinism and seed variation |
| Standard | 3–5 million | Reference exercises and regression tests |
| Large | 10 million or more | Alternative fresh build using build.py large. Key and arithmetic bounds tested, full population unverified |

### Backup and restoration

After a successful standard build create a protected local backup and restore the two writable databases to unused targets.

    .\.venv\Scripts\python recovery.py backup
    .\.venv\Scripts\python recovery.py restore SiriusCommercePractice
    .\.venv\Scripts\python recovery.py restore SiriusCommerceLab

Keep the backup and runtime pointer private. Use the [operations guide](docs/operations.md) for a missing baseline, interrupted builds and disposable-copy resets. A reset discards existing work. A local backup is vulnerable to loss of the same disk.

### Verification and security

Run the first two checks offline. Run the last two against the standard installation with its evidence and writable copies present. The audit includes Git history and local SQL configuration.

    .\.venv\Scripts\python scripts/check_curriculum.py
    .\.venv\Scripts\python scripts/check_practice.py
    .\.venv\Scripts\python -m pytest -q
    .\.venv\Scripts\python audit.py

Use Windows authentication and keep the baseline read-only. Administrator privileges can override protections. Never store credentials, submissions, private validation files, database files or backup media in tracked paths. Use a private folder outside this checkout for personal work. Ignore patterns and secret scans are only additional safeguards.

## Repository map

| Location | Contents |
|---|---|
| [database](database) and [generator](generator) | Schema definitions and seeded data generation |
| [build.py](build.py), [engine.py](engine.py), [recovery.py](recovery.py) | Build gates, connection utilities and recovery |
| [docs](docs) and [reports](reports) | Database reference, operational guidance and validation history |
| [curriculum](curriculum) | Inventory, dependencies, allocations and generation rules |
| [practice](practice) | Released modules, indexes and metadata |
| [scripts](scripts) and [tests](tests) | Checks, launch utilities and regression tests |

## Limits and roadmap

Exercises target the sealed standard snapshot. Different seeds or profiles may change boundary populations. Later topics can require additional fixtures, features or isolated services. The next planned work is prerequisite-gated predicate and logic practice, followed by later modules and scheduled mixed reviews. No learner progress or private solutions are distributed.
