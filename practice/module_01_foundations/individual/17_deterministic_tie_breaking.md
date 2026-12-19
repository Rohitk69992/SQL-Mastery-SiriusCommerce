# Deterministic tie breaking

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC.

## Basic

### Q001 — Supply offers — Supplier ID replay

**Difficulty** · Basic

**Source** · `inventory.SupplierProducts` · `Id int` · `SupplierId int` · `ProductId int`

**Problem** · Write a query. A product can have competing quotes. Build a replayable delivery queue. Priority — SupplierId ascending, then Id ascending.

**Expected output** · Id → ProductId → SupplierId

### Q002 — Pay history — Effective On replay

**Difficulty** · Basic

**Source** · `hr.SalaryHistory` · `Id int` · `EmployeeId int` · `EffectiveOn date`

**Problem** · Write a query. Keep historical rates in scope after a revision. Build a replayable delivery queue. Priority — EffectiveOn latest first, then Id ascending.

**Expected output** · Id → EmployeeId → EffectiveOn

### Q003 — Carrier scans — Scanned At replay

**Difficulty** · Basic

**Source** · `logistics.TrackingEvents` · `Id int` · `ShipmentId int` · `ScannedAt datetime2(0)`

**Problem** · Write a query. Use individual scans regardless of parcel count. Build a replayable delivery queue. Priority — ScannedAt earliest first, then Id ascending.

**Expected output** · Id → ShipmentId → ScannedAt

### Q004 — Shift records — Work Date replay

**Difficulty** · Basic

**Source** · `hr.Attendance` · `Id int` · `EmployeeId int` · `WorkDate date`

**Problem** · Write a query. Only recorded shifts count as observations. Build a replayable delivery queue. Priority — WorkDate earliest first, then Id descending.

**Expected output** · Id → EmployeeId → WorkDate

### Q005 — Campaign calendar — Starts On replay

**Difficulty** · Basic

**Source** · `marketing.Campaigns` · `Id int` · `Label nvarchar(80)` · `StartsOn date`

**Problem** · Write a query. A campaign may exist without an interaction. Build a replayable delivery queue. Priority — StartsOn latest first, then Id ascending.

**Expected output** · Id → Label → StartsOn

### Q006 — Membership archive — Segment ID replay

**Difficulty** · Basic

**Source** · `core.SegmentHistory` · `Id int` · `CustomerId int` · `SegmentId int`

**Problem** · Write a query. Include previous assignments as well as recent ones. Build a replayable delivery queue. Priority — SegmentId ascending, then Id ascending.

**Expected output** · Id → CustomerId → SegmentId

### Q007 — Service transcript — From Agent replay

**Difficulty** · Basic

**Source** · `support.Messages` · `Id int` · `TicketId int` · `FromAgent bit`

**Problem** · Write a query. A ticket may contribute multiple replies. Build a replayable delivery queue. Priority — FromAgent ascending, then Id descending.

**Expected output** · Id → TicketId → FromAgent

### Q008 — Campaign response — Campaign ID replay

**Difficulty** · Basic

**Source** · `marketing.Interactions` · `Id int` · `CampaignId int` · `CustomerId int`

**Problem** · Write a query. Repeated contact with the same buyer is in scope. Build a replayable delivery queue. Priority — CampaignId ascending, then Id ascending.

**Expected output** · Id → CustomerId → CampaignId

## Intermediate

### Q009 — Tender attempts — Amount replay

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `Id int` · `MethodId int` · `Amount decimal(19,2)` · `AttemptedAt datetime2(0)`

**Problem** · Write a query. Retain failed attempts alongside captures. The receiver must be able to reproduce the file sequence on an unchanged snapshot. Priority — Amount ascending, then MethodId descending, then Id ascending.

**Expected output** · Id → AttemptedAt → Amount → MethodId

### Q010 — Basket conversion — Created At replay

**Difficulty** · Intermediate

**Source** · `sales.Carts` · `Id int` · `CustomerId int` · `CreatedAt datetime2(0)` · `ConvertedOrderId int NULL`

**Problem** · Write a query. Include baskets without a purchase reference. The receiver must be able to reproduce the file sequence on an unchanged snapshot. Priority — CreatedAt latest first, then CustomerId ascending, then Id descending.

**Expected output** · Id → ConvertedOrderId → CreatedAt → CustomerId

### Q011 — Line pricing — Discount replay

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Id int` · `VariantId int` · `Qty int` · `Discount decimal(19,2)`

**Problem** · Write a query. The recorded discount applies to a line, and unit price is frozen at checkout. The receiver must be able to reproduce the file sequence on an unchanged snapshot. Priority — Discount descending, then Qty ascending, then Id descending.

**Expected output** · Id → VariantId → Discount → Qty

### Q012 — Contract terms — Started At replay

**Difficulty** · Intermediate

**Source** · `sales.Subscriptions` · `Id int` · `CustomerId int` · `PlanId int` · `StartedAt datetime2(0)`

**Problem** · Write a query. Include contracts without an end date. The receiver must be able to reproduce the file sequence on an unchanged snapshot. Priority — StartedAt earliest first, then PlanId descending, then Id ascending.

**Expected output** · Id → CustomerId → StartedAt → PlanId

### Q013 — Variant properties — Attribute ID replay

**Difficulty** · Intermediate

**Source** · `catalog.AttributeValues` · `Id int` · `VariantId int` · `AttributeId int` · `OptionValue nvarchar(50)`

**Problem** · Write a query. An option belongs to a particular variant and attribute. The receiver must be able to reproduce the file sequence on an unchanged snapshot. Priority — AttributeId ascending, then OptionValue forward database collation order, then Id ascending.

**Expected output** · Id → VariantId → AttributeId → OptionValue

### Q014 — Customer profiles — Market ID replay

**Difficulty** · Intermediate

**Source** · `core.Customers` · `Id int` · `MarketId int` · `Nickname nvarchar(100) NULL` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. Separate the profile grain from the buyer’s order history. The receiver must be able to reproduce the file sequence on an unchanged snapshot. Priority — MarketId ascending, then CreditLimit descending (NULLs last), then Id ascending.

**Expected output** · Id → Nickname → MarketId → CreditLimit

### Q015 — Reward postings — Points replay

**Difficulty** · Intermediate

**Source** · `core.LoyaltyTransactions` · `Id int` · `AccountId int` · `OrderId int` · `Points int`

**Problem** · Write a query. Posted points measure activity before subsequent returns. The receiver must be able to reproduce the file sequence on an unchanged snapshot. Priority — Points ascending, then AccountId ascending, then Id ascending.

**Expected output** · Id → OrderId → Points → AccountId

### Q016 — Checkout audit — Total replay

**Difficulty** · Intermediate

**Source** · `sales.Orders` · `Id int` · `CustomerId int` · `OrderedAt datetime2(0)` · `Total decimal(19,2)`

**Problem** · Write a query. A checkout is recorded even if it never becomes a captured payment. The receiver must be able to reproduce the file sequence on an unchanged snapshot. Priority — Total descending, then CustomerId ascending, then Id descending.

**Expected output** · Id → OrderedAt → Total → CustomerId

## Advanced

### Q017 — Sourcing directory — Market ID replay

**Difficulty** · Advanced

**Source** · `inventory.Suppliers` · `Id int` · `Label nvarchar(90)` · `MarketId int` · `LeadDays int`

**Problem** · Write a query. The population is the supplier directory, independent of its product offers. Prepare a stable audit extract without exposing extra ordering fields. Suppress MarketId in the delivered columns. Priority — MarketId ascending, then LeadDays descending, then Label forward database collation order, then Id descending.

**Expected output** · Label → LeadDays

### Q018 — Withdrawals — Cancelled At replay

**Difficulty** · Advanced

**Source** · `sales.Cancellations` · `Id int` · `OrderId int` · `CancelledAt datetime2(0)` · `Reason nvarchar(60)`

**Problem** · Write a query. Each observation is a recorded cancellation. Prepare a stable audit extract without exposing extra ordering fields. Priority — CancelledAt earliest first, then Reason forward database collation order, then OrderId ascending, then Id ascending.

**Expected output** · Id → OrderId → CancelledAt → Reason

### Q019 — Feedback — Submitted At replay

**Difficulty** · Advanced

**Source** · `catalog.Reviews` · `Id int` · `OrderItemId int` · `Rating int` · `SubmittedAt datetime2(0)`

**Problem** · Write a query. A score remains a review even without a comment. Prepare a stable audit extract without exposing extra ordering fields. Suppress SubmittedAt in the delivered columns. Priority — SubmittedAt latest first, then Rating ascending, then OrderItemId descending, then Id ascending.

**Expected output** · Id → OrderItemId → Rating

### Q020 — Catalog pricing — Effective On replay

**Difficulty** · Advanced

**Source** · `catalog.PriceHistory` · `Id int` · `ProductId int` · `EffectiveOn date` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Retain superseded quotes. Prepare a stable audit extract without exposing extra ordering fields. Priority — EffectiveOn earliest first, then UnitPrice ascending, then ProductId ascending, then Id ascending.

**Expected output** · ProductId → EffectiveOn → UnitPrice

### Q021 — Issued bills — Issued At replay

**Difficulty** · Advanced

**Source** · `finance.Invoices` · `Id int` · `OrderId int` · `IssuedAt datetime2(0)` · `Amount decimal(19,2)`

**Problem** · Write a query. Invoice value belongs to the bill irrespective of the number of payments. Prepare a stable audit extract without exposing extra ordering fields. Suppress IssuedAt in the delivered columns. Priority — IssuedAt latest first, then Amount ascending, then OrderId descending, then Id ascending.

**Expected output** · Id → OrderId → Amount

### Q022 — Product range — Brand ID replay

**Difficulty** · Advanced

**Source** · `catalog.Products` · `Id int` · `Label nvarchar(120)` · `CategoryId int` · `BrandId int`

**Problem** · Write a query. Model records form the population, independent of SKU count. Prepare a stable audit extract without exposing extra ordering fields. Priority — BrandId ascending, then CategoryId descending, then Label forward database collation order, then Id descending.

**Expected output** · Label → BrandId → CategoryId

### Q023 — Checkout milestones — Changed At replay

**Difficulty** · Advanced

**Source** · `sales.StatusHistory` · `Id int` · `OrderId int` · `Status nvarchar(16)` · `ChangedAt datetime2(0)`

**Problem** · Write a query. Historical transitions remain in scope after a later change. Prepare a stable audit extract without exposing extra ordering fields. Suppress ChangedAt in the delivered columns. Priority — ChangedAt earliest first, then Status reverse database collation order, then OrderId ascending, then Id descending.

**Expected output** · OrderId → Status

### Q024 — Warehouse postings — Posted At replay

**Difficulty** · Advanced

**Source** · `inventory.Movements` · `Id int` · `InventoryId int` · `PostedAt datetime2(0)` · `Reason nvarchar(20)`

**Problem** · Write a query. Preserve the posting grain even for consolidated dispatches. Prepare a stable audit extract without exposing extra ordering fields. Priority — PostedAt latest first, then Reason forward database collation order, then InventoryId descending, then Id ascending.

**Expected output** · Id → InventoryId → PostedAt → Reason

## Edge

### Q025 — Market coverage — Zone Name replay

**Difficulty** · Edge cases and logical traps

**Source** · `core.Markets` · `Id int` · `Country nvarchar(40)` · `ZoneName nvarchar(64)`

**Problem** · Write a query. Use registered markets irrespective of customer counts. The handoff must give each source row a reproducible place, including repeated leading values. Priority — ZoneName forward database collation order, then Id ascending.

**Expected output** · Country → ZoneName

### Q026 — Basket contents — Variant ID replay

**Difficulty** · Edge cases and logical traps

**Source** · `sales.CartItems` · `Id int` · `CartId int` · `VariantId int`

**Problem** · Write a query. Each line belongs to one basket and one variant. The handoff must give each source row a reproducible place, including repeated leading values. Priority — VariantId descending, then Id ascending.

**Expected output** · Id → CartId → VariantId

### Q027 — Import audit — Raw Customer replay

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `Id int` · `ExternalId nvarchar(40) NULL` · `RawCustomer nvarchar(40) NULL`

**Problem** · Write a query. Keep invalid and padded input in its stored form. The handoff must give each source row a reproducible place, including repeated leading values. Suppress RawCustomer in the delivered columns. Priority — RawCustomer forward database collation order (NULLs first), then Id ascending.

**Expected output** · Id → ExternalId

### Q028 — Currency history — Effective On replay

**Difficulty** · Edge cases and logical traps

**Source** · `finance.ExchangeRates` · `Id int` · `EffectiveOn date` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. Rates express local units per USD. The handoff must give each source row a reproducible place, including repeated leading values. Priority — EffectiveOn earliest first, then Id descending.

**Expected output** · UnitsPerUSD → EffectiveOn

### Q029 — Service queue — Subject replay

**Difficulty** · Edge cases and logical traps

**Source** · `support.Tickets` · `Id int` · `OpenedAt datetime2(0)` · `Subject nvarchar(90)`

**Problem** · Write a query. Keep unresolved and unassigned tickets in scope. The handoff must give each source row a reproducible place, including repeated leading values. Suppress Subject in the delivered columns. Priority — Subject reverse database collation order, then Id ascending.

**Expected output** · Id → OpenedAt

### Q030 — Address register — Market ID replay

**Difficulty** · Edge cases and logical traps

**Source** · `core.Addresses` · `Id int` · `CustomerId int` · `MarketId int`

**Problem** · Write a query. Buyers can supply multiple destinations. The handoff must give each source row a reproducible place, including repeated leading values. Priority — MarketId ascending, then Id ascending.

**Expected output** · CustomerId → MarketId

### Q031 — Parcel handoff — Promised At replay

**Difficulty** · Edge cases and logical traps

**Source** · `logistics.Shipments` · `Id int` · `ShippedAt datetime2(0)` · `PromisedAt datetime2(0)`

**Problem** · Write a query. Each shipment carries its own delivery timeline. The handoff must give each source row a reproducible place, including repeated leading values. Priority — PromisedAt earliest first, then Id descending.

**Expected output** · ShippedAt → PromisedAt

### Q032 — Risk review — Raised At replay

**Difficulty** · Edge cases and logical traps

**Source** · `support.FraudAlerts` · `Id int` · `PaymentId int` · `RaisedAt datetime2(0)`

**Problem** · Write a query. An alert is evidence of a flag only. The handoff must give each source row a reproducible place, including repeated leading values. Priority — RaisedAt earliest first, then Id ascending.

**Expected output** · Id → PaymentId → RaisedAt
