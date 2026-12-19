# Arithmetic precedence

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Line pricing · Qty grouping

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Price the line with a flat USD 2 packing fee per line. Return Id, Qty, UnitPrice, followed by the packed line amount before discounts.

**Expected output** · Id → Qty → UnitPrice → packed line amount before discounts

### Q002 — Line pricing · Qty grouping

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. A vendor adds USD 2 to every unit before extension. Return Id, Qty, UnitPrice, followed by the revised gross cost for the line.

**Expected output** · Id → Qty → UnitPrice → revised gross cost for the line

### Q003 — Basket contents · Qty grouping

**Difficulty** · Basic

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. A pack contains six pieces with one loose sample per line. Return Id, Qty, followed by the total piece count.

**Expected output** · Id → Qty → total piece count

### Q004 — Stock coverage · On Hand grouping

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. A stockroom stores pairs and keeps the reorder quantity in singles. Return Id, OnHand, ReorderPoint, followed by the combined number of singles.

**Expected output** · Id → OnHand → ReorderPoint → combined number of singles

### Q005 — Shift records · Minutes Worked grouping

**Difficulty** · Basic

**Source** · `hr.Attendance` · `Id int` · `MinutesWorked int`

**Problem** · Write a query. A training shift adds five minutes before converting to seconds. Return Id, MinutesWorked, followed by the adjusted duration in seconds.

**Expected output** · Id → MinutesWorked → adjusted duration in seconds

### Q006 — Sourcing directory · Lead Days grouping

**Difficulty** · Basic

**Source** · `inventory.Suppliers` · `Id int` · `LeadDays int`

**Problem** · Write a query. Allow a two-day buffer after doubling the supplier lead time. Return Id, LeadDays, followed by the elapsed days including the buffer.

**Expected output** · Id → LeadDays → elapsed days including the buffer

## Intermediate

### Q007 — Plans · Monthly Fee grouping

**Difficulty** · Intermediate

**Source** · `sales.Plans` · `Id int` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. A subscription adds USD 1 per month plus a single USD 3 welcome fee. Return Id, MonthlyFee, followed by the first-year cost.

**Expected output** · Id → MonthlyFee → first-year cost

### Q008 — Tender attempts · Amount grouping

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A processor charges two percent of the tender plus USD 0.30 once. Return Id, Amount, followed by the unrounded fee in USD.

**Expected output** · Id → Amount → unrounded fee in USD

### Q009 — Issued bills · Amount grouping

**Difficulty** · Intermediate

**Source** · `finance.Invoices` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A convenience fee of USD 4 is taxable together with the invoice at five percent. Return Id, Amount, followed by the simulated inclusive value.

**Expected output** · Id → Amount → simulated inclusive value

### Q010 — Catalog pricing · Unit Price grouping

**Difficulty** · Intermediate

**Source** · `catalog.PriceHistory` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. A quote has a taxable USD 1 supplement and an untaxed USD 2 fee at seven percent tax. Return Id, UnitPrice, followed by the price including both charges.

**Expected output** · Id → UnitPrice → price including both charges

### Q011 — Stock coverage · On Hand grouping

**Difficulty** · Intermediate

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. Double the total of current stock and the reorder threshold before adding three spare units. Return Id, OnHand, ReorderPoint, followed by the trial allocation.

**Expected output** · Id → OnHand → ReorderPoint → trial allocation

### Q012 — Campaign calendar · Budget grouping

**Difficulty** · Intermediate

**Source** · `marketing.Campaigns` · `Id int` · `Budget decimal(19,2)`

**Problem** · Write a query. Increase only the media budget by ten percent before adding USD 50 for setup. Return Id, Budget, followed by the revised cap.

**Expected output** · Id → Budget → revised cap

## Advanced

### Q013 — Line pricing · Qty grouping

**Difficulty** · Advanced

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. One extra unit is supplied. Every unit costs the original price plus a handling dollar. Return Id, Qty, UnitPrice, followed by the extended new quote.

**Expected output** · Id → Qty → UnitPrice → extended new quote

### Q014 — Basket contents · Qty grouping

**Difficulty** · Advanced

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. Two identical kits each need three parts per stored unit and one spare per kit. Return Id, Qty, followed by the number of parts.

**Expected output** · Id → Qty → number of parts

### Q015 — Stock coverage · On Hand grouping

**Difficulty** · Advanced

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. Simulate two shelves of existing stock and three emergency packs each equal to the threshold plus one. Return Id, OnHand, ReorderPoint, followed by the overall allocation.

**Expected output** · Id → OnHand → ReorderPoint → overall allocation

### Q016 — Pay history · Annual USD grouping

**Difficulty** · Advanced

**Source** · `hr.SalaryHistory` · `Id int` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. A two-year retention budget covers a first year at the recorded rate and a second at four percent above the rate plus USD 500 before that raise. Return Id, AnnualUSD, followed by the two-year cost.

**Expected output** · Id → AnnualUSD → two-year cost

### Q017 — Plans · Monthly Fee grouping

**Difficulty** · Advanced

**Source** · `sales.Plans` · `Id int` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. Compare a single USD 12 account fee with a USD 1 monthly surcharge over six months. Return Id, MonthlyFee, followed by the first plan cost, then the second plan cost.

**Expected output** · Id → MonthlyFee → first plan cost → second plan cost

### Q018 — Supply offers · Unit Cost grouping

**Difficulty** · Advanced

**Source** · `inventory.SupplierProducts` · `Id int` · `UnitCost decimal(19,2)`

**Problem** · Write a query. Three cartons contain eight units each and each carton adds USD 2 packaging before a five percent freight charge. Return Id, UnitCost, followed by the fully loaded quote.

**Expected output** · Id → UnitCost → fully loaded quote

## Edge

### Q019 — Customer profiles · Credit Limit grouping

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. A mock credit review doubles a limit after a USD 25 increase. Missing limits must stay missing. Return Id, CreditLimit, followed by the simulated limit.

**Expected output** · Id → CreditLimit → simulated limit

### Q020 — Refunds · Amount grouping

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. The signed refund and a positive USD 1 adjustment are both scaled by 1.05. Preserve the sign of the outcome. Return Id, Amount, followed by the adjusted posting.

**Expected output** · Id → Amount → adjusted posting

### Q021 — Shift records · Minutes Worked grouping

**Difficulty** · Edge cases and logical traps

**Source** · `hr.Attendance` · `Id int` · `MinutesWorked int`

**Problem** · Write a query. For two days, distinguish a one-time ten-minute setup from ten minutes of setup each day, including zero-minute observations. Return Id, MinutesWorked, followed by the one-time scenario, then the daily scenario.

**Expected output** · Id → MinutesWorked → one-time scenario → daily scenario

### Q022 — Line pricing · Qty grouping

**Difficulty** · Edge cases and logical traps

**Source** · `sales.OrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. An order line carries a USD 0.005 processing assessment per unit and a USD 0.01 fee per line. Do not round intermediate amounts. Return Id, Qty, followed by the raw assessment.

**Expected output** · Id → Qty → raw assessment

### Q023 — Warehouse postings · Qty Delta grouping

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Movements` · `Id int` · `QtyDelta int`

**Problem** · Write a query. A signed movement counts packs. Two returned packs increase that movement. Each pack contains six pieces. Retain negative outcomes. Return Id, QtyDelta, followed by the signed piece effect.

**Expected output** · Id → QtyDelta → signed piece effect

### Q024 — Stock coverage · On Hand grouping

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. Even empty positions incur one container charge of five units. Every current item incurs an allowance of two plus the reorder figure. Return Id, OnHand, ReorderPoint, followed by the full allowance.

**Expected output** · Id → OnHand → ReorderPoint → full allowance
