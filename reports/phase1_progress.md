# Phase 1 checkpoints

- Empty directory verified. git init and empty checkpoint d89b36a. No migration or preservation needed.
- Gate A passed. Get-CimInstance, Get-PSDrive, Get-Service, Get-OdbcDriver, registry, sqlcmd, python -m venv .venv, pip install Faker pyodbc pytest, pip freeze. See environment_assessment.md and requirements.txt. Added ignore files and restricted runtime ACL.
- Pending B through F. Next build schema and verify small before standard. No blocker.

- Created SiriusCommerceSmall using database/001.sql. Schema and negative constraint checks passed.

- Gate B passed. python engine.py refused migration rerun on existing small database.

- Created SiriusCommerceSmall using database/001.sql. Schema and negative constraint checks passed.

- SiriusCommerceSmall loaded small, seed 731, 2.3s including Faker, bulk insert, set operations and columnstore.

- Created SiriusCommerceSmall using database/001.sql. Schema and negative constraint checks passed.

- SiriusCommerceSmall loaded small, seed 731, 2.05s including Faker, bulk insert, set operations and columnstore.
- First small trial exposed zero-saving coupon after rounding. Suppressed those redemptions. Edge probe found unused variants without unused products. Reserved product IDs. Final seed tests pending.

- Created SiriusCommerceSmall using database/001.sql. Schema and negative constraint checks passed.

- SiriusCommerceSmall loaded small, seed 731, 2.13s including Faker, bulk insert, set operations and columnstore.

- Created SiriusCommerceSmall using database/001.sql. Schema and negative constraint checks passed.

- SiriusCommerceSmall loaded small, seed 731, 2.2s including Faker, bulk insert, set operations and columnstore.

- Created SiriusCommerceCheck using database/001.sql. Schema and negative constraint checks passed.

- SiriusCommerceCheck loaded small, seed 731, 2.03s including Faker, bulk insert, set operations and columnstore.

- Created SiriusCommerceCheck using database/001.sql. Schema and negative constraint checks passed.

- SiriusCommerceCheck loaded small, seed 732, 2.0s including Faker, bulk insert, set operations and columnstore.

- Gate C passed. python build.py small. All rows compared using ordered SHA-256, two identical loads and a distinct alternate seed. Standard is eligible.

- Created SiriusCommerce using database/001.sql. Schema and negative constraint checks passed.

- SiriusCommerce loaded standard, seed 731, 53.12s including Faker, bulk insert, set operations and columnstore.

- Gate D passed for standard. Baseline sealed READ_ONLY. Next backup, restore, isolation and final audit.

- Backup verified with checksum in SQL Server default backup directory, SiriusCommerce_5894bee1e09a46a2ae39b454883aee50.bak.

- Restored SiriusCommercePractice with checksum. DBCC CHECKDB passed.

- Restored SiriusCommerceLab with checksum. DBCC CHECKDB passed.

- Reset SiriusCommercePractice with checksum. DBCC CHECKDB passed.

- Reset SiriusCommerceLab with checksum. DBCC CHECKDB passed.

- Gate E passed. python recovery.py verify-isolation. Both disposable databases ready.

- Removed marked transient small database after Gate E. Retained small evidence in reports.
- Incident during SSMS check. The 03 baseline created at 19:42 was replaced at 19:46:33 with an unmarked 67-table database and a separate _Sandbox appeared. Diagnostic returned READ_WRITE. No modifications made to either replacement. Verified original 03 backup and copies remain, leave them alone. Previous results archived in archived-standard03.json. All further deployment targets SQLEXPRESS02 only. Repeating gates on 02.

- Created SiriusCommerceSmall using database/001.sql. Schema and negative constraint checks passed.

- SiriusCommerceSmall loaded small, seed 731, 2.83s including Faker, bulk insert, set operations and columnstore.

- Created SiriusCommerceCheck using database/001.sql. Schema and negative constraint checks passed.

- SiriusCommerceCheck loaded small, seed 731, 2.13s including Faker, bulk insert, set operations and columnstore.

- Created SiriusCommerceCheck using database/001.sql. Schema and negative constraint checks passed.

- SiriusCommerceCheck loaded small, seed 732, 2.0s including Faker, bulk insert, set operations and columnstore.

- Gate C passed. python build.py small. All rows compared using ordered SHA-256, two identical loads and a distinct alternate seed. Standard is eligible.

- Created SiriusCommerce using database/001.sql. Schema and negative constraint checks passed.

- SiriusCommerce loaded standard, seed 731, 54.12s including Faker, bulk insert, set operations and columnstore.

- Gate D passed for standard. Baseline sealed READ_ONLY. Next backup, restore, isolation and final audit.

- Backup verified with checksum in SQL Server default backup directory, SiriusCommerce_e1469cbe432e4271b34f89733c956feb.bak.

- Restored SiriusCommercePractice with checksum. DBCC CHECKDB passed.

- Restored SiriusCommerceLab with checksum. DBCC CHECKDB passed.

- Reset SiriusCommercePractice with checksum. DBCC CHECKDB passed.

- Reset SiriusCommerceLab with checksum. DBCC CHECKDB passed.

- Gate E passed. python recovery.py verify-isolation. Both disposable databases ready.

- SQLEXPRESS02 ready. Transient small database retired.
- SSMS 22 direct check passed on 02. python document.py and node scripts/render.mjs generated dictionary, relationship matrix, DOT, SVG and edge manifest. Targeted pytest catalog and large boundary tests passed.
- Final Gate F. python -m pytest -q passed 80 tests. python audit.py passed. README.md, docs/architecture.md, docs/operations.md, reports/security_audit.md and final_completion_report.md completed. No pending Phase 1 build steps. Resume on SQLEXPRESS02. Check git status -sb, python audit.py and python -m pytest -q before any future change. Avoid resetting user work.
