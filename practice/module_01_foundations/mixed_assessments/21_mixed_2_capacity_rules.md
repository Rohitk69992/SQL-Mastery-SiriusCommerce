# Mixed 2 · Capacity rules

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC.

## Basic

### Q001 — Transition instants

**Difficulty** · Basic

**Source** · `sales.StatusHistory` · `Id int` · `OrderId int` · `Status nvarchar(16)` · `ChangedAt datetime2(0)`

**Problem** · Write a query. The transition instants review covers the first 3,388 places. Never split a ChangedAt group at the boundary. Priority — ChangedAt latest first. Peer order is free.

**Expected output** · Id → ChangedAt → Status → OrderId

### Q002 — Checkout workload

**Difficulty** · Basic

**Source** · `sales.Orders` · `Id int` · `CustomerId int` · `Status nvarchar(16)` · `Total decimal(19,2)`

**Problem** · Write a query. The checkout workload file must cover position 2. Keep the entire final group matching both Status and Total. Priority — Status forward database collation order, then Total descending. Peer order is free.

**Expected output** · Id → Status → Total → CustomerId

### Q003 — Family shortlist

**Difficulty** · Basic

**Source** · `catalog.Categories` · `Id int` · `Label nvarchar(70)` · `ParentId int NULL`

**Problem** · Write a query. The family shortlist file has 15 available slots. Fill them from the start of the register, stopping at capacity. Priority — ParentId ascending (NULLs first), then Id ascending.

**Expected output** · Id → ParentId → Label

### Q004 — Vendor quote rounds

**Difficulty** · Basic

**Source** · `inventory.SupplierProducts` · `Id int` · `SupplierId int` · `ProductId int` · `UnitCost decimal(19,2)`

**Problem** · Write a query. The vendor quote rounds review covers the first 82 places. Never split a SupplierId group at the boundary. Priority — SupplierId ascending. Peer order is free.

**Expected output** · Id → SupplierId → UnitCost → ProductId

### Q005 — Price bands

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `VariantId int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Allocate 5% of all rows to the price bands file. Round any fractional row count up. Priority — UnitPrice ascending, then Id ascending.

**Expected output** · Id → UnitPrice → Qty → VariantId

### Q006 — Packing review

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)` · `Discount decimal(19,2)`

**Problem** · Write a query. The packing review file must cover position 2. Keep the entire final group matching both Qty and Discount. Priority — Qty descending, then Discount descending. Peer order is free.

**Expected output** · Id → Qty → Discount → UnitPrice

### Q007 — Induction dates

**Difficulty** · Basic

**Source** · `hr.Employees` · `Id int` · `DepartmentId int` · `ManagerId int NULL` · `HiredOn date`

**Problem** · Write a query. The induction dates file must cover position 2. Keep the entire final group matching both DepartmentId and HiredOn. Priority — DepartmentId ascending, then HiredOn earliest first. Peer order is free.

**Expected output** · Id → DepartmentId → HiredOn → ManagerId

### Q008 — Issue history

**Difficulty** · Basic

**Source** · `finance.Invoices` · `Id int` · `OrderId int` · `IssuedAt datetime2(0)` · `Amount decimal(19,2)`

**Problem** · Write a query. Allocate 0.5% of all rows to the issue history file. Round any fractional row count up. Priority — IssuedAt earliest first, then Id ascending.

**Expected output** · Id → IssuedAt → Amount → OrderId

## Intermediate

### Q009 — Delivery promises

**Difficulty** · Intermediate

**Source** · `logistics.Shipments` · `Id int` · `ProviderId int` · `ShippedAt datetime2(0)` · `PromisedAt datetime2(0)`

**Problem** · Write a query. The delivery promises review covers the first 11,142 places. Never split a PromisedAt group at the boundary. Priority — PromisedAt earliest first. Peer order is free.

**Expected output** · Id → PromisedAt → ProviderId → ShippedAt

### Q010 — Buyer basket sample

**Difficulty** · Intermediate

**Source** · `sales.Carts` · `Id int` · `CustomerId int` · `CreatedAt datetime2(0)` · `ConvertedOrderId int NULL`

**Problem** · Write a query. The buyer basket sample file has 6 available slots. Fill them from the start of the register, stopping at capacity. Priority — CustomerId ascending, then Id ascending.

**Expected output** · Id → CustomerId → ConvertedOrderId → CreatedAt

### Q011 — Application event classes

**Difficulty** · Intermediate

**Source** · `analytics.AppEvents` · `Id int` · `CustomerId int NULL` · `OccurredAt datetimeoffset(3)` · `EventType nvarchar(32)`

**Problem** · Write a query. Allocate 10% of all rows to the application event classes file. Round any fractional row count up. Priority — EventType reverse database collation order, then Id ascending.

**Expected output** · Id → EventType → CustomerId → OccurredAt

### Q012 — Tender channel budget

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `Id int` · `MethodId int` · `Status nvarchar(16)` · `AttemptedAt datetime2(0)`

**Problem** · Write a query. The tender channel budget review covers the first 4 places. Never split a MethodId group at the boundary. Priority — MethodId descending. Peer order is free.

**Expected output** · Id → MethodId → Status → AttemptedAt

### Q013 — Review batches

**Difficulty** · Intermediate

**Source** · `catalog.Reviews` · `Id int` · `OrderItemId int` · `Rating int` · `SubmittedAt datetime2(0)`

**Problem** · Write a query. Supply the first qualifying record for review batches. Priority — SubmittedAt earliest first, then Id ascending.

**Expected output** · Id → SubmittedAt → Rating → OrderItemId

### Q014 — Owner directory sample

**Difficulty** · Intermediate

**Source** · `core.Addresses` · `Id int` · `CustomerId int` · `MarketId int` · `PostalCode nvarchar(15) NULL`

**Problem** · Write a query. The owner directory sample review covers the first 47 places. Never split a CustomerId group at the boundary. Priority — CustomerId ascending. Peer order is free.

**Expected output** · Id → CustomerId → MarketId → PostalCode

### Q015 — Shift dates

**Difficulty** · Intermediate

**Source** · `hr.Attendance` · `Id int` · `EmployeeId int` · `WorkDate date` · `MinutesWorked int`

**Problem** · Write a query. The shift dates file must cover position 1. Keep the entire final group matching both WorkDate and MinutesWorked. Priority — WorkDate latest first, then MinutesWorked ascending. Peer order is free.

**Expected output** · Id → WorkDate → MinutesWorked → EmployeeId

### Q016 — Agent queues

**Difficulty** · Intermediate

**Source** · `support.Tickets` · `Id int` · `AgentId int NULL` · `ClosedAt datetime2(0) NULL` · `Subject nvarchar(90)`

**Problem** · Write a query. The agent queues file has 8 available slots. Fill them from the start of the register, stopping at capacity. Priority — AgentId ascending (NULLs first), then Id ascending.

**Expected output** · Id → AgentId → ClosedAt → Subject

## Advanced

### Q017 — Ticket conversations

**Difficulty** · Advanced

**Source** · `support.Messages` · `TicketId int` · `SentAt datetime2(0)` · `FromAgent bit`

**Problem** · Write a query. The ticket conversations review covers the first 3 places. Never split a TicketId group at the boundary. Priority — TicketId ascending. Peer order is free. Omit the row Id.

**Expected output** · TicketId → FromAgent → SentAt

### Q018 — Withdrawal times

**Difficulty** · Advanced

**Source** · `sales.Cancellations` · `Id int` · `OrderId int` · `CancelledAt datetime2(0)` · `Reason nvarchar(60)`

**Problem** · Write a query. Allocate 1.5% of all rows to the withdrawal times file. Round any fractional row count up. Priority — CancelledAt latest first, then Id ascending. Use CancelledAt for priority only.

**Expected output** · Id → Reason → OrderId

### Q019 — Stock thresholds

**Difficulty** · Advanced

**Source** · `inventory.Inventory` · `WarehouseId int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. The stock thresholds file must cover position 1. Keep the entire final group matching both ReorderPoint and OnHand. Priority — ReorderPoint descending, then OnHand ascending. Peer order is free. Omit the row Id.

**Expected output** · ReorderPoint → OnHand → WarehouseId

### Q020 — Posting reasons

**Difficulty** · Advanced

**Source** · `inventory.Movements` · `Id int` · `InventoryId int` · `PostedAt datetime2(0)` · `Reason nvarchar(20)` · `QtyDelta int`

**Problem** · Write a query. The posting reasons file must cover position 1. Keep the entire final group matching both Reason and QtyDelta. Priority — Reason forward database collation order, then QtyDelta descending. Peer order is free. Use Reason for priority only. Include InventoryId last under “Audit field”.

**Expected output** · Id → QtyDelta → PostedAt → Audit field

### Q021 — Input state groups

**Difficulty** · Advanced

**Source** · `staging.RawRecords` · `Id int` · `ExternalId nvarchar(40) NULL` · `RawCustomer nvarchar(40) NULL` · `RawStatus nvarchar(40) NULL`

**Problem** · Write a query. Allocate 5% of all rows to the input state groups file. Round any fractional row count up. Priority — RawStatus reverse database collation order (NULLs last), then Id ascending. Keep records with missing RawStatus eligible.

**Expected output** · Id → RawStatus → RawCustomer → ExternalId

### Q022 — Membership bands

**Difficulty** · Advanced

**Source** · `core.SegmentHistory` · `CustomerId int` · `SegmentId int` · `ValidFrom datetime2(0)`

**Problem** · Write a query. The membership bands review covers the first 4 places. Never split a SegmentId group at the boundary. Priority — SegmentId descending. Peer order is free. Omit the row Id.

**Expected output** · SegmentId → ValidFrom → CustomerId

### Q023 — Warehouse handoff

**Difficulty** · Advanced

**Source** · `inventory.Inventory` · `Id int` · `VariantId int` · `WarehouseId int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. The warehouse handoff review covers the first 8,002 places. Never split a WarehouseId group at the boundary. Priority — WarehouseId descending. Peer order is free. Include OnHand last under “Audit field”.

**Expected output** · Id → WarehouseId → ReorderPoint → VariantId → Audit field

### Q024 — Rewards sample

**Difficulty** · Advanced

**Source** · `core.LoyaltyTransactions` · `Id int` · `AccountId int` · `OrderId int` · `Points int` · `PostedAt datetime2(0)`

**Problem** · Write a query. Allocate 0.5% of all rows to the rewards sample file. Round any fractional row count up. Priority — Points ascending, then Id ascending. Omit the row Id. Include PostedAt last under “Audit field”.

**Expected output** · Points → AccountId → OrderId → Audit field

## Edge

### Q025 — Basket ownership

**Difficulty** · Edge cases and logical traps

**Source** · `sales.CartItems` · `Id int` · `CartId int` · `VariantId int` · `Qty int`

**Problem** · Write a query. The basket ownership review covers the first 22 places. Never split a CartId group at the boundary. Priority — CartId ascending. Peer order is free. Use CartId for priority only.

**Expected output** · Id → Qty → VariantId

### Q026 — Staff time sample

**Difficulty** · Edge cases and logical traps

**Source** · `hr.Attendance` · `Id int` · `EmployeeId int` · `WorkDate date` · `MinutesWorked int`

**Problem** · Write a query. The staff time sample file has 36 available slots. Fill them from the start of the register, stopping at capacity. Priority — EmployeeId ascending, then Id ascending.

**Expected output** · Id → EmployeeId → MinutesWorked → WorkDate

### Q027 — Zone coverage

**Difficulty** · Edge cases and logical traps

**Source** · `core.Markets` · `Id int` · `Country nvarchar(40)` · `ZoneName nvarchar(64)` · `CurrencyId int`

**Problem** · Write a query. Allocate 10% of all rows to the zone coverage file. Round any fractional row count up. Priority — ZoneName forward database collation order, then Id ascending. Use ZoneName for priority only.

**Expected output** · Id → CurrencyId → Country

### Q028 — Model families

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.Products` · `Id int` · `Label nvarchar(120)` · `CategoryId int` · `BrandId int` · `ReleasedOn date`

**Problem** · Write a query. The model families file must cover position 1. Keep the entire final group matching both CategoryId and BrandId. Priority — CategoryId ascending, then BrandId ascending. Peer order is free. Include Label last under “Audit field”.

**Expected output** · Id → CategoryId → BrandId → ReleasedOn → Audit field

### Q029 — Signup sample

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `MarketId int` · `JoinedAt datetime2(0)` · `BirthDate date NULL` · `Nickname nvarchar(100) NULL`

**Problem** · Write a query. The signup sample file has 49 available slots. Fill them from the start of the register, stopping at capacity. Priority — JoinedAt earliest first, then Id ascending. Omit the row Id. Include BirthDate last under “Audit field”.

**Expected output** · JoinedAt → MarketId → Nickname → Audit field

### Q030 — Movement sizes

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Movements` · `Id int` · `InventoryId int` · `Reason nvarchar(20)` · `QtyDelta int`

**Problem** · Write a query. The movement sizes review covers the first 22 places. Never split a QtyDelta group at the boundary. Priority — QtyDelta ascending. Peer order is free. Use QtyDelta for priority only.

**Expected output** · Id → Reason → InventoryId

### Q031 — SKU property handoff

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.AttributeValues` · `VariantId int` · `AttributeId int` · `OptionValue nvarchar(50)`

**Problem** · Write a query. The sku property handoff review covers the first 35 places. Never split a VariantId group at the boundary. Priority — VariantId ascending. Peer order is free. Omit the row Id.

**Expected output** · VariantId → AttributeId → OptionValue

### Q032 — Pay revision dates

**Difficulty** · Edge cases and logical traps

**Source** · `hr.SalaryHistory` · `Id int` · `EmployeeId int` · `EffectiveOn date` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. The pay revision dates file has 6 available slots. Fill them from the start of the register, stopping at capacity. Priority — EffectiveOn earliest first, then Id ascending. Use EffectiveOn for priority only.

**Expected output** · Id → AnnualUSD → EmployeeId
