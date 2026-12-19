# Mixed 4 · Pricing policies

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Stock coverage · On Hand policy comparison

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. A safety plan doubles the current balance and adds one threshold quantity. A backup plan doubles the combined quantity. Return Id, OnHand, ReorderPoint, followed by the safety quantity, then the backup quantity.

**Expected output** · Id → OnHand → ReorderPoint → safety quantity → backup quantity

### Q002 — Sourcing directory · Lead Days policy comparison

**Difficulty** · Basic

**Source** · `inventory.Suppliers` · `Id int` · `LeadDays int`

**Problem** · Write a query. A route has three equal lead-time legs. Two customs days may apply per leg or only once. Return Id, LeadDays, followed by the per-leg timeline, then the single-clearance timeline. Prioritize LeadDays descending, then Id ascending. Deliver positions 6 through 12, inclusive, stopping at the end of the register.

**Expected output** · Id → LeadDays → per-leg timeline → single-clearance timeline

### Q003 — Basket contents · Qty policy comparison

**Difficulty** · Basic

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. A display has four pieces per unit. Compare one spare piece with one spare whole unit per line. Return Id, Qty, followed by the loose-spare count, then the whole-spare count. Append the equal and opposite adjustment to the last calculated value.

**Expected output** · Id → Qty → Value 3 → Value 4 → Value 5

### Q004 — Purchase Order Items · Qty policy comparison

**Difficulty** · Basic

**Source** · `inventory.PurchaseOrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. Six units fit in each of the requested number of test boxes. Compare two extras per box with two extras per order line. Return Id, Qty, followed by the per-box piece count, then the per-line piece count. Append the equal and opposite adjustment to the last calculated value.

**Expected output** · Id → Qty → Value 3 → Value 4 → Value 5

### Q005 — Stock coverage · On Hand policy comparison

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. Model the total of three sites sharing the same stock and one reserve, versus three sites each holding that reserve. Return Id, OnHand, ReorderPoint, followed by the shared-reserve total, then the separate-reserve total, then the stock requirement if a fourth site gets the same stock but no reserve and the first three each hold a reserve. Append the equal and opposite adjustment to the last calculated value. Prioritize OnHand ascending, then Id ascending. Deliver page 3 of size 4, counting pages from one.

**Expected output** · Id → OnHand → ReorderPoint → Value 4 → Value 5 → Value 6 → Value 7

### Q006 — Risk review · Score policy comparison

**Difficulty** · Basic

**Source** · `support.FraudAlerts` · `Id int` · `Score int`

**Problem** · Write a query. A simulated index scales risk by three and adds five before or after scaling. The index is uncapped. Return Id, Score, followed by the early adjustment, then the late adjustment.

**Expected output** · Id → Score → early adjustment → late adjustment

## Intermediate

### Q007 — Feedback · Rating policy comparison

**Difficulty** · Intermediate

**Source** · `catalog.Reviews` · `Id int` · `Rating int`

**Problem** · Write a query. A research index awards ten points per star, plus three for participation. Compare an alternate scheme adding three to each star's weight. Return Id, Rating, followed by the participation score, then the reweighted score.

**Expected output** · Id → Rating → participation score → reweighted score

### Q008 — Return Items · Qty policy comparison

**Difficulty** · Intermediate

**Source** · `sales.ReturnItems` · `Id int` · `Qty int`

**Problem** · Write a query. Allow eight minutes per returned unit with a five-minute intake and a three-minute final check. A repeat check doubles only inspection time. Return Id, Qty, followed by the normal minutes, then the extended minutes. Prioritize Qty descending, then Id ascending. Deliver positions 8 through 19, inclusive, stopping at the end of the register.

**Expected output** · Id → Qty → normal minutes → extended minutes

### Q009 — Line pricing · Qty policy comparison

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Each unit incurs a 2% fee and the line incurs a single 25-cent charge. A competing quote places the same fixed charge on every unit. Return Id, Qty, UnitPrice, followed by the first fee, then the competing fee. Append the equal and opposite adjustment to the last calculated value.

**Expected output** · Id → Qty → UnitPrice → Value 4 → Value 5 → Value 6

### Q010 — Checkout audit · Total policy comparison

**Difficulty** · Intermediate

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. A simulated levy of 7% applies to the checkout. A USD 4 shipping fee may be taxable or exempt. Return Id, Total, followed by the taxable scenario, then the exempt scenario. Append the equal and opposite adjustment to the last calculated value.

**Expected output** · Id → Total → Value 3 → Value 4 → Value 5

### Q011 — Refunds · Amount policy comparison

**Difficulty** · Intermediate

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A signed credit receives one positive penny adjustment. A replay test doubles either the adjusted posting or only the original posting. Return Id, Amount, followed by the full replay, then the principal replay. Append the equal and opposite adjustment to the last calculated value. Prioritize Amount ascending, then Id ascending. After 4 records, supply up to 5 more.

**Expected output** · Id → Amount → Value 3 → Value 4 → Value 5

### Q012 — Issued bills · Amount policy comparison

**Difficulty** · Intermediate

**Source** · `finance.Invoices` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A USD 10 supplement is subject to a 5% tax. The existing invoice may already include its own taxes. Return Id, Amount, followed by the total if only the supplement is taxable, then the total if both are taxable.

**Expected output** · Id → Amount → total if only the supplement is taxable → total if both are taxable

## Advanced

### Q013 — Pay history · Annual USD policy comparison

**Difficulty** · Advanced

**Source** · `hr.SalaryHistory` · `Id int` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. A 3% salary revision and a USD 500 annual stipend can occur in either order. Return Id, AnnualUSD, followed by the stipend paid after revision, then the stipend included in revision.

**Expected output** · Id → AnnualUSD → stipend paid after revision → stipend included in revision

### Q014 — Catalog pricing · Unit Price policy comparison

**Difficulty** · Advanced

**Source** · `catalog.PriceHistory` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. A reseller orders five units with USD 1.50 freight per unit. A one-time USD 2 insurance charge may also attract the 10% markup. Return Id, UnitPrice, followed by the exempt insurance quote, then the marked-up quote. Prioritize UnitPrice descending, then Id ascending. Deliver page 2 of size 6, counting pages from one.

**Expected output** · Id → UnitPrice → exempt insurance quote → marked-up quote

### Q015 — Return Items · Credit policy comparison

**Difficulty** · Advanced

**Source** · `sales.ReturnItems` · `Id int` · `Credit decimal(19,2)`

**Problem** · Write a query. A credit can receive a 10% bonus on merchandise only or also on a USD 3 courtesy amount. Return Id, Credit, followed by the merchandise-only outcome, then the all-in outcome. Append the equal and opposite adjustment to the last calculated value.

**Expected output** · Id → Credit → Value 3 → Value 4 → Value 5

### Q016 — Redemptions · Saved policy comparison

**Difficulty** · Advanced

**Source** · `marketing.Redemptions` · `Id int` · `Saved decimal(19,2)`

**Problem** · Write a query. A sponsor contributes half the recorded saving plus USD 2. A second sponsor matches half of the saving increased by USD 2. Return Id, Saved, followed by the first contribution, then the second contribution. Append the equal and opposite adjustment to the last calculated value.

**Expected output** · Id → Saved → Value 3 → Value 4 → Value 5

### Q017 — Customer profiles · Credit Limit policy comparison

**Difficulty** · Advanced

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. Model a five-percent increase and a USD 15 extension in both orders. Do not fill absent limits. Return Id, CreditLimit, followed by the extension applied last, then the extension applied first. Append the equal and opposite adjustment to the last calculated value. Prioritize CreditLimit ascending, then Id ascending. After 0 records, supply up to 7 more.

**Expected output** · Id → CreditLimit → Value 3 → Value 4 → Value 5

### Q018 — Currency history · Units Per USD policy comparison

**Difficulty** · Advanced

**Source** · `finance.ExchangeRates` · `Id int` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. Translate USD 20 with a spread of 0.005 local units per dollar, then compare a flat 0.005 local-unit fee. Return Id, UnitsPerUSD, followed by the spread-based quote, then the flat-fee quote.

**Expected output** · Id → UnitsPerUSD → spread-based quote → flat-fee quote

## Edge

### Q019 — Basket contents · Variant ID policy comparison

**Difficulty** · Edge cases and logical traps

**Source** · `sales.CartItems` · `Id int` · `VariantId int` · `Qty int`

**Problem** · Write a query. Each line generates a packing ticket in a 100-position SKU block. Use quantity as the offset and include a separate overflow marker one block later. Return Id, VariantId, Qty, followed by the ticket, then the overflow marker.

**Expected output** · Id → VariantId → Qty → ticket → overflow marker

### Q020 — Address register · Market ID policy comparison

**Difficulty** · Edge cases and logical traps

**Source** · `core.Addresses` · `Id int` · `MarketId int`

**Problem** · Write a query. Map each market to a block of five delivery slots, numbered from five times the market number. Show the second slot and the next market's block start. Return Id, MarketId, followed by the second slot, then the next start. Prioritize MarketId descending, then Id ascending. Deliver positions 7 through 10, inclusive, stopping at the end of the register.

**Expected output** · Id → MarketId → second slot → next start

### Q021 — Reward postings · Account ID policy comparison

**Difficulty** · Edge cases and logical traps

**Source** · `core.LoyaltyTransactions` · `Id int` · `AccountId int`

**Problem** · Write a query. Reserve one hundred references per account. Identify the fifth and final positions of a block starting at one hundred times the account number. Return Id, AccountId, followed by the fifth reference, then the final reference. Append the equal and opposite adjustment to the last calculated value.

**Expected output** · Id → AccountId → Value 3 → Value 4 → Value 5

### Q022 — Tender attempts · Order ID policy comparison

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Payments` · `Id int` · `OrderId int` · `MethodId int`

**Problem** · Write a query. Each order number defines a ten-position test block. Payment method is its within-block offset. The retry block starts a million positions later. Return Id, OrderId, MethodId, followed by the original reference, then the retry reference. Append the equal and opposite adjustment to the last calculated value.

**Expected output** · Id → OrderId → MethodId → Value 4 → Value 5 → Value 6

### Q023 — Service queue · Agent ID policy comparison

**Difficulty** · Edge cases and logical traps

**Source** · `support.Tickets` · `Id int` · `AgentId int NULL`

**Problem** · Write a query. Each assigned agent has a block of 20 queue codes. Include the base code and the code seven positions later. Unassigned cases keep missing codes. Return Id, AgentId, followed by the base code, then the alternate code. Append the equal and opposite adjustment to the last calculated value. Prioritize AgentId ascending, then Id ascending. Deliver page 2 of size 12, counting pages from one.

**Expected output** · Id → AgentId → Value 3 → Value 4 → Value 5

### Q024 — Import audit · Batch ID policy comparison

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `Id int` · `BatchId int`

**Problem** · Write a query. A test reference gives each import batch 100 positions. The source record Id is the offset. Include an alternate with a leading reserve block. Return Id, BatchId, followed by the current reference, then the reserve-adjusted reference.

**Expected output** · Id → BatchId → current reference → reserve-adjusted reference
