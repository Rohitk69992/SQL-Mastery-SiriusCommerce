# Column selection

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed.

## Basic

### Q001 — Customers · Full Name

**Difficulty** · Basic

**Source** · `core.Customers` · `FullName nvarchar(100)`

**Problem** · Write a query. Prepare a mailing proof for every registered customer. Show their full name only, keeping separate customers with matching names.

**Expected output** · FullName

**Illustrative example** · Synthetic data only. Two separate customers named Jo Lee produce two rows containing Jo Lee.

### Q002 — Orders · Id

**Difficulty** · Basic

**Source** · `sales.Orders` · `Id int` · `OrderedAt datetime2(0)`

**Problem** · Write a query. Build a trace of checkout identifiers with their original timestamps. Return Id, then OrderedAt.

**Expected output** · Id → OrderedAt

### Q003 — Products · Label

**Difficulty** · Basic

**Source** · `catalog.Products` · `Label nvarchar(120)` · `ReleasedOn date`

**Problem** · Write a query. Prepare a public model-release sheet without internal category numbers. Return Label, then ReleasedOn.

**Expected output** · Label → ReleasedOn

### Q004 — Tickets · Subject

**Difficulty** · Basic

**Source** · `support.Tickets` · `Id int` · `Subject nvarchar(90)`

**Problem** · Write a query. The service desk reads the subject before the lookup number. Return Subject, then Id.

**Expected output** · Subject → Id

### Q005 — Invoices · Order ID

**Difficulty** · Basic

**Source** · `finance.Invoices` · `OrderId int` · `Amount decimal(19,2)`

**Problem** · Write a query. Provide billing amounts keyed by the sale rather than the invoice number. Return OrderId, then Amount.

**Expected output** · OrderId → Amount

### Q006 — Warehouses · Market ID

**Difficulty** · Basic

**Source** · `inventory.Warehouses` · `Label nvarchar(60)` · `MarketId int`

**Problem** · Write a query. The site directory needs the regional reference before the friendly name. Return MarketId, then Label.

**Expected output** · MarketId → Label

## Intermediate

### Q007 — Order Items · Order ID

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `OrderId int` · `Qty int` · `Discount decimal(19,2)`

**Problem** · Write a query. A reconciliation file must retain the full line discount alongside quantity while withholding the unit price and variant.

**Expected output** · OrderId → Qty → Discount

### Q008 — Employees · Manager ID

**Difficulty** · Intermediate

**Source** · `hr.Employees` · `Id int` · `DepartmentId int` · `ManagerId int NULL`

**Problem** · Write a query. Build a reporting tree without employee names. A missing supervisor must leave the worker visible.

**Expected output** · ManagerId → Id → DepartmentId

### Q009 — Price History · Product ID

**Difficulty** · Intermediate

**Source** · `catalog.PriceHistory` · `ProductId int` · `EffectiveOn date` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. A pricing archive must keep dates that distinguish successive quotes for a product.

**Expected output** · ProductId → EffectiveOn → UnitPrice

### Q010 — Payments · Method ID

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `OrderId int` · `MethodId int` · `Amount decimal(19,2)` · `Status nvarchar(16)`

**Problem** · Write a query. Capture attempted payment amounts and decisions without processor event detail. Retain every outcome.

**Expected output** · MethodId → OrderId → Amount → Status

### Q011 — Attendance · Work Date

**Difficulty** · Intermediate

**Source** · `hr.Attendance` · `EmployeeId int` · `WorkDate date` · `MinutesWorked int`

**Problem** · Write a query. The payroll reader requires the calendar day first. Preserve zero-minute shifts.

**Expected output** · WorkDate → EmployeeId → MinutesWorked

### Q012 — Addresses · Id

**Difficulty** · Intermediate

**Source** · `core.Addresses` · `Id int` · `CustomerId int` · `IsPrimary bit`

**Problem** · Write a query. Supply an address ownership audit without revealing street or postal text.

**Expected output** · Id → CustomerId → IsPrimary

## Advanced

### Q013 — Shipments · Tracking Code

**Difficulty** · Advanced

**Source** · `logistics.Shipments` · `ShippedAt datetime2(0)` · `PromisedAt datetime2(0)` · `DeliveredAt datetime2(0) NULL` · `TrackingCode nvarchar(40)`

**Problem** · Write a query. Create a parcel timeline with a promise between dispatch and actual delivery.

**Expected output** · TrackingCode → ShippedAt → PromisedAt → DeliveredAt

### Q014 — Supplier Products · Product ID

**Difficulty** · Advanced

**Source** · `inventory.SupplierProducts` · `SupplierId int` · `ProductId int` · `UnitCost decimal(19,2)`

**Problem** · Write a query. The sourcing sheet ends with the price for one unit.

**Expected output** · ProductId → SupplierId → UnitCost

### Q015 — Campaigns · Ends On

**Difficulty** · Advanced

**Source** · `marketing.Campaigns` · `Id int` · `StartsOn date` · `EndsOn date` · `Budget decimal(19,2)`

**Problem** · Write a query. A legacy importer reads the end before the start and locates the campaign in the final position.

**Expected output** · EndsOn → StartsOn → Budget → Id

### Q016 — Movements · Inventory ID

**Difficulty** · Advanced

**Source** · `inventory.Movements` · `InventoryId int` · `PostedAt datetime2(0)` · `Reason nvarchar(20)` · `QtyDelta int`

**Problem** · Write a query. A warehouse journal must preserve the stock position, posting instant, business reason and signed change.

**Expected output** · InventoryId → PostedAt → Reason → QtyDelta

### Q017 — Segment History · Customer ID

**Difficulty** · Advanced

**Source** · `core.SegmentHistory` · `CustomerId int` · `SegmentId int` · `ValidFrom datetime2(0)`

**Problem** · Write a query. The membership archive needs previous assignments as well as recent ones.

**Expected output** · CustomerId → ValidFrom → SegmentId

### Q018 — Refunds · Payment ID

**Difficulty** · Advanced

**Source** · `finance.Refunds` · `PaymentId int` · `ReturnId int` · `RefundedAt datetime2(0)` · `Amount decimal(19,2)`

**Problem** · Write a query. Link each credit to its payment and return while retaining its original sign.

**Expected output** · PaymentId → ReturnId → RefundedAt → Amount

## Edge

### Q019 — Raw Records · External ID

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `ExternalId nvarchar(40) NULL` · `RawDate nvarchar(40) NULL` · `RawAmount nvarchar(40) NULL`

**Problem** · Write a query. The audit retains incoming text exactly as received.

**Expected output** · ExternalId → RawDate → RawAmount

### Q020 — Customers · Id

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `Nickname nvarchar(100) NULL` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. The credit desk needs nickname and limit beside the customer identity.

**Expected output** · Id → Nickname → CreditLimit

### Q021 — App Events · Occurred At

**Difficulty** · Edge cases and logical traps

**Source** · `analytics.AppEvents` · `CustomerId int NULL` · `OccurredAt datetimeoffset(3)` · `EventType nvarchar(32)`

**Problem** · Write a query. Keep original event offsets and anonymous activity without exposing payloads.

**Expected output** · OccurredAt → EventType → CustomerId

### Q022 — Categories · Label

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.Categories` · `Label nvarchar(70)` · `ParentId int NULL`

**Problem** · Write a query. Export category names alongside their parent references. A root must appear even when the parent reference is missing.

**Expected output** · Label → ParentId

### Q023 — Reviews · Rating

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.Reviews` · `Rating int` · `Body nvarchar(500) NULL`

**Problem** · Write a query. A moderation feed carries only ratings and comment text.

**Expected output** · Rating → Body

### Q024 — Subscriptions · Ended At

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Subscriptions` · `Id int` · `StartedAt datetime2(0)` · `EndedAt datetime2(0) NULL`

**Problem** · Write a query. The contract archive places an optional endpoint before the start.

**Expected output** · EndedAt → StartedAt → Id
