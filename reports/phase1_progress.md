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
