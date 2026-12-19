# OFFSET and FETCH

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC.

## Basic

### Q001 — Voucher browser

**Difficulty** · Basic

**Source** · `marketing.Coupons` · `Id int` · `CampaignId int` · `Code nvarchar(24)` · `PercentOff int`

**Problem** · Write a query. Return page 1 of the register at 4 rows per page. Page numbering begins at one. Priority — PercentOff ascending, then Id descending.

**Expected output** · Id → PercentOff → CampaignId → Code

**Illustrative example** · Synthetic data only. If a page holds four records and the register has only three, its first page contains three records.

### Q002 — Payroll review

**Difficulty** · Basic

**Source** · `hr.SalaryHistory` · `Id int` · `EmployeeId int` · `EffectiveOn date` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. Return page 2 of the register at 7 rows per page. Page numbering begins at one. Priority — AnnualUSD descending, then Id ascending.

**Expected output** · Id → AnnualUSD → EffectiveOn → EmployeeId

### Q003 — Supplier directory

**Difficulty** · Basic

**Source** · `inventory.Suppliers` · `Id int` · `Label nvarchar(90)` · `MarketId int` · `LeadDays int`

**Problem** · Write a query. Return page 3 of the register at 10 rows per page. Page numbering begins at one. Priority — MarketId ascending, then Id ascending.

**Expected output** · Id → MarketId → LeadDays → Label

### Q004 — Risk review queue

**Difficulty** · Basic

**Source** · `support.FraudAlerts` · `Id int` · `PaymentId int` · `Score int` · `ReviewedBy int NULL`

**Problem** · Write a query. Return page 4 of the register at 12 rows per page. Page numbering begins at one. Priority — Score descending, then Id descending.

**Expected output** · Id → Score → ReviewedBy → PaymentId

### Q005 — Loyalty statement

**Difficulty** · Basic

**Source** · `core.LoyaltyTransactions` · `Id int` · `AccountId int` · `OrderId int` · `Points int`

**Problem** · Write a query. Return page 1 of the register at 25 rows per page. Page numbering begins at one. Priority — Points ascending, then Id ascending.

**Expected output** · Id → Points → AccountId → OrderId

### Q006 — Application feed

**Difficulty** · Basic

**Source** · `analytics.AppEvents` · `Id int` · `CustomerId int NULL` · `OccurredAt datetimeoffset(3)` · `EventType nvarchar(32)`

**Problem** · Write a query. Return page 2 of the register at 32 rows per page. Page numbering begins at one. Priority — CustomerId descending (NULLs last), then Id ascending.

**Expected output** · Id → CustomerId → EventType → OccurredAt

### Q007 — Signup directory

**Difficulty** · Basic

**Source** · `core.Customers` · `Id int` · `MarketId int` · `JoinedAt datetime2(0)` · `Nickname nvarchar(100) NULL`

**Problem** · Write a query. Return page 3 of the register at 50 rows per page. Page numbering begins at one. Priority — JoinedAt earliest first, then Id descending.

**Expected output** · Id → JoinedAt → MarketId → Nickname

### Q008 — Case queue

**Difficulty** · Basic

**Source** · `support.Tickets` · `Id int` · `AgentId int NULL` · `ClosedAt datetime2(0) NULL` · `Subject nvarchar(90)`

**Problem** · Write a query. Return page 4 of the register at 100 rows per page. Page numbering begins at one. Priority — AgentId descending (NULLs last), then Id ascending.

**Expected output** · Id → AgentId → ClosedAt → Subject

### Q009 — Contract renewal

**Difficulty** · Basic

**Source** · `sales.Subscriptions` · `Id int` · `CustomerId int` · `PlanId int` · `EndedAt datetime2(0) NULL`

**Problem** · Write a query. Return page 1 of the register at 15 rows per page. Page numbering begins at one. Priority — EndedAt earliest first (NULLs first), then Id ascending.

**Expected output** · Id → EndedAt → PlanId → CustomerId

### Q010 — Malformed batch

**Difficulty** · Basic

**Source** · `staging.RawRecords` · `Id int` · `ExternalId nvarchar(40) NULL` · `RawCustomer nvarchar(40) NULL` · `RawStatus nvarchar(40) NULL`

**Problem** · Write a query. Return page 2 of the register at 20 rows per page. Page numbering begins at one. Priority — RawStatus reverse database collation order (NULLs last), then Id descending.

**Expected output** · Id → RawStatus → RawCustomer → ExternalId

## Intermediate

### Q011 — Return feed

**Difficulty** · Intermediate

**Source** · `sales.Returns` · `Id int` · `OrderId int` · `ReceivedAt datetime2(0)` · `Reason nvarchar(60)`

**Problem** · Write a query. The return feed transfer stopped at record 31. Deliver up to 4 further entries without overlap. Priority — ReceivedAt earliest first, then Reason reverse database collation order, then Id ascending.

**Expected output** · Id → ReceivedAt → Reason → OrderId

### Q012 — Variant register

**Difficulty** · Intermediate

**Source** · `sales.CartItems` · `Id int` · `CartId int` · `VariantId int` · `Qty int`

**Problem** · Write a query. The variant register transfer stopped at record 34. Deliver up to 7 further entries without overlap. Priority — VariantId descending, then Qty ascending, then Id ascending.

**Expected output** · Id → VariantId → Qty → CartId

### Q013 — Payment history

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `Id int` · `MethodId int` · `Amount decimal(19,2)` · `AttemptedAt datetime2(0)`

**Problem** · Write a query. The payment history transfer stopped at record 37. Deliver up to 10 further entries without overlap. Priority — AttemptedAt earliest first, then MethodId descending, then Id descending.

**Expected output** · Id → AttemptedAt → MethodId → Amount

### Q014 — Warehouse journal

**Difficulty** · Intermediate

**Source** · `inventory.Movements` · `Id int` · `InventoryId int` · `PostedAt datetime2(0)` · `Reason nvarchar(20)`

**Problem** · Write a query. The warehouse journal transfer stopped at record 40. Deliver up to 12 further entries without overlap. Priority — PostedAt latest first, then Reason forward database collation order, then Id ascending.

**Expected output** · Id → PostedAt → Reason → InventoryId

### Q015 — Support conversation

**Difficulty** · Intermediate

**Source** · `support.Messages` · `Id int` · `TicketId int` · `SentAt datetime2(0)` · `FromAgent bit`

**Problem** · Write a query. The support conversation transfer stopped at record 43. Deliver up to 25 further entries without overlap. Priority — TicketId ascending, then FromAgent descending, then Id ascending.

**Expected output** · Id → TicketId → FromAgent → SentAt

### Q016 — Category register

**Difficulty** · Intermediate

**Source** · `catalog.Categories` · `Id int` · `Label nvarchar(70)` · `ParentId int NULL`

**Problem** · Write a query. The category register transfer stopped at record 46. Deliver up to 32 further entries without overlap. Priority — ParentId descending (NULLs last), then Label forward database collation order, then Id descending.

**Expected output** · Id → ParentId → Label

### Q017 — Membership transfer

**Difficulty** · Intermediate

**Source** · `core.SegmentHistory` · `Id int` · `CustomerId int` · `SegmentId int` · `ValidFrom datetime2(0)`

**Problem** · Write a query. The membership transfer transfer stopped at record 49. Deliver up to 50 further entries without overlap. Priority — ValidFrom earliest first, then SegmentId descending, then Id ascending.

**Expected output** · Id → ValidFrom → SegmentId → CustomerId

### Q018 — Invoice feed

**Difficulty** · Intermediate

**Source** · `finance.Invoices` · `Id int` · `OrderId int` · `IssuedAt datetime2(0)` · `Amount decimal(19,2)`

**Problem** · Write a query. The invoice feed transfer stopped at record 52. Deliver up to 100 further entries without overlap. Priority — Amount descending, then IssuedAt earliest first, then Id ascending.

**Expected output** · Id → Amount → IssuedAt → OrderId

### Q019 — Workday register

**Difficulty** · Intermediate

**Source** · `hr.Attendance` · `Id int` · `EmployeeId int` · `WorkDate date` · `MinutesWorked int`

**Problem** · Write a query. The workday register transfer stopped at record 55. Deliver up to 15 further entries without overlap. Priority — EmployeeId ascending, then MinutesWorked descending, then Id descending.

**Expected output** · Id → EmployeeId → MinutesWorked → WorkDate

### Q020 — Moderation queue

**Difficulty** · Intermediate

**Source** · `catalog.Reviews` · `Id int` · `OrderItemId int` · `Rating int` · `SubmittedAt datetime2(0)`

**Problem** · Write a query. The moderation queue transfer stopped at record 58. Deliver up to 20 further entries without overlap. Priority — SubmittedAt latest first, then Rating ascending, then Id ascending.

**Expected output** · Id → SubmittedAt → Rating → OrderItemId

## Advanced

### Q021 — Processor replay

**Difficulty** · Advanced

**Source** · `finance.PaymentTransactions` · `Id int` · `PaymentId int` · `EventType nvarchar(16)` · `OccurredAt datetime2(0)`

**Problem** · Write a query. Continue the processor replay at one-based position 15,374 for up to 4 rows. The file boundary may fall within one OccurredAt group. Priority — OccurredAt earliest first, then Id ascending.

**Expected output** · Id → OccurredAt → EventType → PaymentId

### Q022 — Cancellation archive

**Difficulty** · Advanced

**Source** · `sales.Cancellations` · `Id int` · `OrderId int` · `CancelledAt datetime2(0)` · `Reason nvarchar(60)`

**Problem** · Write a query. Continue the cancellation archive at one-based position 7,652 for up to 7 rows. The file boundary may fall within one CancelledAt group. Exclude CancelledAt from the output. Priority — CancelledAt latest first, then Id descending.

**Expected output** · Id → Reason → OrderId

### Q023 — Vendor reconciliation

**Difficulty** · Advanced

**Source** · `inventory.SupplierProducts` · `Id int` · `SupplierId int` · `ProductId int` · `UnitCost decimal(19,2)`

**Problem** · Write a query. Continue the vendor reconciliation at one-based position 82 for up to 10 rows. The file boundary may fall within one SupplierId group. Priority — SupplierId ascending, then Id ascending.

**Expected output** · Id → SupplierId → UnitCost → ProductId

### Q024 — Checkout replay

**Difficulty** · Advanced

**Source** · `sales.Orders` · `Id int` · `CustomerId int` · `AddressId int` · `OrderedAt datetime2(0)` · `Total decimal(19,2)`

**Problem** · Write a query. Continue the checkout replay at one-based position 12,739 for up to 12 rows. The file boundary may fall within one OrderedAt group. Exclude OrderedAt from the output. Priority — OrderedAt earliest first, then Id descending.

**Expected output** · Id → CustomerId → Total → Audit field

### Q025 — Fulfillment delivery

**Difficulty** · Advanced

**Source** · `logistics.Shipments` · `Id int` · `ProviderId int` · `ShippedAt datetime2(0)` · `PromisedAt datetime2(0)`

**Problem** · Write a query. Continue the fulfillment delivery at one-based position 3,837 for up to 25 rows. The file boundary may fall within one ShippedAt group. Priority — ShippedAt earliest first, then Id ascending.

**Expected output** · Id → ShippedAt → ProviderId → PromisedAt

### Q026 — Inbound shipment

**Difficulty** · Advanced

**Source** · `inventory.PurchaseOrders` · `Id int` · `SupplierId int` · `WarehouseId int` · `OrderedOn date` · `DueOn date`

**Problem** · Write a query. Continue the inbound shipment at one-based position 1,274 for up to 32 rows. The file boundary may fall within one DueOn group. Exclude DueOn from the output. Priority — DueOn earliest first, then Id descending.

**Expected output** · Id → WarehouseId → SupplierId → Audit field

### Q027 — Delivery destination

**Difficulty** · Advanced

**Source** · `core.Addresses` · `Id int` · `CustomerId int` · `MarketId int` · `IsPrimary bit`

**Problem** · Write a query. Continue the delivery destination at one-based position 36,024 for up to 50 rows. The file boundary may fall within one MarketId group. Priority — MarketId descending, then Id ascending.

**Expected output** · Id → MarketId → IsPrimary → CustomerId

### Q028 — Product details

**Difficulty** · Advanced

**Source** · `catalog.AttributeValues` · `Id int` · `VariantId int` · `AttributeId int` · `OptionValue nvarchar(50)`

**Problem** · Write a query. Continue the product details at one-based position 5 for up to 100 rows. The file boundary may fall within one VariantId group. Exclude VariantId from the output. Priority — VariantId ascending, then Id descending.

**Expected output** · Id → AttributeId → OptionValue

### Q029 — Currency archive

**Difficulty** · Advanced

**Source** · `finance.ExchangeRates` · `Id int` · `CurrencyId int` · `EffectiveOn date` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. Continue the currency archive at one-based position 2 for up to 15 rows. The file boundary may fall within one CurrencyId group. Priority — CurrencyId descending, then Id ascending.

**Expected output** · Id → CurrencyId → EffectiveOn → UnitsPerUSD

### Q030 — Order line register

**Difficulty** · Advanced

**Source** · `sales.OrderItems` · `Id int` · `VariantId int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Continue the order line register at one-based position 583 for up to 20 rows. The file boundary may fall within one VariantId group. Exclude VariantId from the output. Priority — VariantId ascending, then Id descending.

**Expected output** · Id → Qty → UnitPrice

## Edge

### Q031 — Warehouse exhaustion

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Inventory` · `Id int` · `VariantId int` · `WarehouseId int` · `OnHand int`

**Problem** · Write a query. The warehouse exhaustion request starts at row 24,001 (one-based), with space for 4. Preserve the layout even if the result is empty. Priority — OnHand ascending, then WarehouseId descending, then Id descending.

**Expected output** · Id → OnHand → WarehouseId → VariantId

### Q032 — Basket archive

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Carts` · `Id int` · `CustomerId int` · `CreatedAt datetime2(0)` · `ConvertedOrderId int NULL`

**Problem** · Write a query. The basket archive request starts at row 9,677 (one-based), with space for 7. Preserve the layout even if the result is empty. Priority — CreatedAt latest first, then CustomerId ascending, then Id ascending.

**Expected output** · Id → CreatedAt → CustomerId → ConvertedOrderId

### Q033 — Final time zones

**Difficulty** · Edge cases and logical traps

**Source** · `core.Markets` · `Id int` · `Country nvarchar(40)` · `ZoneName nvarchar(64)` · `CurrencyId int`

**Problem** · Write a query. The final time zones request starts at row 2 (one-based), with space for 10. Preserve the layout even if the result is empty. Priority — ZoneName forward database collation order, then CurrencyId descending, then Id ascending.

**Expected output** · Id → ZoneName → CurrencyId → Country

### Q034 — Contact overrun

**Difficulty** · Edge cases and logical traps

**Source** · `marketing.Interactions` · `Id int` · `CustomerId int` · `EventType nvarchar(20)` · `OccurredAt datetime2(0)`

**Problem** · Write a query. The contact overrun request starts at row 500,002 (one-based), with space for 12. Preserve the layout even if the result is empty. Priority — OccurredAt latest first, then EventType forward database collation order, then Id descending.

**Expected output** · Id → OccurredAt → EventType → CustomerId

### Q035 — Initial milestones

**Difficulty** · Edge cases and logical traps

**Source** · `sales.StatusHistory` · `Id int` · `OrderId int` · `Status nvarchar(16)` · `ChangedAt datetime2(0)`

**Problem** · Write a query. The initial milestones request starts at row 1 (one-based), with space for 25. Preserve the layout even if the result is empty. Priority — ChangedAt earliest first, then Status reverse database collation order, then Id ascending.

**Expected output** · Id → ChangedAt → Status → OrderId

### Q036 — Final staff roster

**Difficulty** · Edge cases and logical traps

**Source** · `hr.Employees` · `Id int` · `DepartmentId int` · `ManagerId int NULL` · `HiredOn date` · `LeftOn date NULL`

**Problem** · Write a query. The final staff roster request starts at row 4,969 (one-based), with space for 32. Preserve the layout even if the result is empty. Priority — DepartmentId descending, then ManagerId ascending (NULLs first), then Id ascending.

**Expected output** · Id → DepartmentId → ManagerId → LeftOn → Audit field

### Q037 — Last models

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.Products` · `Id int` · `Label nvarchar(120)` · `CategoryId int` · `BrandId int`

**Problem** · Write a query. The last models request starts at row 19,999 (one-based), with space for 50. Preserve the layout even if the result is empty. Priority — CategoryId ascending, then BrandId descending, then Id descending.

**Expected output** · Id → CategoryId → BrandId → Label

### Q038 — Exhausted campaign file

**Difficulty** · Edge cases and logical traps

**Source** · `marketing.Campaigns` · `Id int` · `Label nvarchar(80)` · `StartsOn date` · `EndsOn date` · `Budget decimal(19,2)`

**Problem** · Write a query. The exhausted campaign file request starts at row 131 (one-based), with space for 100. Preserve the layout even if the result is empty. Priority — StartsOn latest first, then EndsOn earliest first, then Id ascending.

**Expected output** · Id → StartsOn → EndsOn → Label → Audit field

### Q039 — Quote tail

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.PriceHistory` · `Id int` · `ProductId int` · `EffectiveOn date` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. The quote tail request starts at row 39,998 (one-based), with space for 15. Preserve the layout even if the result is empty. Priority — UnitPrice ascending, then EffectiveOn latest first, then Id ascending.

**Expected output** · Id → UnitPrice → EffectiveOn → ProductId

### Q040 — Final tracking batch

**Difficulty** · Edge cases and logical traps

**Source** · `logistics.TrackingEvents` · `Id int` · `ShipmentId int` · `ScannedAt datetime2(0)` · `EventType nvarchar(30)`

**Problem** · Write a query. The final tracking batch request starts at row 15,982 (one-based), with space for 20. Preserve the layout even if the result is empty. Priority — ScannedAt latest first, then EventType forward database collation order, then Id descending.

**Expected output** · Id → ScannedAt → EventType → ShipmentId
