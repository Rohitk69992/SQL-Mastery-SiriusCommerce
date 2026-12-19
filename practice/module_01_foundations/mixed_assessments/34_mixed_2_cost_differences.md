# Mixed 2 · Cost differences

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Line pricing · Qty cost comparison

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)` · `Discount decimal(19,2)`

**Problem** · Write a query. Price the entire line at its frozen unit price without applying any discount. Return Id, Qty, UnitPrice, Discount, followed by the gross extended amount, then the signed excess of that measure over the stored line discount.

**Expected output** · Id → Qty → UnitPrice → Discount → gross extended amount → signed excess of that measure over the stored line discount

### Q002 — Basket contents · Qty cost comparison

**Difficulty** · Basic

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. Prepare labels for packs of six pieces per basket unit. Return Id, Qty, followed by the required piece count, then the signed excess of that measure over the original unit count.

**Expected output** · Id → Qty → required piece count → signed excess of that measure over the original unit count

### Q003 — Plans · Monthly Fee cost comparison

**Difficulty** · Basic

**Source** · `sales.Plans` · `Id int` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. A subscriber renews the same monthly plan for one year without a price change. Return Id, MonthlyFee, followed by the annual charge, then the signed excess of that measure over a USD 120 annual benchmark.

**Expected output** · Id → MonthlyFee → annual charge → signed excess of that measure over a USD 120 annual benchmark

### Q004 — Stock coverage · On Hand cost comparison

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. A site stores each counted unit as a case of twelve. Return Id, OnHand, ReorderPoint, followed by the available individual pieces, then the signed excess of that measure over the reorder point expressed in pieces.

**Expected output** · Id → OnHand → ReorderPoint → available individual pieces → Value 5

### Q005 — Sourcing directory · Lead Days cost comparison

**Difficulty** · Basic

**Source** · `inventory.Suppliers` · `Id int` · `LeadDays int`

**Problem** · Write a query. Convert the lead interval from days to hours on a continuous clock. Return Id, LeadDays, followed by the lead hours, then the signed excess of that measure over one week in hours.

**Expected output** · Id → LeadDays → lead hours → signed excess of that measure over one week in hours

### Q006 — Campaign calendar · Budget cost comparison

**Difficulty** · Basic

**Source** · `marketing.Campaigns` · `Id int` · `Budget decimal(19,2)`

**Problem** · Write a query. Reserve eight percent of the stated budget for creative work. Return Id, Budget, followed by the unrounded reserve, then the signed excess of that measure over a fixed USD 500 reserve.

**Expected output** · Id → Budget → unrounded reserve → signed excess of that measure over a fixed USD 500 reserve

### Q007 — Currency history · Units Per USD cost comparison

**Difficulty** · Basic

**Source** · `finance.ExchangeRates` · `Id int` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. A customer quotes a USD 25 purchase using each monthly conversion. Return Id, UnitsPerUSD, followed by the corresponding local amount, then the signed excess of that measure over the equivalent of USD 10.

**Expected output** · Id → UnitsPerUSD → corresponding local amount → signed excess of that measure over the equivalent of USD 10

### Q008 — Feedback · Rating cost comparison

**Difficulty** · Basic

**Source** · `catalog.Reviews` · `Id int` · `Rating int`

**Problem** · Write a query. Convert stars on a five-star scale to points on a hundred-point scale. Return Id, Rating, followed by the scaled score, then the signed excess of that measure over a pass mark of 60 points.

**Expected output** · Id → Rating → scaled score → signed excess of that measure over a pass mark of 60 points

## Intermediate

### Q009 — Issued bills · Amount cost comparison

**Difficulty** · Intermediate

**Source** · `finance.Invoices` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A simulated levy at 7.5 percent applies to the complete face value. The two measures in order are the levy and the inclusive total. Return Id, Amount, followed by the signed difference of the second measure less the first, then the first measure.

**Expected output** · Id → Amount → signed difference of the second measure less the first → first measure

### Q010 — Pay history · Annual USD cost comparison

**Difficulty** · Intermediate

**Source** · `hr.SalaryHistory` · `Id int` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. Estimate annual employer cost at a benefit loading of 18 percent. The two measures in order are benefits alone and total loaded compensation. Return Id, AnnualUSD, followed by the signed difference of the second measure less the first, then the first measure.

**Expected output** · Id → AnnualUSD → signed difference of the second measure less the first → first measure

### Q011 — Reward postings · Points cost comparison

**Difficulty** · Intermediate

**Source** · `core.LoyaltyTransactions` · `Id int` · `Points int`

**Problem** · Write a query. Every reward point is worth USD 0.0125 in a pilot scheme. Return Id, Points, followed by the raw monetary equivalent, then the signed excess of that measure over one cent per point.

**Expected output** · Id → Points → raw monetary equivalent → signed excess of that measure over one cent per point

### Q012 — Line pricing · Qty cost comparison

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. The carrier charges USD 1.40 per kg for 0.25 kg per unit. Compare this with a flat USD 1 per line. Return Id, Qty, followed by the weight-based freight, then its signed excess over the flat fee.

**Expected output** · Id → Qty → weight-based freight → its signed excess over the flat fee

### Q013 — Purchase Order Items · Qty cost comparison

**Difficulty** · Intermediate

**Source** · `inventory.PurchaseOrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. Every incoming unit takes three 45-second inspections. Automation would reduce each step to 30 seconds. Return Id, Qty, followed by the current seconds, then the seconds saved.

**Expected output** · Id → Qty → current seconds → seconds saved

### Q014 — Risk review · Score cost comparison

**Difficulty** · Intermediate

**Source** · `support.FraudAlerts` · `Id int` · `Score int`

**Problem** · Write a query. A triage simulation gives each risk point two minutes of review time. Four parallel teams each budget that full time. The two measures in order are minutes for one team and the total team minutes. Return Id, Score, followed by the signed difference of the second measure less the first, then the first measure.

**Expected output** · Id → Score → signed difference of the second measure less the first → first measure

### Q015 — Voucher terms · Percent Off cost comparison

**Difficulty** · Intermediate

**Source** · `marketing.Coupons` · `Id int` · `PercentOff int`

**Problem** · Write a query. Model a USD 75 basket eligible for the recorded percentage discount. Return Id, PercentOff, followed by the discount dollars, then the signed excess of that measure over a USD 5 voucher.

**Expected output** · Id → PercentOff → discount dollars → signed excess of that measure over a USD 5 voucher

### Q016 — Redemptions · Saved cost comparison

**Difficulty** · Intermediate

**Source** · `marketing.Redemptions` · `Id int` · `Saved decimal(19,2)`

**Problem** · Write a query. The campaign sponsor funds three quarters of the recorded saving. The two measures in order are the funded share and the retailer share. Return Id, Saved, followed by the signed difference of the second measure less the first, then the first measure.

**Expected output** · Id → Saved → signed difference of the second measure less the first → first measure

## Advanced

### Q017 — Checkout audit · Total cost comparison

**Difficulty** · Advanced

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. Three equal stores are projected to make the same sale, each at 110 percent of the recorded checkout amount. Return Id, Total, followed by the combined projection, then the signed excess of that measure over three stores at the original value.

**Expected output** · Id → Total → combined projection → Value 4

### Q018 — Stock coverage · On Hand cost comparison

**Difficulty** · Advanced

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. Compute the area of a hypothetical storage grid whose width is the reorder figure and whose length is the current holding. Return Id, OnHand, ReorderPoint, followed by the rectangular cell count, then the signed excess of that measure over a square whose side is the threshold.

**Expected output** · Id → OnHand → ReorderPoint → rectangular cell count → Value 5

### Q019 — Tender attempts · Amount cost comparison

**Difficulty** · Advanced

**Source** · `finance.Payments` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Two independent processor rebates are calculated on the full tender at 0.4 and 0.7 percent. The two measures in order are the first rebate and the second rebate. Return Id, Amount, followed by the signed difference of the second measure less the first, then the first measure.

**Expected output** · Id → Amount → signed difference of the second measure less the first → first measure

### Q020 — Campaign calendar · Budget cost comparison

**Difficulty** · Advanced

**Source** · `marketing.Campaigns` · `Id int` · `Budget decimal(19,2)`

**Problem** · Write a query. A channel receives 60 percent of a budget and assigns 30 percent of that share to tests. The two measures in order are the channel allocation and the test portion. Return Id, Budget, followed by the signed difference of the second measure less the first, then the first measure.

**Expected output** · Id → Budget → signed difference of the second measure less the first → first measure

### Q021 — Plans · Monthly Fee cost comparison

**Difficulty** · Advanced

**Source** · `sales.Plans` · `Id int` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. A multi-year model covers 24 billing periods. The first twelve are full price, the second twelve are at 90 percent. Give the periods separately. The two measures in order are the first-year charge and the second-year charge. Return Id, MonthlyFee, followed by the signed difference of the second measure less the first, then the first measure.

**Expected output** · Id → MonthlyFee → signed difference of the second measure less the first → first measure

### Q022 — Customer profiles · Credit Limit cost comparison

**Difficulty** · Advanced

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. A proposed spending cap is 30 percent of available credit. Preserve all missing limits. Return Id, CreditLimit, followed by the new cap, then the signed excess of that measure over a 20 percent cap.

**Expected output** · Id → CreditLimit → new cap → signed excess of that measure over a 20 percent cap

### Q023 — Catalog pricing · Unit Price cost comparison

**Difficulty** · Advanced

**Source** · `catalog.PriceHistory` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. A seller increases a quote twice by ten percent with compounding. A competing rule uses one twenty percent increase. The two measures in order are the compound outcome and the single increase. Return Id, UnitPrice, followed by the signed difference of the second measure less the first, then the first measure.

**Expected output** · Id → UnitPrice → signed difference of the second measure less the first → first measure

### Q024 — Issued bills · Amount cost comparison

**Difficulty** · Advanced

**Source** · `finance.Invoices` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A deposit is one quarter of the invoice. The processor keeps two percent of the deposit. The two measures in order are the deposit and the fee on the deposit. Return Id, Amount, followed by the signed difference of the second measure less the first, then the first measure.

**Expected output** · Id → Amount → signed difference of the second measure less the first → first measure

## Edge

### Q025 — Refunds · Amount cost comparison

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Allocate 40 percent of each refund to an external partner without reversing the credit sign. Return Id, Amount, followed by the signed partner portion, then the signed excess of that measure over the complete signed refund.

**Expected output** · Id → Amount → signed partner portion → signed excess of that measure over the complete signed refund

### Q026 — Warehouse postings · Qty Delta cost comparison

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Movements` · `Id int` · `QtyDelta int`

**Problem** · Write a query. Convert signed movements to pieces at five pieces per unit. Keep outgoing quantities negative. Return Id, QtyDelta, followed by the piece movement, then the signed excess of that measure over four pieces per movement unit.

**Expected output** · Id → QtyDelta → piece movement → signed excess of that measure over four pieces per movement unit

### Q027 — Line pricing · Qty cost comparison

**Difficulty** · Edge cases and logical traps

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)` · `Discount decimal(19,2)`

**Problem** · Write a query. A supplier compensates twice the recorded line discount, independent of quantity. Compare against the gross merchandise value separately. The two measures in order are the compensation and the gross value. Return Id, Qty, UnitPrice, Discount, followed by the signed difference of the second measure less the first, then the first measure.

**Expected output** · Id → Qty → UnitPrice → Discount → signed difference of the second measure less the first → first measure

### Q028 — Currency history · Units Per USD cost comparison

**Difficulty** · Edge cases and logical traps

**Source** · `finance.ExchangeRates` · `Id int` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. Translate a one-cent charge at full stored precision, including the base-currency quote. Return Id, UnitsPerUSD, followed by the raw converted charge, then the signed excess of that measure over a half-cent equivalent, then the local surplus of the converted cent over a fixed one hundredth of a local unit.

**Expected output** · Id → UnitsPerUSD → raw converted charge → signed excess of that measure over a half-cent equivalent → Value 5

### Q029 — Customer profiles · Credit Limit cost comparison

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. A risk simulation squares the recorded limit. Avoid converting the high outlier to a narrow integer and preserve missing inputs. Return Id, CreditLimit, followed by the squared exposure, then the signed excess of that measure over the same exposure measured against a fixed multiplier of 1000.

**Expected output** · Id → CreditLimit → squared exposure → Value 4

### Q030 — Basket contents · Qty cost comparison

**Difficulty** · Edge cases and logical traps

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. Two independent bundle schemes use three full items and half a sample unit per purchased unit respectively. The two measures in order are the whole-item count and the fractional sample allocation. Return Id, Qty, followed by the signed difference of the second measure less the first, then the first measure.

**Expected output** · Id → Qty → signed difference of the second measure less the first → first measure

### Q031 — Supply offers · Unit Cost cost comparison

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.SupplierProducts` · `Id int` · `UnitCost decimal(19,2)`

**Problem** · Write a query. Retain fractional cents when estimating the cost of a half-unit sample with a 2.5 percent surcharge. Return Id, UnitCost, followed by the loaded sample cost, then the signed excess of that measure over the unadjusted half-unit cost.

**Expected output** · Id → UnitCost → loaded sample cost → signed excess of that measure over the unadjusted half-unit cost

### Q032 — Stock coverage · On Hand cost comparison

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. Calculate hypothetical storage occupancy when each on-hand unit consumes 1.25 square meters, including empty positions. Return Id, OnHand, ReorderPoint, followed by the occupied area, then the signed excess of that measure over the space for the reorder figure, then the remaining area in a 100 square meter bay if ten percent is reserved for aisles before housing the current stock.

**Expected output** · Id → OnHand → ReorderPoint → occupied area → Value 5 → Value 6
