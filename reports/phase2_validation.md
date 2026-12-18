# Phase 2 verification

## Phase 1 gate · 18 December 2026

SQLEXPRESS02 reported SQL Server 17.0.1000.7 Express Edition x64 and compatibility 170. All three databases were online with the correct extended ownership marker, 62 user tables, 225 constraints, 2 views and a sequence. TRUSTWORTHY and cross-database chaining were off. The baseline was READ_ONLY with read-only Query Store, MAXDOP 2 and PREVIEW_FEATURES 0. The two writable copies remain independently writable.

| Database | Access | Data allocated MiB | Used data MiB | Log allocated MiB | Active log MiB |
|---|---|---:|---:|---:|---:|
| SiriusCommerce | read only | 520 | 468.375 | 648 | 44.422 |
| SiriusCommercePractice | read/write | 520 | 468.375 | 648 | 44.715 |
| SiriusCommerceLab | read/write | 520 | 468.375 | 648 | 44.691 |

File allocation totals 3,504 MiB. Used data totals 1,405.125 MiB. Active log readings from the log space DMV are transient. Figures exclude backups and tempdb.

Effective permission probes under each of the three test users in each database showed Analyst can read orders only among the tested operations. Practitioner additionally has update permission. Experimenter additionally has database CREATE TABLE and ALTER on sandbox. None has ALTER on sales or database CONTROL. The read-only flag takes precedence over grants. The existing Windows account is a sysadmin and can override protections. The role designs are identical across copies. Separation of Practice and Lab by activity is an operating convention. No permissions changed.

The existing regression suite rechecked every baseline table count against the saved standard report (4,936,135 total), 20 business rules, 56 edge witnesses, column types, key links, constraint trust, migration guards, seed evidence, SVG topology and dictionary. All 80 passed in 27.47 seconds. The live model matched 273 columns and 77 foreign keys across 12 project schemas. This is an integrity and coverage check, not a byte-level historical comparison. No copy was reset.

## SQLEXPRESS03 incident review

Historical project logs show creation at 19:42:12, successful sealing at 19:43:37, verified backup at 19:43:55 and completed recovery tests at 19:44:41. The archived standard report records the original 4,936,135 rows. The Phase 1 progress and audit records describe a newer 19:46:33 creation time, 67 tables, no ownership marker, writable state and a separate sibling database. That combination supports replacement rather than a missed read-only setting alone. No process identity or authoritative DDL audit trail is available in the project. Attribution remains unresolved. No connection to 03 was made in this review. Retain the launcher checks and stop on unexpected ownership, instance or access mode.

## Feature checks

The deployed engine bound regex scalar and table functions, CURRENT_DATE, double-pipe concatenation, BASE64_ENCODE, native JSON, JSON aggregates, JSON array wildcard wrapping, vector distance, PRODUCT, GENERATE_SERIES and bigint date arithmetic with datetime2. The fuzzy matching representatives EDIT_DISTANCE and JARO_WINKLER_SIMILARITY returned error 195. Full-text installation and HADR reported zero. The edition matrix and live configuration govern availability separately. Local binding is not certification of production readiness.

## Curriculum verification

The local 17.x server also accepted JSON_CONTAINS on native JSON. All four fuzzy functions, SESSION_ID, ANY_VALUE, MEDIAN, QUANTILE, APPROX_MEDIAN and APPROX_QUANTILE returned error 195 in the probes. These identifiers stay gated even where newer or cross-product references list them. Median analysis using supported percentile techniques remains separate. The curriculum summary links to official Microsoft references.

The offline checks in scripts/check_curriculum.py passed. They independently enumerate every power-of-two course block and module remainder, verify release order and content membership, check forward and reverse mappings, enforce a unique set for each membership list and match counts to the four bands. Every direct dependency points to an earlier position, proving acyclicity. All 863 IDs have individual, cumulative and revision coverage. There are 2,192 unique directed prerequisite links. All 62 project tables and 56 edge references appear. Columns and physical relationships resolve to the verified Phase 1 model. Missing features are compared with a separate blocked list. These checks establish structural consistency, not empirical feasibility for every future task.

957 coverage obligations resolve to 896 unique cumulative sets after shared membership is reconciled. Singleton tails include one previous topic for context. The 1,829 unique sets reserve 66,292 slots, evenly divided into 16,573 per band. Broad cumulative sets require integrated requirements. Check feasibility and coverage at generation time, particularly for 256 and 512 topics.

JSON and CSV records match including nested values. Two consecutive compilations had matching SHA-256 digests for all nine curriculum files. Automated content checks reject exercise fields, interrogative prompts and reference query patterns. Human-readable materials contain planning rules and objectives only. No exercises, solutions, evaluator or frontend were created.

Security checks passed on project content and Git history. Only two named curriculum CSV exports are exempted from both ignore lists. Other CSV files, credentials, logs, backups and runtime artifacts remain excluded. No remote upload was requested for Phase 2.
