# ORDER BY

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC.

## Basic

### Q001 — Carrier scans — Event Type register

**Difficulty** · Basic

**Source** · `logistics.TrackingEvents` · `Id int` · `ScannedAt datetime2(0)` · `EventType nvarchar(30)`

**Problem** · Write a query. Use individual scans regardless of parcel count. Prepare the complete review file. Priority — EventType forward database collation order. Rows equal on all priorities may appear in either order.

**Expected output** · EventType → ScannedAt → Id

### Q002 — Voucher terms — Percent Off register

**Difficulty** · Basic

**Source** · `marketing.Coupons` · `Id int` · `CampaignId int` · `PercentOff int`

**Problem** · Write a query. An offered discount need never be redeemed. Prepare the complete review file. Priority — PercentOff descending. Rows equal on all priorities may appear in either order.

**Expected output** · PercentOff → CampaignId → Id

### Q003 — Sourcing directory — Lead Days register

**Difficulty** · Basic

**Source** · `inventory.Suppliers` · `Id int` · `MarketId int` · `LeadDays int`

**Problem** · Write a query. The population is the supplier directory, independent of its product offers. Prepare the complete review file. Priority — LeadDays descending. Rows equal on all priorities may appear in either order.

**Expected output** · LeadDays → MarketId → Id

### Q004 — Risk review — Raised At register

**Difficulty** · Basic

**Source** · `support.FraudAlerts` · `Id int` · `Score int` · `RaisedAt datetime2(0)` · `ReviewedBy int NULL`

**Problem** · Write a query. An alert is evidence of a flag only. Prepare the complete review file. Priority — RaisedAt earliest first. Rows equal on all priorities may appear in either order.

**Expected output** · RaisedAt → Score → ReviewedBy → Id

### Q005 — Reward postings — Posted At register

**Difficulty** · Basic

**Source** · `core.LoyaltyTransactions` · `Id int` · `Points int` · `PostedAt datetime2(0)`

**Problem** · Write a query. Posted points measure activity before subsequent returns. Prepare the complete review file. Priority — PostedAt latest first. Rows equal on all priorities may appear in either order.

**Expected output** · PostedAt → Points → Id

### Q006 — Application telemetry — Occurred At register

**Difficulty** · Basic

**Source** · `analytics.AppEvents` · `Id int` · `CustomerId int NULL` · `OccurredAt datetimeoffset(3)` · `EventType nvarchar(32)`

**Problem** · Write a query. Anonymous activity remains in scope. Prepare the complete review file. Priority — OccurredAt earliest first. Rows equal on all priorities may appear in either order.

**Expected output** · OccurredAt → EventType → CustomerId → Id

### Q007 — Service queue — Agent ID register

**Difficulty** · Basic

**Source** · `support.Tickets` · `Id int` · `AgentId int NULL` · `Subject nvarchar(90)`

**Problem** · Write a query. Keep unresolved and unassigned tickets in scope. Prepare the complete review file. Priority — AgentId ascending (NULLs first). Rows equal on all priorities may appear in either order.

**Expected output** · AgentId → Subject → Id

### Q008 — Contract terms — Plan ID register

**Difficulty** · Basic

**Source** · `sales.Subscriptions` · `Id int` · `PlanId int` · `EndedAt datetime2(0) NULL`

**Problem** · Write a query. Include contracts without an end date. Prepare the complete review file. Priority — PlanId descending. Rows equal on all priorities may appear in either order.

**Expected output** · PlanId → EndedAt → Id

## Intermediate

### Q009 — Import audit — Raw Customer register

**Difficulty** · Intermediate

**Source** · `staging.RawRecords` · `Id int` · `RawDate nvarchar(40) NULL` · `RawCustomer nvarchar(40) NULL` · `RawStatus nvarchar(40) NULL`

**Problem** · Write a query. Keep invalid and padded input in its stored form. Create a handoff where display columns and processing priorities are independent. Priority — RawCustomer forward database collation order (NULLs first), then RawDate forward database collation order (NULLs first). Rows equal on all priorities may appear in either order.

**Expected output** · RawCustomer → RawDate → RawStatus → Id

### Q010 — Return intake — Received At register

**Difficulty** · Intermediate

**Source** · `sales.Returns` · `Id int` · `ReceivedAt datetime2(0)` · `Reason nvarchar(60)`

**Problem** · Write a query. Use return headers independent of refund amount. Create a handoff where display columns and processing priorities are independent. Priority — ReceivedAt latest first, then Reason forward database collation order. Rows equal on all priorities may appear in either order.

**Expected output** · ReceivedAt → Reason → Id

### Q011 — Tender attempts — Amount register

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `Id int` · `MethodId int` · `Amount decimal(19,2)` · `Status nvarchar(16)`

**Problem** · Write a query. Retain failed attempts alongside captures. Create a handoff where display columns and processing priorities are independent. Priority — Amount descending, then Status forward database collation order. Rows equal on all priorities may appear in either order.

**Expected output** · Amount → Status → MethodId → Id

### Q012 — Warehouse postings — Inventory ID register

**Difficulty** · Intermediate

**Source** · `inventory.Movements` · `Id int` · `InventoryId int` · `Reason nvarchar(20)` · `QtyDelta int`

**Problem** · Write a query. Preserve the posting grain even for consolidated dispatches. Create a handoff where display columns and processing priorities are independent. Priority — InventoryId ascending, then QtyDelta ascending. Rows equal on all priorities may appear in either order.

**Expected output** · InventoryId → QtyDelta → Reason → Id

### Q013 — Service transcript — Ticket ID register

**Difficulty** · Intermediate

**Source** · `support.Messages` · `Id int` · `TicketId int` · `FromAgent bit`

**Problem** · Write a query. A ticket may contribute multiple replies. Create a handoff where display columns and processing priorities are independent. Priority — TicketId descending, then FromAgent descending. Rows equal on all priorities may appear in either order.

**Expected output** · TicketId → FromAgent → Id

### Q014 — Category tree — Parent ID register

**Difficulty** · Intermediate

**Source** · `catalog.Categories` · `Id int` · `Label nvarchar(70)` · `ParentId int NULL`

**Problem** · Write a query. Include top-level nodes. Create a handoff where display columns and processing priorities are independent. Priority — ParentId ascending (NULLs first), then Label forward database collation order. Rows equal on all priorities may appear in either order.

**Expected output** · ParentId → Label → Id

### Q015 — Issued bills — Issued At register

**Difficulty** · Intermediate

**Source** · `finance.Invoices` · `Id int` · `IssuedAt datetime2(0)` · `Amount decimal(19,2)`

**Problem** · Write a query. Invoice value belongs to the bill irrespective of the number of payments. Create a handoff where display columns and processing priorities are independent. Priority — IssuedAt earliest first, then Amount descending. Rows equal on all priorities may appear in either order.

**Expected output** · IssuedAt → Amount → Id

### Q016 — Shift records — Work Date register

**Difficulty** · Intermediate

**Source** · `hr.Attendance` · `Id int` · `WorkDate date` · `MinutesWorked int`

**Problem** · Write a query. Only recorded shifts count as observations. Create a handoff where display columns and processing priorities are independent. Priority — WorkDate latest first, then MinutesWorked ascending. Rows equal on all priorities may appear in either order.

**Expected output** · WorkDate → MinutesWorked → Id

## Advanced

### Q017 — Feedback — Submitted At register

**Difficulty** · Advanced

**Source** · `catalog.Reviews` · `Id int` · `OrderItemId int` · `Rating int` · `SubmittedAt datetime2(0)`

**Problem** · Write a query. A score remains a review even without a comment. Produce an export respecting each priority only within a tie on all earlier priorities. Suppress SubmittedAt in the delivered columns. Priority — SubmittedAt earliest first, then Rating ascending, then OrderItemId descending. Rows equal on all priorities may appear in either order.

**Expected output** · Rating → Id

### Q018 — Processor activity — Occurred At register

**Difficulty** · Advanced

**Source** · `finance.PaymentTransactions` · `Id int` · `EventType nvarchar(16)` · `Amount decimal(19,2)` · `OccurredAt datetime2(0)`

**Problem** · Write a query. An authorization and a capture can relate to one tender. Produce an export respecting each priority only within a tie on all earlier priorities. Priority — OccurredAt latest first, then Amount descending, then EventType reverse database collation order. Rows equal on all priorities may appear in either order.

**Expected output** · OccurredAt → Amount → EventType → Id

### Q019 — Supply offers — Id register

**Difficulty** · Advanced

**Source** · `inventory.SupplierProducts` · `Id int` · `SupplierId int` · `ProductId int`

**Problem** · Write a query. A product can have competing quotes. Produce an export respecting each priority only within a tie on all earlier priorities. Priority — Id descending, then ProductId ascending, then SupplierId ascending. Rows equal on all priorities may appear in either order.

**Expected output** · Id → ProductId → SupplierId

### Q020 — Checkout audit — Customer ID register

**Difficulty** · Advanced

**Source** · `sales.Orders` · `Id int` · `CustomerId int` · `Status nvarchar(16)` · `Total decimal(19,2)`

**Problem** · Write a query. A checkout is recorded even if it never becomes a captured payment. Produce an export respecting each priority only within a tie on all earlier priorities. Priority — CustomerId ascending, then Status reverse database collation order, then Total descending. Rows equal on all priorities may appear in either order.

**Expected output** · CustomerId → Status → Id

### Q021 — Parcel handoff — Provider ID register

**Difficulty** · Advanced

**Source** · `logistics.Shipments` · `Id int` · `ProviderId int` · `ShippedAt datetime2(0)` · `DeliveredAt datetime2(0) NULL`

**Problem** · Write a query. Each shipment carries its own delivery timeline. Produce an export respecting each priority only within a tie on all earlier priorities. Suppress ProviderId in the delivered columns. Priority — ProviderId descending, then DeliveredAt earliest first (NULLs first), then ShippedAt latest first. Rows equal on all priorities may appear in either order.

**Expected output** · DeliveredAt → Id

### Q022 — Inbound planning — Received On register

**Difficulty** · Advanced

**Source** · `inventory.PurchaseOrders` · `Id int` · `WarehouseId int` · `DueOn date` · `ReceivedOn date`

**Problem** · Write a query. A purchase header can cover several intake lines. Produce an export respecting each priority only within a tie on all earlier priorities. Priority — ReceivedOn earliest first, then DueOn earliest first, then WarehouseId ascending. Rows equal on all priorities may appear in either order.

**Expected output** · ReceivedOn → DueOn → WarehouseId → Id

### Q023 — Variant properties — Variant ID register

**Difficulty** · Advanced

**Source** · `catalog.AttributeValues` · `Id int` · `VariantId int` · `AttributeId int` · `OptionValue nvarchar(50)`

**Problem** · Write a query. An option belongs to a particular variant and attribute. Produce an export respecting each priority only within a tie on all earlier priorities. Suppress VariantId in the delivered columns. Priority — VariantId ascending, then OptionValue forward database collation order, then AttributeId descending. Rows equal on all priorities may appear in either order.

**Expected output** · OptionValue → AttributeId → Id

### Q024 — Currency history — Units Per USD register

**Difficulty** · Advanced

**Source** · `finance.ExchangeRates` · `Id int` · `CurrencyId int` · `EffectiveOn date` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. Rates express local units per USD. Produce an export respecting each priority only within a tie on all earlier priorities. Priority — UnitsPerUSD descending, then CurrencyId ascending, then EffectiveOn latest first. Rows equal on all priorities may appear in either order.

**Expected output** · UnitsPerUSD → CurrencyId → Id

## Edge

### Q025 — Line pricing — Unit Price register

**Difficulty** · Edge cases and logical traps

**Source** · `sales.OrderItems` · `Id int` · `VariantId int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. The recorded discount applies to a line, and unit price is frozen at checkout. Retain every occurrence even when the displayed values match. Suppress UnitPrice in the delivered columns. Priority — UnitPrice ascending. Rows equal on all priorities may appear in either order.

**Expected output** · Id → Qty → VariantId

### Q026 — Stock coverage — Reorder Point register

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Inventory` · `Id int` · `VariantId int` · `WarehouseId int` · `ReorderPoint int`

**Problem** · Write a query. A stock position refers to a variant at a site. Retain every occurrence even when the displayed values match. Priority — ReorderPoint descending. Rows equal on all priorities may appear in either order.

**Expected output** · Id → WarehouseId → VariantId → ReorderPoint

### Q027 — Market coverage — Zone Name register

**Difficulty** · Edge cases and logical traps

**Source** · `core.Markets` · `Id int` · `Country nvarchar(40)` · `ZoneName nvarchar(64)` · `CurrencyId int`

**Problem** · Write a query. Use registered markets irrespective of customer counts. Retain every occurrence even when the displayed values match. Suppress ZoneName in the delivered columns. Priority — ZoneName reverse database collation order. Rows equal on all priorities may appear in either order.

**Expected output** · Id → CurrencyId → Country

### Q028 — Campaign response — Occurred At register

**Difficulty** · Edge cases and logical traps

**Source** · `marketing.Interactions` · `Id int` · `CustomerId int` · `EventType nvarchar(20)` · `OccurredAt datetime2(0)`

**Problem** · Write a query. Repeated contact with the same buyer is in scope. Retain every occurrence even when the displayed values match. Priority — OccurredAt earliest first. Rows equal on all priorities may appear in either order.

**Expected output** · Id → EventType → CustomerId → OccurredAt

### Q029 — Checkout milestones — Order ID register

**Difficulty** · Edge cases and logical traps

**Source** · `sales.StatusHistory` · `Id int` · `OrderId int` · `Status nvarchar(16)` · `ChangedAt datetime2(0)`

**Problem** · Write a query. Historical transitions remain in scope after a later change. Retain every occurrence even when the displayed values match. Suppress OrderId in the delivered columns. Priority — OrderId descending. Rows equal on all priorities may appear in either order.

**Expected output** · Id → Status → ChangedAt

### Q030 — Staff register — Department ID register

**Difficulty** · Edge cases and logical traps

**Source** · `hr.Employees` · `Id int` · `DepartmentId int` · `ManagerId int NULL` · `LeftOn date NULL`

**Problem** · Write a query. A reporting assignment is part of an employee record. Retain every occurrence even when the displayed values match. Priority — DepartmentId ascending. Rows equal on all priorities may appear in either order.

**Expected output** · Id → ManagerId → LeftOn → DepartmentId

### Q031 — Campaign calendar — Starts On register

**Difficulty** · Edge cases and logical traps

**Source** · `marketing.Campaigns` · `Id int` · `Label nvarchar(80)` · `StartsOn date` · `EndsOn date`

**Problem** · Write a query. A campaign may exist without an interaction. Retain every occurrence even when the displayed values match. Suppress StartsOn in the delivered columns. Priority — StartsOn earliest first. Rows equal on all priorities may appear in either order.

**Expected output** · Id → EndsOn → Label

### Q032 — Catalog pricing — Effective On register

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.PriceHistory` · `Id int` · `ProductId int` · `EffectiveOn date` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Retain superseded quotes. Retain every occurrence even when the displayed values match. Priority — EffectiveOn latest first. Rows equal on all priorities may appear in either order.

**Expected output** · Id → UnitPrice → ProductId → EffectiveOn
