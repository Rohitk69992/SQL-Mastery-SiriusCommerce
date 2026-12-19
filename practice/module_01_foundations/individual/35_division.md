# Division

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Shift records · Minutes Worked allocation

**Difficulty** · Basic

**Source** · `hr.Attendance` · `Id int` · `MinutesWorked int`

**Problem** · Write a query. Convert work minutes into fractional hours without dropping partial hours. Return Id, MinutesWorked, followed by hours worked.

**Expected output** · Id → MinutesWorked → hours worked

### Q002 — Stock coverage · On Hand allocation

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `OnHand int`

**Problem** · Write a query. Each case holds six units. Count only fully filled cases from the on-hand stock. Return Id, OnHand, followed by the whole case count.

**Expected output** · Id → OnHand → whole case count

**Illustrative example** · Synthetic data only. A balance of 19 units fills three cases of six.

### Q003 — Basket contents · Qty allocation

**Difficulty** · Basic

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. Split units evenly between two counters. Keep half-unit shares for this model. Return Id, Qty, followed by each counter’s fractional share.

**Expected output** · Id → Qty → each counter’s fractional share

### Q004 — Sourcing directory · Lead Days allocation

**Difficulty** · Basic

**Source** · `inventory.Suppliers` · `Id int` · `LeadDays int`

**Problem** · Write a query. Count completed seven-day intervals within each quoted lead time. Return Id, LeadDays, followed by the number of full weeks.

**Expected output** · Id → LeadDays → number of full weeks

### Q005 — Pay history · Annual USD allocation

**Difficulty** · Basic

**Source** · `hr.SalaryHistory` · `Id int` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. Convert annual pay to twelve equal monthly installments before currency rounding. Return Id, AnnualUSD, followed by the monthly equivalent.

**Expected output** · Id → AnnualUSD → monthly equivalent

### Q006 — Plans · Monthly Fee allocation

**Difficulty** · Basic

**Source** · `sales.Plans` · `Id int` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. Report the daily equivalent of a monthly fee under a fixed 30-day billing convention. Return Id, MonthlyFee, followed by the daily equivalent.

**Expected output** · Id → MonthlyFee → daily equivalent

### Q007 — Campaign calendar · Budget allocation

**Difficulty** · Basic

**Source** · `marketing.Campaigns` · `Id int` · `Budget decimal(19,2)`

**Problem** · Write a query. Distribute each promotion budget equally over four quarters. Return Id, Budget, followed by the allocation per quarter.

**Expected output** · Id → Budget → allocation per quarter

### Q008 — Line pricing · Qty allocation

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `Discount decimal(19,2)`

**Problem** · Write a query. Spread the entire line discount over its positive quantity. Return Id, Discount, Qty, followed by the discount per unit.

**Expected output** · Id → Discount → Qty → discount per unit

### Q009 — Checkout audit · Total allocation

**Difficulty** · Basic

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. Model three equal installments on each checkout without rounding to cents. Return Id, Total, followed by the installment value.

**Expected output** · Id → Total → installment value

### Q010 — Feedback · Rating allocation

**Difficulty** · Basic

**Source** · `catalog.Reviews` · `Id int` · `Rating int`

**Problem** · Write a query. Normalize the recorded rating relative to the maximum five points. Preserve the fractional score. Return Id, Rating, followed by the share of the maximum.

**Expected output** · Id → Rating → share of the maximum

## Intermediate

### Q011 — Stock coverage · On Hand allocation

**Difficulty** · Intermediate

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. Express the current balance as a fractional multiple of the positive reorder level. Keep zero positions. Return Id, OnHand, ReorderPoint, followed by the fractional coverage multiple.

**Expected output** · Id → OnHand → ReorderPoint → fractional coverage multiple

### Q012 — Purchase Order Items · Qty allocation

**Difficulty** · Intermediate

**Source** · `inventory.PurchaseOrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. Show how many complete crates of eight can be filled and the equivalent fractional crate demand. Return Id, Qty, followed by the whole crates, then the crate equivalent.

**Expected output** · Id → Qty → whole crates → crate equivalent

### Q013 — Currency history · Units Per USD allocation

**Difficulty** · Intermediate

**Source** · `finance.ExchangeRates` · `Id int` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. Determine the USD equivalent of 100 local units from a positive local-units-per-dollar rate. Return Id, UnitsPerUSD, followed by the converted value.

**Expected output** · Id → UnitsPerUSD → converted value

### Q014 — Voucher terms · Percent Off allocation

**Difficulty** · Intermediate

**Source** · `marketing.Coupons` · `Id int` · `PercentOff int`

**Problem** · Write a query. Convert a discount stored in percentage points into a fractional discount rate. Return Id, PercentOff, followed by the rate.

**Expected output** · Id → PercentOff → rate

### Q015 — Reward postings · Points allocation

**Difficulty** · Intermediate

**Source** · `core.LoyaltyTransactions` · `Id int` · `Points int`

**Problem** · Write a query. Convert awards to fully claimable voucher counts at 100 points each. No partial vouchers are issued. Return Id, Points, followed by the number of full vouchers.

**Expected output** · Id → Points → number of full vouchers

### Q016 — Catalog pricing · Unit Price allocation

**Difficulty** · Intermediate

**Source** · `catalog.PriceHistory` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. A list price includes a ten percent markup over cost. Recover the implied cost before the markup. Return Id, UnitPrice, followed by the base cost.

**Expected output** · Id → UnitPrice → base cost

### Q017 — Return Items · Qty allocation

**Difficulty** · Intermediate

**Source** · `sales.ReturnItems` · `Id int` · `Qty int` · `Credit decimal(19,2)`

**Problem** · Write a query. Use only accepted units as the positive denominator for a merchandise credit. Return Id, Credit, Qty, followed by the average credit per returned unit.

**Expected output** · Id → Credit → Qty → average credit per returned unit

### Q018 — Tender attempts · Amount allocation

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A tender is shared among four recipients, then each recipient splits that share equally between two funds. Return Id, Amount, followed by a recipient share, then one fund’s share for a recipient.

**Expected output** · Id → Amount → a recipient share → one fund’s share for a recipient

### Q019 — Issued bills · Amount allocation

**Difficulty** · Intermediate

**Source** · `finance.Invoices` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Use a fixed 90-day service quarter. Compare the equal share per day with the equal share per 30-day month. Return Id, Amount, followed by the daily share, then the monthly share.

**Expected output** · Id → Amount → daily share → monthly share

### Q020 — Risk review · Score allocation

**Difficulty** · Intermediate

**Source** · `support.FraudAlerts` · `Id int` · `Score int`

**Problem** · Write a query. Convert points on a hundred-point risk scale into a ratio. Preserve nonintegral scores without representing them as probabilities. Return Id, Score, followed by the normalized score.

**Expected output** · Id → Score → normalized score

## Advanced

### Q021 — Line pricing · Qty allocation

**Difficulty** · Advanced

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)` · `Discount decimal(19,2)`

**Problem** · Write a query. Separate the line discount into equal per-unit amounts and express one such amount as a fraction of the strictly positive unit price. Return Id, Discount, Qty, UnitPrice, followed by the unit discount, then the fraction of the unit price.

**Expected output** · Id → Discount → Qty → UnitPrice → unit discount → fraction of the unit price

### Q022 — Stock coverage · On Hand allocation

**Difficulty** · Advanced

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. Compare the fractional current and target loads of eight-unit containers. Use a fixed positive capacity even for empty bins. Return Id, OnHand, ReorderPoint, followed by current load in containers, then target load in containers.

**Expected output** · Id → OnHand → ReorderPoint → current load in containers → target load in containers

### Q023 — Sourcing directory · Lead Days allocation

**Difficulty** · Advanced

**Source** · `inventory.Suppliers` · `Id int` · `LeadDays int`

**Problem** · Write a query. Lead times are recorded in days. Compare fractional weeks with the fractional number of two-week planning intervals. Return Id, LeadDays, followed by the weeks, then the planning intervals.

**Expected output** · Id → LeadDays → weeks → planning intervals

### Q024 — Shift records · Minutes Worked allocation

**Difficulty** · Advanced

**Source** · `hr.Attendance` · `Id int` · `MinutesWorked int`

**Problem** · Write a query. Model an eight-hour shift. Compare the whole hours worked and the share of a full shift without flooring the share. Return Id, MinutesWorked, followed by the complete hours, then the fractional shift.

**Expected output** · Id → MinutesWorked → complete hours → fractional shift

### Q025 — Campaign calendar · Budget allocation

**Difficulty** · Advanced

**Source** · `marketing.Campaigns` · `Id int` · `Budget decimal(19,2)`

**Problem** · Write a query. A promotion distributes its budget evenly across three regions, each split over four quarterly periods. Preserve fractional amounts. Return Id, Budget, followed by the regional budget, then a single region’s quarterly share.

**Expected output** · Id → Budget → regional budget → a single region’s quarterly share

### Q026 — Supply offers · Unit Cost allocation

**Difficulty** · Advanced

**Source** · `inventory.SupplierProducts` · `Id int` · `UnitCost decimal(19,2)`

**Problem** · Write a query. Compare the cost of one quarter of a quoted unit with a tester size equal to half of that sample. Return Id, UnitCost, followed by the sample cost, then the tester cost.

**Expected output** · Id → UnitCost → sample cost → tester cost

### Q027 — Customer profiles · Credit Limit allocation

**Difficulty** · Advanced

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. A credit review uses four equal spending envelopes. A missing limit must not be interpreted as a known zero. Return Id, CreditLimit, followed by each envelope’s allowance.

**Expected output** · Id → CreditLimit → each envelope’s allowance

### Q028 — Warehouse postings · Qty Delta allocation

**Difficulty** · Advanced

**Source** · `inventory.Movements` · `Id int` · `QtyDelta int`

**Problem** · Write a query. The ledger changes are signed. Express each in fractional twelve-unit cartons, preserving the sign. Return Id, QtyDelta, followed by the signed carton equivalent.

**Expected output** · Id → QtyDelta → signed carton equivalent

### Q029 — Tender attempts · Amount allocation

**Difficulty** · Advanced

**Source** · `finance.Payments` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Compare an even distribution of the whole tender among three agents with a plan where the same tender is first shared between two teams and each team has three agents. Return Id, Amount, followed by one agent’s share in the first plan, then one agent’s share in the second plan, then the ratio of a fixed USD 1 commission to the strictly positive full attempt amount.

**Expected output** · Id → Amount → one agent’s share in the first plan → one agent’s share in the second plan → Value 5

### Q030 — Plans · Monthly Fee allocation

**Difficulty** · Advanced

**Source** · `sales.Plans` · `Id int` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. A plan fee funds five equal service components. A group handles two components, another handles one. Keep decimal portions. Return Id, MonthlyFee, followed by the two-component allocation, then the single-component allocation.

**Expected output** · Id → MonthlyFee → two-component allocation → single-component allocation

## Edge

### Q031 — Refunds · Amount allocation

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Share each signed credit evenly across three cost centers, including a one-cent credit. Do not reverse the sign or round to cents. Return Id, Amount, followed by the signed share.

**Expected output** · Id → Amount → signed share

### Q032 — Stock coverage · On Hand allocation

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. Compare threshold and available stock in fractional packs of ten, even when on-hand stock is zero. Return Id, ReorderPoint, OnHand, followed by the reorder level in ten-unit packs, then the available quantity in ten-unit packs.

**Expected output** · Id → ReorderPoint → OnHand → reorder level in ten-unit packs → available quantity in ten-unit packs

### Q033 — Shift records · Minutes Worked allocation

**Difficulty** · Edge cases and logical traps

**Source** · `hr.Attendance` · `Id int` · `MinutesWorked int`

**Problem** · Write a query. An eight-hour shift has a USD 100 budget. Keep unworked days and use a fixed 480-minute plan for every comparison. Return Id, MinutesWorked, followed by the fractional share of planned minutes, then the number of whole planned shifts covered by the recorded minutes, then the planned cost per minute of the USD 100 budget.

**Expected output** · Id → MinutesWorked → fractional share of planned minutes → number of whole planned shifts covered by the recorded minutes → planned cost per minute of the USD 100 budget

### Q034 — Plans · Monthly Fee allocation

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Plans` · `Id int` · `MonthlyFee decimal(19,2)`

**Problem** · Write a query. Compare daily costs under individual and shared plans, including free offers. Use 31 days for an individual and 29 days for two equal subscribers. Return Id, MonthlyFee, followed by the daily cost, then the cost per day of a February with 29 days if two subscribers share the plan equally.

**Expected output** · Id → MonthlyFee → daily cost → Value 4

### Q035 — Line pricing · Qty allocation

**Difficulty** · Edge cases and logical traps

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `Discount decimal(19,2)`

**Problem** · Write a query. Separate an undiscounted line from a line receiving a positive discount by showing actual per-unit discounts and a one-cent trial credit spread over the same units. Return Id, Discount, Qty, followed by the original amount per unit, then the trial amount per unit.

**Expected output** · Id → Discount → Qty → original amount per unit → trial amount per unit

### Q036 — Basket contents · Qty allocation

**Difficulty** · Edge cases and logical traps

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. A supplier packs three units together. Contrast complete bundles to the fractional equivalent, including one-unit lines. Return Id, Qty, followed by full bundles, then the fractional equivalent.

**Expected output** · Id → Qty → full bundles → fractional equivalent

### Q037 — Catalog pricing · Unit Price allocation

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.PriceHistory` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Translate a USD price to a thousandth-unit sample. Retain sub-cent amounts, including the smallest listed price. Return Id, UnitPrice, followed by the unrounded sample value, then the number of sample equivalents purchasable for USD 1 at this strictly positive sample price, allowing fractions.

**Expected output** · Id → UnitPrice → unrounded sample value → Value 4

### Q038 — Customer profiles · Credit Limit allocation

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. Convert a credit allowance to shares for seven equal users. Keep the largest recorded amount in an exact numeric domain and retain absent values. Return Id, CreditLimit, followed by the share for one user, then the limit as a fraction of a USD 10,000 reference line before any sharing.

**Expected output** · Id → CreditLimit → share for one user → Value 4

### Q039 — Warehouse postings · Qty Delta allocation

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Movements` · `Id int` · `QtyDelta int`

**Problem** · Write a query. For signed stock postings, distinguish a whole-unit conversion truncated toward zero from a fractional conversion using the same ten-unit packing standard. Return Id, QtyDelta, followed by the truncated carton quantity, then the fractional carton quantity.

**Expected output** · Id → QtyDelta → truncated carton quantity → fractional carton quantity

### Q040 — Currency history · Units Per USD allocation

**Difficulty** · Edge cases and logical traps

**Source** · `finance.ExchangeRates` · `Id int` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. The base currency is included. Express one local unit and one hundredth of a local unit in USD without truncating to integer values. Return Id, UnitsPerUSD, followed by the USD equivalent of one local unit, then the USD equivalent of the smaller amount.

**Expected output** · Id → UnitsPerUSD → USD equivalent of one local unit → USD equivalent of the smaller amount
