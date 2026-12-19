# Mixed 2 · Estimate windows

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Line pricing · Qty scenario comparison

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. One packaging carton costs USD 3 and holds the whole line. A second supplier charges USD 3 per unit instead. Return Id, Qty, UnitPrice, followed by the first gross quote, then the competing gross quote. End each row with the text “USD”. Prioritize Qty ascending, then Id ascending. After 0 records, supply up to 5 more.

**Expected output** · Id → Qty → UnitPrice → Value 4 → Value 5 → Value 6

### Q002 — Shift records · Minutes Worked scenario comparison

**Difficulty** · Basic

**Source** · `hr.Attendance` · `Id int` · `MinutesWorked int`

**Problem** · Write a query. Each minute earns two points. A worker gets five points once per shift or five extra eligible minutes before scoring. Return Id, MinutesWorked, followed by the points-bonus outcome, then the time-bonus outcome, then a control total for two identical shifts sharing only one five-point bonus. End each row with the text “Trial”. Prioritize MinutesWorked descending, then Id ascending. Deliver positions 6 through 12, inclusive, stopping at the end of the register.

**Expected output** · Id → MinutesWorked → Value 3 → Value 4 → Value 5 → Value 6

### Q003 — Reward postings · Points scenario comparison

**Difficulty** · Basic

**Source** · `core.LoyaltyTransactions` · `Id int` · `Points int`

**Problem** · Write a query. A double-points campaign awards ten extra points either before or after the promotion. Return Id, Points, followed by the early bonus result, then the late bonus result. End each row with the text “Trial”. Prioritize Points ascending, then Id ascending. Deliver page 2 of size 12, counting pages from one.

**Expected output** · Id → Points → Value 3 → Value 4 → Value 5

### Q004 — Warehouse postings · Qty Delta scenario comparison

**Difficulty** · Basic

**Source** · `inventory.Movements` · `Id int` · `QtyDelta int`

**Problem** · Write a query. A conversion uses twelve pieces per signed unit. A correction adds one unit in one trial and one piece in another. Return Id, QtyDelta, followed by the unit-corrected impact, then the piece-corrected impact. End each row with the text “Trial”. Prioritize QtyDelta descending, then Id ascending. Deliver positions 4 through 9, inclusive, stopping at the end of the register.

**Expected output** · Id → QtyDelta → Value 3 → Value 4 → Value 5

### Q005 — Risk review · Score scenario comparison

**Difficulty** · Basic

**Source** · `support.FraudAlerts` · `Id int` · `Score int`

**Problem** · Write a query. A simulated index scales risk by three and adds five before or after scaling. The index is uncapped. Return Id, Score, followed by the early adjustment, then the late adjustment. End each row with the text “Trial”. Prioritize Score ascending, then Id ascending. Deliver page 3 of size 4, counting pages from one.

**Expected output** · Id → Score → Value 3 → Value 4 → Value 5

## Intermediate

### Q006 — Voucher terms · Percent Off scenario comparison

**Difficulty** · Intermediate

**Source** · `marketing.Coupons` · `Id int` · `PercentOff int`

**Problem** · Write a query. Calculate the discount dollars on a USD 200 purchase, once including an extra five percentage points and once adding five dollars instead. Return Id, PercentOff, followed by the boosted discount, then the fixed-credit discount. End each row with the text “USD”. Prioritize PercentOff descending, then Id ascending. Deliver page 3 of size 5, counting pages from one.

**Expected output** · Id → PercentOff → Value 3 → Value 4 → Value 5

### Q007 — Shipment Items · Qty scenario comparison

**Difficulty** · Intermediate

**Source** · `logistics.ShipmentItems` · `Id int` · `Qty int`

**Problem** · Write a query. Each allocated unit contains four pieces. The shipment also includes a two-piece sample and one extra full unit. Return Id, Qty, followed by the count before the extra unit, then the final piece count. End each row with the text “Trial”. Prioritize Qty ascending, then Id ascending. After 22 records, supply up to 7 more.

**Expected output** · Id → Qty → Value 3 → Value 4 → Value 5

### Q008 — Line pricing · Qty scenario comparison

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `Discount decimal(19,2)`

**Problem** · Write a query. The discount compensation fund matches the line discount once and adds ten cents per unit. An alternative matches the discount twice without the supplement. Return Id, Discount, Qty, followed by the supplemented funding, then the double match. End each row with the text “Trial”. Prioritize Discount descending, then Id ascending. Deliver positions 8 through 19, inclusive, stopping at the end of the register.

**Expected output** · Id → Discount → Qty → Value 4 → Value 5 → Value 6

### Q009 — Tender attempts · Amount scenario comparison

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. An initial 1% charge has a 20-cent service component. A second vendor charges 20 cents plus 1% of the fee-inclusive base including those 20 cents. Return Id, Amount, followed by the first charge, then the second charge. End each row with the text “Trial”. Prioritize Amount ascending, then Id ascending. After 0 records, supply up to 6 more.

**Expected output** · Id → Amount → Value 3 → Value 4 → Value 5

### Q010 — Issued bills · Amount scenario comparison

**Difficulty** · Intermediate

**Source** · `finance.Invoices` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A USD 10 supplement is subject to a 5% tax. The existing invoice may already include its own taxes. Return Id, Amount, followed by the total if only the supplement is taxable, then the total if both are taxable. End each row with the text “USD”. Prioritize Amount descending, then Id ascending. Deliver positions 16 through 19, inclusive, stopping at the end of the register.

**Expected output** · Id → Amount → Value 3 → Value 4 → Value 5

## Advanced

### Q011 — Campaign calendar · Budget scenario comparison

**Difficulty** · Advanced

**Source** · `marketing.Campaigns` · `Id int` · `Budget decimal(19,2)`

**Problem** · Write a query. Two campaign flights share a USD 125 launch fee. Each flight carries an extra 8% agency charge on its budget. Return Id, Budget, followed by the shared launch total, then the separate launch total. End each row with the text “USD”. Prioritize Budget ascending, then Id ascending. After 4 records, supply up to 5 more.

**Expected output** · Id → Budget → Value 3 → Value 4 → Value 5

### Q012 — Plans · Monthly Fee scenario comparison

**Difficulty** · Advanced

**Source** · `sales.Plans` · `Id int` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. Simulate an annual membership with a USD 2 monthly feature for the first three months only and a USD 9 onboarding fee. Return Id, MonthlyFee, followed by the introductory cost, then the full-year feature cost. End each row with the text “USD”. Prioritize MonthlyFee descending, then Id ascending. Deliver positions 2 through 8, inclusive, stopping at the end of the register.

**Expected output** · Id → MonthlyFee → Value 3 → Value 4 → Value 5

### Q013 — Supply offers · Unit Cost scenario comparison

**Difficulty** · Advanced

**Source** · `inventory.SupplierProducts` · `Id int` · `UnitCost decimal(19,2)`

**Problem** · Write a query. Procure eight units twice. The quoted handling of USD 4 is either per delivery or for the whole contract. Return Id, UnitCost, followed by the per-delivery cost, then the contract cost. End each row with the text “USD”. Prioritize UnitCost ascending, then Id ascending. After 101 records, supply up to 12 more.

**Expected output** · Id → UnitCost → Value 3 → Value 4 → Value 5

### Q014 — Processor activity · Amount scenario comparison

**Difficulty** · Advanced

**Source** · `finance.PaymentTransactions` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Each event generates a test cost of 0.3% plus two cents. A failover would double only the variable cost. Return Id, Amount, followed by the normal cost, then the failover cost. End each row with the text “Trial”. Prioritize Amount descending, then Id ascending. Deliver page 2 of size 6, counting pages from one.

**Expected output** · Id → Amount → Value 3 → Value 4 → Value 5

### Q015 — Currency history · Units Per USD scenario comparison

**Difficulty** · Advanced

**Source** · `finance.ExchangeRates` · `Id int` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. Translate USD 20 with a spread of 0.005 local units per dollar, then compare a flat 0.005 local-unit fee. Return Id, UnitsPerUSD, followed by the spread-based quote, then the flat-fee quote. End each row with the text “USD”. Prioritize UnitsPerUSD ascending, then Id ascending. After 2 records, supply up to 4 more.

**Expected output** · Id → UnitsPerUSD → Value 3 → Value 4 → Value 5

## Edge

### Q016 — Checkout audit · Customer ID scenario comparison

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Orders` · `Id int` · `CustomerId int`

**Problem** · Write a query. Generate a trial reference by reserving ten suffix positions per buyer and using suffix three. Compare shifting the buyer number by three before reserving positions. Return Id, CustomerId, followed by the suffixed reference, then the shifted block start. End each row with the text “Trial”. Prioritize CustomerId descending, then Id ascending. Deliver positions 4 through 8, inclusive, stopping at the end of the register.

**Expected output** · Id → CustomerId → Value 3 → Value 4 → Value 5

### Q017 — Purchase Order Items · Purchase Order ID scenario comparison

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.PurchaseOrderItems` · `Id int` · `PurchaseOrderId int`

**Problem** · Write a query. Assign a ten-thousand-position intake block per purchase. Show the base plus one and the next block base plus one. Return Id, PurchaseOrderId, followed by the first slot, then the first slot of the next block. End each row with the text “Trial”. Prioritize PurchaseOrderId ascending, then Id ascending. After 0 records, supply up to 7 more.

**Expected output** · Id → PurchaseOrderId → Value 3 → Value 4 → Value 5

### Q018 — Pay history · Employee ID scenario comparison

**Difficulty** · Edge cases and logical traps

**Source** · `hr.SalaryHistory` · `Id int` · `EmployeeId int`

**Problem** · Write a query. An audit spreadsheet allocates four lines per employee after a two-line header. Employee numbers start at one. The new sheet has one extra header line. Return Id, EmployeeId, followed by the employee's final line on the old sheet, then the corresponding new line. End each row with the text “Trial”. Prioritize EmployeeId descending, then Id ascending. Deliver positions 2 through 13, inclusive, stopping at the end of the register.

**Expected output** · Id → EmployeeId → Value 3 → Value 4 → Value 5

### Q019 — Parcel handoff · Provider ID scenario comparison

**Difficulty** · Edge cases and logical traps

**Source** · `logistics.Shipments` · `Id int` · `ProviderId int`

**Problem** · Write a query. The dispatch simulator reserves 1000 marker positions for each provider number. A new routing zone shifts the provider number by two blocks. Return Id, ProviderId, followed by the old marker at offset ten, then the new marker at the same offset. End each row with the text “Trial”. Prioritize ProviderId ascending, then Id ascending. After 4 records, supply up to 6 more.

**Expected output** · Id → ProviderId → Value 3 → Value 4 → Value 5

### Q020 — Import audit · Batch ID scenario comparison

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `Id int` · `BatchId int`

**Problem** · Write a query. A test reference gives each import batch 100 positions. The source record Id is the offset. Include an alternate with a leading reserve block. Return Id, BatchId, followed by the current reference, then the reserve-adjusted reference. End each row with the text “Trial”. Prioritize BatchId descending, then Id ascending. Deliver page 2 of size 4, counting pages from one.

**Expected output** · Id → BatchId → Value 3 → Value 4 → Value 5
