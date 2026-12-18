# 42 · Arithmetic precedence

**Assessment** · I-TS-ARITH

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-ARITH-B01 · Basic

**Task** Price the line with a flat USD 2 packing fee per line. Use sales.OrderItems. Return Id, Qty, UnitPrice, followed by the packed line amount before discounts.

### I-TS-ARITH-B02 · Basic

**Task** A vendor adds USD 2 to every unit before extension. Use sales.OrderItems. Return Id, Qty, UnitPrice, followed by the revised gross cost for the line.

### I-TS-ARITH-B03 · Basic

**Task** A pack contains six pieces with one loose sample per line. Use sales.CartItems. Return Id, Qty, followed by the total piece count.

### I-TS-ARITH-B04 · Basic

**Task** A stockroom stores pairs and keeps the reorder quantity in singles. Use inventory.Inventory. Return Id, OnHand, ReorderPoint, followed by the combined number of singles.

### I-TS-ARITH-B05 · Basic

**Task** A training shift adds five minutes before converting to seconds. Use hr.Attendance. Return Id, MinutesWorked, followed by the adjusted duration in seconds.

### I-TS-ARITH-B06 · Basic

**Task** Allow a two-day buffer after doubling the supplier lead time. Use inventory.Suppliers. Return Id, LeadDays, followed by the elapsed days including the buffer.

## Intermediate

### I-TS-ARITH-I01 · Intermediate

**Task** A subscription adds USD 1 per month plus a single USD 3 welcome fee. Use sales.Plans. Return Id, MonthlyFee, followed by the first-year cost.

### I-TS-ARITH-I02 · Intermediate

**Task** A processor charges two percent of the tender plus USD 0.30 once. Use finance.Payments. Return Id, Amount, followed by the unrounded fee in USD.

### I-TS-ARITH-I03 · Intermediate

**Task** A convenience fee of USD 4 is taxable together with the invoice at five percent. Use finance.Invoices. Return Id, Amount, followed by the simulated inclusive value.

### I-TS-ARITH-I04 · Intermediate

**Task** A quote has a taxable USD 1 supplement and an untaxed USD 2 fee at seven percent tax. Use catalog.PriceHistory. Return Id, UnitPrice, followed by the price including both charges.

### I-TS-ARITH-I05 · Intermediate

**Task** Double the total of current stock and the reorder threshold before adding three spare units. Use inventory.Inventory. Return Id, OnHand, ReorderPoint, followed by the trial allocation.

### I-TS-ARITH-I06 · Intermediate

**Task** Increase only the media budget by ten percent before adding USD 50 for setup. Use marketing.Campaigns. Return Id, Budget, followed by the revised cap.

## Advanced

### I-TS-ARITH-A01 · Advanced

**Task** One extra unit is supplied. Every unit costs the original price plus a handling dollar. Use sales.OrderItems. Return Id, Qty, UnitPrice, followed by the extended new quote.

### I-TS-ARITH-A02 · Advanced

**Task** Two identical kits each need three parts per stored unit and one spare per kit. Use sales.CartItems. Return Id, Qty, followed by the number of parts.

### I-TS-ARITH-A03 · Advanced

**Task** Simulate two shelves of existing stock and three emergency packs each equal to the threshold plus one. Use inventory.Inventory. Return Id, OnHand, ReorderPoint, followed by the overall allocation.

### I-TS-ARITH-A04 · Advanced

**Task** A two-year retention budget covers a first year at the recorded rate and a second at four percent above the rate plus USD 500 before that raise. Use hr.SalaryHistory. Return Id, AnnualUSD, followed by the two-year cost.

### I-TS-ARITH-A05 · Advanced

**Task** Compare a single USD 12 account fee with a USD 1 monthly surcharge over six months. Use sales.Plans. Return Id, MonthlyFee, followed by the first plan cost, then the second plan cost.

### I-TS-ARITH-A06 · Advanced

**Task** Three cartons contain eight units each and each carton adds USD 2 packaging before a five percent freight charge. Use inventory.SupplierProducts. Return Id, UnitCost, followed by the fully loaded quote.

## Edge cases and logical traps

### I-TS-ARITH-E01 · Edge cases and logical traps

**Task** A mock credit review doubles a limit after a USD 25 increase. Missing limits must stay missing. Use core.Customers. Return Id, CreditLimit, followed by the simulated limit.

### I-TS-ARITH-E02 · Edge cases and logical traps

**Task** The signed refund and a positive USD 1 adjustment are both scaled by 1.05. Preserve the sign of the outcome. Use finance.Refunds. Return Id, Amount, followed by the adjusted posting.

### I-TS-ARITH-E03 · Edge cases and logical traps

**Task** For two days, distinguish a one-time ten-minute setup from ten minutes of setup each day, including zero-minute observations. Use hr.Attendance. Return Id, MinutesWorked, followed by the one-time scenario, then the daily scenario.

### I-TS-ARITH-E04 · Edge cases and logical traps

**Task** An order line carries a USD 0.005 processing assessment per unit and a USD 0.01 fee per line. Do not round intermediate amounts. Use sales.OrderItems. Return Id, Qty, followed by the raw assessment.

### I-TS-ARITH-E05 · Edge cases and logical traps

**Task** A signed movement counts packs. Two returned packs increase that movement. Each pack contains six pieces. Retain negative outcomes. Use inventory.Movements. Return Id, QtyDelta, followed by the signed piece effect.

### I-TS-ARITH-E06 · Edge cases and logical traps

**Task** Even empty positions incur one container charge of five units. Every current item incurs an allowance of two plus the reorder figure. Use inventory.Inventory. Return Id, OnHand, ReorderPoint, followed by the full allowance.
