# Mixed 4 · Capacity planning

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Line pricing · Qty settlement

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. The recorded discount applies to a line, and unit price is frozen at checkout. Use the recorded quantity. The carton size is 2 units. Separate complete groups from loose units. Return Id, Qty, followed by the signed amount covered by full groups, then the corresponding signed number of full groups.

**Expected output** · Id → Qty → signed amount covered by full groups → corresponding signed number of full groups

### Q002 — Stock coverage · On Hand settlement

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `OnHand int`

**Problem** · Write a query. A stock position refers to a variant at a site. Use the on-hand balance. The storage bin capacity is 8 units. Audit the effect of losing one source unit before allocating groups. Return Id, OnHand, followed by the revised fractional group count, then the revised residual.

**Expected output** · Id → OnHand → revised fractional group count → revised residual

### Q003 — Sourcing directory · Lead Days settlement

**Difficulty** · Basic

**Source** · `inventory.Suppliers` · `Id int` · `LeadDays int`

**Problem** · Write a query. The population is the supplier directory, independent of its product offers. Use the supplier lead time. The planning week length is 7 days. One full group is withdrawn irrespective of current balance. Allow a deficit. Return Id, LeadDays, followed by the remaining fractional capacity, then the remaining signed residual.

**Expected output** · Id → LeadDays → remaining fractional capacity → remaining signed residual

### Q004 — Basket contents · Qty settlement

**Difficulty** · Basic

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. Each line belongs to one basket and one variant. Use the basket quantity. The gift box capacity is 4 units. An invoice for capacity prices each full signed block at USD 3. Return Id, Qty, followed by the signed count of fully covered blocks, then the simulation charge in dollars.

**Expected output** · Id → Qty → signed count of fully covered blocks → simulation charge in dollars

### Q005 — Reward postings · Points settlement

**Difficulty** · Basic

**Source** · `core.LoyaltyTransactions` · `Id int` · `Points int`

**Problem** · Write a query. Posted points measure activity before subsequent returns. Use the earned reward. The reward threshold is 100 points. A report needs both consumed value and the signed distance above the first two full groups. Return Id, Points, followed by the value covered by complete groups, then the signed excess above two groups, then fractional groups represented by the input.

**Expected output** · Id → Points → value covered by complete groups → signed excess above two groups → fractional groups represented by the input

### Q006 — Purchase Order Items · Qty settlement

**Difficulty** · Basic

**Source** · `inventory.PurchaseOrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. Use the incoming quantity. The crate capacity is 6 units. Compare the exact fractional capacity with its fully occupied component. Return Id, Qty, followed by the exact quotient at engine precision, then the signed whole-group count, then the difference measured in original units.

**Expected output** · Id → Qty → exact quotient at engine precision → signed whole-group count → difference measured in original units

### Q007 — Stock coverage · Reorder Point settlement

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `ReorderPoint int`

**Problem** · Write a query. A stock position refers to a variant at a site. Use the reorder threshold. The pallet load is 5 units. A reviewer removes the leftover portion and redistributes the covered amount equally over four periods. Return Id, ReorderPoint, followed by the covered value, then the fractional allocation to one period.

**Expected output** · Id → ReorderPoint → covered value → fractional allocation to one period

### Q008 — Risk review · Score settlement

**Difficulty** · Basic

**Source** · `support.FraudAlerts` · `Id int` · `Score int`

**Problem** · Write a query. An alert is evidence of a flag only. Use the recorded risk score. The reporting band width is 10 points. A second inspection uses an allocation size three times the normal size. Return Id, Score, followed by the new signed remainder, then the signed number of complete larger groups.

**Expected output** · Id → Score → new signed remainder → signed number of complete larger groups

## Intermediate

### Q009 — Voucher terms · Percent Off settlement

**Difficulty** · Intermediate

**Source** · `marketing.Coupons` · `Id int` · `PercentOff int`

**Problem** · Write a query. An offered discount need never be redeemed. Use the discount magnitude. The reward tier width is 5 percentage points. Separate complete groups from loose units. Return Id, PercentOff, followed by the signed amount covered by full groups, then the corresponding signed number of full groups.

**Expected output** · Id → PercentOff → signed amount covered by full groups → corresponding signed number of full groups

### Q010 — Feedback · Rating settlement

**Difficulty** · Intermediate

**Source** · `catalog.Reviews` · `Id int` · `Rating int`

**Problem** · Write a query. A score remains a review even without a comment. Use the review score. The badge threshold is 3 points. Audit the effect of losing one source unit before allocating groups. Return Id, Rating, followed by the revised fractional group count, then the revised residual.

**Expected output** · Id → Rating → revised fractional group count → revised residual

### Q011 — Return Items · Qty settlement

**Difficulty** · Intermediate

**Source** · `sales.ReturnItems` · `Id int` · `Qty int`

**Problem** · Write a query. Use the returned quantity. The inspection batch size is 3 units. One full group is withdrawn irrespective of current balance. Allow a deficit. Return Id, Qty, followed by the remaining fractional capacity, then the remaining signed residual.

**Expected output** · Id → Qty → remaining fractional capacity → remaining signed residual

### Q012 — Line pricing · Unit Price settlement

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. The recorded discount applies to a line, and unit price is frozen at checkout. Use the unit list price. The voucher denomination is 5 USD. An invoice for capacity prices each full signed block at USD 3. Return Id, UnitPrice, followed by the signed count of fully covered blocks, then the simulation charge in dollars.

**Expected output** · Id → UnitPrice → signed count of fully covered blocks → simulation charge in dollars

### Q013 — Line pricing · Discount settlement

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Id int` · `Discount decimal(19,2)`

**Problem** · Write a query. The recorded discount applies to a line, and unit price is frozen at checkout. Use the line discount. The coupon face value is 10 USD. A report needs both consumed value and the signed distance above the first two full groups. Return Id, Discount, followed by the value covered by complete groups, then the signed excess above two groups, then fractional groups represented by the input.

**Expected output** · Id → Discount → value covered by complete groups → signed excess above two groups → fractional groups represented by the input

### Q014 — Checkout audit · Total settlement

**Difficulty** · Intermediate

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. A checkout is recorded even if it never becomes a captured payment. Use the checkout amount. The installment value is 25 USD. Compare the exact fractional capacity with its fully occupied component. Return Id, Total, followed by the exact quotient at engine precision, then the signed whole-group count, then the difference measured in original units.

**Expected output** · Id → Total → exact quotient at engine precision → signed whole-group count → difference measured in original units

### Q015 — Refunds · Amount settlement

**Difficulty** · Intermediate

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Use the signed refund. The reconciliation step is 5 USD. A reviewer removes the leftover portion and redistributes the covered amount equally over four periods. Return Id, Amount, followed by the covered value, then the fractional allocation to one period.

**Expected output** · Id → Amount → covered value → fractional allocation to one period

### Q016 — Issued bills · Amount settlement

**Difficulty** · Intermediate

**Source** · `finance.Invoices` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Invoice value belongs to the bill irrespective of the number of payments. Use the invoice face amount. The collection increment is 50 USD. A second inspection uses an allocation size three times the normal size. Return Id, Amount, followed by the new signed remainder, then the signed number of complete larger groups.

**Expected output** · Id → Amount → new signed remainder → signed number of complete larger groups

## Advanced

### Q017 — Campaign calendar · Budget settlement

**Difficulty** · Advanced

**Source** · `marketing.Campaigns` · `Id int` · `Budget decimal(19,2)`

**Problem** · Write a query. A campaign may exist without an interaction. Use the campaign budget. The media block cost is 500 USD. Separate complete groups from loose units. Return Id, Budget, followed by the signed amount covered by full groups, then the corresponding signed number of full groups.

**Expected output** · Id → Budget → signed amount covered by full groups → corresponding signed number of full groups

### Q018 — Pay history · Annual USD settlement

**Difficulty** · Advanced

**Source** · `hr.SalaryHistory` · `Id int` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. Keep historical rates in scope after a revision. Use the annual pay rate. The compensation band width is 1000 USD. Audit the effect of losing one source unit before allocating groups. Return Id, AnnualUSD, followed by the revised fractional group count, then the revised residual.

**Expected output** · Id → AnnualUSD → revised fractional group count → revised residual

### Q019 — Catalog pricing · Unit Price settlement

**Difficulty** · Advanced

**Source** · `catalog.PriceHistory` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Retain superseded quotes. Use the listed price. The pricing band width is 20 USD. One full group is withdrawn irrespective of current balance. Allow a deficit. Return Id, UnitPrice, followed by the remaining fractional capacity, then the remaining signed residual.

**Expected output** · Id → UnitPrice → remaining fractional capacity → remaining signed residual

### Q020 — Return Items · Credit settlement

**Difficulty** · Advanced

**Source** · `sales.ReturnItems` · `Id int` · `Credit decimal(19,2)`

**Problem** · Write a query. Use the return credit. The voucher value is 10 USD. An invoice for capacity prices each full signed block at USD 3. Return Id, Credit, followed by the signed count of fully covered blocks, then the simulation charge in dollars.

**Expected output** · Id → Credit → signed count of fully covered blocks → simulation charge in dollars

### Q021 — Supply offers · Unit Cost settlement

**Difficulty** · Advanced

**Source** · `inventory.SupplierProducts` · `Id int` · `UnitCost decimal(19,2)`

**Problem** · Write a query. A product can have competing quotes. Use the quoted cost. The order increment is 50 USD. A report needs both consumed value and the signed distance above the first two full groups. Return Id, UnitCost, followed by the value covered by complete groups, then the signed excess above two groups, then fractional groups represented by the input.

**Expected output** · Id → UnitCost → value covered by complete groups → signed excess above two groups → fractional groups represented by the input

### Q022 — Redemptions · Saved settlement

**Difficulty** · Advanced

**Source** · `marketing.Redemptions` · `Id int` · `Saved decimal(19,2)`

**Problem** · Write a query. Use the recorded saving. The bonus threshold is 5 USD. Compare the exact fractional capacity with its fully occupied component. Return Id, Saved, followed by the exact quotient at engine precision, then the signed whole-group count, then the difference measured in original units.

**Expected output** · Id → Saved → exact quotient at engine precision → signed whole-group count → difference measured in original units

### Q023 — Customer profiles · Credit Limit settlement

**Difficulty** · Advanced

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. Separate the profile grain from the buyer’s order history. Use the credit ceiling. The spending tranche is 100 USD. A reviewer removes the leftover portion and redistributes the covered amount equally over four periods. Return Id, CreditLimit, followed by the covered value, then the fractional allocation to one period.

**Expected output** · Id → CreditLimit → covered value → fractional allocation to one period

### Q024 — Currency history · Units Per USD settlement

**Difficulty** · Advanced

**Source** · `finance.ExchangeRates` · `Id int` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. Rates express local units per USD. Use the quoted rate. The quote band width is 2 local units per USD. A second inspection uses an allocation size three times the normal size. Return Id, UnitsPerUSD, followed by the new signed remainder, then the signed number of complete larger groups.

**Expected output** · Id → UnitsPerUSD → new signed remainder → signed number of complete larger groups

## Edge

### Q025 — Checkout audit · Customer ID settlement

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Orders` · `Id int` · `CustomerId int`

**Problem** · Write a query. A checkout is recorded even if it never becomes a captured payment. Use the customer number as a zero-based position. The routing pool size is 16. Separate complete groups from loose units. Return Id, CustomerId, followed by the signed amount covered by full groups, then the corresponding signed number of full groups. Fractional quantities describe load, never a physical lane.

**Expected output** · Id → CustomerId → signed amount covered by full groups → corresponding signed number of full groups

### Q026 — Basket contents · Variant ID settlement

**Difficulty** · Edge cases and logical traps

**Source** · `sales.CartItems` · `Id int` · `VariantId int`

**Problem** · Write a query. Each line belongs to one basket and one variant. Use the variant number as a zero-based position. The shard count is 8. Audit the effect of losing one source unit before allocating groups. Return Id, VariantId, followed by the revised fractional group count, then the revised residual. Fractional quantities describe load, never a physical lane.

**Expected output** · Id → VariantId → revised fractional group count → revised residual

### Q027 — Address register · Market ID settlement

**Difficulty** · Edge cases and logical traps

**Source** · `core.Addresses` · `Id int` · `MarketId int`

**Problem** · Write a query. Buyers can supply multiple destinations. Use the market number as a zero-based position. The zone count is 3. One full group is withdrawn irrespective of current balance. Allow a deficit. Return Id, MarketId, followed by the remaining fractional capacity, then the remaining signed residual. Fractional quantities describe load, never a physical lane.

**Expected output** · Id → MarketId → remaining fractional capacity → remaining signed residual

### Q028 — Reward postings · Account ID settlement

**Difficulty** · Edge cases and logical traps

**Source** · `core.LoyaltyTransactions` · `Id int` · `AccountId int`

**Problem** · Write a query. Posted points measure activity before subsequent returns. Use the account number as a zero-based position. The bucket count is 11. An invoice for capacity prices each full signed block at USD 3. Return Id, AccountId, followed by the signed count of fully covered blocks, then the simulation charge in dollars.

**Expected output** · Id → AccountId → signed count of fully covered blocks → simulation charge in dollars

### Q029 — Pay history · Employee ID settlement

**Difficulty** · Edge cases and logical traps

**Source** · `hr.SalaryHistory` · `Id int` · `EmployeeId int`

**Problem** · Write a query. Keep historical rates in scope after a revision. Use the employee number as a zero-based position. The processing group count is 20. A report needs both consumed value and the signed distance above the first two full groups. Return Id, EmployeeId, followed by the value covered by complete groups, then the signed excess above two groups, then fractional groups represented by the input. Fractional quantities describe load, never a physical lane.

**Expected output** · Id → EmployeeId → value covered by complete groups → signed excess above two groups → fractional groups represented by the input

### Q030 — Tender attempts · Order ID settlement

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Payments` · `Id int` · `OrderId int`

**Problem** · Write a query. Retain failed attempts alongside captures. Use the order number as a zero-based position. The worker count is 9. Compare the exact fractional capacity with its fully occupied component. Return Id, OrderId, followed by the exact quotient at engine precision, then the signed whole-group count, then the difference measured in original units. Fractional quantities describe load, never a physical lane.

**Expected output** · Id → OrderId → exact quotient at engine precision → signed whole-group count → difference measured in original units

### Q031 — Service queue · Agent ID settlement

**Difficulty** · Edge cases and logical traps

**Source** · `support.Tickets` · `Id int` · `AgentId int NULL`

**Problem** · Write a query. Keep unresolved and unassigned tickets in scope. Use the agent number as a zero-based position. The team count is 7. A reviewer removes the leftover portion and redistributes the covered amount equally over four periods. Return Id, AgentId, followed by the covered value, then the fractional allocation to one period.

**Expected output** · Id → AgentId → covered value → fractional allocation to one period

### Q032 — Import audit · Batch ID settlement

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `Id int` · `BatchId int`

**Problem** · Write a query. Keep invalid and padded input in its stored form. Use the import batch number as a zero-based position. The partition count is 4. A second inspection uses an allocation size three times the normal size. Return Id, BatchId, followed by the new signed remainder, then the signed number of complete larger groups. Fractional quantities describe load, never a physical lane.

**Expected output** · Id → BatchId → new signed remainder → signed number of complete larger groups
