# Mixed 8 · Partner data exchange

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC.

## Basic

### Q001 — Basket conversion · Customer ID

**Difficulty** · Basic

**Source** · `sales.Carts` · `CustomerId int`

**Problem** · Write a query. Include baskets without a purchase reference. Provide one entry for each different CustomerId represented in the source. Attribute every stored field to “BasketFeed”. Precede the stored fields with the exact text “Checkout Conversion” under Origin. Map CustomerId in order to the remaining headings.

**Expected output** · Origin → Group

### Q002 — Sourcing directory · Market ID

**Difficulty** · Basic

**Source** · `inventory.Suppliers` · `MarketId int`

**Problem** · Write a query. The population is the supplier directory, independent of its product offers. Provide one entry for each different MarketId represented in the source. Attribute every stored field to “PartnerFeed”. Precede the stored fields with the exact text “Sourcing Lead Times” under Origin. Map MarketId in order to the remaining headings.

**Expected output** · Origin → Group

### Q003 — Line pricing · Qty

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Qty int`

**Problem** · Write a query. The recorded discount applies to a line, and unit price is frozen at checkout. Provide one entry for each different Qty represented in the source. Attribute every stored field to “LineFeed”. Precede the stored fields with the exact text “Basket Pricing Behavior” under Origin. Map Qty in order to the remaining headings.

**Expected output** · Origin → Group

### Q004 — Basket contents · Cart ID

**Difficulty** · Basic

**Source** · `sales.CartItems` · `CartId int`

**Problem** · Write a query. Each line belongs to one basket and one variant. Provide one entry for each different CartId represented in the source. Attribute every stored field to “EntryFeed”. Precede the stored fields with the exact text “Basket Composition” under Origin. Map CartId in order to the remaining headings.

**Expected output** · Origin → Group

### Q005 — Address register · Postal Code

**Difficulty** · Basic

**Source** · `core.Addresses` · `PostalCode nvarchar(15) NULL`

**Problem** · Write a query. Buyers can supply multiple destinations. Provide one entry for each different PostalCode represented in the source. Attribute every stored field to “DestinationFeed”. Precede the stored fields with the exact text “Delivery Coverage” under Origin. Map PostalCode in order to the remaining headings.

**Expected output** · Origin → Group

### Q006 — Staff register · Left On

**Difficulty** · Basic

**Source** · `hr.Employees` · `LeftOn date NULL`

**Problem** · Write a query. A reporting assignment is part of an employee record. Provide one entry for each different LeftOn represented in the source. Attribute every stored field to “WorkerFeed”. Precede the stored fields with the exact text “Staff Reporting Structure” under Origin. Map LeftOn in order to the remaining headings.

**Expected output** · Origin → Group

## Intermediate

### Q007 — Stock coverage · Reorder Point

**Difficulty** · Intermediate

**Source** · `inventory.Inventory` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. A stock position refers to a variant at a site. Publish only observed combinations. A repeated first value can occur with different companion values. Attribute every stored field to “PositionFeed”. Precede the stored fields with the exact text “Site Replenishment Policy” under Origin. Map ReorderPoint, OnHand in order to the remaining headings.

**Expected output** · Origin → Group → Detail

### Q008 — Inbound planning · Supplier ID

**Difficulty** · Intermediate

**Source** · `inventory.PurchaseOrders` · `SupplierId int` · `OrderedOn date`

**Problem** · Write a query. A purchase header can cover several intake lines. Publish only observed combinations. A repeated first value can occur with different companion values. Attribute every stored field to “PurchaseFeed”. Precede the stored fields with the exact text “Inbound Scheduling” under Origin. Map SupplierId, OrderedOn in order to the remaining headings.

**Expected output** · Origin → Group → Detail

### Q009 — Application telemetry · Customer ID

**Difficulty** · Intermediate

**Source** · `analytics.AppEvents` · `CustomerId int NULL` · `OccurredAt datetimeoffset(3)`

**Problem** · Write a query. Anonymous activity remains in scope. Publish only observed combinations. A repeated first value can occur with different companion values. Attribute every stored field to “SignalFeed”. Precede the stored fields with the exact text “Application Telemetry” under Origin. Map CustomerId, OccurredAt in order to the remaining headings.

**Expected output** · Origin → Group → Detail

### Q010 — Customer profiles · Credit Limit

**Difficulty** · Intermediate

**Source** · `core.Customers` · `JoinedAt datetime2(0)` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. Separate the profile grain from the buyer’s order history. Publish only observed combinations. A repeated first value can occur with different companion values. Attribute every stored field to “ProfileFeed”. Precede the stored fields with the exact text “Regional Credit Coverage” under Origin. Map CreditLimit, JoinedAt in order to the remaining headings.

**Expected output** · Origin → Group → Detail

### Q011 — Contract terms · Plan ID

**Difficulty** · Intermediate

**Source** · `sales.Subscriptions` · `PlanId int` · `EndedAt datetime2(0) NULL`

**Problem** · Write a query. Include contracts without an end date. Publish only observed combinations. A repeated first value can occur with different companion values. Attribute every stored field to “ContractFeed”. Precede the stored fields with the exact text “Membership Lifecycle” under Origin. Map PlanId, EndedAt in order to the remaining headings.

**Expected output** · Origin → Group → Detail

### Q012 — Checkout audit · Customer ID

**Difficulty** · Intermediate

**Source** · `sales.Orders` · `CustomerId int` · `AddressId int`

**Problem** · Write a query. A checkout is recorded even if it never becomes a captured payment. Publish only observed combinations. A repeated first value can occur with different companion values. Attribute every stored field to “CheckoutFeed”. Precede the stored fields with the exact text “Buyer Lifecycle Register” under Origin. Map CustomerId, AddressId in order to the remaining headings.

**Expected output** · Origin → Group → Detail

## Advanced

### Q013 — Line pricing · Qty

**Difficulty** · Advanced

**Source** · `sales.OrderItems` · `OrderId int` · `Qty int` · `Discount decimal(19,2)`

**Problem** · Write a query. The recorded discount applies to a line, and unit price is frozen at checkout. Merge matching profiles only when all requested fields agree. Attribute every stored field to “LineFeed”. Precede the stored fields with the exact text “Basket Pricing Behavior” under Origin. Map Qty, Discount, OrderId in order to the remaining headings.

**Expected output** · Origin → Group → Detail → Dimension

### Q014 — Customer profiles · Market ID

**Difficulty** · Advanced

**Source** · `core.Customers` · `MarketId int` · `JoinedAt datetime2(0)` · `BirthDate date NULL`

**Problem** · Write a query. Separate the profile grain from the buyer’s order history. Merge matching profiles only when all requested fields agree. Attribute every stored field to “ProfileFeed”. Precede the stored fields with the exact text “Regional Credit Coverage” under Origin. Map MarketId, JoinedAt, BirthDate in order to the remaining headings.

**Expected output** · Origin → Group → Detail → Dimension

### Q015 — Import audit · Raw Customer

**Difficulty** · Advanced

**Source** · `staging.RawRecords` · `ExternalId nvarchar(40) NULL` · `RawAmount nvarchar(40) NULL` · `RawCustomer nvarchar(40) NULL`

**Problem** · Write a query. Keep invalid and padded input in its stored form. Merge matching profiles only when all requested fields agree. Attribute every stored field to “ImportFeed”. Precede the stored fields with the exact text “Source Quality” under Origin. Map RawCustomer, ExternalId, RawAmount in order to the remaining headings.

**Expected output** · Origin → Group → Detail → Dimension

### Q016 — Service queue · Closed At

**Difficulty** · Advanced

**Source** · `support.Tickets` · `CustomerId int` · `ClosedAt datetime2(0) NULL` · `Subject nvarchar(90)`

**Problem** · Write a query. Keep unresolved and unassigned tickets in scope. Merge matching profiles only when all requested fields agree. Attribute every stored field to “CaseFeed”. Precede the stored fields with the exact text “Support Ownership” under Origin. Map ClosedAt, Subject, CustomerId in order to the remaining headings.

**Expected output** · Origin → Group → Detail → Dimension

### Q017 — Basket conversion · Customer ID

**Difficulty** · Advanced

**Source** · `sales.Carts` · `CustomerId int` · `ConvertedOrderId int NULL`

**Problem** · Write a query. Include baskets without a purchase reference. Merge matching profiles only when all requested fields agree. Attribute every stored field to “BasketFeed”. Precede the stored fields with the exact text “Checkout Conversion” under Origin. Map CustomerId, ConvertedOrderId in order to the remaining headings.

**Expected output** · Origin → Group → Detail

### Q018 — Campaign response · Event Type

**Difficulty** · Advanced

**Source** · `marketing.Interactions` · `EventType nvarchar(20)` · `OccurredAt datetime2(0)`

**Problem** · Write a query. Repeated contact with the same buyer is in scope. Merge matching profiles only when all requested fields agree. Attribute every stored field to “ContactFeed”. Precede the stored fields with the exact text “Campaign Participation” under Origin. Map EventType, OccurredAt in order to the remaining headings.

**Expected output** · Origin → Group → Detail

## Edge

### Q019 — Service transcript · Body

**Difficulty** · Edge cases and logical traps

**Source** · `support.Messages` · `Body nvarchar(400)`

**Problem** · Write a query. A ticket may contribute multiple replies. Provide one entry for each different Body represented in the source. Attribute every stored field to “ReplyFeed”. Precede the stored fields with the exact text “Service Correspondence” under Origin. Map Body in order to the remaining headings. Use database equality for case, padding and accents. Any matching stored spelling is acceptable.

**Expected output** · Origin → Group

### Q020 — Shift records · Work Date

**Difficulty** · Edge cases and logical traps

**Source** · `hr.Attendance` · `WorkDate date`

**Problem** · Write a query. Only recorded shifts count as observations. Provide one entry for each different WorkDate represented in the source. Attribute every stored field to “ShiftFeed”. Precede the stored fields with the exact text “Shift Attendance Patterns” under Origin. Map WorkDate in order to the remaining headings. Retain the entire time or date value at its recorded precision.

**Expected output** · Origin → Group

### Q021 — Membership archive · Segment ID

**Difficulty** · Edge cases and logical traps

**Source** · `core.SegmentHistory` · `SegmentId int`

**Problem** · Write a query. Include previous assignments as well as recent ones. Provide one entry for each different SegmentId represented in the source. Attribute every stored field to “MembershipFeed”. Precede the stored fields with the exact text “Segment Migration” under Origin. Map SegmentId in order to the remaining headings.

**Expected output** · Origin → Group

### Q022 — Address register · Market ID

**Difficulty** · Edge cases and logical traps

**Source** · `core.Addresses` · `MarketId int` · `PostalCode nvarchar(15) NULL`

**Problem** · Write a query. Buyers can supply multiple destinations. Keep each different profile once, including incomplete profiles where present. Attribute every stored field to “DestinationFeed”. Precede the stored fields with the exact text “Delivery Coverage” under Origin. Map MarketId, PostalCode in order to the remaining headings. Use database equality for case, padding and accents. Any matching stored spelling is acceptable. Include missing values in the comparison.

**Expected output** · Origin → Group → Detail

### Q023 — Warehouse postings · Qty Delta

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Movements` · `QtyDelta int`

**Problem** · Write a query. Include consolidated dispatches in the source population. Provide one entry for each different QtyDelta represented in the source. Attribute every stored field to “PostingFeed”. Precede the stored fields with the exact text “Stock Changes” under Origin. Map QtyDelta in order to the remaining headings.

**Expected output** · Origin → Group

### Q024 — Product range · Category ID

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.Products` · `CategoryId int`

**Problem** · Write a query. Model records form the population, independent of SKU count. Provide one entry for each different CategoryId represented in the source. Attribute every stored field to “ModelFeed”. Precede the stored fields with the exact text “Merchandise Classification” under Origin. Map CategoryId in order to the remaining headings.

**Expected output** · Origin → Group
