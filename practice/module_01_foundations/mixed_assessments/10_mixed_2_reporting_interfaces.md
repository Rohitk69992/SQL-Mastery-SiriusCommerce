# Mixed 2 · Reporting interfaces

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed.

## Basic

### Q001 — Customer profiles handoff

**Difficulty** · Basic

**Source** · `core.Customers` · `MarketId int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. Prepare a market-level credit review without identifying the customer. Use “CustomerFile” as the source name for all fields in the submitted query. Deliver MarketId, CreditLimit in order under the requested headings.

**Expected output** · Profile MarketId → Profile CreditLimit

### Q002 — Contract terms handoff

**Difficulty** · Basic

**Source** · `sales.Subscriptions` · `PlanId int` · `StartedAt datetime2(0)` · `EndedAt datetime2(0) NULL`

**Problem** · Write a query. The retention tool reads the contract end before the plan and its start. Use “SubscriptionFile” as the source name for all fields in the submitted query. Deliver EndedAt, PlanId, StartedAt in order under the requested headings.

**Expected output** · Contract EndedAt → Contract PlanId → Contract StartedAt

### Q003 — Basket contents handoff

**Difficulty** · Basic

**Source** · `sales.CartItems` · `Id int` · `VariantId int` · `Qty int`

**Problem** · Write a query. A packing label keeps the basket line between its variant and its quantity. Use “CartItemFile” as the source name for all fields in the submitted query. Deliver VariantId, Id, Qty in order under the requested headings.

**Expected output** · Entry VariantId → Entry Id → Entry Qty

### Q004 — Warehouse postings handoff

**Difficulty** · Basic

**Source** · `inventory.Movements` · `Id int` · `Reason nvarchar(20)` · `QtyDelta int`

**Problem** · Write a query. A movement audit must preserve direction and separate postings for one reason. Use “MovementFile” as the source name for all fields in the submitted query. Deliver Reason, Id, QtyDelta in order under the requested headings.

**Expected output** · Posting Reason → Posting Id → Posting QtyDelta

### Q005 — Category tree handoff

**Difficulty** · Basic

**Source** · `catalog.Categories` · `Id int` · `Label nvarchar(70)`

**Problem** · Write a query. Build a category directory without parent details. Use “CategorieFile” as the source name for all fields in the submitted query. Deliver Id, Label in order under the requested headings.

**Expected output** · Family Id → Family Label

## Intermediate

### Q006 — Membership archive handoff

**Difficulty** · Intermediate

**Source** · `core.SegmentHistory` · `SegmentId int` · `ValidFrom datetime2(0)`

**Problem** · Write a query. The segment register needs effective starts. Use “SegmentHistoryFile” as the source name for all fields in the submitted query. Deliver SegmentId, ValidFrom in order under the requested headings.

**Expected output** · SegmentId (membership) → ValidFrom (membership)

### Q007 — Shift records handoff

**Difficulty** · Intermediate

**Source** · `hr.Attendance` · `EmployeeId int` · `WorkDate date` · `MinutesWorked int`

**Problem** · Write a query. Keep zero-minute shifts visible. Use “AttendanceFile” as the source name for all fields in the submitted query. Deliver WorkDate, MinutesWorked, EmployeeId in order under the requested headings.

**Expected output** · WorkDate (shift) → MinutesWorked (shift) → EmployeeId (shift)

### Q008 — Withdrawals handoff

**Difficulty** · Intermediate

**Source** · `sales.Cancellations` · `Id int` · `CancelledAt datetime2(0)` · `Reason nvarchar(60)`

**Problem** · Write a query. Give the cancellation time precedence over the reason. Use “CancellationFile” as the source name for all fields in the submitted query. Deliver CancelledAt, Id, Reason in order under the requested headings.

**Expected output** · CancelledAt (withdrawal) → Id (withdrawal) → Reason (withdrawal)

### Q009 — Checkout audit handoff

**Difficulty** · Intermediate

**Source** · `sales.Orders` · `Id int` · `CustomerId int` · `OrderedAt datetime2(0)`

**Problem** · Write a query. Keep buyer and purchase references separate. Use “OrderFile” as the source name for all fields in the submitted query. Deliver CustomerId, Id, OrderedAt in order under the requested headings.

**Expected output** · CustomerId (checkout) → Id (checkout) → OrderedAt (checkout)

### Q010 — Inbound planning handoff

**Difficulty** · Intermediate

**Source** · `inventory.PurchaseOrders` · `Id int` · `DueOn date` · `ReceivedOn date`

**Problem** · Write a query. Receiving needs a timeline with missing receipts intact. Use “PurchaseOrderFile” as the source name for all fields in the submitted query. Deliver Id, ReceivedOn, DueOn in order under the requested headings.

**Expected output** · Id (purchase) → ReceivedOn (purchase) → DueOn (purchase)

## Advanced

### Q011 — Address register handoff

**Difficulty** · Advanced

**Source** · `core.Addresses` · `MarketId int` · `IsPrimary bit`

**Problem** · Write a query. Produce a privacy-safe primary-address audit. Use “AddresseFile” as the source name for all fields in the submitted query. Deliver MarketId, IsPrimary in order under the requested headings.

**Expected output** · Destination.MarketId → Destination.IsPrimary

### Q012 — Currency history handoff

**Difficulty** · Advanced

**Source** · `finance.ExchangeRates` · `CurrencyId int` · `EffectiveOn date` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. A downstream importer treats a period inside a heading as ordinary text. Use “ExchangeRateFile” as the source name for all fields in the submitted query. Deliver EffectiveOn, CurrencyId, UnitsPerUSD in order under the requested headings.

**Expected output** · Conversion.EffectiveOn → Conversion.CurrencyId → Conversion.UnitsPerUSD

### Q013 — Basket conversion handoff

**Difficulty** · Advanced

**Source** · `sales.Carts` · `Id int` · `CustomerId int` · `ConvertedOrderId int NULL`

**Problem** · Write a query. A cart audit must distinguish conversion identity from basket identity. Use “CartFile” as the source name for all fields in the submitted query. Deliver ConvertedOrderId, Id, CustomerId in order under the requested headings.

**Expected output** · Basket.ConvertedOrderId → Basket.Id → Basket.CustomerId

### Q014 — Campaign response handoff

**Difficulty** · Advanced

**Source** · `marketing.Interactions` · `Id int` · `EventType nvarchar(20)` · `OccurredAt datetime2(0)`

**Problem** · Write a query. A contact log must keep time and event identity while withholding the customer. Use “InteractionFile” as the source name for all fields in the submitted query. Deliver EventType, Id, OccurredAt in order under the requested headings.

**Expected output** · Contact.EventType → Contact.Id → Contact.OccurredAt

### Q015 — Staff register handoff

**Difficulty** · Advanced

**Source** · `hr.Employees` · `Id int` · `ManagerId int NULL` · `HiredOn date`

**Problem** · Write a query. The org chart keeps hiring date but omits names. Use “EmployeeFile” as the source name for all fields in the submitted query. Deliver Id, ManagerId, HiredOn in order under the requested headings.

**Expected output** · Worker.Id → Worker.ManagerId → Worker.HiredOn

## Edge

### Q016 — Product range handoff

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.Products` · `CategoryId int` · `BrandId int`

**Problem** · Write a query. Two models may have matching classification references. Use “ProductFile” as the source name for all fields in the submitted query. Deliver BrandId, CategoryId in order under the requested headings.

**Expected output** · Model_BrandId → Model_CategoryId

### Q017 — Catalog pricing handoff

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.PriceHistory` · `ProductId int` · `EffectiveOn date` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Preserve cent-scale boundary prices. Use “PriceHistoryFile” as the source name for all fields in the submitted query. Deliver UnitPrice, EffectiveOn, ProductId in order under the requested headings.

**Expected output** · Quote_UnitPrice → Quote_EffectiveOn → Quote_ProductId

### Q018 — Pay history handoff

**Difficulty** · Edge cases and logical traps

**Source** · `hr.SalaryHistory` · `Id int` · `EffectiveOn date` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. The payroll exporter reserves the exact heading Id. Use “SalaryHistoryFile” as the source name for all fields in the submitted query. Deliver EffectiveOn, Id, AnnualUSD in order under the requested headings.

**Expected output** · Rate_EffectiveOn → Id → Rate_AnnualUSD

### Q019 — Risk review handoff

**Difficulty** · Edge cases and logical traps

**Source** · `support.FraudAlerts` · `Id int` · `RaisedAt datetime2(0)` · `ReviewedBy int NULL`

**Problem** · Write a query. Keep the alert when no review has been recorded. Use “FraudAlertFile” as the source name for all fields in the submitted query. Deliver ReviewedBy, Id, RaisedAt in order under the requested headings.

**Expected output** · Alert_ReviewedBy → Id → Alert_RaisedAt

### Q020 — Application telemetry handoff

**Difficulty** · Edge cases and logical traps

**Source** · `analytics.AppEvents` · `Id int` · `CustomerId int NULL` · `OccurredAt datetimeoffset(3)`

**Problem** · Write a query. The event archive must preserve anonymous events and original offsets. Use “AppEventFile” as the source name for all fields in the submitted query. Deliver Id, CustomerId, OccurredAt in order under the requested headings.

**Expected output** · Id → Signal_CustomerId → Signal_OccurredAt
