# SQL Mastery · curriculum architecture

854 independently identified topics in 22 modules have 2,020 direct prerequisite links. The schedule has **1,809 unique sets and 65,364 planned questions**. Only Module 1 is released. Totals include deferred work. Nine orientation topics are tracked separately.

## Allocation ledger

| Set class | Unique sets | Planned questions |
|---|---:|---:|
| Individual | 854 | 27,452 |
| Cumulative · 2 | 433 | 17,140 |
| Cumulative · 4 | 219 | 8,684 |
| Cumulative · 8 | 117 | 4,656 |
| Cumulative · 16 | 60 | 2,392 |
| Cumulative · 32 | 30 | 1,200 |
| Cumulative · 64 | 13 | 520 |
| Cumulative · 128 | 7 | 280 |
| Cumulative · 256 | 3 | 120 |
| Cumulative · 512 | 2 | 80 |
| Module | 22 | 880 |
| Revisit | 1 | 40 |
| Cross | 21 | 840 |
| Revision | 21 | 840 |
| Enterprise | 6 | 240 |
| **Total** | **1,809** | **65,364** |

The 884 unique cumulative sets account for 35,072 slots. The other mixed sets add 2,840. Each band receives 16,341 slots across the whole plan. The arithmetic counts an integrated question once even when it touches multiple topics.

| Per concept | Concepts | Slots |
|---:|---:|---:|
| 12 | 66 | 792 |
| 16 | 91 | 1,456 |
| 20 | 99 | 1,980 |
| 24 | 42 | 1,008 |
| 32 | 3 | 96 |
| 40 | 553 | 22,120 |

## Checkpoint reconciliation

| Width | Full course blocks | Course remainder | Module remainders | Obligations |
|---:|---:|---:|---:|---:|
| 2 | 427 | 0 | 12 | 439 |
| 4 | 213 | 1 | 19 | 233 |
| 8 | 106 | 1 | 21 | 128 |
| 16 | 53 | 1 | 21 | 75 |
| 32 | 26 | 1 | 17 | 44 |
| 64 | 13 | 1 | 1 | 15 |
| 128 | 6 | 1 | 0 | 7 |
| 256 | 3 | 1 | 0 | 4 |
| 512 | 1 | 1 | 0 | 2 |

The 947 obligations share 884 sets. The allocation ledger charges each set once to its smallest width. A 512-wide remainder can therefore be funded under a smaller width. Full blocks follow the uninterrupted sequence at every power of two through 512. At each module exit, also close the final local remainder at each width no larger than that module. The module assessment covers the entire short module at larger widths. A one-topic remainder retains the immediately preceding topic as context. Exact membership matches share a set ID and all coverage tags. The focus field identifies the actual remainder. Full blocks have empty focus. Future generation must meet these tags collectively.

## Data readiness

| Classification | Concepts | Share |
|---|---:|---:|
| Fully supported | 470 | 55.04% |
| Partially supported | 55 | 6.44% |
| Requires additional controlled fixtures | 41 | 4.80% |
| Unavailable on detected edition or build | 28 | 3.28% |
| Requires an isolated laboratory exercise | 260 | 30.44% |

Strict coverage is 470/854 or **55.04%**. This measures direct support on the existing baseline and ordinary writable copy, excluding dedicated labs, partial evidence, fixture needs and incompatible features. The mapping touches all 62 tables and all 56 Phase 1 edge references. A topic can be fully supported without its entire prerequisite path being ready. 850 sets have no direct gate. This is not an executable-question count.

## Required environments and fixtures

The [coverage matrix](database_coverage_matrix.csv) resolves every ID to objects, fields, links, boundaries and a future scenario. Logical links describe business associations or deliberate independent populations. Physical arrows are catalog foreign keys. Edge IDs identify relevant witness families in the [index](edge_index.md). Empty lists mean the separately specified boundary is needed. The readiness code identifies the principal gating requirement.

| Code | Topics | Target | Evidence or required controls |
|---|---:|---|---|
| ready | 457 | SiriusCommerce | Existing records, metadata and typed scalar inputs |
| write | 13 | SiriusCommercePractice | Rollback-bounded note mutations or isolated disposable rows, verify state before and after |
| session | 5 | SiriusCommercePractice | Separate connection with known initial options and cleanup on disconnect |
| ddl | 94 | SiriusCommerceLab | Disposable sandbox objects with one valid and one rejected operation, then remove objects |
| instance | 24 | Separate disposable SQL Server lab | Independent disposable SQL Server instance, private files and explicit authorization for administrative operations |
| isodb | 3 | Separate disposable SQL Server lab | Two coordinated test sessions on an independent database with the designated isolation option |
| multi | 30 | SiriusCommerceLab | Two test connections, bounded lock waits, conflicting and nonconflicting schedules, explicit cleanup |
| index | 24 | SiriusCommerceLab | Scratch copy of representative rows with contrasting access paths, before and after measurements |
| partition | 8 | SiriusCommerceLab | Disposable aligned tables, dedicated partition function and scheme, empty and populated ranges |
| trace | 6 | Separate disposable SQL Server lab | Authorized isolated monitoring workload and redacted diagnostics with a defined observation interval |
| qs | 4 | SiriusCommercePractice | Writable Query Store, repeated parameter distributions and a reversible isolated test query |
| work | 38 | SiriusCommercePractice | Repeatable workload, controlled parameter skew and resource budget, no guaranteed plan operator |
| security | 16 | SiriusCommerceLab | Disposable schema and two non-login principals with deliberately unequal grants, no real identities |
| history | 7 | SiriusCommerceLab | Scratch dimension and history copy with adjacent versions, corrections and open intervals |
| pipeline | 9 | SiriusCommerceLab | Isolated raw and target copies with deterministic replay, rejected rows and interrupted batch |
| file | 5 | Separate disposable SQL Server lab | Authorized local synthetic file and restricted disposable import or export path |
| client | 8 | Separate disposable SQL Server lab | Isolated client harness and disposable database with synthetic data only |
| memory | 2 | Separate disposable SQL Server lab | Dedicated memory-optimized filegroup and tightly bounded memory allocation |
| ledger | 1 | Separate disposable SQL Server lab | Disposable ledger database with independent test digest retention |
| tracking | 1 | Separate disposable SQL Server lab | Independent database with change retention and synchronized test clients |
| filestream | 2 | Separate disposable SQL Server lab | FILESTREAM-enabled disposable instance with private synthetic files |
| assembly | 1 | SiriusCommerceLab | Read-only metadata for a trusted test assembly or supplied catalog snapshot |
| graph | 5 | SiriusCommerceLab | Disposable graph nodes, directed edges, alternative routes and isolated vertices |
| tree | 2 | SiriusCommerceLab | Scratch hierarchyid tree with two siblings and one movable subtree |
| xmlLab | 3 | SiriusCommerceLab | Scratch XML column with typed and untyped versions and repeated elements |
| jsonlab | 1 | SiriusCommerceLab | Dedicated 17.x lab with native documents and confirmed JSON index capability before use |
| fuzzy | 4 | Deferred compatible SQL Server lab | Current build returns error 195 for fuzzy functions. Recheck a supported build and preview policy |
| edition | 17 | Deferred compatible SQL Server lab | Express edition restriction. Require a separate edition supporting the named capability |
| preview | 1 | Deferred compatible SQL Server lab | Preview features disabled. Require separate compatible preview-enabled sandbox |
| fts | 7 | Separate disposable SQL Server lab | Full-text component absent here. Require a separately provisioned test catalog and token corpus |
| external | 1 | Separate disposable SQL Server lab | Edition-compatible external reader and local synthetic file set, preflight connector availability |
| volume | 1 | SiriusCommerce | Synthetic boundary metadata or controlled scale test beyond the current integer count range |
| cycle | 1 | SiriusCommerceLab | Disconnected hierarchy with cycle and depth-limit controls outside the protected staff tree |
| model | 1 | SiriusCommerceLab | Controlled overlapping candidate keys with a non-key determinant |
| tokens | 3 | SiriusCommerceLab | Delimited values with repeated, empty, leading and trailing tokens |
| json | 4 | SiriusCommerceLab | Native and text JSON copies with nested arrays, null members and path mismatches |
| xml | 2 | SiriusCommerceLab | Repeated XML siblings and namespace variants absent from the audit sample |
| spatial | 4 | SiriusCommerceLab | Synthetic coordinates, polygons, shared boundaries and mixed reference systems |
| vector | 5 | SiriusCommerceLab | Deterministic fixed-dimension synthetic embeddings with known nearest pairs |
| pairs | 1 | SiriusCommerceLab | Adjudicated match and nonmatch labels for similar synthetic customers |
| weight | 1 | SiriusCommerceLab | Time-bounded bridge weights including incomplete and invalid allocations |
| snap | 2 | SiriusCommerceLab | Regular stock snapshots including missing dates and no-change days |
| cost | 1 | SiriusCommerceLab | Historical realized unit and fulfillment costs linked to sold lines |
| budget | 1 | SiriusCommerceLab | Monthly targets at a stated grain including zero targets |
| experiment | 3 | SiriusCommerceLab | Seeded randomized assignments, exposure timestamps, controls and post-assignment outcomes |
| spend | 1 | SiriusCommerceLab | Realized campaign expenditure and an explicit allocation contract |
| expiry | 1 | SiriusCommerceLab | Cart expiry policy and last interaction timestamps near the cutoff |
| points | 1 | SiriusCommerceLab | Earn, spend, expiry and reversal records plus point valuation |
| plans | 1 | SiriusCommerceLab | Upgrades, downgrades and reactivation events with historical pricing |
| stocktime | 1 | SiriusCommerceLab | Timestamped stock reservations and releases between quarterly postings |
| sla | 1 | SiriusCommerceLab | Priority, service calendar and response deadline policy |
| labels | 4 | SiriusCommerceLab | Independently adjudicated positive, negative and unresolved payment outcomes |
| schedule | 1 | SiriusCommerceLab | Expected rosters, holidays and authorized absences |
| recommend | 1 | SiriusCommerceLab | Chronological holdout, eligible product set and evaluation horizon |
| privacy | 1 | SiriusCommerceLab | Synthetic small and complementary cells with a disclosure threshold |
| newbuild | 6 | Deferred compatible SQL Server lab | Local binding failed with error 195. Require a verified supporting SQL Server build before release |
| policy | 1 | SiriusCommerceLab | Fictional policy metadata snapshot only, no real logins or credentials |
| type | 3 | SiriusCommerceLab | A typed scratch column with contrasting values and an explicit conversion failure |
| shape | 2 | SiriusCommerceLab | Small wide measure matrix with missing cells and asymmetric column pairs |

### Unavailable on detected edition or build

- **fuzzy** · EDIT_DISTANCE (TS-EDIT_DISTANCE), EDIT_DISTANCE_SIMILARITY (TS-EDIT_DISTANCE_SIMILARITY), JARO_WINKLER_DISTANCE (TS-JARO_WINKLER_DISTANCE), JARO_WINKLER_SIMILARITY (TS-JARO_WINKLER_SIMILARITY)
- **edition** · Optimized locking (TS-OPTLOCK), Online index creation and rebuild (TS-ONLINE), Resumable index operations (TS-RESUMABLE), Adaptive joins (TS-ADAPTIVE), Memory grant feedback (TS-FEEDBACK), Automatic plan correction (TS-AUTOTUNE), Transparent data encryption (TS-TDE), Backup compression (TS-BACKUPZIP), Backup encryption (TS-BACKUPCRYPT), Accelerated database recovery (TS-ADR), SQL Server Agent jobs (TS-AGENT), Availability groups and failover (TS-HA), Log shipping (TS-SHIPPING), Replication publishing (TS-REPLICATION), Change data capture (TS-CDC), Service Broker queues (TS-BROKER), Resource Governor (TS-RESOURCE)
- **preview** · Approximate vector search and vector indexes (TS-VECTORSEARCH)
- **newbuild** · ANY_VALUE (TS-ANY_VALUE), MEDIAN aggregate (TS-MEDIANFN), QUANTILE (TS-QUANTILE), APPROX_MEDIAN (TS-APPROX_MEDIAN), APPROX_QUANTILE (TS-APPROX_QUANTILE), SESSION_ID (TS-SESSION_ID)

### Partially supported

- **work** · Estimated execution plans (TS-EST), Actual execution plans (TS-ACTUAL), STATISTICS IO (TS-IO), STATISTICS TIME (TS-TIMING), Table and index scans (TS-SCAN), Index seeks (TS-SEEK), Key and RID lookups (TS-LOOKUP), Nested loops (TS-LOOPS), Merge join algorithm (TS-MERGEJOIN), Hash join algorithm (TS-HASHJOIN), Sort operators (TS-SORT), Stream aggregates (TS-STREAMAGG), Hash aggregates (TS-HASHAGG), Eager and lazy spools (TS-SPOOL), Memory grants (TS-GRANT), Tempdb spills (TS-SPILL), Parallel exchanges and MAXDOP (TS-PARALLEL), Batch mode versus row mode (TS-BATCHMODE), SARGability (TS-SARG), Implicit conversion costs (TS-IMPLICITPLAN), Prefix and substring search plans (TS-LIKEPLAN), Temporal search optimization (TS-DATEPLAN), Cardinality estimation (TS-CE), Statistics histograms (TS-STATS), Density vectors (TS-DENSITY), Skew and correlated predicates (TS-SKEWPLAN), Row goals (TS-GOAL), Equivalent query rewrites (TS-REWRITE), Plan cache and reuse (TS-CACHE), Parameter sniffing (TS-SNIFF), Recompilation (TS-RECOMPILE), Query and table hints (TS-HINTS), Parameter-sensitive plan optimization (TS-PSP), Optional parameter plan optimization (TS-OPPO), Scalar UDF inlining (TS-INLINING), Table variable deferred compilation (TS-DEFERRED), Interleaved execution (TS-INTERLEAVE), Repeatable performance experiments (TS-BENCHMARK)
- **volume** · COUNT_BIG (TS-COUNT_BIG)
- **pairs** · Entity resolution (TS-MATCH)
- **snap** · Periodic snapshots (TS-SNAPSHOTFACT), Inventory turnover (TS-TURNOVER)
- **cost** · Contribution margin (TS-MARGIN)
- **spend** · Campaign return on spend (TS-ROI)
- **expiry** · Basket abandonment (TS-ABANDON)
- **points** · Loyalty liability (TS-LOYALTY)
- **plans** · Subscription movement bridge (TS-CHANGES)
- **stocktime** · Stockout duration (TS-STOCKOUT)
- **sla** · Support SLA compliance (TS-SLA)
- **labels** · Fraud detection performance (TS-FRAUD), Classification confusion matrix (TS-CONFUSION), Precision and recall (TS-PRECISION), Threshold trade-offs and ROC analysis (TS-THRESHOLD)
- **schedule** · Attendance and utilization (TS-ABSENCE)
- **recommend** · Recommendation candidate ranking (TS-RECOMMEND)

### Requires additional controlled fixtures

- **assembly** · ASSEMBLYPROPERTY (TS-ASSEMBLYPROPERTY)
- **fts** · Full-text catalogs and indexes (TS-FULLTEXT), CONTAINS (TS-CONTAINS), FREETEXT (TS-FREETEXT), CONTAINSTABLE (TS-FTTABLE), FREETEXTTABLE (TS-FREETABLE), FULLTEXTCATALOGPROPERTY (TS-FTCAT), Full-text language resources (TS-FTLANG)
- **external** · External table contracts (TS-EXTERNAL)
- **cycle** · Cycle detection (TS-CYCLE)
- **model** · Boyce-Codd normal form (TS-BCNF)
- **tokens** · STRING_SPLIT (TS-STRING_SPLIT), Split ordinal positions (TS-ORDINAL), REGEXP_SPLIT_TO_TABLE (TS-REGEXP_SPLIT_TO_TABLE)
- **json** · JSON_QUERY (TS-JSON_QUERY), Native JSON type (TS-NATIVEJSON), JSON_CONTAINS (TS-JSON_CONTAINS), Array wildcards and WITH ARRAY WRAPPER (TS-JSONWILD)
- **xml** · XML nodes method (TS-XMLNODES), XML namespaces (TS-XMLNS)
- **spatial** · Geometry (TS-GEOMETRY), Geography (TS-GEOGRAPHY), Spatial predicates (TS-SPATIALJOIN), Spatial indexes (TS-SPATIALINDEX)
- **vector** · VECTOR data type (TS-VECTOR), VECTOR_DISTANCE (TS-VECTOR_DISTANCE), VECTOR_NORM (TS-VECTOR_NORM), VECTOR_NORMALIZE (TS-VECTOR_NORMALIZE), VECTORPROPERTY (TS-VECTORPROPERTY)
- **weight** · Bridge weighting (TS-BRIDGEWEIGHT)
- **budget** · Budget variance (TS-BUDGET)
- **experiment** · Campaign incrementality (TS-LIFT), Experimental group balance (TS-ABTEST), Confidence intervals (TS-UNCERTAINTY)
- **privacy** · Small-cell disclosure controls (TS-PRIVACY)
- **policy** · LOGINPROPERTY (TS-LOGINPROPERTY)
- **type** · UNIQUEIDENTIFIER (TS-UUID), SQL_VARIANT (TS-VARIANT), SQL_VARIANT_PROPERTY (TS-SQL_VARIANT_PROPERTY)
- **shape** · UNPIVOT (TS-UNPIVOT), Multi-measure reshaping (TS-TRANSPOSE)

## Source and version policy

The target is the measured SQL Server 2025 Express build at compatibility 170. Version tags indicate a relevant feature family, not a promise that every option works at that historical minimum. Check the target build and flags before release. The [Microsoft edition matrix](https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2025?view=sql-server-ver17) governs edition exclusions. The [17.x release overview](https://learn.microsoft.com/en-us/sql/sql-server/what-s-new-in-sql-server-2025?view=sql-server-ver17) and [regex reference](https://learn.microsoft.com/en-us/sql/relational-databases/regular-expressions/overview?view=sql-server-ver17) inform feature-specific gates. The [function index](https://learn.microsoft.com/en-us/sql/t-sql/functions/functions?view=sql-server-ver17), [aggregate list](https://learn.microsoft.com/en-us/sql/t-sql/functions/aggregate-functions-transact-sql?view=sql-server-ver17), [system functions](https://learn.microsoft.com/en-us/sql/t-sql/functions/system-functions-transact-sql?view=sql-server-ver17), [metadata functions](https://learn.microsoft.com/en-us/sql/t-sql/functions/metadata-functions-transact-sql?view=sql-server-ver17), [JSON functions](https://learn.microsoft.com/en-us/sql/t-sql/functions/json-functions-transact-sql?view=sql-server-ver17) and [date/time reference](https://learn.microsoft.com/en-us/sql/t-sql/functions/date-and-time-data-types-and-functions-transact-sql?view=sql-server-ver17) span several products and releases. Local negative probes override broad catalog listings. Full-text support is absent from this installation despite edition eligibility. Preview and component-dependent work stays gated.

## Reproduction

Run the following offline from the project root after changing the curated topic, mapping or readiness files under scripts. The first command compiles the data. The second runs the structural checks before producing the summary and sequence.

    .\.venv\Scripts\python scripts/curriculum.py
    .\.venv\Scripts\python scripts/describe_curriculum.py

JSON is authoritative. The inventory CSV mirrors it, with JSON in nested cells and a protective apostrophe before formula-like prefixes such as @@. The dependency object maps each stable topic key to its direct prerequisites. A mixed-set hash identifies its ordered members, and reserved final IDs identify the six business portfolios. Keep frozen IDs when editing labels. An amended membership creates a new mixed-set version.
