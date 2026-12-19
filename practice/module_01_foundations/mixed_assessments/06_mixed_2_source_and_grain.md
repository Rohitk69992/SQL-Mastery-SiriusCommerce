# Mixed 2 · Source and grain

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed.

## Basic

### Q001 — Contact directory

**Difficulty** · Basic

**Source** · `core.Customers` · `FullName nvarchar(100)` · `Email nvarchar(120)`

**Problem** · Write a query. The outreach desk needs the registered name and email for every customer. Keep account identifiers private.

**Expected output** · FullName → Email

### Q002 — Order ledger

**Difficulty** · Basic

**Source** · `sales.Orders` · `Id int` · `Status nvarchar(16)` · `Total decimal(19,2)`

**Problem** · Write a query. Provide the purchase identity alongside its current status and booked total. Include every checkout state.

**Expected output** · Id → Status → Total

### Q003 — Brand catalog

**Difficulty** · Basic

**Source** · `catalog.Products` · `Label nvarchar(120)` · `BrandId int`

**Problem** · Write a query. A supplier wants model names alongside brand references. Supply both fields for each product without exposing prices.

**Expected output** · Label → BrandId

### Q004 — Visitor baskets

**Difficulty** · Basic

**Source** · `sales.Carts` · `CustomerId int` · `CreatedAt datetime2(0)`

**Problem** · Write a query. Return the customer reference and creation time of each basket, including those never converted.

**Expected output** · CustomerId → CreatedAt

## Intermediate

### Q005 — Variant demand

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `VariantId int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. For each purchased line, supply the variant and frozen unit price before the ordered quantity. Preserve separate lines for the same variant.

**Expected output** · VariantId → UnitPrice → Qty

### Q006 — Return trail

**Difficulty** · Intermediate

**Source** · `finance.Refunds` · `PaymentId int` · `ReturnId int` · `Amount decimal(19,2)`

**Problem** · Write a query. The returns clerk needs the merchandise return reference ahead of the payment reference and signed credit. Keep the accounting sign.

**Expected output** · ReturnId → PaymentId → Amount

### Q007 — Regional mailing

**Difficulty** · Intermediate

**Source** · `core.Addresses` · `CustomerId int` · `MarketId int` · `PostalCode nvarchar(15) NULL`

**Problem** · Write a query. Export customer, market and postal code for each saved address. Exclude street information and keep addresses without a postal code.

**Expected output** · CustomerId → MarketId → PostalCode

### Q008 — Pay chronology

**Difficulty** · Intermediate

**Source** · `hr.SalaryHistory` · `EmployeeId int` · `EffectiveOn date` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. Produce the effective start of each pay version with the employee reference and annual USD amount. Do not collapse historical versions.

**Expected output** · EffectiveOn → EmployeeId → AnnualUSD

## Advanced

### Q009 — Promise audit

**Difficulty** · Advanced

**Source** · `logistics.Shipments` · `ShippedAt datetime2(0)` · `PromisedAt datetime2(0)` · `DeliveredAt datetime2(0) NULL` · `TrackingCode nvarchar(40)`

**Problem** · Write a query. Design a carrier handoff in which the contractual deadline comes first, the actual receipt second and dispatch third. Keep tracking identity at the end.

**Expected output** · PromisedAt → DeliveredAt → ShippedAt → TrackingCode

### Q010 — Payment retry export

**Difficulty** · Advanced

**Source** · `finance.Payments` · `Id int` · `OrderId int` · `MethodId int` · `Amount decimal(19,2)` · `Status nvarchar(16)`

**Problem** · Write a query. Keep a record per attempt. Put its identity between the purchase reference and method, then include the amount and outcome. A failed attempt must remain visible.

**Expected output** · OrderId → Id → MethodId → Amount → Status

### Q011 — Replenishment comparison

**Difficulty** · Advanced

**Source** · `inventory.Inventory` · `VariantId int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. The intake sheet references the variant twice, once for each stock measure. Supply the available balance and the replenishment threshold after their respective references.

**Expected output** · VariantId → OnHand → VariantId → ReorderPoint

### Q012 — Transition register

**Difficulty** · Advanced

**Source** · `sales.StatusHistory` · `Id int` · `OrderId int` · `Status nvarchar(16)` · `ChangedAt datetime2(0)`

**Problem** · Write a query. The audit file requires the purchase reference and transition instant before the recorded state. Include the event identity so repeat states remain traceable.

**Expected output** · OrderId → ChangedAt → Status → Id

## Edge

### Q013 — Unclean amounts

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `Id int` · `ExternalId nvarchar(40) NULL` · `RawDate nvarchar(40) NULL` · `RawAmount nvarchar(40) NULL`

**Problem** · Write a query. Keep both internal and external identity for every incoming record. Preserve amount and date in their received text formats, including unusable values.

**Expected output** · Id → ExternalId → RawAmount → RawDate

### Q014 — Contact exceptions

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `Nickname nvarchar(100) NULL`

**Problem** · Write a query. The display must retain missing, empty and padded nicknames. Place the original nickname on either side of the customer identifier without substitutions.

**Expected output** · Nickname → Id → Nickname

### Q015 — Telemetry clock

**Difficulty** · Edge cases and logical traps

**Source** · `analytics.AppEvents` · `Id int` · `CustomerId int NULL` · `OccurredAt datetimeoffset(3)`

**Problem** · Write a query. Provide event identity, the instant with its stored offset and the optional customer reference. Do not omit anonymous events or coalesce coincident timestamps.

**Expected output** · Id → OccurredAt → CustomerId

### Q016 — Reporting chain

**Difficulty** · Edge cases and logical traps

**Source** · `hr.Employees` · `Id int` · `ManagerId int NULL` · `LeftOn date NULL`

**Problem** · Write a query. Supply supervisor and employee references, followed by the departure date. Keep the highest-level employee and current staff even when the corresponding cells are absent.

**Expected output** · ManagerId → Id → LeftOn
