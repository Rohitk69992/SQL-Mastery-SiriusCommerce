# Subtraction

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Stock coverage · On Hand variance

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. A restocking sheet needs the difference above the reorder point. Allow negative results. Return Id, OnHand, ReorderPoint, followed by the signed amount above threshold.

**Expected output** · Id → OnHand → ReorderPoint → signed amount above threshold

### Q002 — Line pricing · Unit Price variance

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `UnitPrice decimal(19,2)` · `Discount decimal(19,2)`

**Problem** · Write a query. Procurement compares a single unit price with the entire recorded line discount. Treat this as a price comparison, not a net line amount. Return Id, UnitPrice, Discount, followed by the signed excess of one unit price over the line discount.

**Expected output** · Id → UnitPrice → Discount → signed excess of one unit price over the line discount

### Q003 — Checkout audit · Total variance

**Difficulty** · Basic

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. Compare the order total to a USD 50 checkout threshold. Return Id, Total, followed by the excess over the threshold, retaining shortfalls.

**Expected output** · Id → Total → excess over the threshold, retaining shortfalls

### Q004 — Basket contents · Qty variance

**Difficulty** · Basic

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. One unit from each basket line is set aside for inspection. Return Id, Qty, followed by the quantity left.

**Expected output** · Id → Qty → quantity left

### Q005 — Shift records · Minutes Worked variance

**Difficulty** · Basic

**Source** · `hr.Attendance` · `Id int` · `MinutesWorked int`

**Problem** · Write a query. A normal shift lasts 480 minutes. Treat an unworked sampled day as a full deficit. Return Id, MinutesWorked, followed by the signed shortfall against a normal shift.

**Expected output** · Id → MinutesWorked → signed shortfall against a normal shift

## Intermediate

### Q006 — Tender attempts · Amount variance

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A fixed processor charge of USD 0.30 is withheld from a tender. Return Id, Amount, followed by the remaining amount before settlement.

**Expected output** · Id → Amount → remaining amount before settlement

### Q007 — Campaign calendar · Budget variance

**Difficulty** · Intermediate

**Source** · `marketing.Campaigns` · `Id int` · `Budget decimal(19,2)`

**Problem** · Write a query. A USD 12000 funding limit applies to each promotion. Overspending must appear negative. Return Id, Budget, followed by the unused signed capacity.

**Expected output** · Id → Budget → unused signed capacity

### Q008 — Voucher terms · Percent Off variance

**Difficulty** · Intermediate

**Source** · `marketing.Coupons` · `Id int` · `PercentOff int`

**Problem** · Write a query. A discount expressed in percentage points leaves part of the original price payable. Return Id, PercentOff, followed by the percentage of the price still payable.

**Expected output** · Id → PercentOff → percentage of the price still payable

### Q009 — Sourcing directory · Lead Days variance

**Difficulty** · Intermediate

**Source** · `inventory.Suppliers` · `Id int` · `LeadDays int`

**Problem** · Write a query. Procurement allows a fourteen-day lead time. Retain early and late variances with delay positive. Return Id, LeadDays, followed by the variance in days.

**Expected output** · Id → LeadDays → variance in days

### Q010 — Feedback · Rating variance

**Difficulty** · Intermediate

**Source** · `catalog.Reviews` · `Id int` · `Rating int`

**Problem** · Write a query. Measure rating points below the maximum five-star rating. Return Id, Rating, followed by the gap to the maximum.

**Expected output** · Id → Rating → gap to the maximum

## Advanced

### Q011 — Refunds · Amount variance

**Difficulty** · Advanced

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A test settlement of USD 250 is reduced by the magnitude of each stored negative credit. Return Id, Amount, followed by the remaining signed settlement.

**Expected output** · Id → Amount → remaining signed settlement

### Q012 — Warehouse postings · Qty Delta variance

**Difficulty** · Advanced

**Source** · `inventory.Movements` · `Id int` · `QtyDelta int`

**Problem** · Write a query. Reconstruct the preceding balance for a hypothetical ending stock of 100 units and a single signed posting. Return Id, QtyDelta, followed by the implied balance before that movement.

**Expected output** · Id → QtyDelta → implied balance before that movement

### Q013 — Pay history · Annual USD variance

**Difficulty** · Advanced

**Source** · `hr.SalaryHistory` · `Id int` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. Compare the annual base rate with a USD 60000 benchmark after a USD 1200 deduction. Return Id, AnnualUSD, followed by the amount above the benchmark after the deduction.

**Expected output** · Id → AnnualUSD → amount above the benchmark after the deduction

### Q014 — Issued bills · Amount variance

**Difficulty** · Advanced

**Source** · `finance.Invoices` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Model a remaining receivable after two independent deposits of USD 20 and USD 15. Retain overpayments as negative balances. Return Id, Amount, followed by the signed receivable.

**Expected output** · Id → Amount → signed receivable

### Q015 — Line pricing · Discount variance

**Difficulty** · Advanced

**Source** · `sales.OrderItems` · `Id int` · `Discount decimal(19,2)`

**Problem** · Write a query. A discount budget starts at USD 10. The posted line discount consumes part of it. A USD 1 reversal reduces the amount consumed. Return Id, Discount, followed by the revised signed budget balance.

**Expected output** · Id → Discount → revised signed budget balance

## Edge

### Q016 — Customer profiles · Credit Limit variance

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. A credit policy removes USD 25 from each existing limit. Missing limits must stay missing and negative balances must remain visible. Return Id, CreditLimit, followed by the revised limit.

**Expected output** · Id → CreditLimit → revised limit

### Q017 — Plans · Monthly Fee variance

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Plans` · `Id int` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. Deduct a USD 5 trial credit from every plan charge, even when the plan is free. Return Id, MonthlyFee, followed by the uncapped monthly balance.

**Expected output** · Id → MonthlyFee → uncapped monthly balance

### Q018 — Catalog pricing · Unit Price variance

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.PriceHistory` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. A price correction subtracts one cent. Retain a resulting exact zero. Return Id, UnitPrice, followed by the corrected price.

**Expected output** · Id → UnitPrice → corrected price

### Q019 — Refunds · Amount variance

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A second one-cent credit follows the existing refund. Retain the signed accounting representation. Return Id, Amount, followed by the combined credit posting.

**Expected output** · Id → Amount → combined credit posting

### Q020 — Stock coverage · On Hand variance

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. Two independent planners want the same difference in opposite sign conventions. Return Id, ReorderPoint, OnHand, followed by the deficit with shortages positive, then the surplus with excess positive.

**Expected output** · Id → ReorderPoint → OnHand → deficit with shortages positive → surplus with excess positive
