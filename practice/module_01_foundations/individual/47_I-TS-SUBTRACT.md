# 47 · Subtraction

**Assessment** · I-TS-SUBTRACT

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-SUBTRACT-B01 · Basic

**Task** A restocking sheet needs the difference above the reorder point. Allow negative results. Use inventory.Inventory. Return Id, OnHand, ReorderPoint, followed by the signed amount above threshold.

### I-TS-SUBTRACT-B02 · Basic

**Task** Procurement compares a single unit price with the entire recorded line discount. Treat this as a price comparison, not a net line amount. Use sales.OrderItems. Return Id, UnitPrice, Discount, followed by the signed excess of one unit price over the line discount.

### I-TS-SUBTRACT-B03 · Basic

**Task** Compare the order total to a USD 50 checkout threshold. Use sales.Orders. Return Id, Total, followed by the excess over the threshold, retaining shortfalls.

### I-TS-SUBTRACT-B04 · Basic

**Task** One unit from each basket line is set aside for inspection. Use sales.CartItems. Return Id, Qty, followed by the quantity left.

### I-TS-SUBTRACT-B05 · Basic

**Task** A normal shift lasts 480 minutes. Treat an unworked sampled day as a full deficit. Use hr.Attendance. Return Id, MinutesWorked, followed by the signed shortfall against a normal shift.

## Intermediate

### I-TS-SUBTRACT-I01 · Intermediate

**Task** A fixed processor charge of USD 0.30 is withheld from a tender. Use finance.Payments. Return Id, Amount, followed by the remaining amount before settlement.

### I-TS-SUBTRACT-I02 · Intermediate

**Task** A USD 12000 funding limit applies to each promotion. Overspending must appear negative. Use marketing.Campaigns. Return Id, Budget, followed by the unused signed capacity.

### I-TS-SUBTRACT-I03 · Intermediate

**Task** A discount expressed in percentage points leaves part of the original price payable. Use marketing.Coupons. Return Id, PercentOff, followed by the percentage of the price still payable.

### I-TS-SUBTRACT-I04 · Intermediate

**Task** Procurement allows a fourteen-day lead time. Retain early and late variances with delay positive. Use inventory.Suppliers. Return Id, LeadDays, followed by the variance in days.

### I-TS-SUBTRACT-I05 · Intermediate

**Task** Measure rating points below the maximum five-star rating. Use catalog.Reviews. Return Id, Rating, followed by the gap to the maximum.

## Advanced

### I-TS-SUBTRACT-A01 · Advanced

**Task** A test settlement of USD 250 is reduced by the magnitude of each stored negative credit. Use finance.Refunds. Return Id, Amount, followed by the remaining signed settlement.

### I-TS-SUBTRACT-A02 · Advanced

**Task** Reconstruct the preceding balance for a hypothetical ending stock of 100 units and a single signed posting. Use inventory.Movements. Return Id, QtyDelta, followed by the implied balance before that movement.

### I-TS-SUBTRACT-A03 · Advanced

**Task** Compare the annual base rate with a USD 60000 benchmark after a USD 1200 deduction. Use hr.SalaryHistory. Return Id, AnnualUSD, followed by the amount above the benchmark after the deduction.

### I-TS-SUBTRACT-A04 · Advanced

**Task** Model a remaining receivable after two independent deposits of USD 20 and USD 15. Retain overpayments as negative balances. Use finance.Invoices. Return Id, Amount, followed by the signed receivable.

### I-TS-SUBTRACT-A05 · Advanced

**Task** A discount budget starts at USD 10. The posted line discount consumes part of it. A USD 1 reversal reduces the amount consumed. Use sales.OrderItems. Return Id, Discount, followed by the revised signed budget balance.

## Edge cases and logical traps

### I-TS-SUBTRACT-E01 · Edge cases and logical traps

**Task** A credit policy removes USD 25 from each existing limit. Missing limits must stay missing and negative balances must remain visible. Use core.Customers. Return Id, CreditLimit, followed by the revised limit.

### I-TS-SUBTRACT-E02 · Edge cases and logical traps

**Task** Deduct a USD 5 trial credit from every plan charge, even when the plan is free. Use sales.Plans. Return Id, MonthlyFee, followed by the uncapped monthly balance.

### I-TS-SUBTRACT-E03 · Edge cases and logical traps

**Task** A price correction subtracts one cent. Retain a resulting exact zero. Use catalog.PriceHistory. Return Id, UnitPrice, followed by the corrected price.

### I-TS-SUBTRACT-E04 · Edge cases and logical traps

**Task** A second one-cent credit follows the existing refund. Retain the signed accounting representation. Use finance.Refunds. Return Id, Amount, followed by the combined credit posting.

### I-TS-SUBTRACT-E05 · Edge cases and logical traps

**Task** Two independent planners want the same difference in opposite sign conventions. Use inventory.Inventory. Return Id, ReorderPoint, OnHand, followed by the deficit with shortages positive, then the surplus with excess positive.
