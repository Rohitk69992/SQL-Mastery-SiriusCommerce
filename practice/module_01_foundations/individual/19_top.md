# TOP

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC.

## Basic

### Q001 — Currency archive sample

**Difficulty** · Basic

**Source** · `finance.ExchangeRates` · `Id int` · `CurrencyId int` · `EffectiveOn date` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. The currency archive sample file has 3 available slots. Fill them from the start of the register, stopping at capacity. Priority — CurrencyId ascending, then Id descending.

**Expected output** · Id → CurrencyId → EffectiveOn → UnitsPerUSD

### Q002 — Discount exposure

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `VariantId int` · `Qty int` · `Discount decimal(19,2)`

**Problem** · Write a query. The discount exposure file has 6 available slots. Fill them from the start of the register, stopping at capacity. Priority — Discount descending, then Id ascending.

**Expected output** · Id → Discount → Qty → VariantId

### Q003 — Stock count sample

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `VariantId int` · `WarehouseId int` · `OnHand int`

**Problem** · Write a query. The stock count sample file has 10 available slots. Fill them from the start of the register, stopping at capacity. Priority — OnHand descending, then Id descending.

**Expected output** · Id → OnHand → WarehouseId → VariantId

### Q004 — Basket intake

**Difficulty** · Basic

**Source** · `sales.Carts` · `Id int` · `CustomerId int` · `CreatedAt datetime2(0)` · `ConvertedOrderId int NULL`

**Problem** · Write a query. The basket intake file has 15 available slots. Fill them from the start of the register, stopping at capacity. Priority — CreatedAt latest first, then Id ascending.

**Expected output** · Id → CreatedAt → CustomerId → ConvertedOrderId

### Q005 — Time zone directory

**Difficulty** · Basic

**Source** · `core.Markets` · `Id int` · `Country nvarchar(40)` · `ZoneName nvarchar(64)` · `CurrencyId int`

**Problem** · Write a query. The time zone directory file has 7 available slots. Fill them from the start of the register, stopping at capacity. Priority — ZoneName forward database collation order, then Id descending.

**Expected output** · Id → ZoneName → CurrencyId → Country

### Q006 — Contact sample

**Difficulty** · Basic

**Source** · `marketing.Interactions` · `Id int` · `CampaignId int` · `CustomerId int` · `EventType nvarchar(20)`

**Problem** · Write a query. Supply the first qualifying record for contact sample. Priority — EventType forward database collation order, then Id ascending.

**Expected output** · Id → EventType → CampaignId → CustomerId

### Q007 — Milestone chronology

**Difficulty** · Basic

**Source** · `sales.StatusHistory` · `Id int` · `OrderId int` · `Status nvarchar(16)` · `ChangedAt datetime2(0)`

**Problem** · Write a query. The milestone chronology file has 9 available slots. Fill them from the start of the register, stopping at capacity. Priority — ChangedAt latest first, then Id descending.

**Expected output** · Id → ChangedAt → Status → OrderId

### Q008 — Hiring cohort sample

**Difficulty** · Basic

**Source** · `hr.Employees` · `Id int` · `DepartmentId int` · `HiredOn date` · `LeftOn date NULL`

**Problem** · Write a query. The hiring cohort sample file has 4 available slots. Fill them from the start of the register, stopping at capacity. Priority — HiredOn earliest first, then Id ascending.

**Expected output** · Id → HiredOn → DepartmentId → LeftOn

### Q009 — Model coverage

**Difficulty** · Basic

**Source** · `catalog.Products` · `Id int` · `Label nvarchar(120)` · `CategoryId int` · `BrandId int`

**Problem** · Write a query. The model coverage file has 12 available slots. Fill them from the start of the register, stopping at capacity. Priority — CategoryId ascending, then Id descending.

**Expected output** · Id → CategoryId → BrandId → Label

### Q010 — Campaign calendar

**Difficulty** · Basic

**Source** · `marketing.Campaigns` · `Id int` · `Label nvarchar(80)` · `StartsOn date` · `EndsOn date`

**Problem** · Write a query. The campaign calendar file has 8 available slots. Fill them from the start of the register, stopping at capacity. Priority — StartsOn earliest first, then Id ascending.

**Expected output** · Id → StartsOn → EndsOn → Label

## Intermediate

### Q011 — Repricing budget

**Difficulty** · Intermediate

**Source** · `catalog.PriceHistory` · `Id int` · `ProductId int` · `EffectiveOn date` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Allocate 0.25% of all rows to the repricing budget file. Round any fractional row count up. Priority — ProductId ascending, then Id descending.

**Expected output** · Id → ProductId → EffectiveOn → UnitPrice

### Q012 — Scan sample

**Difficulty** · Intermediate

**Source** · `logistics.TrackingEvents` · `Id int` · `ShipmentId int` · `ScannedAt datetime2(0)` · `EventType nvarchar(30)`

**Problem** · Write a query. Allocate 1.5% of all rows to the scan sample file. Round any fractional row count up. Priority — ScannedAt latest first, then Id ascending.

**Expected output** · Id → ScannedAt → EventType → ShipmentId

### Q013 — Voucher rate review

**Difficulty** · Intermediate

**Source** · `marketing.Coupons` · `Id int` · `CampaignId int` · `Code nvarchar(24)` · `PercentOff int`

**Problem** · Write a query. Allocate 2.75% of all rows to the voucher rate review file. Round any fractional row count up. Priority — PercentOff ascending, then Id descending.

**Expected output** · Id → PercentOff → CampaignId → Code

### Q014 — Salary benchmark

**Difficulty** · Intermediate

**Source** · `hr.SalaryHistory` · `Id int` · `EmployeeId int` · `EffectiveOn date` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. Allocate 10% of all rows to the salary benchmark file. Round any fractional row count up. Priority — AnnualUSD ascending, then Id ascending.

**Expected output** · Id → AnnualUSD → EffectiveOn → EmployeeId

### Q015 — Supplier territory

**Difficulty** · Intermediate

**Source** · `inventory.Suppliers` · `Id int` · `Label nvarchar(90)` · `MarketId int` · `LeadDays int`

**Problem** · Write a query. Allocate 12.5% of all rows to the supplier territory file. Round any fractional row count up. Priority — MarketId ascending, then Id descending.

**Expected output** · Id → MarketId → LeadDays → Label

### Q016 — Risk triage

**Difficulty** · Intermediate

**Source** · `support.FraudAlerts` · `Id int` · `PaymentId int` · `Score int` · `ReviewedBy int NULL`

**Problem** · Write a query. Allocate 5% of all rows to the risk triage file. Round any fractional row count up. Priority — Score ascending, then Id ascending.

**Expected output** · Id → Score → ReviewedBy → PaymentId

### Q017 — Reward exposure

**Difficulty** · Intermediate

**Source** · `core.LoyaltyTransactions` · `Id int` · `AccountId int` · `OrderId int` · `Points int`

**Problem** · Write a query. Allocate 3.125% of all rows to the reward exposure file. Round any fractional row count up. Priority — Points ascending, then Id descending.

**Expected output** · Id → Points → AccountId → OrderId

### Q018 — Anonymous usage

**Difficulty** · Intermediate

**Source** · `analytics.AppEvents` · `Id int` · `CustomerId int NULL` · `OccurredAt datetimeoffset(3)` · `EventType nvarchar(32)`

**Problem** · Write a query. Allocate 8.5% of all rows to the anonymous usage file. Round any fractional row count up. Priority — CustomerId ascending (NULLs first), then Id ascending. Keep records with missing CustomerId eligible.

**Expected output** · Id → CustomerId → EventType → OccurredAt

### Q019 — Customer intake

**Difficulty** · Intermediate

**Source** · `core.Customers` · `Id int` · `MarketId int` · `JoinedAt datetime2(0)` · `Nickname nvarchar(100) NULL`

**Problem** · Write a query. Allocate 15% of all rows to the customer intake file. Round any fractional row count up. Priority — JoinedAt earliest first, then Id descending.

**Expected output** · Id → JoinedAt → MarketId → Nickname

### Q020 — Service ownership

**Difficulty** · Intermediate

**Source** · `support.Tickets` · `Id int` · `AgentId int NULL` · `ClosedAt datetime2(0) NULL` · `Subject nvarchar(90)`

**Problem** · Write a query. Allocate 0.5% of all rows to the service ownership file. Round any fractional row count up. Priority — AgentId ascending (NULLs first), then Id ascending. Keep records with missing AgentId eligible.

**Expected output** · Id → AgentId → ClosedAt → Subject

## Advanced

### Q021 — Contract expiry

**Difficulty** · Advanced

**Source** · `sales.Subscriptions` · `Id int` · `CustomerId int` · `PlanId int` · `EndedAt datetime2(0) NULL`

**Problem** · Write a query. The contract expiry file has 3 available slots. Fill them from the start of the register, stopping at capacity. Priority — EndedAt latest first (NULLs last), then PlanId ascending, then Id descending. Keep records with missing EndedAt eligible. Omit the row Id.

**Expected output** · EndedAt → PlanId → CustomerId

### Q022 — Intake status

**Difficulty** · Advanced

**Source** · `staging.RawRecords` · `Id int` · `ExternalId nvarchar(40) NULL` · `RawCustomer nvarchar(40) NULL` · `RawStatus nvarchar(40) NULL`

**Problem** · Write a query. The intake status file has 6 available slots. Fill them from the start of the register, stopping at capacity. Priority — RawStatus reverse database collation order (NULLs last), then RawCustomer reverse database collation order (NULLs last), then Id ascending. Keep records with missing RawStatus eligible. Use RawStatus for priority only.

**Expected output** · Id → RawCustomer → ExternalId

### Q023 — Return receipts

**Difficulty** · Advanced

**Source** · `sales.Returns` · `Id int` · `OrderId int` · `ReceivedAt datetime2(0)` · `Reason nvarchar(60)`

**Problem** · Write a query. The return receipts file has 10 available slots. Fill them from the start of the register, stopping at capacity. Priority — ReceivedAt latest first, then Reason forward database collation order, then Id descending.

**Expected output** · Id → ReceivedAt → Reason → OrderId

### Q024 — Basket stock

**Difficulty** · Advanced

**Source** · `sales.CartItems` · `Id int` · `CartId int` · `VariantId int` · `Qty int`

**Problem** · Write a query. The basket stock file has 15 available slots. Fill them from the start of the register, stopping at capacity. Priority — VariantId ascending, then Qty descending, then Id ascending. Omit the row Id.

**Expected output** · VariantId → Qty → CartId

### Q025 — Tender attempts

**Difficulty** · Advanced

**Source** · `finance.Payments` · `Id int` · `MethodId int` · `Amount decimal(19,2)` · `AttemptedAt datetime2(0)`

**Problem** · Write a query. The tender attempts file has 7 available slots. Fill them from the start of the register, stopping at capacity. Priority — AttemptedAt earliest first, then MethodId ascending, then Id descending. Use AttemptedAt for priority only.

**Expected output** · Id → MethodId → Amount

### Q026 — Warehouse posting window

**Difficulty** · Advanced

**Source** · `inventory.Movements` · `Id int` · `InventoryId int` · `PostedAt datetime2(0)` · `Reason nvarchar(20)` · `QtyDelta int`

**Problem** · Write a query. Supply the first qualifying record for warehouse posting window. Priority — PostedAt earliest first, then Reason reverse database collation order, then Id ascending. Include QtyDelta last under “Audit field”.

**Expected output** · Id → PostedAt → Reason → InventoryId → Audit field

### Q027 — Service thread

**Difficulty** · Advanced

**Source** · `support.Messages` · `Id int` · `TicketId int` · `SentAt datetime2(0)` · `FromAgent bit`

**Problem** · Write a query. The service thread file has 9 available slots. Fill them from the start of the register, stopping at capacity. Priority — TicketId ascending, then FromAgent ascending, then Id descending. Omit the row Id.

**Expected output** · TicketId → FromAgent → SentAt

### Q028 — Root category coverage

**Difficulty** · Advanced

**Source** · `catalog.Categories` · `Id int` · `Label nvarchar(70)` · `ParentId int NULL`

**Problem** · Write a query. The root category coverage file has 4 available slots. Fill them from the start of the register, stopping at capacity. Priority — ParentId ascending (NULLs first), then Label reverse database collation order, then Id ascending. Keep records with missing ParentId eligible. Use ParentId for priority only.

**Expected output** · Id → Label

### Q029 — Segment entry dates

**Difficulty** · Advanced

**Source** · `core.SegmentHistory` · `Id int` · `CustomerId int` · `SegmentId int` · `ValidFrom datetime2(0)`

**Problem** · Write a query. The segment entry dates file has 12 available slots. Fill them from the start of the register, stopping at capacity. Priority — ValidFrom earliest first, then SegmentId ascending, then Id descending.

**Expected output** · Id → ValidFrom → SegmentId → CustomerId

### Q030 — Invoice amounts

**Difficulty** · Advanced

**Source** · `finance.Invoices` · `Id int` · `OrderId int` · `IssuedAt datetime2(0)` · `Amount decimal(19,2)`

**Problem** · Write a query. The invoice amounts file has 8 available slots. Fill them from the start of the register, stopping at capacity. Priority — Amount ascending, then IssuedAt latest first, then Id ascending. Omit the row Id.

**Expected output** · Amount → IssuedAt → OrderId

## Edge

### Q031 — Cancelled attendance export

**Difficulty** · Edge cases and logical traps

**Source** · `hr.Attendance` · `Id int` · `EmployeeId int` · `WorkDate date` · `MinutesWorked int`

**Problem** · Write a query. The attendance export was cancelled after the layout was agreed. Deliver the requested headings with zero records.

**Expected output** · Id → MinutesWorked → WorkDate

### Q032 — Feedback intake

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.Reviews` · `Id int` · `OrderItemId int` · `Rating int` · `SubmittedAt datetime2(0)`

**Problem** · Write a query. Allocate 1.5% of all rows to the feedback intake file. Round any fractional row count up. Priority — SubmittedAt earliest first, then Rating descending, then Id ascending.

**Expected output** · Id → SubmittedAt → Rating → OrderItemId

### Q033 — Authorization chronology

**Difficulty** · Edge cases and logical traps

**Source** · `finance.PaymentTransactions` · `Id int` · `PaymentId int` · `EventType nvarchar(16)` · `OccurredAt datetime2(0)`

**Problem** · Write a query. The authorization chronology file has 500 available slots. Fill them from the start of the register, stopping at capacity. Priority — OccurredAt earliest first, then EventType forward database collation order, then Id descending. Omit the row Id.

**Expected output** · OccurredAt → EventType → PaymentId

### Q034 — Withdrawal log

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Cancellations` · `Id int` · `OrderId int` · `CancelledAt datetime2(0)` · `Reason nvarchar(60)`

**Problem** · Write a query. The withdrawal log file has 500 available slots. Fill them from the start of the register, stopping at capacity. Priority — CancelledAt latest first, then Reason reverse database collation order, then Id ascending. Use CancelledAt for priority only.

**Expected output** · Id → Reason → OrderId

### Q035 — Vendor price sample

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.SupplierProducts` · `Id int` · `SupplierId int` · `ProductId int` · `UnitCost decimal(19,2)`

**Problem** · Write a query. The vendor price sample file has 81 available slots. Fill them from the start of the register, stopping at capacity. Priority — SupplierId ascending, then UnitCost ascending, then Id descending.

**Expected output** · Id → SupplierId → UnitCost → ProductId

### Q036 — Checkout chronology

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Orders` · `Id int` · `CustomerId int` · `AddressId int` · `OrderedAt datetime2(0)` · `Total decimal(19,2)`

**Problem** · Write a query. Allocate 5% of all rows to the checkout chronology file. Round any fractional row count up. Priority — OrderedAt earliest first, then CustomerId descending, then Id ascending. Omit the row Id. Include AddressId last under “Audit field”.

**Expected output** · OrderedAt → CustomerId → Total → Audit field

### Q037 — Dispatch sample

**Difficulty** · Edge cases and logical traps

**Source** · `logistics.Shipments` · `Id int` · `ProviderId int` · `ShippedAt datetime2(0)` · `PromisedAt datetime2(0)`

**Problem** · Write a query. The dispatch sample file has 500 available slots. Fill them from the start of the register, stopping at capacity. Priority — ShippedAt earliest first, then ProviderId ascending, then Id descending. Use ShippedAt for priority only.

**Expected output** · Id → ProviderId → PromisedAt

### Q038 — Inbound commitments

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.PurchaseOrders` · `Id int` · `SupplierId int` · `WarehouseId int` · `OrderedOn date` · `DueOn date`

**Problem** · Write a query. The inbound commitments file has 500 available slots. Fill them from the start of the register, stopping at capacity. Priority — DueOn earliest first, then WarehouseId descending, then Id ascending. Include OrderedOn last under “Audit field”.

**Expected output** · Id → DueOn → WarehouseId → SupplierId → Audit field

### Q039 — Address territory

**Difficulty** · Edge cases and logical traps

**Source** · `core.Addresses` · `Id int` · `CustomerId int` · `MarketId int` · `IsPrimary bit`

**Problem** · Write a query. The address territory file has 500 available slots. Fill them from the start of the register, stopping at capacity. Priority — MarketId descending, then IsPrimary ascending, then Id descending. Omit the row Id.

**Expected output** · MarketId → IsPrimary → CustomerId

### Q040 — Variant specifications

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.AttributeValues` · `Id int` · `VariantId int` · `AttributeId int` · `OptionValue nvarchar(50)`

**Problem** · Write a query. Allocate 0.5% of all rows to the variant specifications file. Round any fractional row count up. Priority — VariantId ascending, then AttributeId descending, then Id ascending. Use VariantId for priority only.

**Expected output** · Id → AttributeId → OptionValue
