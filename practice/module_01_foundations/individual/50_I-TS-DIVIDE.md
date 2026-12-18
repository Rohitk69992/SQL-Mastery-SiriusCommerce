# 50 · Division

**Assessment** · I-TS-DIVIDE

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-DIVIDE-B01 · Basic

**Task** Convert work minutes into fractional hours without dropping partial hours. Use hr.Attendance. Return Id, MinutesWorked, followed by hours worked.

### I-TS-DIVIDE-B02 · Basic

**Task** Each case holds six units. Count only fully filled cases from the on-hand stock. Use inventory.Inventory. Return Id, OnHand, followed by the whole case count.

### I-TS-DIVIDE-B03 · Basic

**Task** Split units evenly between two counters. Keep half-unit shares for this model. Use sales.CartItems. Return Id, Qty, followed by each counter’s fractional share.

### I-TS-DIVIDE-B04 · Basic

**Task** Count completed seven-day intervals within each quoted lead time. Use inventory.Suppliers. Return Id, LeadDays, followed by the number of full weeks.

### I-TS-DIVIDE-B05 · Basic

**Task** Convert annual pay to twelve equal monthly installments before currency rounding. Use hr.SalaryHistory. Return Id, AnnualUSD, followed by the monthly equivalent.

### I-TS-DIVIDE-B06 · Basic

**Task** Report the daily equivalent of a monthly fee under a fixed 30-day billing convention. Use sales.Plans. Return Id, MonthlyFee, followed by the daily equivalent.

### I-TS-DIVIDE-B07 · Basic

**Task** Distribute each promotion budget equally over four quarters. Use marketing.Campaigns. Return Id, Budget, followed by the allocation per quarter.

### I-TS-DIVIDE-B08 · Basic

**Task** Spread the entire line discount over its positive quantity. Use sales.OrderItems. Return Id, Discount, Qty, followed by the discount per unit.

### I-TS-DIVIDE-B09 · Basic

**Task** Model three equal installments on each checkout without rounding to cents. Use sales.Orders. Return Id, Total, followed by the installment value.

### I-TS-DIVIDE-B10 · Basic

**Task** Normalize the recorded rating relative to the maximum five points. Preserve the fractional score. Use catalog.Reviews. Return Id, Rating, followed by the share of the maximum.

## Intermediate

### I-TS-DIVIDE-I01 · Intermediate

**Task** Express the current balance as a fractional multiple of the positive reorder level. Keep zero positions. Use inventory.Inventory. Return Id, OnHand, ReorderPoint, followed by the fractional coverage multiple.

### I-TS-DIVIDE-I02 · Intermediate

**Task** Show how many complete crates of eight can be filled and the equivalent fractional crate demand. Use inventory.PurchaseOrderItems. Return Id, Qty, followed by the whole crates, then the crate equivalent.

### I-TS-DIVIDE-I03 · Intermediate

**Task** Determine the USD equivalent of 100 local units from a positive local-units-per-dollar rate. Use finance.ExchangeRates. Return Id, UnitsPerUSD, followed by the converted value.

### I-TS-DIVIDE-I04 · Intermediate

**Task** Convert a discount stored in percentage points into a fractional discount rate. Use marketing.Coupons. Return Id, PercentOff, followed by the rate.

### I-TS-DIVIDE-I05 · Intermediate

**Task** Convert awards to fully claimable voucher counts at 100 points each. No partial vouchers are issued. Use core.LoyaltyTransactions. Return Id, Points, followed by the number of full vouchers.

### I-TS-DIVIDE-I06 · Intermediate

**Task** A list price includes a ten percent markup over cost. Recover the implied cost before the markup. Use catalog.PriceHistory. Return Id, UnitPrice, followed by the base cost.

### I-TS-DIVIDE-I07 · Intermediate

**Task** Use only accepted units as the positive denominator for a merchandise credit. Use sales.ReturnItems. Return Id, Credit, Qty, followed by the average credit per returned unit.

### I-TS-DIVIDE-I08 · Intermediate

**Task** A tender is shared among four recipients, then each recipient splits that share equally between two funds. Use finance.Payments. Return Id, Amount, followed by a recipient share, then one fund’s share for a recipient.

### I-TS-DIVIDE-I09 · Intermediate

**Task** Use a fixed 90-day service quarter. Compare the equal share per day with the equal share per 30-day month. Use finance.Invoices. Return Id, Amount, followed by the daily share, then the monthly share.

### I-TS-DIVIDE-I10 · Intermediate

**Task** Convert points on a hundred-point risk scale into a ratio. Preserve nonintegral scores without representing them as probabilities. Use support.FraudAlerts. Return Id, Score, followed by the normalized score.

## Advanced

### I-TS-DIVIDE-A01 · Advanced

**Task** Separate the line discount into equal per-unit amounts and express one such amount as a fraction of the strictly positive unit price. Use sales.OrderItems. Return Id, Discount, Qty, UnitPrice, followed by the unit discount, then the fraction of the unit price.

### I-TS-DIVIDE-A02 · Advanced

**Task** Compare the fractional current and target loads of eight-unit containers. Use a fixed positive capacity even for empty bins. Use inventory.Inventory. Return Id, OnHand, ReorderPoint, followed by current load in containers, then target load in containers.

### I-TS-DIVIDE-A03 · Advanced

**Task** Lead times are recorded in days. Compare fractional weeks with the fractional number of two-week planning intervals. Use inventory.Suppliers. Return Id, LeadDays, followed by the weeks, then the planning intervals.

### I-TS-DIVIDE-A04 · Advanced

**Task** Model an eight-hour shift. Compare the whole hours worked and the share of a full shift without flooring the share. Use hr.Attendance. Return Id, MinutesWorked, followed by the complete hours, then the fractional shift.

### I-TS-DIVIDE-A05 · Advanced

**Task** A promotion distributes its budget evenly across three regions, each split over four quarterly periods. Preserve fractional amounts. Use marketing.Campaigns. Return Id, Budget, followed by the regional budget, then a single region’s quarterly share.

### I-TS-DIVIDE-A06 · Advanced

**Task** Compare the cost of one quarter of a quoted unit with a tester size equal to half of that sample. Use inventory.SupplierProducts. Return Id, UnitCost, followed by the sample cost, then the tester cost.

### I-TS-DIVIDE-A07 · Advanced

**Task** A credit review uses four equal spending envelopes. A missing limit must not be interpreted as a known zero. Use core.Customers. Return Id, CreditLimit, followed by each envelope’s allowance.

### I-TS-DIVIDE-A08 · Advanced

**Task** The ledger changes are signed. Express each in fractional twelve-unit cartons, preserving the sign. Use inventory.Movements. Return Id, QtyDelta, followed by the signed carton equivalent.

### I-TS-DIVIDE-A09 · Advanced

**Task** Compare an even distribution of the whole tender among three agents with a plan where the same tender is first shared between two teams and each team has three agents. Use finance.Payments. Return Id, Amount, followed by one agent’s share in the first plan, then one agent’s share in the second plan, then the ratio of a fixed USD 1 commission to the strictly positive full attempt amount.

### I-TS-DIVIDE-A10 · Advanced

**Task** A plan fee funds five equal service components. A group handles two components, another handles one. Keep decimal portions. Use sales.Plans. Return Id, MonthlyFee, followed by the two-component allocation, then the single-component allocation.

## Edge cases and logical traps

### I-TS-DIVIDE-E01 · Edge cases and logical traps

**Task** Share each signed credit evenly across three cost centers, including a one-cent credit. Do not reverse the sign or round to cents. Use finance.Refunds. Return Id, Amount, followed by the signed share.

### I-TS-DIVIDE-E02 · Edge cases and logical traps

**Task** A proposal divides the reorder threshold by the current balance. Do not run that unsafe calculation. State which possible denominator blocks a universal answer, then report both inputs and a safe comparison against a fixed capacity of ten. Use inventory.Inventory. Return Id, ReorderPoint, OnHand, followed by the reorder level in ten-unit packs, then the available quantity in ten-unit packs.

### I-TS-DIVIDE-E03 · Edge cases and logical traps

**Task** Unworked days are present. The proposed cost per minute would divide USD 100 by recorded minutes. Avoid evaluating that expression and report why it is unsafe. Instead, use a planned 480-minute denominator. Use hr.Attendance. Return Id, MinutesWorked, followed by the fractional share of planned minutes, then the number of whole planned shifts covered by the recorded minutes, then the planned cost per minute of the USD 100 budget.

### I-TS-DIVIDE-E04 · Edge cases and logical traps

**Task** A free plan is a valid offer. Report the monthly amount per billed day for a 31-day month and explain why inverting that ratio is not always valid. Use sales.Plans. Return Id, MonthlyFee, followed by the daily cost, then the cost per day of a February with 29 days if two subscribers share the plan equally.

### I-TS-DIVIDE-E05 · Edge cases and logical traps

**Task** Separate an undiscounted line from a line receiving a positive discount by showing actual per-unit discounts and a one-cent trial credit spread over the same units. Use sales.OrderItems. Return Id, Discount, Qty, followed by the original amount per unit, then the trial amount per unit.

### I-TS-DIVIDE-E06 · Edge cases and logical traps

**Task** A supplier packs three units together. Contrast complete bundles to the fractional equivalent, including one-unit lines. Use sales.CartItems. Return Id, Qty, followed by full bundles, then the fractional equivalent.

### I-TS-DIVIDE-E07 · Edge cases and logical traps

**Task** Translate a USD price to a thousandth-unit sample. Retain sub-cent amounts, including the smallest listed price. Use catalog.PriceHistory. Return Id, UnitPrice, followed by the unrounded sample value, then the number of sample equivalents purchasable for USD 1 at this strictly positive sample price, allowing fractions.

### I-TS-DIVIDE-E08 · Edge cases and logical traps

**Task** Convert a credit allowance to shares for seven equal users. Keep the largest recorded amount in an exact numeric domain and retain absent values. Use core.Customers. Return Id, CreditLimit, followed by the share for one user, then the limit as a fraction of a USD 10,000 reference line before any sharing.

### I-TS-DIVIDE-E09 · Edge cases and logical traps

**Task** For signed stock postings, distinguish a whole-unit conversion truncated toward zero from a fractional conversion using the same ten-unit packing standard. Use inventory.Movements. Return Id, QtyDelta, followed by the truncated carton quantity, then the fractional carton quantity.

### I-TS-DIVIDE-E10 · Edge cases and logical traps

**Task** The base currency is included. Express one local unit and one hundredth of a local unit in USD without truncating to integer values. Use finance.ExchangeRates. Return Id, UnitsPerUSD, followed by the USD equivalent of one local unit, then the USD equivalent of the smaller amount.
