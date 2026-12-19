# Modulo

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Stock coverage · On Hand residual

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `OnHand int`

**Problem** · Write a query. After filling complete boxes of eight, determine how many units remain loose. Return Id, OnHand, followed by the loose units.

**Expected output** · Id → OnHand → loose units

**Illustrative example** · Synthetic data only. A balance of 19 units with room for 8 per box leaves 3 loose units.

### Q002 — Shift records · Minutes Worked residual

**Difficulty** · Basic

**Source** · `hr.Attendance` · `Id int` · `MinutesWorked int`

**Problem** · Write a query. Each complete hour is billed separately. Identify the remaining minutes outside full hours. Return Id, MinutesWorked, followed by the extra minutes.

**Expected output** · Id → MinutesWorked → extra minutes

### Q003 — Sourcing directory · Lead Days residual

**Difficulty** · Basic

**Source** · `inventory.Suppliers` · `Id int` · `LeadDays int`

**Problem** · Write a query. Separate the part of a supplier timeline that falls beyond completed seven-day blocks. Return Id, LeadDays, followed by the remaining days.

**Expected output** · Id → LeadDays → remaining days

### Q004 — Reward postings · Points residual

**Difficulty** · Basic

**Source** · `core.LoyaltyTransactions` · `Id int` · `Points int`

**Problem** · Write a query. Rewards issue one voucher per hundred points. Determine how many points carry forward. Return Id, Points, followed by the unused points.

**Expected output** · Id → Points → unused points

### Q005 — Checkout audit · Customer ID residual

**Difficulty** · Basic

**Source** · `sales.Orders` · `Id int` · `CustomerId int`

**Problem** · Write a query. Assign buyers to a stable zero-based pool of sixteen processing lanes using their customer number. Return Id, CustomerId, followed by the lane number.

**Expected output** · Id → CustomerId → lane number

## Intermediate

### Q006 — Basket contents · Qty residual

**Difficulty** · Intermediate

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. Prepare items in pairs. Determine the number of unpaired units, retaining zero for an exact pairing. Return Id, Qty, followed by the number left unmatched.

**Expected output** · Id → Qty → number left unmatched

### Q007 — Staff register · residual

**Difficulty** · Intermediate

**Source** · `hr.Employees` · `Id int`

**Problem** · Write a query. Rotate onboarding duty through five desks using each employee’s positive identifier, with an exact multiple assigned to desk zero. Return Id, followed by the desk index.

**Expected output** · Id → desk index

### Q008 — Line pricing · Qty residual

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. A three-unit pack receives a single seal. Identify units outside completed packs. Return Id, Qty, followed by the uncovered quantity.

**Expected output** · Id → Qty → uncovered quantity

### Q009 — Tender attempts · Amount residual

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Calculate the portion of each tender below the whole-dollar component in USD. Return Id, Amount, followed by the fractional currency component.

**Expected output** · Id → Amount → fractional currency component

### Q010 — Purchase Order Items · Purchase Order ID residual

**Difficulty** · Intermediate

**Source** · `inventory.PurchaseOrderItems` · `Id int` · `PurchaseOrderId int` · `VariantId int`

**Problem** · Write a query. Compare routing by purchase number against routing by the variant identifier within the same three-lane zero-based system. Return Id, PurchaseOrderId, VariantId, followed by the purchase lane, then the lane from the variant identifier.

**Expected output** · Id → PurchaseOrderId → VariantId → purchase lane → lane from the variant identifier

## Advanced

### Q011 — Stock coverage · On Hand residual

**Difficulty** · Advanced

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. Packing capacity varies by site position. One full package contains the positive reorder quantity. Return Id, OnHand, ReorderPoint, followed by the unpacked units.

**Expected output** · Id → OnHand → ReorderPoint → unpacked units

### Q012 — Customer profiles · Credit Limit residual

**Difficulty** · Advanced

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. A review desk uses the residual of each known limit after USD 100 tranches. Preserve missing limits. Return Id, CreditLimit, followed by the unallocated amount.

**Expected output** · Id → CreditLimit → unallocated amount

### Q013 — Line pricing · Unit Price residual

**Difficulty** · Advanced

**Source** · `sales.OrderItems` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. A sales feed checks the cents component of the unit price using whole-dollar increments. Do not convert the amount into whole cents. Return Id, UnitPrice, followed by the residual in dollars.

**Expected output** · Id → UnitPrice → residual in dollars

### Q014 — Address register · Customer ID residual

**Difficulty** · Advanced

**Source** · `core.Addresses` · `Id int` · `CustomerId int`

**Problem** · Write a query. A routing register assigns each address to a zero-based four-way cycle. A parallel register uses the buyer instead. Return Id, CustomerId, followed by the address route, then the buyer route.

**Expected output** · Id → CustomerId → address route → buyer route

### Q015 — Voucher terms · Percent Off residual

**Difficulty** · Advanced

**Source** · `marketing.Coupons` · `Id int` · `PercentOff int`

**Problem** · Write a query. A legacy printer recognizes complete ten-point discount steps. Preserve the additional percentage points separately. Return Id, PercentOff, followed by the extra points.

**Expected output** · Id → PercentOff → extra points

## Edge

### Q016 — Warehouse postings · Qty Delta residual

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Movements` · `Id int` · `QtyDelta int`

**Problem** · Write a query. Divide changes into groups of twelve units. Retain the SQL Server sign convention for the leftover signed change. Return Id, QtyDelta, followed by the signed remainder.

**Expected output** · Id → QtyDelta → signed remainder

### Q017 — Refunds · Amount residual

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Separate a negative tender credit into five-dollar blocks and its signed residual. Only the residual is required. Return Id, Amount, followed by the signed residual in dollars.

**Expected output** · Id → Amount → signed residual in dollars

### Q018 — Shift records · Minutes Worked residual

**Difficulty** · Edge cases and logical traps

**Source** · `hr.Attendance` · `Id int` · `MinutesWorked int`

**Problem** · Write a query. Check sampled shifts against 45-minute sessions. Show whole sessions and unused minutes even for zero-minute observations. Return Id, MinutesWorked, followed by the full sessions, then the leftover minutes.

**Expected output** · Id → MinutesWorked → full sessions → leftover minutes

### Q019 — Import audit · residual

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `Id int`

**Problem** · Write a query. Replayed files can contain duplicate raw records. Route each received occurrence by its own internal identity into three zero-based queues. Return Id, followed by the assigned occurrence queue.

**Expected output** · Id → assigned occurrence queue

### Q020 — Stock coverage · On Hand residual

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. Use the strictly positive reorder quantity as the variable package size. Compare leftover units with those under a fixed five-unit package. Return Id, OnHand, ReorderPoint, followed by the policy remainder, then the fixed remainder.

**Expected output** · Id → OnHand → ReorderPoint → policy remainder → fixed remainder
