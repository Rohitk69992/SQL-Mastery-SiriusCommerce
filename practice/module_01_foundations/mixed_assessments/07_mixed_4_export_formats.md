# Mixed 4 · Export formats

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed.

## Basic

### Q001 — Locale manifest

**Difficulty** · Basic

**Source** · `core.Markets` · `Id int` · `City nvarchar(60)`

**Problem** · Write a query. Prefix each market identity and city with the text “Market”.

**Expected output** · Value 1 → Id → City

### Q002 — Conversion checklist

**Difficulty** · Basic

**Source** · `sales.Carts` · `Id int` · `ConvertedOrderId int NULL`

**Problem** · Write a query. Return the basket number, an initial numeric flag of zero and the original conversion reference.

**Expected output** · Id → Value 2 → ConvertedOrderId

### Q003 — Settlement imports

**Difficulty** · Basic

**Source** · `finance.Payments` · `Amount decimal(19,2)` · `Status nvarchar(16)`

**Problem** · Write a query. Show each payment amount next to an exact USD text marker. Leave payment status in the last position.

**Expected output** · Amount → Value 2 → Status

### Q004 — Roster envelopes

**Difficulty** · Basic

**Source** · `hr.Departments` · `Label nvarchar(50)`

**Problem** · Write a query. Give each department an envelope containing its label between the literal text markers “Start” and “End”.

**Expected output** · Value 1 → Label → Value 3

## Intermediate

### Q005 — Queue transfer

**Difficulty** · Intermediate

**Source** · `support.Tickets` · `AgentId int NULL` · `Subject nvarchar(90)`

**Problem** · Write a query. Begin each ticket with the number 1 for the queue version. Follow the subject and original agent reference with an empty text note.

**Expected output** · Value 1 → Subject → AgentId → Value 4

### Q006 — Inspection copies

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `OrderId int` · `Qty int`

**Problem** · Write a query. Show the purchase reference and quantity, then a numeric inspection default of 1, then the same recorded quantity again.

**Expected output** · OrderId → Qty → Value 3 → Qty

### Q007 — Bilingual labels

**Difficulty** · Intermediate

**Source** · `catalog.Products` · `Label nvarchar(120)`

**Problem** · Write a query. A printer needs the fixed text “商品”, the model label and a zero-length translation placeholder in that order.

**Expected output** · Value 1 → Label → Value 3

### Q008 — Unit quotation

**Difficulty** · Intermediate

**Source** · `finance.ExchangeRates` · `CurrencyId int` · `EffectiveOn date` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. Pair each currency reference with its effective date. Include a numeric base of 1.000000 before the corresponding local quote.

**Expected output** · CurrencyId → EffectiveOn → Value 3 → UnitsPerUSD

## Advanced

### Q009 — Customer copy

**Difficulty** · Advanced

**Source** · `finance.Invoices` · `OrderId int` · `Amount decimal(19,2)`

**Problem** · Write a query. Return each sale reference followed by “Buyer's copy”, the invoice face value, the USD text marker and a second copy of the sale reference.

**Expected output** · OrderId → Value 2 → Amount → Value 4 → OrderId

### Q010 — Count sheet

**Difficulty** · Advanced

**Source** · `inventory.Inventory` · `VariantId int` · `WarehouseId int` · `OnHand int`

**Problem** · Write a query. Print each warehouse and variant reference, then the text “000”, the actual on-hand balance and a numeric zero for recounting. Keep empty bins.

**Expected output** · WarehouseId → VariantId → Value 3 → OnHand → Value 5

### Q011 — Rating scale

**Difficulty** · Advanced

**Source** · `catalog.Reviews` · `Id int` · `Rating int` · `Body nvarchar(500) NULL`

**Problem** · Write a query. An export repeats the top of the five-star scale around the actual score. Use the number 5 on the left and the text “5” on the right. Lead with review identity and end with the original comment.

**Expected output** · Id → Value 2 → Rating → Value 4 → Body

### Q012 — Contract feed

**Difficulty** · Advanced

**Source** · `sales.Subscriptions` · `Id int` · `PlanId int` · `StartedAt datetime2(0)` · `EndedAt datetime2(0) NULL`

**Problem** · Write a query. Insert the literal word “through” between the original start and end. Precede them with the plan, and place the contract identity last. Do not complete missing dates.

**Expected output** · PlanId → StartedAt → Value 3 → EndedAt → Id

## Edge

### Q013 — Source markers

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `ExternalId nvarchar(40) NULL` · `RawAmount nvarchar(40) NULL`

**Problem** · Write a query. Preserve the external code and raw amount in order. Immediately after each, show the literal word “NULL”. The marker must occupy its own cell even for a missing input.

**Expected output** · ExternalId → Value 2 → RawAmount → Value 4

### Q014 — Blank reference

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `Nickname nvarchar(100) NULL`

**Problem** · Write a query. Place one ordinary space before each nickname and a zero-character string after it, in separate cells. Include the customer identity first.

**Expected output** · Id → Value 2 → Nickname → Value 4

### Q015 — Reconciliation starting point

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Refunds` · `PaymentId int` · `Amount decimal(19,2)`

**Problem** · Write a query. Show the payment reference, numeric 0.00, recorded negative posting and text “0.00” in that order. Retain sub-dollar credits.

**Expected output** · PaymentId → Value 2 → Amount → Value 4

### Q016 — Offset export

**Difficulty** · Edge cases and logical traps

**Source** · `analytics.AppEvents` · `CustomerId int NULL` · `OccurredAt datetimeoffset(3)` · `EventType nvarchar(32)`

**Problem** · Write a query. Each observation needs a text flag “as recorded”, the original timestamp, event type, optional customer and the text “+00:00” as a separate comparison label. Preserve original offsets.

**Expected output** · Value 1 → OccurredAt → EventType → CustomerId → Value 5
