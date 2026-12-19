# DISTINCT

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC.

## Basic

### Q001 — Currency history · Currency ID

**Difficulty** · Basic

**Source** · `finance.ExchangeRates` · `CurrencyId int`

**Problem** · Write a query. Rates express local units per USD. Provide one entry for each different CurrencyId represented in the source. Requested attributes — CurrencyId.

**Expected output** · CurrencyId

### Q002 — Voucher terms · Percent Off

**Difficulty** · Basic

**Source** · `marketing.Coupons` · `PercentOff int`

**Problem** · Write a query. An offered discount need never be redeemed. Build a list of the different discount percentages offered across all campaigns. Exclude voucher codes. Requested attributes — PercentOff.

**Expected output** · PercentOff

**Illustrative example** · Synthetic data only. Offers of 10, 10 and 25 percent produce two entries, 10 and 25, in either order.

### Q003 — Market coverage · Zone Name

**Difficulty** · Basic

**Source** · `core.Markets` · `ZoneName nvarchar(64)`

**Problem** · Write a query. Use registered markets irrespective of customer counts. Provide one entry for each different ZoneName represented in the source. Requested attributes — ZoneName.

**Expected output** · ZoneName

### Q004 — Stock coverage · Reorder Point

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `ReorderPoint int`

**Problem** · Write a query. A stock position refers to a variant at a site. Provide one entry for each different ReorderPoint represented in the source. Requested attributes — ReorderPoint.

**Expected output** · ReorderPoint

### Q005 — Contract terms · Started At

**Difficulty** · Basic

**Source** · `sales.Subscriptions` · `StartedAt datetime2(0)`

**Problem** · Write a query. Include contracts without an end date. Provide one entry for each different StartedAt represented in the source. Requested attributes — StartedAt.

**Expected output** · StartedAt

### Q006 — Basket conversion · Created At

**Difficulty** · Basic

**Source** · `sales.Carts` · `CreatedAt datetime2(0)`

**Problem** · Write a query. Include baskets without a purchase reference. Provide one entry for each different CreatedAt represented in the source. Requested attributes — CreatedAt.

**Expected output** · CreatedAt

### Q007 — Service queue · Subject

**Difficulty** · Basic

**Source** · `support.Tickets` · `Subject nvarchar(90)`

**Problem** · Write a query. Keep unresolved and unassigned tickets in scope. Provide one entry for each different Subject represented in the source. Requested attributes — Subject.

**Expected output** · Subject

### Q008 — Address register · Market ID

**Difficulty** · Basic

**Source** · `core.Addresses` · `MarketId int`

**Problem** · Write a query. Buyers can supply multiple destinations. Provide one entry for each different MarketId represented in the source. Requested attributes — MarketId.

**Expected output** · MarketId

## Intermediate

### Q009 — Import audit · Raw Customer

**Difficulty** · Intermediate

**Source** · `staging.RawRecords` · `RawDate nvarchar(40) NULL` · `RawCustomer nvarchar(40) NULL`

**Problem** · Write a query. Keep invalid and padded input in its stored form. Publish only observed combinations. A repeated first value can occur with different companion values. Requested attributes — RawCustomer, RawDate.

**Expected output** · RawCustomer → RawDate

### Q010 — Product range · Brand ID

**Difficulty** · Intermediate

**Source** · `catalog.Products` · `CategoryId int` · `BrandId int`

**Problem** · Write a query. Model records form the population, independent of SKU count. Publish only observed combinations. A repeated first value can occur with different companion values. Requested attributes — BrandId, CategoryId.

**Expected output** · BrandId → CategoryId

### Q011 — Line pricing · Qty

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `OrderId int` · `Qty int`

**Problem** · Write a query. The recorded discount applies to a line, and unit price is frozen at checkout. Publish only observed combinations. A repeated first value can occur with different companion values. Requested attributes — Qty, OrderId.

**Expected output** · Qty → OrderId

### Q012 — Inbound planning · Due On

**Difficulty** · Intermediate

**Source** · `inventory.PurchaseOrders` · `SupplierId int` · `DueOn date`

**Problem** · Write a query. A purchase header can cover several intake lines. Publish only observed combinations. A repeated first value can occur with different companion values. Requested attributes — DueOn, SupplierId.

**Expected output** · DueOn → SupplierId

### Q013 — Warehouse postings · Posted At

**Difficulty** · Intermediate

**Source** · `inventory.Movements` · `PostedAt datetime2(0)` · `QtyDelta int`

**Problem** · Write a query. Include consolidated dispatches in the source population. Publish only observed combinations. A repeated first value can occur with different companion values. Requested attributes — PostedAt, QtyDelta.

**Expected output** · PostedAt → QtyDelta

### Q014 — Processor activity · Event Type

**Difficulty** · Intermediate

**Source** · `finance.PaymentTransactions` · `EventType nvarchar(16)` · `Amount decimal(19,2)`

**Problem** · Write a query. An authorization and a capture can relate to one tender. Publish only observed combinations. A repeated first value can occur with different companion values. Requested attributes — EventType, Amount.

**Expected output** · EventType → Amount

### Q015 — Staff register · Hired On

**Difficulty** · Intermediate

**Source** · `hr.Employees` · `HiredOn date` · `LeftOn date NULL`

**Problem** · Write a query. A reporting assignment is part of an employee record. Publish only observed combinations. A repeated first value can occur with different companion values. Requested attributes — HiredOn, LeftOn.

**Expected output** · HiredOn → LeftOn

### Q016 — Basket contents · Qty

**Difficulty** · Intermediate

**Source** · `sales.CartItems` · `VariantId int` · `Qty int`

**Problem** · Write a query. Each line belongs to one basket and one variant. Publish only observed combinations. A repeated first value can occur with different companion values. Requested attributes — Qty, VariantId.

**Expected output** · Qty → VariantId

## Advanced

### Q017 — Tender attempts · Method ID

**Difficulty** · Advanced

**Source** · `finance.Payments` · `MethodId int` · `Amount decimal(19,2)` · `Status nvarchar(16)`

**Problem** · Write a query. Retain failed attempts alongside captures. Merge matching profiles only when all requested fields agree. Requested attributes — MethodId, Status, Amount.

**Expected output** · MethodId → Status → Amount

### Q018 — Application telemetry · Event Type

**Difficulty** · Advanced

**Source** · `analytics.AppEvents` · `CustomerId int NULL` · `OccurredAt datetimeoffset(3)` · `EventType nvarchar(32)`

**Problem** · Write a query. Anonymous activity remains in scope. Merge matching profiles only when all requested fields agree. Requested attributes — EventType, CustomerId, OccurredAt.

**Expected output** · EventType → CustomerId → OccurredAt

### Q019 — Variant properties · Attribute ID

**Difficulty** · Advanced

**Source** · `catalog.AttributeValues` · `AttributeId int` · `OptionValue nvarchar(50)`

**Problem** · Write a query. An option belongs to a particular variant and attribute. Merge matching profiles only when all requested fields agree. Requested attributes — AttributeId, OptionValue.

**Expected output** · AttributeId → OptionValue

### Q020 — Membership archive · Segment ID

**Difficulty** · Advanced

**Source** · `core.SegmentHistory` · `SegmentId int` · `ValidFrom datetime2(0)`

**Problem** · Write a query. Include previous assignments as well as recent ones. Merge matching profiles only when all requested fields agree. Requested attributes — SegmentId, ValidFrom.

**Expected output** · SegmentId → ValidFrom

### Q021 — Parcel handoff · Provider ID

**Difficulty** · Advanced

**Source** · `logistics.Shipments` · `ProviderId int` · `DeliveredAt datetime2(0) NULL`

**Problem** · Write a query. Each shipment carries its own delivery timeline. Merge matching profiles only when all requested fields agree. Requested attributes — ProviderId, DeliveredAt.

**Expected output** · ProviderId → DeliveredAt

### Q022 — Catalog pricing · Effective On

**Difficulty** · Advanced

**Source** · `catalog.PriceHistory` · `EffectiveOn date` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Retain superseded quotes. Merge matching profiles only when all requested fields agree. Requested attributes — EffectiveOn, UnitPrice.

**Expected output** · EffectiveOn → UnitPrice

### Q023 — Shift records · Minutes Worked

**Difficulty** · Advanced

**Source** · `hr.Attendance` · `WorkDate date` · `MinutesWorked int`

**Problem** · Write a query. Only recorded shifts count as observations. Merge matching profiles only when all requested fields agree. Requested attributes — MinutesWorked, WorkDate.

**Expected output** · MinutesWorked → WorkDate

### Q024 — Reward postings · Points

**Difficulty** · Advanced

**Source** · `core.LoyaltyTransactions` · `AccountId int` · `Points int`

**Problem** · Write a query. Posted points measure activity before subsequent returns. Merge matching profiles only when all requested fields agree. Requested attributes — Points, AccountId.

**Expected output** · Points → AccountId

## Edge

### Q025 — Customer profiles · Nickname

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Nickname nvarchar(100) NULL`

**Problem** · Write a query. Separate the profile grain from the buyer’s order history. Provide one entry for each different Nickname represented in the source. Requested attributes — Nickname. Use database equality for case, padding and accents. Any matching stored spelling is acceptable. Include missing values in the comparison.

**Expected output** · Nickname

### Q026 — Import audit · Raw Status

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `RawStatus nvarchar(40) NULL`

**Problem** · Write a query. Keep invalid and padded input in its stored form. Provide one entry for each different RawStatus represented in the source. Requested attributes — RawStatus. Use database equality for case, padding and accents. Any matching stored spelling is acceptable. Include missing values in the comparison.

**Expected output** · RawStatus

### Q027 — Import audit · External ID

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `ExternalId nvarchar(40) NULL`

**Problem** · Write a query. Keep invalid and padded input in its stored form. Provide one entry for each different ExternalId represented in the source. Requested attributes — ExternalId. Use database equality for case, padding and accents. Any matching stored spelling is acceptable. Include missing values in the comparison.

**Expected output** · ExternalId

### Q028 — Application telemetry · Customer ID

**Difficulty** · Edge cases and logical traps

**Source** · `analytics.AppEvents` · `CustomerId int NULL`

**Problem** · Write a query. Anonymous activity remains in scope. Provide one entry for each different CustomerId represented in the source. Requested attributes — CustomerId. Include missing values in the comparison.

**Expected output** · CustomerId

### Q029 — Staff register · Manager ID

**Difficulty** · Edge cases and logical traps

**Source** · `hr.Employees` · `ManagerId int NULL`

**Problem** · Write a query. A reporting assignment is part of an employee record. Provide one entry for each different ManagerId represented in the source. Requested attributes — ManagerId. Include missing values in the comparison.

**Expected output** · ManagerId

### Q030 — Customer profiles · Credit Limit

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. Separate the profile grain from the buyer’s order history. Provide one entry for each different CreditLimit represented in the source. Requested attributes — CreditLimit. Compare before display rounding. Include missing values in the comparison.

**Expected output** · CreditLimit

### Q031 — Stock coverage · On Hand

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Inventory` · `OnHand int`

**Problem** · Write a query. A stock position refers to a variant at a site. Provide one entry for each different OnHand represented in the source. Requested attributes — OnHand.

**Expected output** · OnHand

### Q032 — Service queue · Closed At

**Difficulty** · Edge cases and logical traps

**Source** · `support.Tickets` · `ClosedAt datetime2(0) NULL`

**Problem** · Write a query. Keep unresolved and unassigned tickets in scope. Provide one entry for each different ClosedAt represented in the source. Requested attributes — ClosedAt. Retain the entire time or date value at its recorded precision. Include missing values in the comparison.

**Expected output** · ClosedAt
