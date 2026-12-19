# Mixed 2 · Packaging and routing

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Line pricing · Qty capacity

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. A retailer ships complete cartons before handling loose merchandise. Use the recorded quantity. The carton size is 12 units. Return Id, Qty, followed by the fractional number of groups, then the remaining amount in original units, then the original number of complete groups truncated toward zero.

**Expected output** · Id → Qty → fractional number of groups → remaining amount in original units → original number of complete groups truncated toward zero

### Q002 — Stock coverage · On Hand capacity

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `OnHand int`

**Problem** · Write a query. A storage coordinator counts bins independently at each stock position, including empty positions. Use the on-hand balance. The storage bin capacity is 8 units. Return Id, OnHand, followed by the fractional standard group count, then the remainder for a larger group of 16.

**Expected output** · Id → OnHand → fractional standard group count → remainder for a larger group of 16

### Q003 — Sourcing directory · Lead Days capacity

**Difficulty** · Basic

**Source** · `inventory.Suppliers` · `Id int` · `LeadDays int`

**Problem** · Write a query. Procurement measures lead intervals against the same planning calendar for every supplier. Use the supplier lead time. The planning week length is 7 days. Return Id, LeadDays, followed by the original fractional group count, then the residual if half the input were processed separately, then the original number of complete groups truncated toward zero.

**Expected output** · Id → LeadDays → original fractional group count → residual if half the input were processed separately → original number of complete groups truncated toward zero

### Q004 — Basket contents · Qty capacity

**Difficulty** · Basic

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. A gift desk processes each basket line independently, not the entire cart together. Use the basket quantity. The gift box capacity is 4 units. Return Id, Qty, followed by the portion outside complete groups, then the fractional half-share of the residual.

**Expected output** · Id → Qty → portion outside complete groups → fractional half-share of the residual

### Q005 — Reward postings · Points capacity

**Difficulty** · Basic

**Source** · `core.LoyaltyTransactions` · `Id int` · `Points int`

**Problem** · Write a query. A member’s points are considered at the posting level, not as a running balance. Use the earned reward. The reward threshold is 100 points. Return Id, Points, followed by the fractional count of larger groups of 300, then the standard residual.

**Expected output** · Id → Points → fractional count of larger groups of 300 → standard residual

### Q006 — Purchase Order Items · Qty capacity

**Difficulty** · Basic

**Source** · `inventory.PurchaseOrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. The inbound dock works with line quantities instead of combining entire purchases. Use the incoming quantity. The crate capacity is 6 units. Return Id, Qty, followed by the original residual, then the fractional count for a wider group of 12, then the residual at that wider size, then the original number of complete groups truncated toward zero.

**Expected output** · Id → Qty → original residual → fractional count for a wider group of 12 → residual at that wider size → original number of complete groups truncated toward zero

### Q007 — Stock coverage · Reorder Point capacity

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `ReorderPoint int`

**Problem** · Write a query. A planner checks whether the reorder quantity fits the chosen pallet configuration. Use the reorder threshold. The pallet load is 5 units. Return Id, ReorderPoint, followed by the fractional group count under a trial size of 6, then the nominal remainder, then the trial remainder.

**Expected output** · Id → ReorderPoint → fractional group count under a trial size of 6 → nominal remainder → trial remainder

### Q008 — Risk review · Score capacity

**Difficulty** · Basic

**Source** · `support.FraudAlerts` · `Id int` · `Score int`

**Problem** · Write a query. Risk calibration uses a numerical band scale. Do not interpret the score as a probability. Use the recorded risk score. The reporting band width is 10 points. Return Id, Score, followed by the fractional number of groups, then the amount left after first removing complete groups of 30 and then full normal groups, then the original number of complete groups truncated toward zero.

**Expected output** · Id → Score → fractional number of groups → Value 4 → original number of complete groups truncated toward zero

## Intermediate

### Q009 — Voucher terms · Percent Off capacity

**Difficulty** · Intermediate

**Source** · `marketing.Coupons` · `Id int` · `PercentOff int`

**Problem** · Write a query. A printing system groups promotions by percentage points, not by a fraction between zero and one. Use the discount magnitude. The reward tier width is 5 percentage points. Return Id, PercentOff, followed by the fractional number of groups, then the remaining amount in original units, then the original number of complete groups truncated toward zero.

**Expected output** · Id → PercentOff → fractional number of groups → remaining amount in original units → original number of complete groups truncated toward zero

### Q010 — Feedback · Rating capacity

**Difficulty** · Intermediate

**Source** · `catalog.Reviews` · `Id int` · `Rating int`

**Problem** · Write a query. A research team studies raw star points rather than a percentage of the maximum. Use the review score. The badge threshold is 3 points. Return Id, Rating, followed by the fractional standard group count, then the remainder for a larger group of 6.

**Expected output** · Id → Rating → fractional standard group count → remainder for a larger group of 6

### Q011 — Return Items · Qty capacity

**Difficulty** · Intermediate

**Source** · `sales.ReturnItems` · `Id int` · `Qty int`

**Problem** · Write a query. Inspection batching uses accepted item quantities rather than original purchase quantities. Use the returned quantity. The inspection batch size is 3 units. Return Id, Qty, followed by the original fractional group count, then the residual if half the input were processed separately, then the original number of complete groups truncated toward zero.

**Expected output** · Id → Qty → original fractional group count → residual if half the input were processed separately → original number of complete groups truncated toward zero

### Q012 — Line pricing · Unit Price capacity

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. A coupon trial measures single-unit prices rather than extended line amounts. Use the unit list price. The voucher denomination is 5 USD. Return Id, UnitPrice, followed by the portion outside complete groups, then the fractional half-share of the residual.

**Expected output** · Id → UnitPrice → portion outside complete groups → fractional half-share of the residual

### Q013 — Line pricing · Discount capacity

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Id int` · `Discount decimal(19,2)`

**Problem** · Write a query. A promotion audit considers total line discounts, including zero discounts. Use the line discount. The coupon face value is 10 USD. Return Id, Discount, followed by the fractional count of larger groups of 30, then the standard residual.

**Expected output** · Id → Discount → fractional count of larger groups of 30 → standard residual

### Q014 — Checkout audit · Total capacity

**Difficulty** · Intermediate

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. The installment model concerns the full checkout, even on unfulfilled attempts. Use the checkout amount. The installment value is 25 USD. Return Id, Total, followed by the original residual, then the fractional count for a wider group of 50, then the residual at that wider size.

**Expected output** · Id → Total → original residual → fractional count for a wider group of 50 → residual at that wider size

### Q015 — Refunds · Amount capacity

**Difficulty** · Intermediate

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. A credit desk works directly with negative accounting amounts and must retain sub-dollar residuals. Use the signed refund. The reconciliation step is 5 USD. Return Id, Amount, followed by the fractional group count under a trial size of 6, then the nominal remainder, then the trial remainder.

**Expected output** · Id → Amount → fractional group count under a trial size of 6 → nominal remainder → trial remainder

### Q016 — Issued bills · Amount capacity

**Difficulty** · Intermediate

**Source** · `finance.Invoices` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Collections considers each issued invoice independently of payment timing. Use the invoice face amount. The collection increment is 50 USD. Return Id, Amount, followed by the fractional number of groups, then the amount left after first removing complete groups of 150 and then full normal groups.

**Expected output** · Id → Amount → fractional number of groups → Value 4

## Advanced

### Q017 — Campaign calendar · Budget capacity

**Difficulty** · Advanced

**Source** · `marketing.Campaigns` · `Id int` · `Budget decimal(19,2)`

**Problem** · Write a query. An agency buys advertising blocks for individual campaign budgets. Use the campaign budget. The media block cost is 500 USD. Return Id, Budget, followed by the fractional number of groups, then the remaining amount in original units.

**Expected output** · Id → Budget → fractional number of groups → remaining amount in original units

### Q018 — Pay history · Annual USD capacity

**Difficulty** · Advanced

**Source** · `hr.SalaryHistory` · `Id int` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. Compensation bands are defined on annual rates. Retain historical versions. Use the annual pay rate. The compensation band width is 1000 USD. Return Id, AnnualUSD, followed by the fractional standard group count, then the remainder for a larger group of 2000.

**Expected output** · Id → AnnualUSD → fractional standard group count → remainder for a larger group of 2000

### Q019 — Catalog pricing · Unit Price capacity

**Difficulty** · Advanced

**Source** · `catalog.PriceHistory` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. The seasonal price archive includes one-cent offers. Keep fractional dollars. Use the listed price. The pricing band width is 20 USD. Return Id, UnitPrice, followed by the original fractional group count, then the residual if half the input were processed separately.

**Expected output** · Id → UnitPrice → original fractional group count → residual if half the input were processed separately

### Q020 — Return Items · Credit capacity

**Difficulty** · Advanced

**Source** · `sales.ReturnItems` · `Id int` · `Credit decimal(19,2)`

**Problem** · Write a query. The returns desk processes recorded credits rather than original gross line prices. Use the return credit. The voucher value is 10 USD. Return Id, Credit, followed by the portion outside complete groups, then the fractional half-share of the residual.

**Expected output** · Id → Credit → portion outside complete groups → fractional half-share of the residual

### Q021 — Supply offers · Unit Cost capacity

**Difficulty** · Advanced

**Source** · `inventory.SupplierProducts` · `Id int` · `UnitCost decimal(19,2)`

**Problem** · Write a query. Sourcing analysis is per approved quote, including competing suppliers for one product. Use the quoted cost. The order increment is 50 USD. Return Id, UnitCost, followed by the fractional count of larger groups of 150, then the standard residual.

**Expected output** · Id → UnitCost → fractional count of larger groups of 150 → standard residual

### Q022 — Redemptions · Saved capacity

**Difficulty** · Advanced

**Source** · `marketing.Redemptions` · `Id int` · `Saved decimal(19,2)`

**Problem** · Write a query. Only realized savings on recorded redemptions enter the promotional review. Use the recorded saving. The bonus threshold is 5 USD. Return Id, Saved, followed by the original residual, then the fractional count for a wider group of 10, then the residual at that wider size.

**Expected output** · Id → Saved → original residual → fractional count for a wider group of 10 → residual at that wider size

### Q023 — Customer profiles · Credit Limit capacity

**Difficulty** · Advanced

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. Credit review distinguishes unassigned limits from true zero and very large positive limits. Use the credit ceiling. The spending tranche is 100 USD. Return Id, CreditLimit, followed by the fractional group count under a trial size of 101, then the nominal remainder, then the trial remainder.

**Expected output** · Id → CreditLimit → fractional group count under a trial size of 101 → nominal remainder → trial remainder

### Q024 — Currency history · Units Per USD capacity

**Difficulty** · Advanced

**Source** · `finance.ExchangeRates` · `Id int` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. A rate band is denominated in local units per USD. Do not invert the currency quote. Use the quoted rate. The quote band width is 2 local units per USD. Return Id, UnitsPerUSD, followed by the fractional number of groups, then the amount left after first removing complete groups of 6 and then full normal groups.

**Expected output** · Id → UnitsPerUSD → fractional number of groups → Value 4

## Edge

### Q025 — Checkout audit · Customer ID capacity

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Orders` · `Id int` · `CustomerId int`

**Problem** · Write a query. Use the same buyer-based route for separate orders placed by one customer. Use the customer number. The routing pool size is 16 positions. Return Id, CustomerId, followed by the fractional number of groups, then the remaining amount in original units, then the original number of complete groups truncated toward zero.

**Expected output** · Id → CustomerId → fractional number of groups → remaining amount in original units → original number of complete groups truncated toward zero

### Q026 — Basket contents · Variant ID capacity

**Difficulty** · Edge cases and logical traps

**Source** · `sales.CartItems` · `Id int` · `VariantId int`

**Problem** · Write a query. Repeated SKUs on different carts must receive consistent assignments. Use the variant number. The shard count is 8 positions. Return Id, VariantId, followed by the fractional standard group count, then the remainder for a larger group of 16.

**Expected output** · Id → VariantId → fractional standard group count → remainder for a larger group of 16

### Q027 — Address register · Market ID capacity

**Difficulty** · Edge cases and logical traps

**Source** · `core.Addresses` · `Id int` · `MarketId int`

**Problem** · Write a query. Group destinations by delivery market rather than home market. Use the market number. The zone count is 3 positions. Return Id, MarketId, followed by the original fractional group count, then the residual if half the input were processed separately, then the original number of complete groups truncated toward zero.

**Expected output** · Id → MarketId → original fractional group count → residual if half the input were processed separately → original number of complete groups truncated toward zero

### Q028 — Reward postings · Account ID capacity

**Difficulty** · Edge cases and logical traps

**Source** · `core.LoyaltyTransactions` · `Id int` · `AccountId int`

**Problem** · Write a query. Reward postings for the same account share a routing input regardless of the posted points. Use the account number. The bucket count is 11 positions. Return Id, AccountId, followed by the portion outside complete groups, then the fractional half-share of the residual.

**Expected output** · Id → AccountId → portion outside complete groups → fractional half-share of the residual

### Q029 — Pay history · Employee ID capacity

**Difficulty** · Edge cases and logical traps

**Source** · `hr.SalaryHistory` · `Id int` · `EmployeeId int`

**Problem** · Write a query. Pay revisions for a worker share a payroll route even across effective dates. Use the employee number. The processing group count is 20 positions. Return Id, EmployeeId, followed by the fractional count of larger groups of 60, then the standard residual.

**Expected output** · Id → EmployeeId → fractional count of larger groups of 60 → standard residual

### Q030 — Tender attempts · Order ID capacity

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Payments` · `Id int` · `OrderId int`

**Problem** · Write a query. Multiple tenders for a checkout must start in the same processing pool. Use the order number. The worker count is 9 positions. Return Id, OrderId, followed by the original residual, then the fractional count for a wider group of 18, then the residual at that wider size, then the original number of complete groups truncated toward zero.

**Expected output** · Id → OrderId → original residual → fractional count for a wider group of 18 → residual at that wider size → original number of complete groups truncated toward zero

### Q031 — Service queue · Agent ID capacity

**Difficulty** · Edge cases and logical traps

**Source** · `support.Tickets` · `Id int` · `AgentId int NULL`

**Problem** · Write a query. Unassigned cases have no routing number. Preserve that absence in every dependent field. Use the agent number. The team count is 7 positions. Return Id, AgentId, followed by the fractional group count under a trial size of 8, then the nominal remainder, then the trial remainder.

**Expected output** · Id → AgentId → fractional group count under a trial size of 8 → nominal remainder → trial remainder

### Q032 — Import audit · Batch ID capacity

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `Id int` · `BatchId int`

**Problem** · Write a query. Keep every received occurrence, including duplicate raw records inheriting the same batch number. Use the import batch number. The partition count is 4 positions. Return Id, BatchId, followed by the fractional number of groups, then the amount left after first removing complete groups of 12 and then full normal groups, then the original number of complete groups truncated toward zero.

**Expected output** · Id → BatchId → fractional number of groups → Value 4 → original number of complete groups truncated toward zero
