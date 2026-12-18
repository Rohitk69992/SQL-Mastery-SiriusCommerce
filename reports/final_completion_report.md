# Phase 1 completion · 18 December 2026

**Ready on lpc:.\SQLEXPRESS02.** SSMS 22.10.12210.168 successfully executed scripts/connection.sql against SiriusCommerce and returned READ_ONLY and Shared memory. Use Database Engine, Windows Authentication, mandatory encryption and Trust server certificate for this local endpoint. See [connection settings](../README.md) and [reset procedures](../docs/operations.md).

| Verified property | Result |
|---|---|
| SQL Server | 17.0.1000.7 Express Edition x64, compatibility 170 |
| Dataset | Standard, seed 731, 4,936,135 rows per copy |
| Load duration | 54.12 seconds including name generation, load and columnstore, excluding validation and backup |
| Catalog | 12 business schemas, 62 user tables, 273 columns, 2 views, 1 sequence |
| Foreign keys | 77 total, 10 unique and 67 nonunique child keys, including 8 nullable and 2 self-referencing links |
| Constraints | 225 total, comprising 62 primary, 77 foreign, 47 unique, 37 check and 2 default |
| Indexes | 62 clustered, 97 nonclustered rowstore and 1 nonclustered columnstore |
| Baseline allocation | 520 MiB data plus 648 MiB log, 1,168 MiB total. About 468 MiB of data file used at inspection |
| Verified backup | SiriusCommerce_e1469cbe432e4271b34f89733c956feb.bak, SQL Server recorded 491,288,576 bytes |
| Writable copies | SiriusCommercePractice and SiriusCommerceLab, each restored, tested, reset and recounted |
| Regression | 80 passed in 21.04 seconds, including 56 edge probes and 20 business checks |
| Git | Local main branch, checkpointed implementation, no remote or push |

## Verification and limits

A through F passed on the final deployment. The migration refuses existing databases and rejected invalid FK, duplicate, check and NULL inserts in testing. DBCC CHECKDB and CHECKCONSTRAINTS succeeded. Two small seed 731 builds had 82,786 rows and identical ordered SHA-256 results across all tables. Seed 732 produced 83,314 rows and a different digest. The standard build followed these checks. Large was tested for scale arithmetic, key boundaries and a 1.5-million-row hash calculation. A full large database was not generated.

The original directory was empty. No Antigravity code existed. A concurrent change replaced the first baseline on SQLEXPRESS03 before final verification. Leave that instance alone, including the earlier project copies and backup. All final steps used SQLEXPRESS02. No outstanding blocker was observed. The current Windows account is a sysadmin and can override read-only protections. Local backups share the same disk. Resource checks cover free space and configured limits, not measured peak memory. Historical events are sampled and inventory dispatches are consolidated quarterly. No educational questions, answer keys or validator were created.

[Security audit](security_audit.md) · [Validation evidence](validation_results.md) · [Design](../docs/architecture.md) · [Edge manifest](../docs/edge_manifest.md) · [Full ER diagram](../docs/commerce.svg) · [Dictionary](../docs/dictionary.md)

## Verified row counts per database

| Table | Rows |
|---|---:|
| analytics.AppEvents | 500,000 |
| analytics.AuditLogs | 12,000 |
| analytics.CustomerEvents | 45,000 |
| catalog.Attributes | 2 |
| catalog.AttributeValues | 28,800 |
| catalog.Brands | 55 |
| catalog.Categories | 64 |
| catalog.PriceHistory | 40,000 |
| catalog.Products | 20,000 |
| catalog.Reviews | 100,000 |
| catalog.Variants | 24,000 |
| core.Addresses | 120,000 |
| core.Customers | 100,000 |
| core.LoyaltyAccounts | 11,112 |
| core.LoyaltyTransactions | 26,490 |
| core.Markets | 6 |
| core.Preferences | 20,000 |
| core.SegmentHistory | 125,000 |
| core.Segments | 4 |
| finance.Currencies | 6 |
| finance.ExchangeRates | 576 |
| finance.Invoices | 249,000 |
| finance.PaymentMethods | 4 |
| finance.Payments | 324,000 |
| finance.PaymentTransactions | 348,000 |
| finance.Refunds | 12,530 |
| hr.Attendance | 25,000 |
| hr.Departments | 8 |
| hr.Employees | 5,000 |
| hr.SalaryHistory | 10,000 |
| inventory.Inventory | 24,000 |
| inventory.Movements | 428,490 |
| inventory.PurchaseOrderItems | 24,000 |
| inventory.PurchaseOrders | 24,000 |
| inventory.SupplierProducts | 25,000 |
| inventory.Suppliers | 1,000 |
| inventory.Warehouses | 13 |
| logistics.Providers | 3 |
| logistics.ShipmentItems | 6,000 |
| logistics.Shipments | 249,000 |
| logistics.TrackingEvents | 16,000 |
| marketing.Campaigns | 30 |
| marketing.Coupons | 30 |
| marketing.Interactions | 500,000 |
| marketing.Redemptions | 33,081 |
| sales.Cancellations | 36,000 |
| sales.CartItems | 30,804 |
| sales.Carts | 9,677 |
| sales.OrderItems | 958,406 |
| sales.Orders | 300,000 |
| sales.Plans | 3 |
| sales.ReturnItems | 12,530 |
| sales.Returns | 12,530 |
| sales.StatusHistory | 30,000 |
| sales.SubscriptionHistory | 17,142 |
| sales.Subscriptions | 14,285 |
| sandbox.Notes | 1 |
| staging.Batches | 1 |
| staging.RawRecords | 6 |
| support.FraudAlerts | 9,000 |
| support.Messages | 18,102 |
| support.Tickets | 10,344 |
| **Total** | **4,936,135** |
