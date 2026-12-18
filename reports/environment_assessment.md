# Environment assessment

Windows 11 Home Single Language x64 10.0.26300, Ryzen 5 5600H, 12 logical CPUs, 13.86 GiB visible RAM, 3.12 GiB free at inspection, 143.3 GiB free on C. Python 3.11.9, Git 2.55.0, sqlcmd, bcp, SSMS 22 Release, Microsoft ODBC 17 and 18 x64 and x86. Empty directory, no dependencies, history or Antigravity material. No system installation.

SQLEXPRESS and SQLEXPRESS01 stopped. SQLEXPRESS02 and SQLEXPRESS03 running, both 17.0.1000.7 Express Edition x64. MSSQLLocalDB available. Selected SQLEXPRESS03, Windows-only authentication, shared memory, TCP disabled in registry. Windows account has sysadmin. No name collisions at inspection. No service, firewall, PostgreSQL or instance configuration changes. Backup folder ACL inspection denied to the desktop user. Use the engine default backup directory via SQL Server.

Gate A passed with sqlcmd -E and pyodbc 5.5.0 (Driver 18, lpc, master, @@SERVICENAME), isolated .venv and pinned requirements.

## Final instance selection
Switched to SQLEXPRESS02 after external name collision on 03. Same SQL version and Windows authentication, TCP disabled in registry, default data and backup locations on C. No SiriusCommerce-prefixed databases existed on 02 at the new preflight. The original 03 results are historical.
