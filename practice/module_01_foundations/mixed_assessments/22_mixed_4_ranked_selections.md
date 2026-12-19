# Mixed 4 · Ranked selections

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC.

## Basic

### Q001 — Invoice amount bands

**Difficulty** · Basic

**Source** · `finance.Invoices` · `Id int` · `OrderId int` · `IssuedAt datetime2(0)` · `Amount decimal(19,2)`

**Problem** · Write a query. The invoice amount bands review covers the first 18 places. Never split an Amount group at the boundary. Priority — Amount ascending. Peer order is free.

**Expected output** · Id → Amount → IssuedAt → OrderId

### Q002 — Site occupancy

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `VariantId int` · `WarehouseId int` · `ReorderPoint int`

**Problem** · Write a query. Allocate 1.5% of all rows to the site occupancy file. Round any fractional row count up. Priority — WarehouseId descending, then Id descending.

**Expected output** · Id → WarehouseId → ReorderPoint → VariantId

### Q003 — Delivery lead commitments

**Difficulty** · Basic

**Source** · `inventory.Suppliers` · `Id int` · `Label nvarchar(90)` · `MarketId int` · `LeadDays int`

**Problem** · Write a query. The delivery lead commitments file must cover position 1. Keep the entire final group matching both LeadDays and MarketId. Priority — LeadDays descending, then MarketId ascending. Peer order is free.

**Expected output** · Id → LeadDays → MarketId → Label

### Q004 — Variant price review

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `VariantId int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. The variant price review file has 7 available slots. Fill them from the start of the register, stopping at capacity. Priority — VariantId ascending, then Id ascending.

**Expected output** · Id → VariantId → Qty → UnitPrice

### Q005 — Market territories

**Difficulty** · Basic

**Source** · `inventory.Suppliers` · `Id int` · `Label nvarchar(90)` · `MarketId int` · `LeadDays int`

**Problem** · Write a query. The market territories review covers the first 4 places. Never split a MarketId group at the boundary. Priority — MarketId ascending. Peer order is free.

**Expected output** · Id → MarketId → LeadDays → Label

### Q006 — Family hierarchy

**Difficulty** · Basic

**Source** · `catalog.Categories` · `Id int` · `Label nvarchar(70)` · `ParentId int NULL`

**Problem** · Write a query. Return the entire leading ParentId group for family hierarchy. Priority — ParentId descending (NULLs last). Peer order is free.

**Expected output** · Id → ParentId → Label

### Q007 — Pay version windows

**Difficulty** · Basic

**Source** · `hr.SalaryHistory` · `Id int` · `EmployeeId int` · `EffectiveOn date` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. The pay version windows review covers the first 3 places. Never split a EffectiveOn group at the boundary. Priority — EffectiveOn earliest first. Peer order is free.

**Expected output** · Id → EffectiveOn → AnnualUSD → EmployeeId

### Q008 — Receiving sites

**Difficulty** · Basic

**Source** · `inventory.PurchaseOrders` · `Id int` · `WarehouseId int` · `DueOn date` · `ReceivedOn date`

**Problem** · Write a query. The receiving sites file must cover position 1. Keep the entire final group matching both WarehouseId and DueOn. Priority — WarehouseId ascending, then DueOn earliest first. Peer order is free.

**Expected output** · Id → WarehouseId → DueOn → ReceivedOn

## Intermediate

### Q009 — Option spellings

**Difficulty** · Intermediate

**Source** · `catalog.AttributeValues` · `Id int` · `VariantId int` · `AttributeId int` · `OptionValue nvarchar(50)`

**Problem** · Write a query. The option spellings file has 3 available slots. Fill them from the start of the register, stopping at capacity. Priority — OptionValue forward database collation order, then Id ascending.

**Expected output** · Id → OptionValue → AttributeId → VariantId

### Q010 — Tender outcome groups

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `Id int` · `MethodId int` · `Amount decimal(19,2)` · `Status nvarchar(16)`

**Problem** · Write a query. The tender outcome groups file must cover position 1. Keep the entire final group matching both Status and MethodId. Priority — Status reverse database collation order, then MethodId ascending. Peer order is free.

**Expected output** · Id → Status → MethodId → Amount

### Q011 — Saved destinations

**Difficulty** · Intermediate

**Source** · `core.Addresses` · `Id int` · `CustomerId int` · `MarketId int` · `PostalCode nvarchar(15) NULL`

**Problem** · Write a query. Allocate 10% of all rows to the saved destinations file. Round any fractional row count up. Priority — CustomerId ascending, then Id descending.

**Expected output** · Id → CustomerId → MarketId → PostalCode

### Q012 — Primary address flags

**Difficulty** · Intermediate

**Source** · `core.Addresses` · `Id int` · `CustomerId int` · `MarketId int` · `IsPrimary bit`

**Problem** · Write a query. The primary address flags file must cover position 1. Keep the entire final group matching both IsPrimary and MarketId. Priority — IsPrimary descending, then MarketId ascending. Peer order is free.

**Expected output** · Id → IsPrimary → MarketId → CustomerId

### Q013 — Payment retry sample

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `Id int` · `MethodId int` · `Amount decimal(19,2)` · `AttemptedAt datetime2(0)`

**Problem** · Write a query. The payment retry sample review covers the first 6,154 places. Never split a AttemptedAt group at the boundary. Priority — AttemptedAt earliest first. Peer order is free.

**Expected output** · Id → AttemptedAt → MethodId → Amount

### Q014 — Vendor order commitments

**Difficulty** · Intermediate

**Source** · `inventory.PurchaseOrders` · `Id int` · `SupplierId int` · `WarehouseId int` · `DueOn date`

**Problem** · Write a query. The vendor order commitments file has 9 available slots. Fill them from the start of the register, stopping at capacity. Priority — SupplierId ascending, then Id ascending.

**Expected output** · Id → SupplierId → WarehouseId → DueOn

### Q015 — Basket quantities

**Difficulty** · Intermediate

**Source** · `sales.CartItems` · `Id int` · `CartId int` · `VariantId int` · `Qty int`

**Problem** · Write a query. The basket quantities review covers the first 10,254 places. Never split a Qty group at the boundary. Priority — Qty ascending. Peer order is free.

**Expected output** · Id → Qty → VariantId → CartId

### Q016 — Delivery completion

**Difficulty** · Intermediate

**Source** · `logistics.Shipments` · `Id int` · `ProviderId int` · `ShippedAt datetime2(0)` · `DeliveredAt datetime2(0) NULL`

**Problem** · Write a query. The delivery completion file has 8 available slots. Fill them from the start of the register, stopping at capacity. Priority — DeliveredAt earliest first (NULLs first), then Id descending.

**Expected output** · Id → DeliveredAt → ProviderId → ShippedAt

## Advanced

### Q017 — Quote chronology

**Difficulty** · Advanced

**Source** · `catalog.PriceHistory` · `ProductId int` · `EffectiveOn date` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. The quote chronology file must cover position 11. Keep the entire final group matching both EffectiveOn and UnitPrice. Priority — EffectiveOn latest first, then UnitPrice ascending. Peer order is free. Omit the row Id.

**Expected output** · EffectiveOn → UnitPrice → ProductId

### Q018 — Checkout arrival

**Difficulty** · Advanced

**Source** · `sales.Orders` · `Id int` · `CustomerId int` · `OrderedAt datetime2(0)` · `Total decimal(19,2)`

**Problem** · Write a query. The checkout arrival review covers the first 4,422 places. Never split a OrderedAt group at the boundary. Priority — OrderedAt earliest first. Peer order is free. Use OrderedAt for priority only.

**Expected output** · Id → CustomerId → Total

### Q019 — Unclean identities

**Difficulty** · Advanced

**Source** · `staging.RawRecords` · `ExternalId nvarchar(40) NULL` · `RawCustomer nvarchar(40) NULL` · `RawStatus nvarchar(40) NULL`

**Problem** · Write a query. The unclean identities review covers the first 3 places. Never split a RawCustomer group at the boundary. Priority — RawCustomer forward database collation order (NULLs first). Peer order is free. Keep records with missing RawCustomer eligible. Omit the row Id.

**Expected output** · RawCustomer → RawStatus → ExternalId

### Q020 — Campaign touchpoints

**Difficulty** · Advanced

**Source** · `marketing.Interactions` · `Id int` · `CampaignId int` · `CustomerId int` · `EventType nvarchar(20)` · `OccurredAt datetime2(0)`

**Problem** · Write a query. The campaign touchpoints file must cover position 1. Keep the entire final group matching both CampaignId and EventType. Priority — CampaignId descending, then EventType forward database collation order. Peer order is free. Use CampaignId for priority only. Include OccurredAt last under “Audit field”.

**Expected output** · Id → EventType → CustomerId → Audit field

### Q021 — Supervisory groups

**Difficulty** · Advanced

**Source** · `hr.Employees` · `Id int` · `DepartmentId int` · `ManagerId int NULL` · `LeftOn date NULL`

**Problem** · Write a query. Allocate 5% of all rows to the supervisory groups file. Round any fractional row count up. Priority — ManagerId ascending (NULLs first), then DepartmentId descending, then Id descending. Keep records with missing ManagerId eligible.

**Expected output** · Id → ManagerId → DepartmentId → LeftOn

### Q022 — Activation batches

**Difficulty** · Advanced

**Source** · `sales.Subscriptions` · `CustomerId int` · `PlanId int` · `StartedAt datetime2(0)`

**Problem** · Write a query. The activation batches review covers the first 48 places. Never split a StartedAt group at the boundary. Priority — StartedAt earliest first. Peer order is free. Omit the row Id.

**Expected output** · StartedAt → PlanId → CustomerId

### Q023 — Order progression

**Difficulty** · Advanced

**Source** · `sales.StatusHistory` · `Id int` · `OrderId int` · `Status nvarchar(16)` · `ChangedAt datetime2(0)`

**Problem** · Write a query. The order progression file has 12 available slots. Fill them from the start of the register, stopping at capacity. Priority — OrderId ascending, then Status forward database collation order, then Id ascending.

**Expected output** · Id → OrderId → Status → ChangedAt

### Q024 — Ticket title groups

**Difficulty** · Advanced

**Source** · `support.Tickets` · `CustomerId int` · `AgentId int NULL` · `OpenedAt datetime2(0)` · `Subject nvarchar(90)`

**Problem** · Write a query. The ticket title groups review covers the first 4 places. Never split a Subject group at the boundary. Priority — Subject reverse database collation order. Peer order is free. Omit the row Id. Include CustomerId last under “Audit field”.

**Expected output** · Subject → AgentId → OpenedAt → Audit field

## Edge

### Q025 — Payment sizes

**Difficulty** · Edge cases and logical traps

**Source** · `finance.PaymentTransactions` · `Id int` · `PaymentId int` · `EventType nvarchar(16)` · `Amount decimal(19,2)`

**Problem** · Write a query. The payment sizes review covers the first 32 places. Never split a Amount group at the boundary. Priority — Amount ascending. Peer order is free. Use Amount for priority only.

**Expected output** · Id → EventType → PaymentId

### Q026 — Repeated customer outreach

**Difficulty** · Edge cases and logical traps

**Source** · `marketing.Interactions` · `Id int` · `CampaignId int` · `CustomerId int` · `EventType nvarchar(20)` · `OccurredAt datetime2(0)`

**Problem** · Write a query. The repeated customer outreach file has 112 available slots. Fill them from the start of the register, stopping at capacity. Priority — CustomerId ascending, then EventType reverse database collation order, then Id descending. Include CampaignId last under “Audit field”.

**Expected output** · Id → CustomerId → EventType → OccurredAt → Audit field

### Q027 — Score groups

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.Reviews` · `Id int` · `OrderItemId int` · `Rating int` · `Body nvarchar(500) NULL`

**Problem** · Write a query. The score groups review covers the first 4 places. Never split a Rating group at the boundary. Priority — Rating descending. Peer order is free. Use Rating for priority only.

**Expected output** · Id → Body → OrderItemId

### Q028 — Market time zones

**Difficulty** · Edge cases and logical traps

**Source** · `core.Markets` · `Id int` · `Country nvarchar(40)` · `City nvarchar(60)` · `ZoneName nvarchar(64)` · `CurrencyId int`

**Problem** · Write a query. Supply the first qualifying record for market time zones. Priority — ZoneName forward database collation order, then CurrencyId ascending, then Id ascending. Include City last under “Audit field”.

**Expected output** · Id → ZoneName → CurrencyId → Country → Audit field

### Q029 — Anonymous events

**Difficulty** · Edge cases and logical traps

**Source** · `analytics.AppEvents` · `CustomerId int NULL` · `OccurredAt datetimeoffset(3)` · `EventType nvarchar(32)`

**Problem** · Write a query. The anonymous events review covers the first 2 places. Never split a CustomerId group at the boundary. Priority — CustomerId ascending (NULLs first). Peer order is free. Keep records with missing CustomerId eligible. Omit the row Id.

**Expected output** · CustomerId → EventType → OccurredAt

### Q030 — Basket workload

**Difficulty** · Edge cases and logical traps

**Source** · `sales.CartItems` · `Id int` · `CartId int` · `VariantId int` · `Qty int`

**Problem** · Write a query. The basket workload file must cover position 1. Keep the entire final group matching both Qty and VariantId. Priority — Qty descending, then VariantId ascending. Peer order is free. Use Qty for priority only.

**Expected output** · Id → VariantId → CartId

### Q031 — Loyalty account postings

**Difficulty** · Edge cases and logical traps

**Source** · `core.LoyaltyTransactions` · `AccountId int` · `OrderId int` · `Points int`

**Problem** · Write a query. The loyalty account postings review covers the first 399 places. Never split an AccountId group at the boundary. Priority — AccountId ascending. Peer order is free. Omit the row Id.

**Expected output** · AccountId → Points → OrderId

### Q032 — Supplier terms

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.SupplierProducts` · `Id int` · `SupplierId int` · `ProductId int` · `UnitCost decimal(19,2)`

**Problem** · Write a query. The supplier terms file must cover position 20,977. Keep the entire final group matching both SupplierId and UnitCost. Priority — SupplierId ascending, then UnitCost ascending. Peer order is free. Use SupplierId for priority only.

**Expected output** · Id → UnitCost → ProductId
