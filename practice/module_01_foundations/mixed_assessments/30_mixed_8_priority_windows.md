# Mixed 8 · Priority windows

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Line pricing · Qty review window

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. Use the quantity in units. Allow 2 units for the sample item allowance and model 12 identical observations per source record. Return only these scenario fields — Id, Qty, followed by the amount for just one original observation plus all 12 allowances, then the group with the allowance applied to every observation plus one extra unsupplemented observation. Priority — Qty descending, then Id descending. Take the first 2.5% of all records, rounding any fractional row up.

**Expected output** · Id → Qty → amount for just one original observation plus all 12 allowances → Value 4

### Q002 — Stock coverage · On Hand review window

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `OnHand int`

**Problem** · Write a query. Use the on-hand balance in units. Allow 3 units for the safety reserve and model 8 identical observations per source record. Return only these scenario fields — Id, OnHand, followed by the group with the allowance applied to every observation plus one extra unsupplemented observation, then the total when every observation receives the safety reserve. Priority — OnHand ascending, then Id ascending. Return at most the first 7 rows.

**Expected output** · Id → OnHand → Value 3 → total when every observation receives the safety reserve

### Q003 — Shift records · Minutes Worked review window

**Difficulty** · Basic

**Source** · `hr.Attendance` · `Id int` · `MinutesWorked int`

**Problem** · Write a query. Each minute earns two points. A worker gets five points once per shift or five extra eligible minutes before scoring. Return only these scenario fields — Id, MinutesWorked, followed by the points-bonus outcome, then the recorded duration increased independently by 5 minutes. Priority — MinutesWorked ascending, then Id ascending. The output has 5 records per page. Deliver page 3 using page numbers starting at one. Include a final reversal of the last calculated figure.

**Expected output** · Id → MinutesWorked → Value 3 → Value 4 → Value 5

### Q004 — Sourcing directory · Lead Days review window

**Difficulty** · Basic

**Source** · `inventory.Suppliers` · `Id int` · `LeadDays int`

**Problem** · Write a query. Use the supplier lead time in days. Allow 2 days for the receiving allowance and model 7 identical observations per source record. Return only these scenario fields — Id, LeadDays, followed by the total with a single receiving allowance for the entire group, then the amount for just one original observation plus all 7 allowances. Priority — LeadDays descending. Begin with the leading record. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted.

**Expected output** · Id → LeadDays → total with a single receiving allowance for the entire group → amount for just one original observation plus all 7 allowances

### Q005 — Basket contents · Qty review window

**Difficulty** · Basic

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. A display has four pieces per unit. Compare one spare piece with one spare whole unit per line. Return only these scenario fields — Id, Qty, followed by the loose-spare count, then the recorded basket quantity increased independently by 1 unit. Priority — Qty ascending, then Id ascending. Deliver one-based positions 14 through 20, inclusive.

**Expected output** · Id → Qty → loose-spare count → recorded basket quantity increased independently by 1 unit

### Q006 — Reward postings · Points review window

**Difficulty** · Basic

**Source** · `core.LoyaltyTransactions` · `Id int` · `Points int`

**Problem** · Write a query. A double-points campaign awards ten extra points either before or after the promotion. Return only these scenario fields — Id, Points, followed by the late bonus result, then the recorded earned reward increased independently by 10 points. Priority — Points descending, then Id ascending. A file already contains 26,488 rows. Prepare the next 8. Include a final reversal of the last calculated figure.

**Expected output** · Id → Points → Value 3 → Value 4 → Value 5

### Q007 — Purchase Order Items · Qty review window

**Difficulty** · Basic

**Source** · `inventory.PurchaseOrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. Six units fit in each of the requested number of test boxes. Compare two extras per box with two extras per order line. Return only these scenario fields — Id, Qty, followed by the per-box piece count, then the recorded incoming quantity increased independently by 3 units. Priority — Qty ascending, then Id descending. Provide up to 9 records beginning with record 23,988 in one-based order.

**Expected output** · Id → Qty → per-box piece count → recorded incoming quantity increased independently by 3 units

### Q008 — Warehouse postings · Qty Delta review window

**Difficulty** · Basic

**Source** · `inventory.Movements` · `Id int` · `QtyDelta int`

**Problem** · Write a query. Use the signed stock change in units. Allow 1 unit for the inbound correction and model 10 identical observations per source record. Return only these scenario fields — Id, QtyDelta, followed by the total with a single inbound correction for the entire group, then the amount for just one original observation plus all 10 allowances, then the signed impact of applying one correction before doubling a single movement. Priority — QtyDelta descending. Start with the first 2 places. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted.

**Expected output** · Id → QtyDelta → total with a single inbound correction for the entire group → amount for just one original observation plus all 10 allowances → Value 5

## Intermediate

### Q009 — Voucher terms · Percent Off review window

**Difficulty** · Intermediate

**Source** · `marketing.Coupons` · `Id int` · `PercentOff int`

**Problem** · Write a query. Use the discount magnitude in percentage points. Allow 2 percentage points for the festival uplift and model 5 identical observations per source record. Return only these scenario fields — Id, PercentOff, followed by the total when every observation receives the festival uplift, then the total with a single festival uplift for the entire group, then the tier value after two successive festival uplifts to a single offer, in percentage points. Priority — PercentOff ascending, then Id ascending. The output has 13 records per page. Deliver page 3 using page numbers starting at one.

**Expected output** · Id → PercentOff → total when every observation receives the festival uplift → total with a single festival uplift for the entire group → Value 5

### Q010 — Feedback · Rating review window

**Difficulty** · Intermediate

**Source** · `catalog.Reviews` · `Id int` · `Rating int`

**Problem** · Write a query. Use the review score in points. Allow 1 point for the survey incentive and model 3 identical observations per source record. Return only these scenario fields — Id, Rating, followed by the total with a single survey incentive for the entire group, then the amount for just one original observation plus all 3 allowances, then the score of a two-review panel awarding half weight to the second review and the incentive only to the first. Priority — Rating descending. Begin with the leading record. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted. Include a final reversal of the last calculated figure.

**Expected output** · Id → Rating → Value 3 → Value 4 → Value 5 → Value 6

### Q011 — Shipment Items · Qty review window

**Difficulty** · Intermediate

**Source** · `logistics.ShipmentItems` · `Id int` · `Qty int`

**Problem** · Write a query. Each allocated unit contains four pieces. The shipment also includes a two-piece sample and one extra full unit. Return only these scenario fields — Id, Qty, followed by the count before the extra unit, then the recorded allocated quantity increased independently by 2 units. Priority — Qty ascending, then Id descending. Deliver one-based positions 14 through 17, inclusive.

**Expected output** · Id → Qty → count before the extra unit → recorded allocated quantity increased independently by 2 units

### Q012 — Return Items · Qty review window

**Difficulty** · Intermediate

**Source** · `sales.ReturnItems` · `Id int` · `Qty int`

**Problem** · Write a query. Use the returned quantity in units. Allow 1 unit for the test replacements and model 3 identical observations per source record. Return only these scenario fields — Id, Qty, followed by the group with the allowance applied to every observation plus one extra unsupplemented observation, then the total when every observation receives the test replacements, then the number of items in a second inspection of one line where every returned item gets one replacement. Priority — Qty ascending, then Id ascending. Return at most the first 12 rows.

**Expected output** · Id → Qty → Value 3 → total when every observation receives the test replacements → Value 5

### Q013 — Line pricing · Qty review window

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Each unit incurs a 2% fee and the line incurs a single 25-cent charge. A competing quote places the same fixed charge on every unit. Return only these scenario fields — Id, Qty, UnitPrice, followed by the first fee, then the recorded unit list price increased independently by 0.25 USD. Priority — Qty ascending, then Id ascending. Provide up to 6 records beginning with record 958,397 in one-based order. Include a final reversal of the last calculated figure.

**Expected output** · Id → Qty → UnitPrice → Value 4 → Value 5 → Value 6

### Q014 — Line pricing · Discount review window

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Id int` · `Discount decimal(19,2)`

**Problem** · Write a query. The discount compensation fund matches the line discount once and adds ten cents per unit. An alternative matches the discount twice without the supplement. Return only these scenario fields — Id, Discount, followed by the double match, then the recorded line discount increased independently by 1.50 USD. Priority — Discount descending, then Id descending. Prepare a slice of 7 after the first 21 records.

**Expected output** · Id → Discount → double match → recorded line discount increased independently by 1.50 USD

### Q015 — Checkout audit · Total review window

**Difficulty** · Intermediate

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. A simulated levy of 7% applies to the checkout. A USD 4 shipping fee may be taxable or exempt. Return only these scenario fields — Id, Total, followed by the taxable scenario, then the recorded checkout amount increased independently by 4.95 USD. Priority — Total ascending, then Id ascending. The output has 8 records per page. Deliver page 1 using page numbers starting at one.

**Expected output** · Id → Total → taxable scenario → recorded checkout amount increased independently by 4.95 USD

### Q016 — Tender attempts · Amount review window

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Use the tender amount in USD. Allow 0.30 USD for the processing charge and model 20 identical observations per source record. Return only these scenario fields — Id, Amount, followed by the group with the allowance applied to every observation plus one extra unsupplemented observation, then the total when every observation receives the processing charge, then a single tender including the processing charge plus a one percent fee on the original tender only. Priority — Amount ascending, then Id ascending. Return at most the first 9 rows. Include a final reversal of the last calculated figure.

**Expected output** · Id → Amount → Value 3 → Value 4 → Value 5 → Value 6

## Advanced

### Q017 — Campaign calendar · Budget review window

**Difficulty** · Advanced

**Source** · `marketing.Campaigns` · `Id int` · `Budget decimal(19,2)`

**Problem** · Write a query. Use the campaign budget in USD. Allow 125.00 USD for the sponsorship and model 500 identical observations per source record. Return only these scenario fields — Id, Budget, followed by the amount for just one original observation plus all 500 allowances, then the group with the allowance applied to every observation plus one extra unsupplemented observation, then the funding for two campaigns at the same budget, one earning sponsorship and one earning double sponsorship. Priority — Budget descending, then Id ascending. Take the first 2.5% of all records, rounding any fractional row up. Include a final reversal of the last calculated figure.

**Expected output** · Id → Budget → Value 3 → Value 4 → Value 5 → Value 6

### Q018 — Pay history · Annual USD review window

**Difficulty** · Advanced

**Source** · `hr.SalaryHistory` · `Id int` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. Use the annual pay rate in USD. Allow 250.00 USD for the annual stipend and model 1000 identical observations per source record. Return only these scenario fields — Id, AnnualUSD, followed by the group with the allowance applied to every observation plus one extra unsupplemented observation, then the total when every observation receives the annual stipend, then the annual amount after a 4 percent raise on the base rate and an unchanged stipend. Priority — AnnualUSD ascending, then Id descending. Return at most the first 6 rows.

**Expected output** · Id → AnnualUSD → Value 3 → total when every observation receives the annual stipend → Value 5

### Q019 — Plans · Monthly Fee review window

**Difficulty** · Advanced

**Source** · `sales.Plans` · `Id int` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. Simulate an annual membership with a USD 2 monthly feature for the first three months only in the introductory offer or all twelve months in the regular offer and a USD 9 onboarding fee. Return only these scenario fields — Id, MonthlyFee, followed by the introductory cost, then the recorded monthly charge increased independently by 1.99 USD. Priority — MonthlyFee ascending, then Id ascending. The output has 3 records per page. Deliver page 1 using page numbers starting at one.

**Expected output** · Id → MonthlyFee → introductory cost → recorded monthly charge increased independently by 1.99 USD

### Q020 — Catalog pricing · Unit Price review window

**Difficulty** · Advanced

**Source** · `catalog.PriceHistory` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Use the listed price in USD. Allow 0.75 USD for the freight allowance and model 20 identical observations per source record. Return only these scenario fields — Id, UnitPrice, followed by the total with a single freight allowance for the entire group, then the amount for just one original observation plus all 20 allowances, then the cost of two units sharing a single shipment at double the normal freight allowance. Priority — UnitPrice descending. Start with the first 6 places. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted. Include a final reversal of the last calculated figure.

**Expected output** · Id → UnitPrice → Value 3 → Value 4 → Value 5 → Value 6

### Q021 — Return Items · Credit review window

**Difficulty** · Advanced

**Source** · `sales.ReturnItems` · `Id int` · `Credit decimal(19,2)`

**Problem** · Write a query. A credit can receive a 10% bonus on merchandise only or also on a USD 3 courtesy amount. Return only these scenario fields — Id, Credit, followed by the merchandise-only outcome, then the recorded return credit increased independently by 0.50 USD. Priority — Credit ascending, then Id descending. The output has 5 records per page. Deliver page 1 using page numbers starting at one.

**Expected output** · Id → Credit → merchandise-only outcome → recorded return credit increased independently by 0.50 USD

### Q022 — Supply offers · Unit Cost review window

**Difficulty** · Advanced

**Source** · `inventory.SupplierProducts` · `Id int` · `UnitCost decimal(19,2)`

**Problem** · Write a query. Procure eight units twice. The quoted handling of USD 4 is either per delivery or for the whole contract. Return only these scenario fields — Id, UnitCost, followed by the contract cost, then the quoted cost increased independently by 0.15 USD. Priority — UnitCost descending, then Id ascending. A file already contains 6 rows. Prepare the next 6.

**Expected output** · Id → UnitCost → contract cost → quoted cost increased independently by 0.15 USD

### Q023 — Redemptions · Saved review window

**Difficulty** · Advanced

**Source** · `marketing.Redemptions` · `Id int` · `Saved decimal(19,2)`

**Problem** · Write a query. A sponsor contributes half the recorded saving plus USD 2. A second sponsor matches half of the saving increased by USD 2. Return only these scenario fields — Id, Saved, followed by the first contribution, then the recorded saving increased independently by 0.05 USD. Priority — Saved ascending, then Id ascending. The output has 7 records per page. Deliver page 3 using page numbers starting at one. Include a final reversal of the last calculated figure.

**Expected output** · Id → Saved → Value 3 → Value 4 → Value 5

### Q024 — Processor activity · Amount review window

**Difficulty** · Advanced

**Source** · `finance.PaymentTransactions` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Use the event amount in USD. Allow 0.10 USD for the handling charge and model 100 identical observations per source record. Return only these scenario fields — Id, Amount, followed by the total with a single handling charge for the entire group, then the amount for just one original observation plus all 100 allowances, then the cost of two identical processor events if only the second event incurs a half-price handling charge and the first incurs none. Priority — Amount descending. Begin with the leading record. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted.

**Expected output** · Id → Amount → total with a single handling charge for the entire group → amount for just one original observation plus all 100 allowances → Value 5

## Edge

### Q025 — Checkout audit · Customer ID review window

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Orders` · `Id int` · `CustomerId int`

**Problem** · Write a query. Routing blocks are consecutive, with block zero starting at zero. For a trial routing grid, customer number determines a block of 16 slots. The migration offset is 3 slots. Return only these scenario fields — Id, CustomerId, followed by the start of the next block shifted forward by the stated offset, then the current block start shifted forward by the offset. Priority — CustomerId ascending, then Id descending. Provide up to 11 records beginning with record 299,986 in one-based order.

**Expected output** · Id → CustomerId → start of the next block shifted forward by the stated offset → current block start shifted forward by the offset

### Q026 — Basket contents · Variant ID review window

**Difficulty** · Edge cases and logical traps

**Source** · `sales.CartItems` · `Id int` · `VariantId int`

**Problem** · Write a query. Routing blocks are consecutive, with block zero starting at zero. For a trial routing grid, variant number determines a block of 8 slots. The catalog offset is 1 slot. Return only these scenario fields — Id, VariantId, followed by the current block start shifted forward by the offset, then the new block start if the offset is applied to the block number instead of the position. Priority — VariantId descending. Start with the first 5 places. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted.

**Expected output** · Id → VariantId → current block start shifted forward by the offset → Value 4

### Q027 — Purchase Order Items · Purchase Order ID review window

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.PurchaseOrderItems` · `Id int` · `PurchaseOrderId int`

**Problem** · Write a query. Assign a ten-thousand-position intake block per purchase. The first slot of each block is its base plus one. Return only these scenario fields — Id, PurchaseOrderId, followed by the first slot, then the recorded purchase number increased independently by 4 slots. Priority — PurchaseOrderId ascending, then Id ascending. The output has 13 records per page. Deliver page 1 using page numbers starting at one. Include a final reversal of the last calculated figure.

**Expected output** · Id → PurchaseOrderId → Value 3 → Value 4 → Value 5

### Q028 — Address register · Market ID review window

**Difficulty** · Edge cases and logical traps

**Source** · `core.Addresses` · `Id int` · `MarketId int`

**Problem** · Write a query. Routing blocks are consecutive, with block zero starting at zero. For a trial routing grid, market number determines a block of 3 slots. The regional offset is 2 slots. Return only these scenario fields — Id, MarketId, followed by the one-based position of the original block start advanced by the stated number of slots, then the start of the next block shifted forward by the stated offset. Priority — MarketId ascending, then Id descending. Return at most the first 11 rows.

**Expected output** · Id → MarketId → Value 3 → start of the next block shifted forward by the stated offset

### Q029 — Reward postings · Account ID review window

**Difficulty** · Edge cases and logical traps

**Source** · `core.LoyaltyTransactions` · `Id int` · `AccountId int`

**Problem** · Write a query. Reserve one hundred references per account. Each block starts at one hundred times the account number. Return only these scenario fields — Id, AccountId, followed by the fifth reference, then the recorded account number increased independently by 5 slots. Priority — AccountId ascending, then Id ascending. The output has 4 records per page. Deliver page 3 using page numbers starting at one.

**Expected output** · Id → AccountId → fifth reference → recorded account number increased independently by 5 slots

### Q030 — Pay history · Employee ID review window

**Difficulty** · Edge cases and logical traps

**Source** · `hr.SalaryHistory` · `Id int` · `EmployeeId int`

**Problem** · Write a query. An audit spreadsheet allocates four lines per employee after a two-line header. Employee numbers start at one. The new sheet has one extra header line. Return only these scenario fields — Id, EmployeeId, followed by the corresponding new line, then the recorded employee number increased independently by 7 slots. Priority — EmployeeId descending, then Id ascending. Prepare a slice of 5 after the first 7 records. Include a final reversal of the last calculated figure.

**Expected output** · Id → EmployeeId → Value 3 → Value 4 → Value 5

### Q031 — Tender attempts · Order ID review window

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Payments` · `Id int` · `OrderId int` · `MethodId int`

**Problem** · Write a query. Each order number defines a ten-position test block. Payment method is its within-block offset. The retry block starts a million positions later. Return only these scenario fields — Id, OrderId, MethodId, followed by the original reference, then the recorded order number increased independently by 2 slots. Priority — OrderId ascending, then Id descending. Deliver one-based positions 14 through 19, inclusive.

**Expected output** · Id → OrderId → MethodId → original reference → recorded order number increased independently by 2 slots

### Q032 — Parcel handoff · Provider ID review window

**Difficulty** · Edge cases and logical traps

**Source** · `logistics.Shipments` · `Id int` · `ProviderId int`

**Problem** · Write a query. Routing blocks are consecutive, with block zero starting at zero. For a trial routing grid, carrier number determines a block of 3 slots. The dispatch offset is 1 slot. Return only these scenario fields — Id, ProviderId, followed by the one-based position of the original block start advanced by the stated number of slots, then the start of the next block shifted forward by the stated offset. Priority — ProviderId ascending, then Id ascending. Return at most the first 8 rows.

**Expected output** · Id → ProviderId → Value 3 → start of the next block shifted forward by the stated offset
