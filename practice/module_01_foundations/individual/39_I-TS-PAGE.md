# 39 · OFFSET and FETCH

**Assessment** · I-TS-PAGE

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

**Contract** · Page numbers and row positions start at one. Stop at the end of the snapshot. Never pad or wrap. Preserve the requested columns even when no records qualify.

## Basic

### I-TS-PAGE-B01 · Basic

**Task** Voucher terms — marketing.Coupons. An offered discount need never be redeemed. Output — Id, PercentOff, CampaignId, Code. Priority — PercentOff ascending, then Id descending. Provide page 1 at 4 rows per page. The first page is numbered 1.

### I-TS-PAGE-B02 · Basic

**Task** Pay history — hr.SalaryHistory. Keep historical rates in scope after a revision. Output — Id, AnnualUSD, EffectiveOn, EmployeeId. Priority — AnnualUSD descending, then Id ascending. Provide page 2 at 7 rows per page. The first page is numbered 1.

### I-TS-PAGE-B03 · Basic

**Task** Sourcing directory — inventory.Suppliers. The population is the supplier directory, independent of its product offers. Output — Id, MarketId, LeadDays, Label. Priority — MarketId ascending, then Id ascending. Provide page 3 at 10 rows per page. The first page is numbered 1.

### I-TS-PAGE-B04 · Basic

**Task** Risk review — support.FraudAlerts. An alert is evidence of a flag only. Output — Id, Score, ReviewedBy, PaymentId. Priority — Score descending, then Id descending. Provide page 4 at 12 rows per page. The first page is numbered 1.

### I-TS-PAGE-B05 · Basic

**Task** Reward postings — core.LoyaltyTransactions. Posted points measure activity before subsequent returns. Output — Id, Points, AccountId, OrderId. Priority — Points ascending, then Id ascending. Provide page 1 at 25 rows per page. The first page is numbered 1.

### I-TS-PAGE-B06 · Basic

**Task** Application telemetry — analytics.AppEvents. Anonymous activity remains in scope. Output — Id, CustomerId, EventType, OccurredAt. Priority — CustomerId descending (NULLs last), then Id ascending. Provide page 2 at 32 rows per page. The first page is numbered 1.

### I-TS-PAGE-B07 · Basic

**Task** Customer profiles — core.Customers. Separate the profile grain from the buyer’s order history. Output — Id, JoinedAt, MarketId, Nickname. Priority — JoinedAt earliest first, then Id descending. Provide page 3 at 50 rows per page. The first page is numbered 1.

### I-TS-PAGE-B08 · Basic

**Task** Service queue — support.Tickets. Keep unresolved and unassigned tickets in scope. Output — Id, AgentId, ClosedAt, Subject. Priority — AgentId descending (NULLs last), then Id ascending. Provide page 4 at 100 rows per page. The first page is numbered 1.

### I-TS-PAGE-B09 · Basic

**Task** Contract terms — sales.Subscriptions. Include contracts without an end date. Output — Id, EndedAt, PlanId, CustomerId. Priority — EndedAt earliest first (NULLs first), then Id ascending. Provide page 1 at 15 rows per page. The first page is numbered 1.

### I-TS-PAGE-B10 · Basic

**Task** Import audit — staging.RawRecords. Keep invalid and padded input in its stored form. Output — Id, RawStatus, RawCustomer, ExternalId. Priority — RawStatus reverse database collation order (NULLs last), then Id descending. Provide page 2 at 20 rows per page. The first page is numbered 1.

## Intermediate

### I-TS-PAGE-I01 · Intermediate

**Task** Return intake — sales.Returns. Use return headers independent of refund amount. Output — Id, ReceivedAt, Reason, OrderId. Priority — ReceivedAt earliest first, then Reason reverse database collation order, then Id ascending. Archive rows 32 through 35, inclusive.

### I-TS-PAGE-I02 · Intermediate

**Task** Basket contents — sales.CartItems. Each line belongs to one basket and one variant. Output — Id, VariantId, Qty, CartId. Priority — VariantId descending, then Qty ascending, then Id ascending. The previous delivery ended at position 34. Resume there without overlap and stop before position 42.

### I-TS-PAGE-I03 · Intermediate

**Task** Tender attempts — finance.Payments. Retain failed attempts alongside captures. Output — Id, AttemptedAt, MethodId, Amount. Priority — AttemptedAt earliest first, then MethodId descending, then Id descending. After 37 accepted entries, send at most 10 more.

### I-TS-PAGE-I04 · Intermediate

**Task** Warehouse postings — inventory.Movements. Preserve the posting grain even for consolidated dispatches. Output — Id, PostedAt, Reason, InventoryId. Priority — PostedAt latest first, then Reason forward database collation order, then Id ascending. Two exports share a boundary. The first owns positions 1 through 40. Supply the remainder through 52.

### I-TS-PAGE-I05 · Intermediate

**Task** Service transcript — support.Messages. A ticket may contribute multiple replies. Output — Id, TicketId, FromAgent, SentAt. Priority — TicketId ascending, then FromAgent descending, then Id ascending. Archive rows 44 through 68, inclusive.

### I-TS-PAGE-I06 · Intermediate

**Task** Category tree — catalog.Categories. Include top-level nodes. Output — Id, ParentId, Label. Priority — ParentId descending (NULLs last), then Label forward database collation order, then Id descending. The previous delivery ended at position 46. Resume there without overlap and stop before position 79.

### I-TS-PAGE-I07 · Intermediate

**Task** Membership archive — core.SegmentHistory. Include previous assignments as well as recent ones. Output — Id, ValidFrom, SegmentId, CustomerId. Priority — ValidFrom earliest first, then SegmentId descending, then Id ascending. After 49 accepted entries, send at most 50 more.

### I-TS-PAGE-I08 · Intermediate

**Task** Issued bills — finance.Invoices. Invoice value belongs to the bill irrespective of the number of payments. Output — Id, Amount, IssuedAt, OrderId. Priority — Amount descending, then IssuedAt earliest first, then Id ascending. Two exports share a boundary. The first owns positions 1 through 52. Supply the remainder through 152.

### I-TS-PAGE-I09 · Intermediate

**Task** Shift records — hr.Attendance. Only recorded shifts count as observations. Output — Id, EmployeeId, MinutesWorked, WorkDate. Priority — EmployeeId ascending, then MinutesWorked descending, then Id descending. Archive rows 56 through 70, inclusive.

### I-TS-PAGE-I10 · Intermediate

**Task** Feedback — catalog.Reviews. A score remains a review even without a comment. Output — Id, SubmittedAt, Rating, OrderItemId. Priority — SubmittedAt latest first, then Rating ascending, then Id ascending. The previous delivery ended at position 58. Resume there without overlap and stop before position 79.

## Advanced

### I-TS-PAGE-A01 · Advanced

**Task** Processor activity — finance.PaymentTransactions. An authorization and a capture can relate to one tender. Output — Id, OccurredAt, EventType, PaymentId. Priority — OccurredAt earliest first, then Id ascending. Archive rows 15,374 through 15,377, inclusive. Explain how the receiver should handle equal OccurredAt values across the boundary.

### I-TS-PAGE-A02 · Advanced

**Task** Withdrawals — sales.Cancellations. Each observation is a recorded cancellation. Output — Id, CancelledAt, Reason, OrderId. Priority — CancelledAt latest first, then Id descending. The previous delivery ended at position 7,651. Resume there without overlap and stop before position 7,659. Identify the first position belonging to the next full delivery.

### I-TS-PAGE-A03 · Advanced

**Task** Supply offers — inventory.SupplierProducts. A product can have competing quotes. Output — Id, SupplierId, UnitCost, ProductId. Priority — SupplierId ascending, then Id ascending. After 81 accepted entries, send at most 10 more. Can a tie require extending this page? Justify the decision.

### I-TS-PAGE-A04 · Advanced

**Task** Checkout audit — sales.Orders. A checkout is recorded even if it never becomes a captured payment. Output — Id, OrderedAt, CustomerId, Total. Priority — OrderedAt earliest first, then Id descending. Two exports share a boundary. The first owns positions 1 through 12,738. Supply the remainder through 12,750. State which comparison keeps consecutive pages reproducible.

### I-TS-PAGE-A05 · Advanced

**Task** Parcel handoff — logistics.Shipments. Each shipment carries its own delivery timeline. Output — Id, ShippedAt, ProviderId, PromisedAt. Priority — ShippedAt earliest first, then Id ascending. Archive rows 3,837 through 3,861, inclusive. Explain the risk of resuming on the first priority value alone.

### I-TS-PAGE-A06 · Advanced

**Task** Inbound planning — inventory.PurchaseOrders. A purchase header can cover several intake lines. Output — Id, DueOn, WarehouseId, SupplierId. Priority — DueOn earliest first, then Id descending. The previous delivery ended at position 1,273. Resume there without overlap and stop before position 1,306. Explain how the receiver should handle equal DueOn values across the boundary.

### I-TS-PAGE-A07 · Advanced

**Task** Address register — core.Addresses. Buyers can supply multiple destinations. Output — Id, MarketId, IsPrimary, CustomerId. Priority — MarketId descending, then Id ascending. After 36,023 accepted entries, send at most 50 more. Identify the first position belonging to the next full delivery.

### I-TS-PAGE-A08 · Advanced

**Task** Variant properties — catalog.AttributeValues. An option belongs to a particular variant and attribute. Output — Id, VariantId, AttributeId, OptionValue. Priority — VariantId ascending, then Id descending. Two exports share a boundary. The first owns positions 1 through 4. Supply the remainder through 104. Can a tie require extending this page? Justify the decision.

### I-TS-PAGE-A09 · Advanced

**Task** Currency history — finance.ExchangeRates. Rates express local units per USD. Output — Id, CurrencyId, EffectiveOn, UnitsPerUSD. Priority — CurrencyId descending, then Id ascending. Archive rows 2 through 16, inclusive. State which comparison keeps consecutive pages reproducible.

### I-TS-PAGE-A10 · Advanced

**Task** Line pricing — sales.OrderItems. The recorded discount applies to a line, and unit price is frozen at checkout. Output — Id, VariantId, Qty, UnitPrice. Priority — VariantId ascending, then Id descending. The previous delivery ended at position 582. Resume there without overlap and stop before position 603. Explain the risk of resuming on the first priority value alone.

## Edge cases and logical traps

### I-TS-PAGE-E01 · Edge cases and logical traps

**Task** Stock coverage — inventory.Inventory. A stock position refers to a variant at a site. Output — Id, OnHand, WarehouseId, VariantId. Priority — OnHand ascending, then WarehouseId descending, then Id descending. After 24,000 records, allow 4 places. Report the number actually filled and distinguish exhaustion from a missing result.

### I-TS-PAGE-E02 · Edge cases and logical traps

**Task** Basket conversion — sales.Carts. Include baskets without a purchase reference. Output — Id, CreatedAt, CustomerId, ConvertedOrderId. Priority — CreatedAt latest first, then CustomerId ascending, then Id ascending. After 9,676 records, allow 7 places. Report the number actually filled and distinguish exhaustion from a missing result.

### I-TS-PAGE-E03 · Edge cases and logical traps

**Task** Market coverage — core.Markets. Use registered markets irrespective of customer counts. Output — Id, ZoneName, CurrencyId, Country. Priority — ZoneName forward database collation order, then CurrencyId descending, then Id ascending. After 1 records, allow 10 places. Report the number actually filled and distinguish exhaustion from a missing result.

### I-TS-PAGE-E04 · Edge cases and logical traps

**Task** Campaign response — marketing.Interactions. Repeated contact with the same buyer is in scope. Output — Id, OccurredAt, EventType, CustomerId. Priority — OccurredAt latest first, then EventType forward database collation order, then Id descending. After 500,001 records, allow 12 places. Report the number actually filled and distinguish exhaustion from a missing result.

### I-TS-PAGE-E05 · Edge cases and logical traps

**Task** Checkout milestones — sales.StatusHistory. Historical transitions remain in scope after a later change. Output — Id, ChangedAt, Status, OrderId. Priority — ChangedAt earliest first, then Status reverse database collation order, then Id ascending. After 0 records, allow 25 places. Report the number actually filled and distinguish exhaustion from a missing result.

### I-TS-PAGE-E06 · Edge cases and logical traps

**Task** Staff register — hr.Employees. A reporting assignment is part of an employee record. Output — Id, DepartmentId, ManagerId, LeftOn. Priority — DepartmentId descending, then ManagerId ascending (NULLs first), then Id ascending. After 4,968 records, allow 32 places. Report the number actually filled and distinguish exhaustion from a missing result.

### I-TS-PAGE-E07 · Edge cases and logical traps

**Task** Product range — catalog.Products. Model records form the population, independent of SKU count. Output — Id, CategoryId, BrandId, Label. Priority — CategoryId ascending, then BrandId descending, then Id descending. After 19,998 records, allow 50 places. Report the number actually filled and distinguish exhaustion from a missing result.

### I-TS-PAGE-E08 · Edge cases and logical traps

**Task** Campaign calendar — marketing.Campaigns. A campaign may exist without an interaction. Output — Id, StartsOn, EndsOn, Label. Priority — StartsOn latest first, then EndsOn earliest first, then Id ascending. After 130 records, allow 100 places. Report the number actually filled and distinguish exhaustion from a missing result.

### I-TS-PAGE-E09 · Edge cases and logical traps

**Task** Catalog pricing — catalog.PriceHistory. Retain superseded quotes. Output — Id, UnitPrice, EffectiveOn, ProductId. Priority — UnitPrice ascending, then EffectiveOn latest first, then Id ascending. After 39,997 records, allow 15 places. Report the number actually filled and distinguish exhaustion from a missing result.

### I-TS-PAGE-E10 · Edge cases and logical traps

**Task** Carrier scans — logistics.TrackingEvents. Use individual scans regardless of parcel count. Output — Id, ScannedAt, EventType, ShipmentId. Priority — ScannedAt latest first, then EventType forward database collation order, then Id descending. After 15,981 records, allow 20 places. Report the number actually filled and distinguish exhaustion from a missing result.
