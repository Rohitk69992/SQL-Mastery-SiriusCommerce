# Mixed 2 · Lookup panels

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC.

## Basic

### Q001 — Warehouse postings · Posted At

**Difficulty** · Basic

**Source** · `inventory.Movements` · `PostedAt datetime2(0)`

**Problem** · Write a query. Include consolidated dispatches in the source population. Provide one entry for each different PostedAt represented in the source. Requested attributes — PostedAt. Append the text “Source” as a separate final cell.

**Expected output** · PostedAt → Value 2

### Q002 — Category tree · Parent ID

**Difficulty** · Basic

**Source** · `catalog.Categories` · `ParentId int NULL`

**Problem** · Write a query. Include top-level nodes. Provide one entry for each different ParentId represented in the source. Requested attributes — ParentId. Append the text “Source” as a separate final cell.

**Expected output** · ParentId → Value 2

### Q003 — Inbound planning · Due On

**Difficulty** · Basic

**Source** · `inventory.PurchaseOrders` · `DueOn date`

**Problem** · Write a query. A purchase header can cover several intake lines. Provide one entry for each different DueOn represented in the source. Requested attributes — DueOn. Append the text “Source” as a separate final cell.

**Expected output** · DueOn → Value 2

### Q004 — Parcel handoff · Delivered At

**Difficulty** · Basic

**Source** · `logistics.Shipments` · `DeliveredAt datetime2(0) NULL`

**Problem** · Write a query. Each shipment carries its own delivery timeline. Provide one entry for each different DeliveredAt represented in the source. Requested attributes — DeliveredAt. Append the text “Source” as a separate final cell.

**Expected output** · DeliveredAt → Value 2

## Intermediate

### Q005 — Basket contents · Qty

**Difficulty** · Intermediate

**Source** · `sales.CartItems` · `CartId int` · `Qty int`

**Problem** · Write a query. Each line belongs to one basket and one variant. Publish only observed combinations. A repeated first value can occur with different companion values. Requested attributes — Qty, CartId. Append the numeric standard 1.00 as a separate final cell.

**Expected output** · Qty → CartId → Value 3

### Q006 — Address register · Is Primary

**Difficulty** · Intermediate

**Source** · `core.Addresses` · `PostalCode nvarchar(15) NULL` · `IsPrimary bit`

**Problem** · Write a query. Buyers can supply multiple destinations. Publish only observed combinations. A repeated first value can occur with different companion values. Requested attributes — IsPrimary, PostalCode. Append the numeric standard 1.00 as a separate final cell.

**Expected output** · IsPrimary → PostalCode → Value 3

### Q007 — Feedback · Rating

**Difficulty** · Intermediate

**Source** · `catalog.Reviews` · `Rating int` · `Body nvarchar(500) NULL`

**Problem** · Write a query. A score remains a review even without a comment. Publish only observed combinations. A repeated first value can occur with different companion values. Requested attributes — Rating, Body. Append the numeric standard 1.00 as a separate final cell.

**Expected output** · Rating → Body → Value 3

### Q008 — Basket conversion · Converted Order ID

**Difficulty** · Intermediate

**Source** · `sales.Carts` · `CreatedAt datetime2(0)` · `ConvertedOrderId int NULL`

**Problem** · Write a query. Include baskets without a purchase reference. Publish only observed combinations. A repeated first value can occur with different companion values. Requested attributes — ConvertedOrderId, CreatedAt. Append the numeric standard 1.00 as a separate final cell.

**Expected output** · ConvertedOrderId → CreatedAt → Value 3

## Advanced

### Q009 — Stock coverage · Warehouse ID

**Difficulty** · Advanced

**Source** · `inventory.Inventory` · `WarehouseId int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. A stock position refers to a variant at a site. Merge matching profiles only when all requested fields agree. Requested attributes — WarehouseId, ReorderPoint, OnHand. Append the printed code “000” as a separate cell. Repeat WarehouseId after that cell for the comparison panel.

**Expected output** · WarehouseId → ReorderPoint → OnHand → Value 4 → WarehouseId

### Q010 — Customer profiles · Market ID

**Difficulty** · Advanced

**Source** · `core.Customers` · `FullName nvarchar(100)` · `MarketId int` · `Nickname nvarchar(100) NULL`

**Problem** · Write a query. Separate the profile grain from the buyer’s order history. Merge matching profiles only when all requested fields agree. Requested attributes — MarketId, Nickname, FullName. Append the printed code “000” as a separate cell. Repeat MarketId after that cell for the comparison panel.

**Expected output** · MarketId → Nickname → FullName → Value 4 → MarketId

### Q011 — Campaign calendar · Starts On

**Difficulty** · Advanced

**Source** · `marketing.Campaigns` · `StartsOn date` · `EndsOn date`

**Problem** · Write a query. A campaign may exist without an interaction. Merge matching profiles only when all requested fields agree. Requested attributes — StartsOn, EndsOn. Append the printed code “000” as a separate cell. Repeat StartsOn after that cell for the comparison panel.

**Expected output** · StartsOn → EndsOn → Value 3 → StartsOn

### Q012 — Warehouse postings · Reason

**Difficulty** · Advanced

**Source** · `inventory.Movements` · `PostedAt datetime2(0)` · `Reason nvarchar(20)` · `QtyDelta int`

**Problem** · Write a query. Include consolidated dispatches in the source population. Merge matching profiles only when all requested fields agree. Requested attributes — Reason, PostedAt, QtyDelta. Append the printed code “000” as a separate cell. Repeat Reason after that cell for the comparison panel.

**Expected output** · Reason → PostedAt → QtyDelta → Value 4 → Reason

## Edge

### Q013 — Processor activity · Amount

**Difficulty** · Edge cases and logical traps

**Source** · `finance.PaymentTransactions` · `Amount decimal(19,2)`

**Problem** · Write a query. An authorization and a capture can relate to one tender. Provide one entry for each different Amount represented in the source. Requested attributes — Amount. Append a zero-length text note as a separate cell. Compare before display rounding. Repeat Amount after that cell for the comparison panel.

**Expected output** · Amount → Value 2 → Amount

### Q014 — Membership archive · Valid From

**Difficulty** · Edge cases and logical traps

**Source** · `core.SegmentHistory` · `ValidFrom datetime2(0)`

**Problem** · Write a query. Include previous assignments as well as recent ones. Provide one entry for each different ValidFrom represented in the source. Requested attributes — ValidFrom. Append a zero-length text note as a separate cell. Retain the entire time or date value at its recorded precision. Repeat ValidFrom after that cell for the comparison panel.

**Expected output** · ValidFrom → Value 2 → ValidFrom

### Q015 — Shift records · Minutes Worked

**Difficulty** · Edge cases and logical traps

**Source** · `hr.Attendance` · `MinutesWorked int`

**Problem** · Write a query. Only recorded shifts count as observations. Provide one entry for each different MinutesWorked represented in the source. Requested attributes — MinutesWorked. Append a zero-length text note as a separate cell. Repeat MinutesWorked after that cell for the comparison panel.

**Expected output** · MinutesWorked → Value 2 → MinutesWorked

### Q016 — Catalog pricing · Effective On

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.PriceHistory` · `EffectiveOn date`

**Problem** · Write a query. Retain superseded quotes. Provide one entry for each different EffectiveOn represented in the source. Requested attributes — EffectiveOn. Append a zero-length text note as a separate cell. Retain the entire time or date value at its recorded precision. Repeat EffectiveOn after that cell for the comparison panel.

**Expected output** · EffectiveOn → Value 2 → EffectiveOn
