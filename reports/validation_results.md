# Validation log

Gate A passed. The first round below was on SQLEXPRESS03. The second round is the final SQLEXPRESS02 deployment.

- SiriusCommerceSmall, small seed 731: 82786 rows. DBCC CHECKDB and CHECKCONSTRAINTS, all counts, 20 reconciliation checks, 56 edge probes and distribution checks passed.

- SiriusCommerceCheck, small seed 731: 82786 rows. DBCC CHECKDB and CHECKCONSTRAINTS, all counts, 20 reconciliation checks, 56 edge probes and distribution checks passed.

- SiriusCommerceCheck, small seed 732: 83314 rows. DBCC CHECKDB and CHECKCONSTRAINTS, all counts, 20 reconciliation checks, 56 edge probes and distribution checks passed.

- SiriusCommerce, standard seed 731: 4936135 rows. DBCC CHECKDB and CHECKCONSTRAINTS, all counts, 20 reconciliation checks, 56 edge probes and distribution checks passed.

- Gate E passed. SQL error 3906 on baseline write, 229 for analyst on writable clone. Practitioner DML and Experimenter DDL isolated. Both resets removed probes, restored every count and passed CHECKDB.

## Final SQLEXPRESS02 deployment

- SiriusCommerceSmall, small seed 731: 82786 rows. DBCC CHECKDB and CHECKCONSTRAINTS, all counts, 20 reconciliation checks, 56 edge probes and distribution checks passed.

- SiriusCommerceCheck, small seed 731: 82786 rows. DBCC CHECKDB and CHECKCONSTRAINTS, all counts, 20 reconciliation checks, 56 edge probes and distribution checks passed.

- SiriusCommerceCheck, small seed 732: 83314 rows. DBCC CHECKDB and CHECKCONSTRAINTS, all counts, 20 reconciliation checks, 56 edge probes and distribution checks passed.

- SiriusCommerce, standard seed 731: 4936135 rows. DBCC CHECKDB and CHECKCONSTRAINTS, all counts, 20 reconciliation checks, 56 edge probes and distribution checks passed.

- Gate E passed. SQL error 3906 on baseline write, 229 for analyst on writable clone. Practitioner DML and Experimenter DDL isolated. Both resets removed probes, restored every count and passed CHECKDB.
- SSMS 22.10.12210.168 on SQLEXPRESS02. Launched scripts/open_ssms.ps1, confirmed Windows Authentication in SSMS, ran scripts/connection.sql and observed successful grid values SQLEXPRESS02, SiriusCommerce, READ_ONLY, Shared memory.
- Gate F passed. python -m pytest -q returned 80 passed in 21.04s. Schema catalog, SVG nodes and connectors, all columns and edge probes matched. Large tests covered formula bounds and the 1.5M row hash path without full persistence. python audit.py passed. See security_audit.md.
