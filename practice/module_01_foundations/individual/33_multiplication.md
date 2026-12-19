# Multiplication

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Line pricing · Qty extension

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Price the entire line at its frozen unit price without applying any discount. Return Id, Qty, UnitPrice, followed by the gross extended amount.

**Expected output** · Id → Qty → UnitPrice → gross extended amount

### Q002 — Basket contents · Qty extension

**Difficulty** · Basic

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. Prepare labels for packs of six pieces per basket unit. Return Id, Qty, followed by the required piece count.

**Expected output** · Id → Qty → required piece count

### Q003 — Shift records · Minutes Worked extension

**Difficulty** · Basic

**Source** · `hr.Attendance` · `Id int` · `MinutesWorked int`

**Problem** · Write a query. Translate sampled work durations into seconds. Return Id, MinutesWorked, followed by the elapsed seconds.

**Expected output** · Id → MinutesWorked → elapsed seconds

### Q004 — Plans · Monthly Fee extension

**Difficulty** · Basic

**Source** · `sales.Plans` · `Id int` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. A subscriber renews the same monthly plan for one year without a price change. Return Id, MonthlyFee, followed by the annual charge.

**Expected output** · Id → MonthlyFee → annual charge

### Q005 — Stock coverage · On Hand extension

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `OnHand int`

**Problem** · Write a query. A site stores each counted unit as a case of twelve. Return Id, OnHand, followed by the available individual pieces.

**Expected output** · Id → OnHand → available individual pieces

### Q006 — Sourcing directory · Lead Days extension

**Difficulty** · Basic

**Source** · `inventory.Suppliers` · `Id int` · `LeadDays int`

**Problem** · Write a query. Convert the lead interval from days to hours on a continuous clock. Return Id, LeadDays, followed by the lead hours.

**Expected output** · Id → LeadDays → lead hours

### Q007 — Campaign calendar · Budget extension

**Difficulty** · Basic

**Source** · `marketing.Campaigns` · `Id int` · `Budget decimal(19,2)`

**Problem** · Write a query. Reserve eight percent of the stated budget for creative work. Return Id, Budget, followed by the unrounded reserve.

**Expected output** · Id → Budget → unrounded reserve

### Q008 — Tender attempts · Amount extension

**Difficulty** · Basic

**Source** · `finance.Payments` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. The tender fee is 1.75 percent of attempted value irrespective of status. Return Id, Amount, followed by the unrounded fee.

**Expected output** · Id → Amount → unrounded fee

### Q009 — Currency history · Units Per USD extension

**Difficulty** · Basic

**Source** · `finance.ExchangeRates` · `Id int` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. A customer quotes a USD 25 purchase using each monthly conversion. Return Id, UnitsPerUSD, followed by the corresponding local amount.

**Expected output** · Id → UnitsPerUSD → corresponding local amount

### Q010 — Feedback · Rating extension

**Difficulty** · Basic

**Source** · `catalog.Reviews` · `Id int` · `Rating int`

**Problem** · Write a query. Convert stars on a five-star scale to points on a hundred-point scale. Return Id, Rating, followed by the scaled score.

**Expected output** · Id → Rating → scaled score

## Intermediate

### Q011 — Issued bills · Amount extension

**Difficulty** · Intermediate

**Source** · `finance.Invoices` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A simulated levy at 7.5 percent applies to the complete face value. Return Id, Amount, followed by the levy, then the inclusive total.

**Expected output** · Id → Amount → levy → inclusive total

### Q012 — Pay history · Annual USD extension

**Difficulty** · Intermediate

**Source** · `hr.SalaryHistory` · `Id int` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. Estimate annual employer cost at a benefit loading of 18 percent. Return Id, AnnualUSD, followed by benefits alone, then total loaded compensation.

**Expected output** · Id → AnnualUSD → benefits alone → total loaded compensation

### Q013 — Catalog pricing · Unit Price extension

**Difficulty** · Intermediate

**Source** · `catalog.PriceHistory` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. A wholesale agreement charges 85 percent of list price for a package of eight units. Return Id, UnitPrice, followed by the package price.

**Expected output** · Id → UnitPrice → package price

### Q014 — Reward postings · Points extension

**Difficulty** · Intermediate

**Source** · `core.LoyaltyTransactions` · `Id int` · `Points int`

**Problem** · Write a query. Every reward point is worth USD 0.0125 in a pilot scheme. Return Id, Points, followed by the raw monetary equivalent.

**Expected output** · Id → Points → raw monetary equivalent

### Q015 — Line pricing · Qty extension

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. All units on a line weigh 0.25 kg and incur freight of USD 1.40 per kg. Return Id, Qty, followed by the shipment weight in kg, then the freight.

**Expected output** · Id → Qty → shipment weight in kg → freight

### Q016 — Purchase Order Items · Qty extension

**Difficulty** · Intermediate

**Source** · `inventory.PurchaseOrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. One incoming unit requires three inspection steps taking 45 seconds each. Return Id, Qty, followed by the step count, then the total inspection seconds.

**Expected output** · Id → Qty → step count → total inspection seconds

### Q017 — Risk review · Score extension

**Difficulty** · Intermediate

**Source** · `support.FraudAlerts` · `Id int` · `Score int`

**Problem** · Write a query. A triage simulation gives each risk point two minutes of review time. Four parallel teams each budget that full time. Return Id, Score, followed by minutes for one team, then the total team minutes.

**Expected output** · Id → Score → minutes for one team → total team minutes

### Q018 — Supply offers · Unit Cost extension

**Difficulty** · Intermediate

**Source** · `inventory.SupplierProducts` · `Id int` · `UnitCost decimal(19,2)`

**Problem** · Write a query. Compare the invoice value of twelve quoted units with the value of twelve after a 4 percent supplier increase. Return Id, UnitCost, followed by the base quote, then the increased quote.

**Expected output** · Id → UnitCost → base quote → increased quote

### Q019 — Voucher terms · Percent Off extension

**Difficulty** · Intermediate

**Source** · `marketing.Coupons` · `Id int` · `PercentOff int`

**Problem** · Write a query. Model a USD 75 basket eligible for the recorded percentage discount. Return Id, PercentOff, followed by the discount dollars.

**Expected output** · Id → PercentOff → discount dollars

### Q020 — Redemptions · Saved extension

**Difficulty** · Intermediate

**Source** · `marketing.Redemptions` · `Id int` · `Saved decimal(19,2)`

**Problem** · Write a query. The campaign sponsor funds three quarters of the recorded saving. Return Id, Saved, followed by the funded share, then the retailer share.

**Expected output** · Id → Saved → funded share → retailer share

## Advanced

### Q021 — Checkout audit · Total extension

**Difficulty** · Advanced

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. Three equal stores are projected to make the same sale, each at 110 percent of the recorded checkout amount. Return Id, Total, followed by the combined projection.

**Expected output** · Id → Total → combined projection

### Q022 — Stock coverage · On Hand extension

**Difficulty** · Advanced

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. Compute the area of a hypothetical storage grid whose width is the reorder figure and whose length is the current holding. Return Id, OnHand, ReorderPoint, followed by the rectangular cell count.

**Expected output** · Id → OnHand → ReorderPoint → rectangular cell count

### Q023 — Line pricing · Qty extension

**Difficulty** · Advanced

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Estimate gross sales tax of six percent on all units and also show the tax on one unit. Return Id, Qty, UnitPrice, followed by the gross line tax, then the single-unit tax.

**Expected output** · Id → Qty → UnitPrice → gross line tax → single-unit tax

### Q024 — Tender attempts · Amount extension

**Difficulty** · Advanced

**Source** · `finance.Payments` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Two independent processor rebates are calculated on the full tender at 0.4 and 0.7 percent. Return Id, Amount, followed by the first rebate, then the second rebate.

**Expected output** · Id → Amount → first rebate → second rebate

### Q025 — Campaign calendar · Budget extension

**Difficulty** · Advanced

**Source** · `marketing.Campaigns` · `Id int` · `Budget decimal(19,2)`

**Problem** · Write a query. A channel receives 60 percent of a budget and assigns 30 percent of that share to tests. Return Id, Budget, followed by the channel allocation, then the test portion.

**Expected output** · Id → Budget → channel allocation → test portion

### Q026 — Plans · Monthly Fee extension

**Difficulty** · Advanced

**Source** · `sales.Plans` · `Id int` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. A multi-year model covers 24 billing periods. The first twelve are full price, the second twelve are at 90 percent. Give the periods separately. Return Id, MonthlyFee, followed by the first-year charge, then the second-year charge.

**Expected output** · Id → MonthlyFee → first-year charge → second-year charge

### Q027 — Customer profiles · Credit Limit extension

**Difficulty** · Advanced

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. A proposed spending cap is 30 percent of available credit. Preserve all missing limits. Return Id, CreditLimit, followed by the new cap.

**Expected output** · Id → CreditLimit → new cap

### Q028 — Return Items · Qty extension

**Difficulty** · Advanced

**Source** · `sales.ReturnItems` · `Id int` · `Qty int` · `Credit decimal(19,2)`

**Problem** · Write a query. A warehouse pays USD 0.65 per returned unit plus a separate reserve of five percent of the recorded credit. Keep the figures separate. Return Id, Qty, Credit, followed by the handling charge, then the value reserve.

**Expected output** · Id → Qty → Credit → handling charge → value reserve

### Q029 — Catalog pricing · Unit Price extension

**Difficulty** · Advanced

**Source** · `catalog.PriceHistory` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. A seller increases a quote twice by ten percent with compounding. A competing rule uses one twenty percent increase. Return Id, UnitPrice, followed by the compound outcome, then the single increase.

**Expected output** · Id → UnitPrice → compound outcome → single increase

### Q030 — Issued bills · Amount extension

**Difficulty** · Advanced

**Source** · `finance.Invoices` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A deposit is one quarter of the invoice. The processor keeps two percent of the deposit. Return Id, Amount, followed by the deposit, then the fee on the deposit.

**Expected output** · Id → Amount → deposit → fee on the deposit

## Edge

### Q031 — Refunds · Amount extension

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Allocate 40 percent of each refund to an external partner without reversing the credit sign. Return Id, Amount, followed by the signed partner portion.

**Expected output** · Id → Amount → signed partner portion

### Q032 — Warehouse postings · Qty Delta extension

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Movements` · `Id int` · `QtyDelta int`

**Problem** · Write a query. Convert signed movements to pieces at five pieces per unit. Keep outgoing quantities negative. Return Id, QtyDelta, followed by the piece movement.

**Expected output** · Id → QtyDelta → piece movement

### Q033 — Shift records · Minutes Worked extension

**Difficulty** · Edge cases and logical traps

**Source** · `hr.Attendance` · `Id int` · `MinutesWorked int`

**Problem** · Write a query. A compensation test pays exactly USD 0.125 per minute. Show zero-duration shifts and keep all fractions. Return Id, MinutesWorked, followed by the unrounded pay, then the cost of matching each paid minute with half a minute of training at the same rate.

**Expected output** · Id → MinutesWorked → unrounded pay → Value 4

### Q034 — Line pricing · Qty extension

**Difficulty** · Edge cases and logical traps

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)` · `Discount decimal(19,2)`

**Problem** · Write a query. A supplier compensates twice the recorded line discount, independent of quantity. Compare against the gross merchandise value separately. Return Id, Discount, Qty, UnitPrice, followed by the compensation, then the gross value.

**Expected output** · Id → Discount → Qty → UnitPrice → compensation → gross value

### Q035 — Currency history · Units Per USD extension

**Difficulty** · Edge cases and logical traps

**Source** · `finance.ExchangeRates` · `Id int` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. Translate a one-cent charge at full stored precision, including the base-currency quote. Return Id, UnitsPerUSD, followed by the raw converted charge, then the local value of a tray of 250 such charges after a 2 percent markup.

**Expected output** · Id → UnitsPerUSD → raw converted charge → Value 4

### Q036 — Customer profiles · Credit Limit extension

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. A risk simulation squares the recorded limit. Avoid converting the high outlier to a narrow integer and preserve missing inputs. Return Id, CreditLimit, followed by the squared exposure.

**Expected output** · Id → CreditLimit → squared exposure

### Q037 — Basket contents · Qty extension

**Difficulty** · Edge cases and logical traps

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. Two independent bundle schemes use three full items and half a sample unit per purchased unit respectively. Return Id, Qty, followed by the whole-item count, then the fractional sample allocation.

**Expected output** · Id → Qty → whole-item count → fractional sample allocation

### Q038 — Pay history · Annual USD extension

**Difficulty** · Edge cases and logical traps

**Source** · `hr.SalaryHistory` · `Id int` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. Compare a 0.05 percent charge with a five percent charge without rounding either to whole dollars. Return Id, AnnualUSD, followed by the smaller assessment, then the larger assessment, then the small assessment calculated on the larger assessment alone.

**Expected output** · Id → AnnualUSD → smaller assessment → larger assessment → small assessment calculated on the larger assessment alone

### Q039 — Supply offers · Unit Cost extension

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.SupplierProducts` · `Id int` · `UnitCost decimal(19,2)`

**Problem** · Write a query. Retain fractional cents when estimating the cost of a half-unit sample with a 2.5 percent surcharge. Return Id, UnitCost, followed by the loaded sample cost.

**Expected output** · Id → UnitCost → loaded sample cost

### Q040 — Stock coverage · On Hand extension

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Inventory` · `Id int` · `OnHand int`

**Problem** · Write a query. Calculate hypothetical storage occupancy when each on-hand unit consumes 1.25 square meters, including empty positions. Return Id, OnHand, followed by the occupied area, then the area needed by the same units after a redesign halves both dimensions of each footprint.

**Expected output** · Id → OnHand → occupied area → Value 4
