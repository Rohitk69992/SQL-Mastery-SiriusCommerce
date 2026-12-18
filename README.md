# SQL Mastery · Sirius Commerce

## Connect in SSMS 22

Use **lpc:.\SQLEXPRESS02** on this computer. The same database name on SQLEXPRESS03 belongs to a different deployment. Check the instance on the SSMS status bar before working.

| Connection field | Value |
|---|---|
| Server type | Database Engine |
| Server name | lpc:.\SQLEXPRESS02 |
| Authentication | Windows Authentication |
| Encrypt | Mandatory |
| Trust server certificate | Checked for this local shared-memory endpoint only |
| Database name | SiriusCommerce |

From PowerShell in the repository, **.\scripts\open_ssms.ps1** checks the baseline marker and read-only state, then opens the diagnostic file with the local SSMS 22 client. Accept the connection for SQLEXPRESS02. Execute the file to confirm READ_ONLY. The [Microsoft SSMS command-line reference](https://learn.microsoft.com/en-us/ssms/ssms-utility) describes the launch options.

| Database on SQLEXPRESS02 | Purpose |
|---|---|
| SiriusCommerce | Sealed reference for analysis |
| SiriusCommercePractice | Writable, full-sized DML and performance copy |
| SiriusCommerceLab | Disposable, full-sized copy for destructive work |

Each copy starts with 4,936,135 rows. The three databases share a local SQL Server service. Do not change server-wide settings or run destructive operations against master or the baseline.

[Completion and counts](reports/final_completion_report.md) · [Architecture](docs/architecture.md) · [Operations](docs/operations.md) · [Diagram](docs/commerce.svg) · [Dictionary](docs/dictionary.md) · [Cardinalities](docs/relationships.md) · [Edge cases](docs/edge_manifest.md) · [Validation](reports/validation_results.md) · [Security](reports/security_audit.md) · [Progress](reports/phase1_progress.md)
