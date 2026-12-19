# Mixed 16 · Reporting pipeline

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed. Text follows database collation. Equal spellings may use any stored representative when combined. Times without offsets are UTC. Use native exact numeric precision without intermediate rounding. Monetary amounts are USD unless stated otherwise. Keep the sign of remainders. A missing input leaves dependent calculations unknown.

## Basic

### Q001 — Line pricing · Qty release

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `Id int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. One packaging carton costs USD 3 and holds the whole line. A second supplier charges USD 3 per unit instead. Return only these scenario fields — Id, Qty, UnitPrice, followed by the first gross quote, then the recorded quantity increased independently by 2 units. Append the fixed text “Preview” under Stage. Supply the four largest quantities and every additional line sharing the cutoff quantity. Keep larger quantities first. Peer order is unrestricted.

**Expected output** · Id → Qty → UnitPrice → first gross quote → recorded quantity increased independently by 2 units → Stage

### Q002 — Stock coverage · On Hand release

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. A safety plan doubles the current balance and adds one threshold quantity. A backup plan doubles the combined quantity. Return only these scenario fields — Id, OnHand, ReorderPoint, followed by the backup quantity, then the recorded on-hand balance increased independently by 3 units. Priority — OnHand descending, then Id ascending. A file already contains 4 rows. Prepare the next 4. Append the fixed text “Preview” under Stage.

**Expected output** · Id → OnHand → ReorderPoint → backup quantity → recorded on-hand balance increased independently by 3 units → Stage

### Q003 — Sourcing directory · Lead Days release

**Difficulty** · Basic

**Source** · `inventory.Suppliers` · `Id int` · `LeadDays int`

**Problem** · Write a query. A route has three equal lead-time legs. Two customs days may apply per leg or only once. Return only these scenario fields — Id, LeadDays, followed by the single-clearance timeline, then the recorded supplier lead time increased independently by 2 days. Priority — LeadDays descending, then Id descending. Prepare a slice of 6 after the first 7 records. Append the fixed text “Preview” under Stage.

**Expected output** · Id → LeadDays → single-clearance timeline → recorded supplier lead time increased independently by 2 days → Stage

### Q004 — Basket contents · Qty release

**Difficulty** · Basic

**Source** · `sales.CartItems` · `Id int` · `Qty int`

**Problem** · Write a query. Use the basket quantity in units. Allow 1 unit for the bonus samples and model 4 identical observations per source record. Return only these scenario fields — Id, Qty, followed by the amount for just one original observation plus all 4 allowances, then the group with the allowance applied to every observation plus one extra unsupplemented observation, then a duplicate shipment in which only the first basket receives its bonus. Priority — Qty descending, then Id ascending. Take the first 2.5% of all records, rounding any fractional row up. Append the fixed text “Preview” under Stage.

**Expected output** · Id → Qty → amount for just one original observation plus all 4 allowances → Value 4 → Value 5 → Stage

### Q005 — Purchase Order Items · Qty release

**Difficulty** · Basic

**Source** · `inventory.PurchaseOrderItems` · `Id int` · `Qty int`

**Problem** · Write a query. Use the incoming quantity in units. Allow 3 units for the inspection samples and model 6 identical observations per source record. Return only these scenario fields — Id, Qty, followed by the total when every observation receives the inspection samples, then the total with a single inspection samples for the entire group, then the quantity if one extra intake is processed with twice the usual sample allowance, in addition to six normal supplemented intakes. Priority — Qty ascending, then Id descending. Provide up to 9 records beginning with record 23,988 in one-based order. Append the fixed text “Preview” under Stage.

**Expected output** · Id → Qty → total when every observation receives the inspection samples → total with a single inspection samples for the entire group → Value 5 → Stage

### Q006 — Stock coverage · Reorder Point release

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `Id int` · `ReorderPoint int`

**Problem** · Write a query. Use the reorder threshold in units. Allow 4 units for the seasonal reserve and model 5 identical observations per source record. Return only these scenario fields — Id, ReorderPoint, followed by the amount for just one original observation plus all 5 allowances, then the group with the allowance applied to every observation plus one extra unsupplemented observation, then the threshold including a single reserve for every pair of sites in a separate four-site model. Priority — ReorderPoint descending, then Id ascending. Take the first 2.5% of all records, rounding any fractional row up. Include a final reversal of the last calculated figure. Append the fixed text “Preview” under Stage.

**Expected output** · Id → ReorderPoint → Value 3 → Value 4 → Value 5 → Value 6 → Stage

### Q007 — Line pricing · Variant ID roster

**Difficulty** · Basic

**Source** · `sales.OrderItems` · `VariantId int`

**Problem** · Write a query. Build one row per observed combination of VariantId. Use the local name “LineFeed” on all stored fields. Map them to the requested headings in order and append the fixed text “Roster” under Stage. Priority — VariantId ascending.

**Expected output** · Group → Stage

### Q008 — Contract terms · Plan ID roster

**Difficulty** · Basic

**Source** · `sales.Subscriptions` · `PlanId int`

**Problem** · Write a query. Build one row per observed combination of PlanId. Use the local name “ContractFeed” on all stored fields. Map them to the requested headings in order and append the fixed text “Roster” under Stage. Priority — PlanId ascending.

**Expected output** · Group → Stage

## Intermediate

### Q009 — Voucher terms · Percent Off release

**Difficulty** · Intermediate

**Source** · `marketing.Coupons` · `Id int` · `PercentOff int`

**Problem** · Write a query. Calculate the discount dollars on a USD 200 purchase, once including an extra five percentage points and once adding five dollars instead. Return only these scenario fields — Id, PercentOff, followed by the boosted discount, then the recorded discount magnitude increased independently by 2 percentage points. Priority — PercentOff ascending, then Id ascending. The output has 13 records per page. Deliver page 3 using page numbers starting at one. Append the fixed text “Preview” under Stage.

**Expected output** · Id → PercentOff → boosted discount → Value 4 → Stage

### Q010 — Feedback · Rating release

**Difficulty** · Intermediate

**Source** · `catalog.Reviews` · `Id int` · `Rating int`

**Problem** · Write a query. A research index awards ten points per star, plus three for participation. Compare an alternate scheme adding three to each star's weight. Return only these scenario fields — Id, Rating, followed by the reweighted score, then the recorded review score increased independently by 1 point. Priority — Rating descending, then Id ascending. Prepare a slice of 3 after the first 7 records. Include a final reversal of the last calculated figure. Append the fixed text “Preview” under Stage.

**Expected output** · Id → Rating → Value 3 → Value 4 → Value 5 → Stage

### Q011 — Return Items · Qty release

**Difficulty** · Intermediate

**Source** · `sales.ReturnItems` · `Id int` · `Qty int`

**Problem** · Write a query. Allow eight minutes per returned unit with a five-minute intake and a three-minute final check. A repeat check doubles only inspection time. Return only these scenario fields — Id, Qty, followed by the extended minutes, then the recorded returned quantity increased independently by 1 unit. Priority — Qty descending, then Id ascending. A file already contains 12,528 rows. Prepare the next 5. Append the fixed text “Preview” under Stage.

**Expected output** · Id → Qty → extended minutes → recorded returned quantity increased independently by 1 unit → Stage

### Q012 — Line pricing · Unit Price release

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Use the unit list price in USD. Allow 0.25 USD for the unit packaging and model 5 identical observations per source record. Return only these scenario fields — Id, UnitPrice, followed by the total when every observation receives the unit packaging, then the total with a single unit packaging for the entire group, then the combined quote for one packaged item and one unpackaged item at half price. Priority — UnitPrice ascending, then Id ascending. Provide up to 6 records beginning with record 958,397 in one-based order. Include a final reversal of the last calculated figure. Append the fixed text “Preview” under Stage.

**Expected output** · Id → UnitPrice → Value 3 → Value 4 → Value 5 → Value 6 → Stage

### Q013 — Checkout audit · Total release

**Difficulty** · Intermediate

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. Use the checkout amount in USD. Allow 4.95 USD for the delivery charge and model 25 identical observations per source record. Return only these scenario fields — Id, Total, followed by the amount for just one original observation plus all 25 allowances, then the group with the allowance applied to every observation plus one extra unsupplemented observation, then the cost of one checkout including delivery if a two percent service fee also applies to delivery. Priority — Total descending, then Id ascending. Take the first 2.5% of all records, rounding any fractional row up. Append the fixed text “Preview” under Stage.

**Expected output** · Id → Total → amount for just one original observation plus all 25 allowances → Value 4 → Value 5 → Stage

### Q014 — Refunds · Amount release

**Difficulty** · Intermediate

**Source** · `finance.Refunds` · `Id int` · `Amount decimal(19,2)`

**Problem** · Write a query. Use the signed refund in USD. Allow 0.01 USD for the positive correction and model 5 identical observations per source record. Return only these scenario fields — Id, Amount, followed by the total when every observation receives the positive correction, then the total with a single positive correction for the entire group, then the signed value of one credit with a positive correction followed by a half-size replay of the corrected posting. Priority — Amount ascending, then Id descending. The output has 10 records per page. Deliver page 3 using page numbers starting at one. Append the fixed text “Preview” under Stage.

**Expected output** · Id → Amount → Value 3 → Value 4 → Value 5 → Stage

### Q015 — Campaign response · Campaign ID roster

**Difficulty** · Intermediate

**Source** · `marketing.Interactions` · `CampaignId int` · `CustomerId int`

**Problem** · Write a query. Build one row per observed combination of CampaignId, CustomerId. Use the local name “ContactFeed” on all stored fields. Map them to the requested headings in order and append the fixed text “Roster” under Stage. Priority — CampaignId ascending, then CustomerId descending.

**Expected output** · Group → Detail → Stage

### Q016 — Address register · Market ID roster

**Difficulty** · Intermediate

**Source** · `core.Addresses` · `MarketId int` · `IsPrimary bit`

**Problem** · Write a query. Build one row per observed combination of MarketId, IsPrimary. Use the local name “DestinationFeed” on all stored fields. Map them to the requested headings in order and append the fixed text “Roster” under Stage. Priority — MarketId ascending, then IsPrimary descending.

**Expected output** · Group → Detail → Stage

## Advanced

### Q017 — Campaign calendar · Budget release

**Difficulty** · Advanced

**Source** · `marketing.Campaigns` · `Id int` · `Budget decimal(19,2)`

**Problem** · Write a query. Two campaign flights share a USD 125 launch fee. Each flight carries an extra 8% agency charge on its budget. Return only these scenario fields — Id, Budget, followed by the shared launch total, then the recorded campaign budget increased independently by 125.00 USD. Priority — Budget ascending, then Id ascending. Deliver one-based positions 14 through 25, inclusive. Include a final reversal of the last calculated figure. Append the fixed text “Preview” under Stage.

**Expected output** · Id → Budget → Value 3 → Value 4 → Value 5 → Stage

### Q018 — Pay history · Annual USD release

**Difficulty** · Advanced

**Source** · `hr.SalaryHistory` · `Id int` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. A 3% salary revision and a USD 500 annual stipend can occur in either order. Return only these scenario fields — Id, AnnualUSD, followed by the stipend included in revision, then the recorded annual pay rate increased independently by 250.00 USD. Priority — AnnualUSD descending, then Id descending. A file already contains 9,998 rows. Prepare the next 13. Append the fixed text “Preview” under Stage.

**Expected output** · Id → AnnualUSD → stipend included in revision → recorded annual pay rate increased independently by 250.00 USD → Stage

### Q019 — Catalog pricing · Unit Price release

**Difficulty** · Advanced

**Source** · `catalog.PriceHistory` · `Id int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. A reseller orders five units with USD 1.50 freight per unit. A one-time USD 2 insurance charge may also attract the 10% markup. Return only these scenario fields — Id, UnitPrice, followed by the marked-up quote, then the listed price increased independently by 0.75 USD. Priority — UnitPrice descending, then Id ascending. Prepare a slice of 4 after the first 12 records. Include a final reversal of the last calculated figure. Append the fixed text “Preview” under Stage.

**Expected output** · Id → UnitPrice → Value 3 → Value 4 → Value 5 → Stage

### Q020 — Return Items · Credit release

**Difficulty** · Advanced

**Source** · `sales.ReturnItems` · `Id int` · `Credit decimal(19,2)`

**Problem** · Write a query. Use the return credit in USD. Allow 0.50 USD for the goodwill credit and model 10 identical observations per source record. Return only these scenario fields — Id, Credit, followed by the amount for just one original observation plus all 10 allowances, then the group with the allowance applied to every observation plus one extra unsupplemented observation, then one credit including goodwill plus a 5 percent bonus on the original credit. Priority — Credit descending, then Id descending. Take the first 2.5% of all records, rounding any fractional row up. Append the fixed text “Preview” under Stage.

**Expected output** · Id → Credit → amount for just one original observation plus all 10 allowances → Value 4 → Value 5 → Stage

### Q021 — Redemptions · Saved release

**Difficulty** · Advanced

**Source** · `marketing.Redemptions` · `Id int` · `Saved decimal(19,2)`

**Problem** · Write a query. Use the recorded saving in USD. Allow 0.05 USD for the partner contribution and model 5 identical observations per source record. Return only these scenario fields — Id, Saved, followed by the total when every observation receives the partner contribution, then the total with a single partner contribution for the entire group, then one redemption with the partner share doubled and then the combined value matched by another sponsor. Priority — Saved ascending, then Id ascending. The output has 7 records per page. Deliver page 3 using page numbers starting at one. Include a final reversal of the last calculated figure. Append the fixed text “Preview” under Stage.

**Expected output** · Id → Saved → Value 3 → Value 4 → Value 5 → Value 6 → Stage

### Q022 — Customer profiles · Credit Limit release

**Difficulty** · Advanced

**Source** · `core.Customers` · `Id int` · `CreditLimit decimal(19,2) NULL`

**Problem** · Write a query. Use the credit ceiling in USD. Allow 5.00 USD for the temporary extension and model 100 identical observations per source record. A missing input must leave its calculation missing. Return only these scenario fields — Id, CreditLimit, followed by the amount for just one original observation plus all 100 allowances, then the group with the allowance applied to every observation plus one extra unsupplemented observation, then the revised ceiling after a single extension followed by a 10 percent increase on the revised line. Priority — CreditLimit descending (NULLs last), then Id ascending. Take the first 2.5% of all records, rounding any fractional row up. Append the fixed text “Preview” under Stage.

**Expected output** · Id → CreditLimit → Value 3 → Value 4 → Value 5 → Stage

### Q023 — Import audit · Batch ID roster

**Difficulty** · Advanced

**Source** · `staging.RawRecords` · `BatchId int` · `RawDate nvarchar(40) NULL` · `RawStatus nvarchar(40) NULL`

**Problem** · Write a query. Build one row per observed combination of RawStatus, RawDate, BatchId. Use the local name “ImportFeed” on all stored fields. Map them to the requested headings in order and append the fixed text “Roster” under Stage. Priority — RawStatus ascending, then RawDate descending, then BatchId ascending. Skip the leading combination and deliver at most eight more.

**Expected output** · Group → Detail → Dimension → Stage

### Q024 — Contract terms · Plan ID roster

**Difficulty** · Advanced

**Source** · `sales.Subscriptions` · `PlanId int` · `StartedAt datetime2(0)` · `EndedAt datetime2(0) NULL`

**Problem** · Write a query. Build one row per observed combination of PlanId, EndedAt, StartedAt. Use the local name “ContractFeed” on all stored fields. Map them to the requested headings in order and append the fixed text “Roster” under Stage. Priority — PlanId ascending, then EndedAt descending, then StartedAt ascending. Skip the leading combination and deliver at most eight more.

**Expected output** · Group → Detail → Dimension → Stage

## Edge

### Q025 — Checkout audit · Customer ID release

**Difficulty** · Edge cases and logical traps

**Source** · `sales.Orders` · `Id int` · `CustomerId int`

**Problem** · Write a query. Generate a trial reference by reserving ten suffix positions per buyer and using suffix three. Compare shifting the buyer number by three before reserving positions. Return only these scenario fields — Id, CustomerId, followed by the suffixed reference, then the recorded customer number increased independently by 3 slots. Priority — CustomerId ascending, then Id descending. Provide up to 11 records beginning with record 299,986 in one-based order. Append the fixed text “Preview” under Stage.

**Expected output** · Id → CustomerId → suffixed reference → recorded customer number increased independently by 3 slots → Stage

### Q026 — Basket contents · Variant ID release

**Difficulty** · Edge cases and logical traps

**Source** · `sales.CartItems` · `Id int` · `VariantId int` · `Qty int`

**Problem** · Write a query. Each line generates a packing ticket in a 100-position SKU block. Use quantity as the offset. An overflow marker sits one block later. Return only these scenario fields — Id, VariantId, Qty, followed by the overflow marker, then the recorded variant number increased independently by 1 slot. Priority — VariantId descending, then Id ascending. Prepare a slice of 12 after the first 36 records. Append the fixed text “Preview” under Stage.

**Expected output** · Id → VariantId → Qty → overflow marker → recorded variant number increased independently by 1 slot → Stage

### Q027 — Address register · Market ID release

**Difficulty** · Edge cases and logical traps

**Source** · `core.Addresses` · `Id int` · `MarketId int`

**Problem** · Write a query. Map each market to a block of five delivery slots, numbered from five times the market number. The next market number is one higher. Return only these scenario fields — Id, MarketId, followed by the next start, then the recorded market number increased independently by 2 slots. Priority — MarketId descending, then Id descending. A file already contains 3 rows. Prepare the next 3. Append the fixed text “Preview” under Stage.

**Expected output** · Id → MarketId → next start → recorded market number increased independently by 2 slots → Stage

### Q028 — Reward postings · Account ID release

**Difficulty** · Edge cases and logical traps

**Source** · `core.LoyaltyTransactions` · `Id int` · `AccountId int`

**Problem** · Write a query. Routing blocks are consecutive, with block zero starting at zero. For a trial routing grid, account number determines a block of 11 slots. The program offset is 5 slots. Return only these scenario fields — Id, AccountId, followed by the start of the next block shifted forward by the stated offset, then the current block start shifted forward by the offset. Priority — AccountId ascending, then Id ascending. The output has 4 records per page. Deliver page 3 using page numbers starting at one. Append the fixed text “Preview” under Stage.

**Expected output** · Id → AccountId → start of the next block shifted forward by the stated offset → current block start shifted forward by the offset → Stage

### Q029 — Tender attempts · Order ID release

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Payments` · `Id int` · `OrderId int`

**Problem** · Write a query. For a trial routing grid, order number determines a block of 9 slots. The processor offset is 2 slots. Return only these scenario fields — Id, OrderId, followed by the new block start if the offset is applied to the block number instead of the position, then the one-based position of the original block start advanced by the stated number of slots. Priority — OrderId descending, then Id descending. Take the first 2.5% of all records, rounding any fractional row up. Append the fixed text “Preview” under Stage.

**Expected output** · Id → OrderId → Value 3 → Value 4 → Stage

### Q030 — Service queue · Agent ID release

**Difficulty** · Edge cases and logical traps

**Source** · `support.Tickets` · `Id int` · `AgentId int NULL`

**Problem** · Write a query. Routing blocks are consecutive, with block zero starting at zero. For a trial routing grid, agent number determines a block of 7 slots. The routing offset is 3 slots. A missing input must leave its calculation missing. Return only these scenario fields — Id, AgentId, followed by the start of the next block shifted forward by the stated offset, then the current block start shifted forward by the offset. Priority — AgentId ascending (NULLs first), then Id ascending. Provide up to 8 records beginning with record 10,333 in one-based order. Include a final reversal of the last calculated figure. Append the fixed text “Preview” under Stage.

**Expected output** · Id → AgentId → Value 3 → Value 4 → Value 5 → Stage

### Q031 — Feedback · Body roster

**Difficulty** · Edge cases and logical traps

**Source** · `catalog.Reviews` · `Body nvarchar(500) NULL`

**Problem** · Write a query. Build one row per observed combination of Body. Use the local name “ReviewFeed” on all stored fields. Map them to the requested headings in order and append the fixed text “Roster” under Stage. Priority — Body ascending. Skip the leading combination and deliver at most eight more.

**Expected output** · Group → Stage

### Q032 — Voucher directory continuation

**Difficulty** · Edge cases and logical traps

**Source** · `marketing.Coupons` · `CampaignId int` · `PercentOff int`

**Problem** · Write a query. Prepare a voucher directory with one entry per observed campaign and discount percentage pair. Use “PromotionFeed” for both source fields. Display the campaign under Group, its offered percentage under Rate and fixed text “Roster” under Stage. Place lower campaign numbers first, with larger percentages first within a campaign. Omit the leading pair and deliver up to eight more.

**Expected output** · Group → Rate → Stage
