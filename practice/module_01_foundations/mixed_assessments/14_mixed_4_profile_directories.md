# Mixed 4 · Profile directories

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC.

## Basic

### Q001 — Line pricing · Variant ID

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `VariantId int`

**Problem** · Write a query. The recorded discount applies to a line, and unit price is frozen at checkout. Provide one entry for each different VariantId represented in the source. Attribute every stored field to “LineFeed”. Map VariantId in order to the requested headings.

**Expected output** · Group

### Q002 — Basket contents · Variant ID

**Difficulty** · Basic

**Source** · `sales.CartItems` · `VariantId int`

**Problem** · Write a query. Each line belongs to one basket and one variant. Provide one entry for each different VariantId represented in the source. Attribute every stored field to “EntryFeed”. Map VariantId in order to the requested stored-field headings. Append the numeric revision 1 under Control.

**Expected output** · Group → Control

### Q003 — Supply offers · Unit Cost

**Difficulty** · Basic

**Source** · `inventory.SupplierProducts` · `UnitCost decimal(19,2)`

**Problem** · Write a query. A product can have competing quotes. Provide one entry for each different UnitCost represented in the source. Attribute every stored field to “OfferFeed”. Map UnitCost in order to the requested headings.

**Expected output** · Group

### Q004 — Parcel handoff · Provider ID

**Difficulty** · Basic

**Source** · `logistics.Shipments` · `ProviderId int`

**Problem** · Write a query. Each shipment carries its own delivery timeline. Provide one entry for each different ProviderId represented in the source. Attribute every stored field to “ParcelFeed”. Map ProviderId in order to the requested stored-field headings. Append the numeric revision 1 under Control.

**Expected output** · Group → Control

### Q005 — Tender attempts · Amount

**Difficulty** · Basic

**Source** · `finance.Payments` · `Amount decimal(19,2)`

**Problem** · Write a query. Retain failed attempts alongside captures. Provide one entry for each different Amount represented in the source. Attribute every stored field to “TenderFeed”. Map Amount in order to the requested headings.

**Expected output** · Group

## Intermediate

### Q006 — Campaign response · Campaign ID

**Difficulty** · Intermediate

**Source** · `marketing.Interactions` · `CampaignId int` · `CustomerId int`

**Problem** · Write a query. Repeated contact with the same buyer is in scope. Publish only observed combinations. A repeated first value can occur with different companion values. Attribute every stored field to “ContactFeed”. Map CampaignId, CustomerId in order to the requested stored-field headings. Append the text “Verified” under Control.

**Expected output** · Group → Detail → Control

### Q007 — Staff register · Department ID

**Difficulty** · Intermediate

**Source** · `hr.Employees` · `DepartmentId int` · `LeftOn date NULL`

**Problem** · Write a query. A reporting assignment is part of an employee record. Publish only observed combinations. A repeated first value can occur with different companion values. Attribute every stored field to “WorkerFeed”. Map DepartmentId, LeftOn in order to the requested headings.

**Expected output** · Group → Detail

### Q008 — Warehouse postings · Reason

**Difficulty** · Intermediate

**Source** · `inventory.Movements` · `PostedAt datetime2(0)` · `Reason nvarchar(20)`

**Problem** · Write a query. Include consolidated dispatches in the source population. Publish only observed combinations. A repeated first value can occur with different companion values. Attribute every stored field to “PostingFeed”. Map Reason, PostedAt in order to the requested stored-field headings. Append the text “Verified” under Control.

**Expected output** · Group → Detail → Control

### Q009 — Application telemetry · Event Type

**Difficulty** · Intermediate

**Source** · `analytics.AppEvents` · `OccurredAt datetimeoffset(3)` · `EventType nvarchar(32)`

**Problem** · Write a query. Anonymous activity remains in scope. Publish only observed combinations. A repeated first value can occur with different companion values. Attribute every stored field to “SignalFeed”. Map EventType, OccurredAt in order to the requested headings.

**Expected output** · Group → Detail

### Q010 — Customer profiles · Nickname

**Difficulty** · Intermediate

**Source** · `core.Customers` · `FullName nvarchar(100)` · `Nickname nvarchar(100) NULL`

**Problem** · Write a query. Separate the profile grain from the buyer’s order history. Publish only observed combinations. A repeated first value can occur with different companion values. Attribute every stored field to “ProfileFeed”. Map Nickname, FullName in order to the requested stored-field headings. Append the text “Verified” under Control.

**Expected output** · Group → Detail → Control

## Advanced

### Q011 — Import audit · Raw Status

**Difficulty** · Advanced

**Source** · `staging.RawRecords` · `BatchId int` · `RawDate nvarchar(40) NULL` · `RawStatus nvarchar(40) NULL`

**Problem** · Write a query. Keep invalid and padded input in its stored form. Merge matching profiles only when all requested fields agree. Attribute every stored field to “ImportFeed”. Map RawStatus, RawDate, BatchId in order to the requested headings.

**Expected output** · Group → Detail → Dimension

### Q012 — Campaign response · Event Type

**Difficulty** · Advanced

**Source** · `marketing.Interactions` · `CampaignId int` · `CustomerId int` · `EventType nvarchar(20)`

**Problem** · Write a query. Repeated contact with the same buyer is in scope. Merge matching profiles only when all requested fields agree. Attribute every stored field to “ContactFeed”. Map EventType, CampaignId, CustomerId in order to the requested stored-field headings. Append the decimal 0.00 under Control.

**Expected output** · Group → Detail → Dimension → Control

### Q013 — Service queue · Agent ID

**Difficulty** · Advanced

**Source** · `support.Tickets` · `CustomerId int` · `AgentId int NULL` · `Subject nvarchar(90)`

**Problem** · Write a query. Keep unresolved and unassigned tickets in scope. Merge matching profiles only when all requested fields agree. Attribute every stored field to “CaseFeed”. Map AgentId, Subject, CustomerId in order to the requested headings.

**Expected output** · Group → Detail → Dimension

### Q014 — Staff register · Manager ID

**Difficulty** · Advanced

**Source** · `hr.Employees` · `ManagerId int NULL` · `HiredOn date` · `LeftOn date NULL`

**Problem** · Write a query. A reporting assignment is part of an employee record. Merge matching profiles only when all requested fields agree. Attribute every stored field to “WorkerFeed”. Map ManagerId, HiredOn, LeftOn in order to the requested stored-field headings. Append the decimal 0.00 under Control.

**Expected output** · Group → Detail → Dimension → Control

### Q015 — Import audit · Raw Status

**Difficulty** · Advanced

**Source** · `staging.RawRecords` · `ExternalId nvarchar(40) NULL` · `RawCustomer nvarchar(40) NULL` · `RawStatus nvarchar(40) NULL`

**Problem** · Write a query. Keep invalid and padded input in its stored form. Merge matching profiles only when all requested fields agree. Attribute every stored field to “ImportFeed”. Map RawStatus, RawCustomer, ExternalId in order to the requested headings.

**Expected output** · Group → Detail → Dimension

## Edge

### Q016 — Feedback · Body

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.Reviews` · `Body nvarchar(500) NULL`

**Problem** · Write a query. A score remains a review even without a comment. Provide one entry for each different Body represented in the source. Attribute every stored field to “ReviewFeed”. Map Body in order to the requested stored-field headings. Use database equality for case, padding and accents. Any matching stored spelling is acceptable. Include missing values in the comparison. Append a zero-length text note under Control.

**Expected output** · Group → Control

### Q017 — Return intake · Reason

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Returns` · `Reason nvarchar(60)`

**Problem** · Write a query. Use return headers independent of refund amount. Provide one entry for each different Reason represented in the source. Attribute every stored field to “ConsignmentFeed”. Map Reason in order to the requested headings. Use database equality for case, padding and accents. Any matching stored spelling is acceptable.

**Expected output** · Group

### Q018 — Variant properties · Option Value

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.AttributeValues` · `OptionValue nvarchar(50)`

**Problem** · Write a query. An option belongs to a particular variant and attribute. Provide one entry for each different OptionValue represented in the source. Attribute every stored field to “OptionFeed”. Map OptionValue in order to the requested stored-field headings. Use database equality for case, padding and accents. Any matching stored spelling is acceptable. Append a zero-length text note under Control.

**Expected output** · Group → Control

### Q019 — Risk review · Reviewed By

**Difficulty** · Edge cases and logical traps

**Source** · `support.FraudAlerts` · `ReviewedBy int NULL`

**Problem** · Write a query. An alert is evidence of a flag only. Provide one entry for each different ReviewedBy represented in the source. Attribute every stored field to “AlertFeed”. Map ReviewedBy in order to the requested headings. Include missing values in the comparison.

**Expected output** · Group

### Q020 — Processor activity · Event Type

**Difficulty** · Edge cases and logical traps

**Source** · `finance.PaymentTransactions` · `EventType nvarchar(16)`

**Problem** · Write a query. An authorization and a capture can relate to one tender. Provide one entry for each different EventType represented in the source. Attribute every stored field to “EventFeed”. Map EventType in order to the requested stored-field headings. Use database equality for case, padding and accents. Any matching stored spelling is acceptable. Append a zero-length text note under Control.

**Expected output** · Group → Control
