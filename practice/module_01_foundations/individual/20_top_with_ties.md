# TOP WITH TIES

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC.

## Basic

### Q001 — Basket SKU cohort

**Difficulty** · Basic

**Source** · `sales.CartItems` · `Id int` · `CartId int` · `VariantId int` · `Qty int`

**Problem** · Write a query. The basket sku cohort review covers the first 50 places. Never split a VariantId group at the boundary. Priority — VariantId ascending. Peer order is free.

**Expected output** · Id → VariantId → Qty → CartId

**Illustrative example** · Synthetic data only. For a hypothetical capacity of 2 and priorities 9, 8, 8, 5, with the highest first, the qualifying priorities are 9, 8, 8.

### Q002 — Voucher rate bands

**Difficulty** · Basic

**Source** · `marketing.Coupons` · `Id int` · `CampaignId int` · `Code nvarchar(24)` · `PercentOff int`

**Problem** · Write a query. The voucher rate bands review covers the first 14 places. Never split a PercentOff group at the boundary. Priority — PercentOff ascending. Peer order is free.

**Expected output** · Id → PercentOff → CampaignId → Code

### Q003 — Price parity

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `VariantId int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. The price parity review covers the first 133 places. Never split a UnitPrice group at the boundary. Priority — UnitPrice ascending. Peer order is free.

**Expected output** · Id → UnitPrice → Qty → VariantId

### Q004 — Employee shift blocks

**Difficulty** · Basic

**Source** · `hr.Attendance` · `Id int` · `EmployeeId int` · `WorkDate date` · `MinutesWorked int`

**Problem** · Write a query. The employee shift blocks review covers the first 34 places. Never split a EmployeeId group at the boundary. Priority — EmployeeId ascending. Peer order is free.

**Expected output** · Id → EmployeeId → MinutesWorked → WorkDate

### Q005 — Outstanding tickets

**Difficulty** · Basic

**Source** · `support.Tickets` · `Id int` · `AgentId int NULL` · `ClosedAt datetime2(0) NULL` · `Subject nvarchar(90)`

**Problem** · Write a query. Return the entire leading ClosedAt group for outstanding tickets. Priority — ClosedAt earliest first (NULLs first). Peer order is free.

**Expected output** · Id → ClosedAt → AgentId → Subject

### Q006 — Complete product families

**Difficulty** · Basic

**Source** · `catalog.Products` · `Id int` · `Label nvarchar(120)` · `CategoryId int` · `BrandId int`

**Problem** · Write a query. The complete product families review covers the first 2 places. Never split a CategoryId group at the boundary. Priority — CategoryId ascending. Peer order is free.

**Expected output** · Id → CategoryId → BrandId → Label

## Intermediate

### Q007 — Receiving dates

**Difficulty** · Intermediate

**Source** · `inventory.PurchaseOrders` · `Id int` · `SupplierId int` · `WarehouseId int` · `DueOn date`

**Problem** · Write a query. The receiving dates review covers the first 1,923 places. Never split a DueOn group at the boundary. Priority — DueOn earliest first. Peer order is free.

**Expected output** · Id → DueOn → WarehouseId → SupplierId

### Q008 — Matching reply text

**Difficulty** · Intermediate

**Source** · `support.Messages` · `Id int` · `TicketId int` · `FromAgent bit` · `Body nvarchar(400)`

**Problem** · Write a query. The matching reply text review covers the first 4 places. Never split a Body group at the boundary. Priority — Body reverse database collation order. Peer order is free.

**Expected output** · Id → Body → FromAgent → TicketId

### Q009 — Risk score cutoff

**Difficulty** · Intermediate

**Source** · `support.FraudAlerts` · `Id int` · `PaymentId int` · `Score int` · `ReviewedBy int NULL`

**Problem** · Write a query. The risk score cutoff review covers the first 3,000 places. Never split a Score group at the boundary. Priority — Score ascending. Peer order is free.

**Expected output** · Id → Score → ReviewedBy → PaymentId

### Q010 — Shared time zones

**Difficulty** · Intermediate

**Source** · `core.Markets` · `Id int` · `Country nvarchar(40)` · `ZoneName nvarchar(64)` · `CurrencyId int`

**Problem** · Write a query. Return the entire leading ZoneName group for shared time zones. Priority — ZoneName forward database collation order. Peer order is free.

**Expected output** · Id → ZoneName → CurrencyId → Country

### Q011 — Cancellation reasons

**Difficulty** · Intermediate

**Source** · `sales.Cancellations` · `Id int` · `OrderId int` · `CancelledAt datetime2(0)` · `Reason nvarchar(60)`

**Problem** · Write a query. The cancellation reasons review covers the first 3 places. Never split a Reason group at the boundary. Priority — Reason reverse database collation order. Peer order is free.

**Expected output** · Id → Reason → CancelledAt → OrderId

### Q012 — Receipt batches

**Difficulty** · Intermediate

**Source** · `sales.Returns` · `Id int` · `OrderId int` · `ReceivedAt datetime2(0)` · `Reason nvarchar(60)`

**Problem** · Write a query. The receipt batches review covers the first 3,523 places. Never split a ReceivedAt group at the boundary. Priority — ReceivedAt latest first. Peer order is free.

**Expected output** · Id → ReceivedAt → Reason → OrderId

## Advanced

### Q013 — Simultaneous scans

**Difficulty** · Advanced

**Source** · `logistics.TrackingEvents` · `Id int` · `ShipmentId int` · `ScannedAt datetime2(0)` · `EventType nvarchar(30)`

**Problem** · Write a query. The simultaneous scans review covers the first 486 places. Never split a ScannedAt group at the boundary. Priority — ScannedAt latest first. Peer order is free. Use ScannedAt for priority only.

**Expected output** · Id → EventType → ShipmentId

### Q014 — Currency quotation bands

**Difficulty** · Advanced

**Source** · `finance.ExchangeRates` · `Id int` · `CurrencyId int` · `EffectiveOn date` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. The currency quotation bands review covers the first 79 places. Never split a UnitsPerUSD group at the boundary. Priority — UnitsPerUSD ascending. Peer order is free.

**Expected output** · Id → UnitsPerUSD → CurrencyId → EffectiveOn

### Q015 — Billing runs

**Difficulty** · Advanced

**Source** · `finance.Invoices` · `OrderId int` · `IssuedAt datetime2(0)` · `Amount decimal(19,2)`

**Problem** · Write a query. The billing runs review covers the first 4,890 places. Never split a IssuedAt group at the boundary. Priority — IssuedAt earliest first. Peer order is free. Omit the row Id.

**Expected output** · IssuedAt → Amount → OrderId

### Q016 — Simultaneous registrations

**Difficulty** · Advanced

**Source** · `core.Customers` · `Id int` · `MarketId int` · `JoinedAt datetime2(0)` · `BirthDate date NULL` · `Nickname nvarchar(100) NULL`

**Problem** · Write a query. The simultaneous registrations review covers the first 99 places. Never split a JoinedAt group at the boundary. Priority — JoinedAt earliest first. Peer order is free. Use JoinedAt for priority only. Include BirthDate last under “Audit field”.

**Expected output** · Id → MarketId → Nickname → Audit field

### Q017 — Department handoff

**Difficulty** · Advanced

**Source** · `hr.Employees` · `Id int` · `DepartmentId int` · `ManagerId int NULL` · `HiredOn date` · `LeftOn date NULL`

**Problem** · Write a query. The department handoff review covers the first 645 places. Never split a DepartmentId group at the boundary. Priority — DepartmentId descending. Peer order is free. Include HiredOn last under “Audit field”.

**Expected output** · Id → DepartmentId → ManagerId → LeftOn → Audit field

### Q018 — Delivery groups

**Difficulty** · Advanced

**Source** · `logistics.Shipments` · `ProviderId int` · `ShippedAt datetime2(0)` · `DeliveredAt datetime2(0) NULL`

**Problem** · Write a query. The delivery groups review covers the first 12,802 places. Never split a DeliveredAt group at the boundary. Priority — DeliveredAt earliest first (NULLs first). Peer order is free. Keep records with missing DeliveredAt eligible. Omit the row Id.

**Expected output** · DeliveredAt → ProviderId → ShippedAt

## Edge

### Q019 — Posting batches

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Movements` · `Id int` · `InventoryId int` · `PostedAt datetime2(0)` · `Reason nvarchar(20)`

**Problem** · Write a query. The posting batches review covers the first 3 places. Never split a PostedAt group at the boundary. Priority — PostedAt earliest first. Peer order is free. Use PostedAt for priority only.

**Expected output** · Id → Reason → InventoryId

### Q020 — Supplier lead buckets

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Suppliers` · `Id int` · `Label nvarchar(90)` · `MarketId int` · `LeadDays int`

**Problem** · Write a query. The supplier lead buckets review covers the first 31 places. Never split a LeadDays group at the boundary. Priority — LeadDays ascending. Peer order is free.

**Expected output** · Id → LeadDays → MarketId → Label

### Q021 — Cart creation times

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Carts` · `CustomerId int` · `CreatedAt datetime2(0)` · `ConvertedOrderId int NULL`

**Problem** · Write a query. The cart creation times review covers the first 1,352 places. Never split a CreatedAt group at the boundary. Priority — CreatedAt latest first. Peer order is free. Omit the row Id.

**Expected output** · CreatedAt → CustomerId → ConvertedOrderId

### Q022 — Processor event classes

**Difficulty** · Edge cases and logical traps

**Source** · `finance.PaymentTransactions` · `Id int` · `PaymentId int` · `EventType nvarchar(16)` · `Amount decimal(19,2)`

**Problem** · Write a query. The processor event classes review covers the first 2 places. Never split a EventType group at the boundary. Priority — EventType forward database collation order. Peer order is free. Use EventType for priority only.

**Expected output** · Id → Amount → PaymentId

### Q023 — Raw status classes

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `Id int` · `BatchId int` · `ExternalId nvarchar(40) NULL` · `RawCustomer nvarchar(40) NULL` · `RawStatus nvarchar(40) NULL`

**Problem** · Write a query. Return the entire leading RawStatus group for raw status classes. Priority — RawStatus forward database collation order (NULLs first). Peer order is free. Keep records with missing RawStatus eligible. Include BatchId last under “Audit field”.

**Expected output** · Id → RawStatus → RawCustomer → ExternalId → Audit field

### Q024 — Product price versions

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.PriceHistory` · `ProductId int` · `EffectiveOn date` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. The product price versions review covers the first 9 places. Never split a ProductId group at the boundary. Priority — ProductId ascending. Peer order is free. Omit the row Id.

**Expected output** · ProductId → EffectiveOn → UnitPrice
