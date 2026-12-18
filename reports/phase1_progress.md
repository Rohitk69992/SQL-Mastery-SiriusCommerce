# Phase 1 checkpoints

- Empty directory verified. git init and empty checkpoint d89b36a. No migration or preservation needed.
- Gate A passed. Get-CimInstance, Get-PSDrive, Get-Service, Get-OdbcDriver, registry, sqlcmd, python -m venv .venv, pip install Faker pyodbc pytest, pip freeze. See environment_assessment.md and requirements.txt. Added ignore files and restricted runtime ACL.
- Pending B through F. Next build schema and verify small before standard. No blocker.
