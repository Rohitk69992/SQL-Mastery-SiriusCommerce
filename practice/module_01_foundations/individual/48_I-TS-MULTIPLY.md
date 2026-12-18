# 48 · Multiplication

**Assessment** · I-TS-MULTIPLY

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-MULTIPLY-B01 · Basic

**Task** Price the entire line at its frozen unit price without applying any discount. Use sales.OrderItems. Return Id, Qty, UnitPrice, followed by the gross extended amount.

### I-TS-MULTIPLY-B02 · Basic

**Task** Prepare labels for packs of six pieces per basket unit. Use sales.CartItems. Return Id, Qty, followed by the required piece count.

### I-TS-MULTIPLY-B03 · Basic

**Task** Translate sampled work durations into seconds. Use hr.Attendance. Return Id, MinutesWorked, followed by the elapsed seconds.

### I-TS-MULTIPLY-B04 · Basic

**Task** A subscriber renews the same monthly plan for one year without a price change. Use sales.Plans. Return Id, MonthlyFee, followed by the annual charge.

### I-TS-MULTIPLY-B05 · Basic

**Task** A site stores each counted unit as a case of twelve. Use inventory.Inventory. Return Id, OnHand, followed by the available individual pieces.

### I-TS-MULTIPLY-B06 · Basic

**Task** Convert the lead interval from days to hours on a continuous clock. Use inventory.Suppliers. Return Id, LeadDays, followed by the lead hours.

### I-TS-MULTIPLY-B07 · Basic

**Task** Reserve eight percent of the stated budget for creative work. Use marketing.Campaigns. Return Id, Budget, followed by the unrounded reserve.

### I-TS-MULTIPLY-B08 · Basic

**Task** The tender fee is 1.75 percent of attempted value irrespective of status. Use finance.Payments. Return Id, Amount, followed by the unrounded fee.

### I-TS-MULTIPLY-B09 · Basic

**Task** A customer quotes a USD 25 purchase using each monthly conversion. Use finance.ExchangeRates. Return Id, UnitsPerUSD, followed by the corresponding local amount.

### I-TS-MULTIPLY-B10 · Basic

**Task** Convert stars on a five-star scale to points on a hundred-point scale. Use catalog.Reviews. Return Id, Rating, followed by the scaled score.

## Intermediate

### I-TS-MULTIPLY-I01 · Intermediate

**Task** A simulated levy at 7.5 percent applies to the complete face value. Use finance.Invoices. Return Id, Amount, followed by the levy, then the inclusive total.

### I-TS-MULTIPLY-I02 · Intermediate

**Task** Estimate annual employer cost at a benefit loading of 18 percent. Use hr.SalaryHistory. Return Id, AnnualUSD, followed by benefits alone, then total loaded compensation.

### I-TS-MULTIPLY-I03 · Intermediate

**Task** A wholesale agreement charges 85 percent of list price for a package of eight units. Use catalog.PriceHistory. Return Id, UnitPrice, followed by the package price.

### I-TS-MULTIPLY-I04 · Intermediate

**Task** Every reward point is worth USD 0.0125 in a pilot scheme. Use core.LoyaltyTransactions. Return Id, Points, followed by the raw monetary equivalent.

### I-TS-MULTIPLY-I05 · Intermediate

**Task** All units on a line weigh 0.25 kg and incur freight of USD 1.40 per kg. Use sales.OrderItems. Return Id, Qty, followed by the shipment weight in kg, then the freight.

### I-TS-MULTIPLY-I06 · Intermediate

**Task** One incoming unit requires three inspection steps taking 45 seconds each. Use inventory.PurchaseOrderItems. Return Id, Qty, followed by the step count, then the total inspection seconds.

### I-TS-MULTIPLY-I07 · Intermediate

**Task** A triage simulation gives each risk point two minutes of review time. Four parallel teams each budget that full time. Use support.FraudAlerts. Return Id, Score, followed by minutes for one team, then the total team minutes.

### I-TS-MULTIPLY-I08 · Intermediate

**Task** Compare the invoice value of twelve quoted units with the value of twelve after a 4 percent supplier increase. Use inventory.SupplierProducts. Return Id, UnitCost, followed by the base quote, then the increased quote.

### I-TS-MULTIPLY-I09 · Intermediate

**Task** Model a USD 75 basket eligible for the recorded percentage discount. Use marketing.Coupons. Return Id, PercentOff, followed by the discount dollars.

### I-TS-MULTIPLY-I10 · Intermediate

**Task** The campaign sponsor funds three quarters of the recorded saving. Use marketing.Redemptions. Return Id, Saved, followed by the funded share, then the retailer share.

## Advanced

### I-TS-MULTIPLY-A01 · Advanced

**Task** Three equal stores are projected to make the same sale, each at 110 percent of the recorded checkout amount. Use sales.Orders. Return Id, Total, followed by the combined projection.

### I-TS-MULTIPLY-A02 · Advanced

**Task** Compute the area of a hypothetical storage grid whose width is the reorder figure and whose length is the current holding. Use inventory.Inventory. Return Id, OnHand, ReorderPoint, followed by the rectangular cell count.

### I-TS-MULTIPLY-A03 · Advanced

**Task** Estimate gross sales tax of six percent on all units and also show the tax on one unit. Use sales.OrderItems. Return Id, Qty, UnitPrice, followed by the gross line tax, then the single-unit tax.

### I-TS-MULTIPLY-A04 · Advanced

**Task** Two independent processor rebates are calculated on the full tender at 0.4 and 0.7 percent. Use finance.Payments. Return Id, Amount, followed by the first rebate, then the second rebate.

### I-TS-MULTIPLY-A05 · Advanced

**Task** A channel receives 60 percent of a budget and assigns 30 percent of that share to tests. Use marketing.Campaigns. Return Id, Budget, followed by the channel allocation, then the test portion.

### I-TS-MULTIPLY-A06 · Advanced

**Task** A multi-year model covers 24 billing periods. The first twelve are full price, the second twelve are at 90 percent. Give the periods separately. Use sales.Plans. Return Id, MonthlyFee, followed by the first-year charge, then the second-year charge.

### I-TS-MULTIPLY-A07 · Advanced

**Task** A proposed spending cap is 30 percent of available credit. Preserve all missing limits. Use core.Customers. Return Id, CreditLimit, followed by the new cap.

### I-TS-MULTIPLY-A08 · Advanced

**Task** A warehouse pays USD 0.65 per returned unit plus a separate reserve of five percent of the recorded credit. Keep the figures separate. Use sales.ReturnItems. Return Id, Qty, Credit, followed by the handling charge, then the value reserve.

### I-TS-MULTIPLY-A09 · Advanced

**Task** A seller increases a quote twice by ten percent with compounding. A competing rule uses one twenty percent increase. Use catalog.PriceHistory. Return Id, UnitPrice, followed by the compound outcome, then the single increase.

### I-TS-MULTIPLY-A10 · Advanced

**Task** A deposit is one quarter of the invoice. The processor keeps two percent of the deposit. Use finance.Invoices. Return Id, Amount, followed by the deposit, then the fee on the deposit.

## Edge cases and logical traps

### I-TS-MULTIPLY-E01 · Edge cases and logical traps

**Task** Allocate 40 percent of each refund to an external partner without reversing the credit sign. Use finance.Refunds. Return Id, Amount, followed by the signed partner portion.

### I-TS-MULTIPLY-E02 · Edge cases and logical traps

**Task** Convert signed movements to pieces at five pieces per unit. Keep outgoing quantities negative. Use inventory.Movements. Return Id, QtyDelta, followed by the piece movement.

### I-TS-MULTIPLY-E03 · Edge cases and logical traps

**Task** A compensation test pays exactly USD 0.125 per minute. Show zero-duration shifts and keep all fractions. Use hr.Attendance. Return Id, MinutesWorked, followed by the unrounded pay, then the cost of matching each paid minute with half a minute of training at the same rate.

### I-TS-MULTIPLY-E04 · Edge cases and logical traps

**Task** A supplier compensates twice the recorded line discount, independent of quantity. Compare against the gross merchandise value separately. Use sales.OrderItems. Return Id, Discount, Qty, UnitPrice, followed by the compensation, then the gross value.

### I-TS-MULTIPLY-E05 · Edge cases and logical traps

**Task** Translate a one-cent charge at full stored precision, including the base-currency quote. Use finance.ExchangeRates. Return Id, UnitsPerUSD, followed by the raw converted charge, then the local value of a tray of 250 such charges after a 2 percent markup.

### I-TS-MULTIPLY-E06 · Edge cases and logical traps

**Task** A risk simulation squares the recorded limit. Avoid converting the high outlier to a narrow integer and preserve missing inputs. Use core.Customers. Return Id, CreditLimit, followed by the squared exposure.

### I-TS-MULTIPLY-E07 · Edge cases and logical traps

**Task** Two independent bundle schemes use three full items and half a sample unit per purchased unit respectively. Use sales.CartItems. Return Id, Qty, followed by the whole-item count, then the fractional sample allocation.

### I-TS-MULTIPLY-E08 · Edge cases and logical traps

**Task** Compare a 0.05 percent charge with a five percent charge without rounding either to whole dollars. Use hr.SalaryHistory. Return Id, AnnualUSD, followed by the smaller assessment, then the larger assessment, then the small assessment calculated on the larger assessment alone.

### I-TS-MULTIPLY-E09 · Edge cases and logical traps

**Task** Retain fractional cents when estimating the cost of a half-unit sample with a 2.5 percent surcharge. Use inventory.SupplierProducts. Return Id, UnitCost, followed by the loaded sample cost.

### I-TS-MULTIPLY-E10 · Edge cases and logical traps

**Task** Calculate hypothetical storage occupancy when each on-hand unit consumes 1.25 square meters, including empty positions. Use inventory.Inventory. Return Id, OnHand, followed by the occupied area, then the area needed by the same units after a redesign halves both dimensions of each footprint.
