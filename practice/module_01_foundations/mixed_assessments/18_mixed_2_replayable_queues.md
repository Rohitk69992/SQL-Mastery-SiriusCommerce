# Mixed 2 · Replayable queues

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC.

## Basic

### Q001 — Application telemetry — Event Type delivery

**Difficulty** · Basic

**Source** · `analytics.AppEvents` · `Id int` · `CustomerId int NULL` · `EventType nvarchar(32)`

**Problem** · Write a query. Anonymous activity remains in scope. Build a replayable delivery queue. Priority — EventType reverse database collation order, then CustomerId descending (NULLs last), then Id descending.

**Expected output** · Id → EventType → CustomerId

### Q002 — Variant properties — Variant ID delivery

**Difficulty** · Basic

**Source** · `catalog.AttributeValues` · `Id int` · `VariantId int` · `AttributeId int` · `OptionValue nvarchar(50)`

**Problem** · Write a query. An option belongs to a particular variant and attribute. Build a replayable delivery queue. Priority — VariantId descending, then AttributeId ascending.

**Expected output** · Id → OptionValue → VariantId → AttributeId

### Q003 — Import audit — Raw Status delivery

**Difficulty** · Basic

**Source** · `staging.RawRecords` · `Id int` · `RawCustomer nvarchar(40) NULL` · `RawStatus nvarchar(40) NULL`

**Problem** · Write a query. Keep invalid and padded input in its stored form. Build a replayable delivery queue. Priority — RawStatus reverse database collation order (NULLs last), then RawCustomer forward database collation order (NULLs first), then Id descending.

**Expected output** · Id → RawStatus → RawCustomer

### Q004 — Voucher terms — Percent Off delivery

**Difficulty** · Basic

**Source** · `marketing.Coupons` · `Id int` · `CampaignId int` · `Code nvarchar(24)` · `PercentOff int`

**Problem** · Write a query. An offered discount need never be redeemed. Build a replayable delivery queue. Priority — PercentOff ascending, then Code reverse database collation order.

**Expected output** · Id → PercentOff → Code → CampaignId

### Q005 — Supply offers — Unit Cost delivery

**Difficulty** · Basic

**Source** · `inventory.SupplierProducts` · `Id int` · `SupplierId int` · `ProductId int` · `UnitCost decimal(19,2)`

**Problem** · Write a query. A product can have competing quotes. Build a replayable delivery queue. Priority — UnitCost ascending, then SupplierId descending, then ProductId ascending.

**Expected output** · Id → UnitCost → ProductId → SupplierId

### Q006 — Reward postings — Points delivery

**Difficulty** · Basic

**Source** · `core.LoyaltyTransactions` · `Id int` · `AccountId int` · `OrderId int` · `Points int`

**Problem** · Write a query. Posted points measure activity before subsequent returns. Build a replayable delivery queue. Priority — Points descending, then OrderId descending.

**Expected output** · Id → Points → OrderId → AccountId

## Intermediate

### Q007 — Staff register — Hired On delivery

**Difficulty** · Intermediate

**Source** · `hr.Employees` · `Id int` · `DepartmentId int` · `ManagerId int NULL` · `HiredOn date`

**Problem** · Write a query. A reporting assignment is part of an employee record. The receiver must be able to reproduce the file sequence on an unchanged snapshot. Use Record as the heading for Id. Priority — HiredOn latest first, then DepartmentId ascending, then Id descending.

**Expected output** · DepartmentId → Record → ManagerId → HiredOn

### Q008 — Issued bills — Amount delivery

**Difficulty** · Intermediate

**Source** · `finance.Invoices` · `Id int` · `OrderId int` · `IssuedAt datetime2(0)` · `Amount decimal(19,2)`

**Problem** · Write a query. Invoice value belongs to the bill irrespective of the number of payments. The receiver must be able to reproduce the file sequence on an unchanged snapshot. Use Record as the heading for Id. Priority — Amount descending, then IssuedAt latest first, then OrderId descending.

**Expected output** · IssuedAt → Record → Amount → OrderId

### Q009 — Carrier scans — Scanned At delivery

**Difficulty** · Intermediate

**Source** · `logistics.TrackingEvents` · `Id int` · `ShipmentId int` · `ScannedAt datetime2(0)` · `EventType nvarchar(30)`

**Problem** · Write a query. Use individual scans regardless of parcel count. The receiver must be able to reproduce the file sequence on an unchanged snapshot. Use Record as the heading for Id. Priority — ScannedAt latest first, then EventType forward database collation order, then ShipmentId descending.

**Expected output** · EventType → Record → ScannedAt → ShipmentId

### Q010 — Stock coverage — Warehouse ID delivery

**Difficulty** · Intermediate

**Source** · `inventory.Inventory` · `Id int` · `VariantId int` · `WarehouseId int` · `ReorderPoint int`

**Problem** · Write a query. A stock position refers to a variant at a site. The receiver must be able to reproduce the file sequence on an unchanged snapshot. Use Record as the heading for Id. Priority — WarehouseId descending, then ReorderPoint descending, then VariantId descending.

**Expected output** · ReorderPoint → Record → WarehouseId → VariantId

### Q011 — Tender attempts — Status delivery

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `Id int` · `MethodId int` · `Status nvarchar(16)`

**Problem** · Write a query. Retain failed attempts alongside captures. The receiver must be able to reproduce the file sequence on an unchanged snapshot. Use Record as the heading for Id. Priority — Status forward database collation order, then MethodId descending, then Id ascending.

**Expected output** · MethodId → Record → Status

### Q012 — Checkout milestones — Changed At delivery

**Difficulty** · Intermediate

**Source** · `sales.StatusHistory` · `Id int` · `OrderId int` · `Status nvarchar(16)` · `ChangedAt datetime2(0)`

**Problem** · Write a query. Historical transitions remain in scope after a later change. The receiver must be able to reproduce the file sequence on an unchanged snapshot. Use Record as the heading for Id. Priority — ChangedAt earliest first, then Status reverse database collation order, then OrderId ascending.

**Expected output** · Status → Record → ChangedAt → OrderId

## Advanced

### Q013 — Inbound planning — Warehouse ID delivery

**Difficulty** · Advanced

**Source** · `inventory.PurchaseOrders` · `Id int` · `SupplierId int` · `WarehouseId int` · `ReceivedOn date`

**Problem** · Write a query. A purchase header can cover several intake lines. Prepare a stable audit extract without exposing extra ordering fields. Suppress WarehouseId in the delivered columns. Every row ends with the fixed text “Checked” under Review. Priority — WarehouseId descending, then ReceivedOn earliest first, then SupplierId descending, then Id ascending.

**Expected output** · ReceivedOn → SupplierId → Review

### Q014 — Service queue — Closed At delivery

**Difficulty** · Advanced

**Source** · `support.Tickets` · `Id int` · `AgentId int NULL` · `ClosedAt datetime2(0) NULL` · `Subject nvarchar(90)`

**Problem** · Write a query. Keep unresolved and unassigned tickets in scope. Prepare a stable audit extract without exposing extra ordering fields. Every row ends with the fixed text “Checked” under Review. Priority — ClosedAt latest first (NULLs last), then AgentId ascending (NULLs first), then Subject reverse database collation order, then Id ascending.

**Expected output** · AgentId → ClosedAt → Subject → Review

### Q015 — Line pricing — Qty delivery

**Difficulty** · Advanced

**Source** · `sales.OrderItems` · `Id int` · `OrderId int` · `VariantId int` · `Qty int` · `Discount decimal(19,2)`

**Problem** · Write a query. The recorded discount applies to a line, and unit price is frozen at checkout. Prepare a stable audit extract without exposing extra ordering fields. Suppress Qty in the delivered columns. Every row ends with the fixed text “Checked” under Review. Priority — Qty descending, then Discount descending, then VariantId descending, then OrderId descending.

**Expected output** · Discount → Id → VariantId → Review

### Q016 — Processor activity — Amount delivery

**Difficulty** · Advanced

**Source** · `finance.PaymentTransactions` · `Id int` · `PaymentId int` · `EventType nvarchar(16)` · `Amount decimal(19,2)`

**Problem** · Write a query. An authorization and a capture can relate to one tender. Prepare a stable audit extract without exposing extra ordering fields. Every row ends with the fixed text “Checked” under Review. Priority — Amount ascending, then EventType reverse database collation order, then PaymentId ascending, then Id descending.

**Expected output** · EventType → Id → Amount → PaymentId → Review

### Q017 — Sourcing directory — Lead Days delivery

**Difficulty** · Advanced

**Source** · `inventory.Suppliers` · `Id int` · `Label nvarchar(90)` · `MarketId int` · `LeadDays int`

**Problem** · Write a query. The population is the supplier directory, independent of its product offers. Prepare a stable audit extract without exposing extra ordering fields. Suppress LeadDays in the delivered columns. Every row ends with the fixed text “Checked” under Review. Priority — LeadDays descending, then MarketId descending, then Label reverse database collation order, then Id descending.

**Expected output** · MarketId → Id → Label → Review

### Q018 — Parcel handoff — Delivered At delivery

**Difficulty** · Advanced

**Source** · `logistics.Shipments` · `Id int` · `ProviderId int` · `ShippedAt datetime2(0)` · `DeliveredAt datetime2(0) NULL` · `TrackingCode nvarchar(40)`

**Problem** · Write a query. Each shipment carries its own delivery timeline. Prepare a stable audit extract without exposing extra ordering fields. Every row ends with the fixed text “Checked” under Review. Priority — DeliveredAt earliest first (NULLs first), then ProviderId descending, then ShippedAt earliest first, then TrackingCode reverse database collation order.

**Expected output** · ProviderId → Id → DeliveredAt → ShippedAt → TrackingCode → Review

## Edge

### Q019 — Category tree — Parent ID delivery

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.Categories` · `Id int` · `Label nvarchar(70)` · `ParentId int NULL`

**Problem** · Write a query. Include top-level nodes. The handoff must give each source row a reproducible place, including repeated leading values. Provide an empty text cell under Note on every row. Priority — ParentId descending (NULLs last), then Label reverse database collation order, then Id descending.

**Expected output** · Label → ParentId → Note

### Q020 — Campaign calendar — Starts On delivery

**Difficulty** · Edge cases and logical traps

**Source** · `marketing.Campaigns` · `Label nvarchar(80)` · `StartsOn date` · `EndsOn date`

**Problem** · Write a query. A campaign may exist without an interaction. The handoff must give each source row a reproducible place, including repeated leading values. Provide an empty text cell under Note on every row. Priority — StartsOn latest first, then EndsOn earliest first, then Label reverse database collation order.

**Expected output** · EndsOn → StartsOn → Note

### Q021 — Feedback — Body delivery

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.Reviews` · `OrderItemId int` · `Rating int` · `Body nvarchar(500) NULL`

**Problem** · Write a query. A score remains a review even without a comment. The handoff must give each source row a reproducible place, including repeated leading values. Suppress Body in the delivered columns. Provide an empty text cell under Note on every row. Priority — Body reverse database collation order (NULLs last), then Rating ascending, then OrderItemId descending.

**Expected output** · Rating → Note

### Q022 — Return intake — Received At delivery

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Returns` · `OrderId int` · `ReceivedAt datetime2(0)` · `Reason nvarchar(60)`

**Problem** · Write a query. Use return headers independent of refund amount. The handoff must give each source row a reproducible place, including repeated leading values. Provide an empty text cell under Note on every row. Priority — ReceivedAt earliest first, then Reason reverse database collation order, then OrderId ascending.

**Expected output** · Reason → ReceivedAt → OrderId → Note

### Q023 — Market coverage — Zone Name delivery

**Difficulty** · Edge cases and logical traps

**Source** · `core.Markets` · `Country nvarchar(40)` · `City nvarchar(60)` · `ZoneName nvarchar(64)` · `CurrencyId int`

**Problem** · Write a query. Use registered markets irrespective of customer counts. The handoff must give each source row a reproducible place, including repeated leading values. Suppress ZoneName in the delivered columns. Provide an empty text cell under Note on every row. Priority — ZoneName forward database collation order, then CurrencyId descending, then Country forward database collation order, then City reverse database collation order.

**Expected output** · CurrencyId → Country → City → Note

### Q024 — Service transcript — Ticket ID delivery

**Difficulty** · Edge cases and logical traps

**Source** · `support.Messages` · `Id int` · `TicketId int` · `FromAgent bit` · `Body nvarchar(400)`

**Problem** · Write a query. A ticket may contribute multiple replies. The handoff must give each source row a reproducible place, including repeated leading values. Provide an empty text cell under Note on every row. Priority — TicketId descending, then FromAgent descending, then Id descending.

**Expected output** · FromAgent → Body → TicketId → Note
