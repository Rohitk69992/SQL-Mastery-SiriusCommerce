# Advanced revisit · ranked business measures

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Line pricing · Qty priority

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)` · `Discount decimal(19,2)`

**Problem** · Write a query. The sales desk needs all units valued at their frozen price, with the full line discount applied once. Return Id, Qty, UnitPrice, Discount, followed by gross value, then net value. Rank by net value descending, then by ascending Id for equal ranks. Stop after 12 rows or the end of the file, whichever comes first.

**Expected output** · Id → Qty → UnitPrice → Discount → gross value → net value

### Q002 — Stock coverage · On Hand priority

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. The stock desk prioritizes shortages. Positive values must indicate units below the reorder point. Return Id, ReorderPoint, OnHand, followed by shortage in units, then fractional threshold coverage. Rank by shortage in units descending, then by ascending Id for equal ranks. Stop after 17 rows or the end of the file, whichever comes first.

**Expected output** · Id → ReorderPoint → OnHand → shortage in units → fractional threshold coverage

### Q003 — Shift records · Minutes Worked priority

**Difficulty** · Basic

**Source** · `hr.Attendance` · `Id int` · `MinutesWorked int`

**Problem** · Write a query. Payroll compares actual work to a planned eight-hour shift. Keep unworked days. Return Id, MinutesWorked, followed by excess minutes above plan, then fractional hours. Rank by excess minutes above plan ascending. Cover the first 6 positions and every additional row equal on the stated priority at the cutoff. Tied rows may appear in any relative order.

**Expected output** · Id → MinutesWorked → excess minutes above plan → fractional hours

### Q004 — Plans · Monthly Fee priority

**Difficulty** · Basic

**Source** · `sales.Plans` · `Id int` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. The billing team models a full year with an onboarding fee of USD 9. Include free offers. Return Id, MonthlyFee, followed by first-year cost, then monthly equivalent. Rank by first-year cost ascending, then by ascending Id for equal ranks. Stop after 2 rows or the end of the file, whichever comes first.

**Expected output** · Id → MonthlyFee → first-year cost → monthly equivalent

### Q005 — Tender attempts · Amount priority

**Difficulty** · Basic

**Source** · `finance.Payments` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. The tender file needs a 1.5 percent charge plus USD 0.10 per attempt, even on a declined attempt. Return Id, Amount, followed by processing fee, then amount after the fee. Rank by processing fee descending, then by ascending Id for equal ranks. Stop after 8 rows or the end of the file, whichever comes first.

**Expected output** · Id → Amount → processing fee → amount after the fee

### Q006 — Sourcing directory · Lead Days priority

**Difficulty** · Basic

**Source** · `inventory.Suppliers` · `Id int` · `LeadDays int`

**Problem** · Write a query. The receiving office promises delivery two days after the supplier lead interval. Show the timeline in whole weeks and additional days. Return Id, LeadDays, followed by complete weeks, then extra days. Rank by LeadDays descending. Cover the first 9 positions and every additional row equal on the stated priority at the cutoff. Tied rows may appear in any relative order.

**Expected output** · Id → LeadDays → complete weeks → extra days

### Q007 — Basket contents · Qty priority

**Difficulty** · Basic

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. Fulfillment lots contain two units each. Show leftover singles separately from full lots. Return Id, Qty, followed by full lots, then unpaired units. Rank by full lots descending, then by ascending Id for equal ranks. Return one-based positions 6 through 10, inclusive, without padding.

**Expected output** · Id → Qty → full lots → unpaired units

### Q008 — Refunds · Amount priority

**Difficulty** · Basic

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A support statement shows the positive refund magnitude and the positive half-share payable by a partner. Return Id, Amount, followed by customer-facing magnitude, then partner share. Rank by customer-facing magnitude descending, then by ascending Id for equal ranks. Stop after 7 rows or the end of the file, whichever comes first.

**Expected output** · Id → Amount → customer-facing magnitude → partner share

### Q009 — Checkout audit · Total priority

**Difficulty** · Basic

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. A hypothetical deposit is 20 percent of the checkout value. Compare the remaining balance to USD 100. Return Id, Total, followed by deposit, then signed excess of the remainder. Rank by deposit ascending, then by ascending Id for equal ranks. Take the first 1 percent of all rows, rounding the row count upward.

**Expected output** · Id → Total → deposit → signed excess of the remainder

### Q010 — Feedback · Rating priority

**Difficulty** · Basic

**Source** · `catalog.Reviews` · `Id int` · `Rating int`

**Problem** · Write a query. The experience team needs the share of a five-star maximum and the remaining points to that maximum. Return Id, Rating, followed by fraction of maximum, then points missing. Rank by points missing ascending. Cover the first 12 positions and every additional row equal on the stated priority at the cutoff. Tied rows may appear in any relative order.

**Expected output** · Id → Rating → fraction of maximum → points missing

## Intermediate

### Q011 — Pay history · Annual USD priority

**Difficulty** · Intermediate

**Source** · `hr.SalaryHistory` · `Id int` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. A retention simulation adds USD 1200 before applying a three-percent increase. Keep compensation versions separate. Return Id, AnnualUSD, followed by new annual amount, then new monthly amount. Rank by new monthly amount descending, then by ascending Id for equal ranks. Return one-based positions 13 through 24, inclusive, without padding.

**Expected output** · Id → AnnualUSD → new annual amount → new monthly amount

### Q012 — Catalog pricing · Unit Price priority

**Difficulty** · Intermediate

**Source** · `catalog.PriceHistory` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. A competitor charges 95 percent of the recorded price plus USD 1 delivery. Report the signed premium over the original. Return Id, UnitPrice, followed by competitor quote, then premium. Rank by premium descending, then by ascending Id for equal ranks. Take the first 3 percent of all rows, rounding the row count upward.

**Expected output** · Id → UnitPrice → competitor quote → premium

### Q013 — Voucher terms · Percent Off priority

**Difficulty** · Intermediate

**Source** · `marketing.Coupons` · `Id int` · `PercentOff int`

**Problem** · Write a query. For a USD 120 basket, rebate the stored percentage and then apply a flat USD 3 credit. Return Id, PercentOff, followed by percentage rebate, then remaining cost. Rank by remaining cost ascending. Cover the first 3 positions and every additional row equal on the stated priority at the cutoff. Tied rows may appear in any relative order.

**Expected output** · Id → PercentOff → percentage rebate → remaining cost

### Q014 — Campaign calendar · Budget priority

**Difficulty** · Intermediate

**Source** · `marketing.Campaigns` · `Id int` · `Budget decimal(19,2)`

**Problem** · Write a query. A quarter of the budget is reserved. The remainder funds three equal campaign stages. Return Id, Budget, followed by reserve, then per-stage amount. Rank by Budget descending, then by ascending Id for equal ranks. Return one-based positions 8 through 13, inclusive, without padding.

**Expected output** · Id → Budget → reserve → per-stage amount

### Q015 — Issued bills · Amount priority

**Difficulty** · Intermediate

**Source** · `finance.Invoices` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A payer contributes USD 25 upfront and divides the remaining invoice into six installments. Preserve small negative balances. Return Id, Amount, followed by outstanding value, then single installment. Rank by outstanding value ascending, then by ascending Id for equal ranks. Stop after 15 rows or the end of the file, whichever comes first.

**Expected output** · Id → Amount → outstanding value → single installment

### Q016 — Warehouse postings · Qty Delta priority

**Difficulty** · Intermediate

**Source** · `inventory.Movements` · `Id int` · `QtyDelta int`

**Problem** · Write a query. Reverse each stock change and separate the signed remainder after ten-unit cartons. Use SQL Server signed residuals. Return Id, QtyDelta, followed by opposite posting, then signed residual of the opposite posting. Rank by opposite posting descending. Cover the first 10 positions and every additional row equal on the stated priority at the cutoff. Tied rows may appear in any relative order.

**Expected output** · Id → QtyDelta → opposite posting → signed residual of the opposite posting

### Q017 — Risk review · Score priority

**Difficulty** · Intermediate

**Source** · `support.FraudAlerts` · `Id int` · `Score int`

**Problem** · Write a query. Review capacity is 15 points per block. Assign two extra points before calculating completed review blocks and loose points. Return Id, Score, followed by complete blocks, then loose points. Rank by loose points descending, then by ascending Id for equal ranks. Return one-based positions 16 through 20, inclusive, without padding.

**Expected output** · Id → Score → complete blocks → loose points

### Q018 — Purchase Order Items · Qty priority

**Difficulty** · Intermediate

**Source** · `inventory.PurchaseOrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. An incoming line requires a half-hour setup and three minutes per unit. Express total time in both minutes and fractional hours. Return Id, Qty, followed by handling minutes, then handling hours. Rank by handling hours descending. Cover the first 4 positions and every additional row equal on the stated priority at the cutoff. Tied rows may appear in any relative order.

**Expected output** · Id → Qty → handling minutes → handling hours

### Q019 — Currency history · Units Per USD priority

**Difficulty** · Intermediate

**Source** · `finance.ExchangeRates` · `Id int` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. Translate USD 250 after holding back a USD 5 fee. Keep the fee equivalent separate. Return Id, UnitsPerUSD, followed by net local amount, then local fee. Rank by net local amount ascending, then by ascending Id for equal ranks. Take the first 2.5 percent of all rows, rounding the row count upward.

**Expected output** · Id → UnitsPerUSD → net local amount → local fee

### Q020 — Customer profiles · Credit Limit priority

**Difficulty** · Intermediate

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. Estimate headroom after a USD 40 reservation and split the headroom in two. Missing limits remain missing. Return Id, CreditLimit, followed by headroom, then half the headroom. Rank by headroom descending with NULLs last, then by ascending Id for equal ranks. Stop after 9 rows or the end of the file, whichever comes first.

**Expected output** · Id → CreditLimit → headroom → half the headroom

## Advanced

### Q021 — Reward postings · Points priority

**Difficulty** · Advanced

**Source** · `core.LoyaltyTransactions` · `Id int` · `Points int`

**Problem** · Write a query. Issue one voucher per 75 points. Value each full voucher at USD 4.50 and retain points below the threshold. Return Id, Points, followed by full vouchers, then claimed value, then carried points. Rank by claimed value descending, then by ascending Id for equal ranks. Return one-based positions 19 through 27, inclusive, without padding.

**Expected output** · Id → Points → full vouchers → claimed value → carried points

### Q022 — Line pricing · Qty priority

**Difficulty** · Advanced

**Source** · `sales.OrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. A three-unit bundle receives one sample. Show complete bundles, loose units and total items including samples. Return Id, Qty, followed by bundle count, then loose units, then outgoing items. Rank by outgoing items descending. Cover the first 8 positions and every additional row equal on the stated priority at the cutoff. Tied rows may appear in any relative order.

**Expected output** · Id → Qty → bundle count → loose units → outgoing items

### Q023 — Redemptions · Saved priority

**Difficulty** · Advanced

**Source** · `marketing.Redemptions` · `Id int` · `Saved decimal(19,2)`

**Problem** · Write a query. Split the recorded saving between retailer and sponsor in a two-to-one ratio. A USD 0.15 processing cost reduces only the retailer portion. Return Id, Saved, followed by sponsor share, then retailer portion after processing. Rank by retailer portion after processing ascending, then by ascending Id for equal ranks. Return one-based positions 10 through 12, inclusive, without padding.

**Expected output** · Id → Saved → sponsor share → retailer portion after processing

### Q024 — Supply offers · Unit Cost priority

**Difficulty** · Advanced

**Source** · `inventory.SupplierProducts` · `Id int` · `UnitCost decimal(19,2)`

**Problem** · Write a query. The procurement team compares a six-unit quote plus USD 4 freight with an eight-unit quote discounted by ten percent. A positive difference means the larger quote is dearer. Return Id, UnitCost, followed by smaller quote, then larger quote, then difference. Rank by difference descending, then by ascending Id for equal ranks. Take the first 4 percent of all rows, rounding the row count upward.

**Expected output** · Id → UnitCost → smaller quote → larger quote → difference

### Q025 — Tender attempts · Order ID priority

**Difficulty** · Advanced

**Source** · `finance.Payments` · `Id int` · `OrderId int` · `Amount decimal(19,2)`

**Problem** · Write a query. Assign the order number to one of seven zero-based queues and split each tender into three unrounded portions. Keep every attempt. Return Id, OrderId, Amount, followed by queue, then one portion. Rank by queue ascending, then by ascending Id for equal ranks. Return one-based positions 14 through 26, inclusive, without padding.

**Expected output** · Id → OrderId → Amount → queue → one portion

### Q026 — Return Items · Qty priority

**Difficulty** · Advanced

**Source** · `sales.ReturnItems` · `Id int` · `Qty int` · `Credit decimal(19,2)`

**Problem** · Write a query. A handling charge of USD 0.25 per accepted unit reduces the recorded credit. Present the net credit and its opposite ledger effect. Return Id, Credit, Qty, followed by net credit, then opposite ledger effect. Rank by net credit descending, then by ascending Id for equal ranks. Stop after 11 rows or the end of the file, whichever comes first.

**Expected output** · Id → Credit → Qty → net credit → opposite ledger effect

### Q027 — Campaign calendar · Budget priority

**Difficulty** · Advanced

**Source** · `marketing.Campaigns` · `Id int` · `Budget decimal(19,2)`

**Problem** · Write a query. A 40 percent digital share is spread over 28 days. A one-time agency bill of USD 75 is charged before spreading the money. Return Id, Budget, followed by net digital spend, then daily spend. Rank by daily spend descending, then by ascending Id for equal ranks. Return one-based positions 11 through 20, inclusive, without padding.

**Expected output** · Id → Budget → net digital spend → daily spend

### Q028 — Stock coverage · On Hand priority

**Difficulty** · Advanced

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. A safety carton holds the positive reorder quantity. Report full cartons, loose units and fractional cartons represented by the current balance. Return Id, OnHand, ReorderPoint, followed by complete cartons, then loose units, then fractional cartons. Rank by loose units descending. Cover the first 25 positions and every additional row equal on the stated priority at the cutoff. Tied rows may appear in any relative order.

**Expected output** · Id → OnHand → ReorderPoint → complete cartons → loose units → fractional cartons

### Q029 — Line pricing · Qty priority

**Difficulty** · Advanced

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)` · `Discount decimal(19,2)`

**Problem** · Write a query. A line is priced at gross less one line discount, then taxed at 4 percent. Show the exact taxable base and its per-unit tax. Return Id, UnitPrice, Qty, Discount, followed by taxable base, then tax per unit. Rank by tax per unit descending, then by ascending Id for equal ranks. Stop after 25 rows or the end of the file, whichever comes first.

**Expected output** · Id → UnitPrice → Qty → Discount → taxable base → tax per unit

### Q030 — Service queue · Agent ID priority

**Difficulty** · Advanced

**Source** · `support.Tickets` · `Id int` · `AgentId int NULL`

**Problem** · Write a query. A roster assigns agents to five groups by zero-based agent-number remainder. Add a one-based presentation number in a separate field. Preserve unassigned tickets. Return Id, AgentId, followed by group, then display number. Rank by group ascending with NULLs first, then by ascending Id for equal ranks. Return one-based positions 6 through 10, inclusive, without padding.

**Expected output** · Id → AgentId → group → display number

## Edge

### Q031 — Customer profiles · Credit Limit priority

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. The portfolio report expresses one percent of each credit ceiling as a negative reserve. Preserve missing credit and zero credit separately. Return Id, CreditLimit, followed by reserve, then unreserved capacity. Rank by reserve ascending with NULLs first, then by ascending Id for equal ranks. Stop after 10 rows or the end of the file, whichever comes first.

**Expected output** · Id → CreditLimit → reserve → unreserved capacity

### Q032 — Refunds · Amount priority

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A one-cent positive adjustment precedes a reversal. Report the amount after adjustment and the offsetting amount. Return Id, Amount, followed by corrected amount, then offset. Rank by offset ascending. Cover the first 3 positions and every additional row equal on the stated priority at the cutoff. Tied rows may appear in any relative order.

**Expected output** · Id → Amount → corrected amount → offset

### Q033 — Shift records · Minutes Worked priority

**Difficulty** · Edge cases and logical traps

**Source** · `hr.Attendance` · `Id int` · `MinutesWorked int`

**Problem** · Write a query. Inspect a shift's remainder after complete 45-minute blocks. Show the signed gap to the next strictly greater multiple of 45, with the current duration less that target. Return Id, MinutesWorked, followed by residual, then signed gap. Rank by signed gap ascending, then by ascending Id for equal ranks. Return one-based positions 8 through 14, inclusive, without padding.

**Expected output** · Id → MinutesWorked → residual → signed gap

### Q034 — Plans · Monthly Fee priority

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Plans` · `Id int` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. Estimate a 30-day equivalent for plans after a USD 2 credit. Keep any negative amount rather than suppressing it. Return Id, MonthlyFee, followed by signed fee, then daily equivalent. Rank by signed fee ascending, then by ascending Id for equal ranks. Stop after 5 rows or the end of the file, whichever comes first.

**Expected output** · Id → MonthlyFee → signed fee → daily equivalent

### Q035 — Warehouse postings · Qty Delta priority

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Movements` · `Id int` · `QtyDelta int`

**Problem** · Write a query. Keep both a signed position and its negation relative to seven-unit blocks. Remainders follow SQL Server sign conventions. Return Id, QtyDelta, followed by original residual, then opposite residual. Rank by original residual ascending. Cover the first position and every additional row equal on the stated priority at the cutoff. Tied rows may appear in any relative order.

**Expected output** · Id → QtyDelta → original residual → opposite residual

### Q036 — Catalog pricing · Unit Price priority

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.PriceHistory` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. A one-cent reduction precedes a half-unit sale. Retain zero and fractional cents. Return Id, UnitPrice, followed by adjusted unit value, then half-unit value. Rank by half-unit value ascending, then by ascending Id for equal ranks. Take the first 0.25 percent of all rows, rounding the row count upward.

**Expected output** · Id → UnitPrice → adjusted unit value → half-unit value

### Q037 — Application telemetry · Customer ID priority

**Difficulty** · Edge cases and logical traps

**Source** · `analytics.AppEvents` · `Id int` · `CustomerId int NULL`

**Problem** · Write a query. An event route is the zero-based customer-number remainder across eight queues. Keep anonymous references missing and present the next queue with wraparound. Return Id, CustomerId, followed by current queue, then next queue. Rank by current queue ascending with NULLs first, then by ascending Id for equal ranks. Stop after 10 rows or the end of the file, whichever comes first.

**Expected output** · Id → CustomerId → current queue → next queue

### Q038 — Import audit · priority

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `Id int`

**Problem** · Write a query. Assign each raw occurrence independently to two audit channels using the remainder of its internal Id. Preserve duplicate occurrences and reverse the channel sign separately. Return Id, followed by channel, then opposite-signed channel. Rank by channel ascending, then by ascending Id for equal ranks. Return one-based positions 5 through 9, inclusive, without padding.

**Expected output** · Id → channel → opposite-signed channel

### Q039 — Stock coverage · On Hand priority

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. Even at zero stock, use the positive reorder point as the reference. Show the fractional gap from target and the signed quantity required to reverse that gap. Return Id, OnHand, ReorderPoint, followed by fractional gap, then counterbalancing quantity. Rank by fractional gap ascending, then by ascending Id for equal ranks. Return one-based positions 20 through 27, inclusive, without padding.

**Expected output** · Id → OnHand → ReorderPoint → fractional gap → counterbalancing quantity

### Q040 — Issued bills · Amount priority

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Invoices` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A fixed USD 100 payment is applied first. Show the signed remainder relative to USD 10 blocks, including negative outcomes and exact multiples. Return Id, Amount, followed by balance, then signed residual. Rank by signed residual ascending, then by ascending Id for equal ranks. Take the first 0.5 percent of all rows, rounding the row count upward.

**Expected output** · Id → Amount → balance → signed residual
