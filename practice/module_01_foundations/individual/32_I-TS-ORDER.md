# 32 · ORDER BY

**Assessment** · I-TS-ORDER

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

**Contract** · Rows equal on every stated priority can appear in any relative order. A timestamp without an offset is UTC. Compare text using the database collation.

## Basic

### I-TS-ORDER-B01 · Basic

**Task** Carrier scans — logistics.TrackingEvents. Use individual scans regardless of parcel count. Output — EventType, ScannedAt, Id. Priority — EventType forward database collation order.

### I-TS-ORDER-B02 · Basic

**Task** Voucher terms — marketing.Coupons. An offered discount need never be redeemed. Output — PercentOff, CampaignId, Id. Priority — PercentOff descending.

### I-TS-ORDER-B03 · Basic

**Task** Pay history — hr.SalaryHistory. Keep historical rates in scope after a revision. Output — EffectiveOn, EmployeeId, AnnualUSD, Id. Priority — EffectiveOn earliest first.

### I-TS-ORDER-B04 · Basic

**Task** Sourcing directory — inventory.Suppliers. The population is the supplier directory, independent of its product offers. Output — LeadDays, MarketId, Id. Priority — LeadDays descending.

### I-TS-ORDER-B05 · Basic

**Task** Risk review — support.FraudAlerts. An alert is evidence of a flag only. Output — RaisedAt, Score, ReviewedBy, Id. Priority — RaisedAt earliest first.

### I-TS-ORDER-B06 · Basic

**Task** Reward postings — core.LoyaltyTransactions. Posted points measure activity before subsequent returns. Output — PostedAt, Points, Id. Priority — PostedAt latest first.

### I-TS-ORDER-B07 · Basic

**Task** Application telemetry — analytics.AppEvents. Anonymous activity remains in scope. Output — OccurredAt, EventType, CustomerId, Id. Priority — OccurredAt earliest first.

### I-TS-ORDER-B08 · Basic

**Task** Customer profiles — core.Customers. Separate the profile grain from the buyer’s order history. Output — Nickname, MarketId, Id. Priority — Nickname reverse database collation order (NULLs last).

### I-TS-ORDER-B09 · Basic

**Task** Service queue — support.Tickets. Keep unresolved and unassigned tickets in scope. Output — AgentId, Subject, Id. Priority — AgentId ascending (NULLs first).

### I-TS-ORDER-B10 · Basic

**Task** Contract terms — sales.Subscriptions. Include contracts without an end date. Output — PlanId, EndedAt, Id. Priority — PlanId descending.

## Intermediate

### I-TS-ORDER-I01 · Intermediate

**Task** Import audit — staging.RawRecords. Keep invalid and padded input in its stored form. Output — RawCustomer, RawDate, RawStatus, Id. Priority — RawCustomer forward database collation order (NULLs first), then RawDate forward database collation order (NULLs first).

### I-TS-ORDER-I02 · Intermediate

**Task** Return intake — sales.Returns. Use return headers independent of refund amount. Output — ReceivedAt, Reason, Id. Priority — ReceivedAt latest first, then Reason forward database collation order.

### I-TS-ORDER-I03 · Intermediate

**Task** Basket contents — sales.CartItems. Each line belongs to one basket and one variant. Output — CartId, Qty, VariantId, Id. Priority — CartId ascending, then Qty descending.

### I-TS-ORDER-I04 · Intermediate

**Task** Tender attempts — finance.Payments. Retain failed attempts alongside captures. Output — Amount, Status, MethodId, Id. Priority — Amount descending, then Status forward database collation order.

### I-TS-ORDER-I05 · Intermediate

**Task** Warehouse postings — inventory.Movements. Preserve the posting grain even for consolidated dispatches. Output — InventoryId, QtyDelta, Reason, Id. Priority — InventoryId ascending, then QtyDelta ascending.

### I-TS-ORDER-I06 · Intermediate

**Task** Service transcript — support.Messages. A ticket may contribute multiple replies. Output — TicketId, FromAgent, Id. Priority — TicketId descending, then FromAgent descending.

### I-TS-ORDER-I07 · Intermediate

**Task** Category tree — catalog.Categories. Include top-level nodes. Output — ParentId, Label, Id. Priority — ParentId ascending (NULLs first), then Label forward database collation order.

### I-TS-ORDER-I08 · Intermediate

**Task** Membership archive — core.SegmentHistory. Include previous assignments as well as recent ones. Output — SegmentId, CustomerId, Id. Priority — SegmentId descending, then CustomerId ascending.

### I-TS-ORDER-I09 · Intermediate

**Task** Issued bills — finance.Invoices. Invoice value belongs to the bill irrespective of the number of payments. Output — IssuedAt, Amount, Id. Priority — IssuedAt earliest first, then Amount descending.

### I-TS-ORDER-I10 · Intermediate

**Task** Shift records — hr.Attendance. Only recorded shifts count as observations. Output — WorkDate, MinutesWorked, Id. Priority — WorkDate latest first, then MinutesWorked ascending.

## Advanced

### I-TS-ORDER-A01 · Advanced

**Task** Feedback — catalog.Reviews. A score remains a review even without a comment. Output — SubmittedAt, Rating, Id. Priority — SubmittedAt earliest first, then Rating ascending, then OrderItemId descending. Identify which field decides between rows tied on the first two priorities.

### I-TS-ORDER-A02 · Advanced

**Task** Processor activity — finance.PaymentTransactions. An authorization and a capture can relate to one tender. Output — OccurredAt, Amount, EventType, Id. Priority — OccurredAt latest first, then Amount descending, then EventType reverse database collation order. Which two rows could exchange places without violating this contract? Give a hypothetical example or explain why none could.

### I-TS-ORDER-A03 · Advanced

**Task** Withdrawals — sales.Cancellations. Each observation is a recorded cancellation. Output — Id, Reason, CancelledAt. Priority — Id ascending, then Reason forward database collation order, then CancelledAt earliest first. Distinguish the first display column from the primary sort field.

### I-TS-ORDER-A04 · Advanced

**Task** Supply offers — inventory.SupplierProducts. A product can have competing quotes. Output — Id, ProductId, SupplierId. Priority — Id descending, then ProductId ascending, then SupplierId ascending. State whether reversing only the last comparison affects records with different leading values.

### I-TS-ORDER-A05 · Advanced

**Task** Checkout audit — sales.Orders. A checkout is recorded even if it never becomes a captured payment. Output — CustomerId, Status, Id. Priority — CustomerId ascending, then Status reverse database collation order, then Total descending. If the leading values match, explain whether the third priority can override the second.

### I-TS-ORDER-A06 · Advanced

**Task** Parcel handoff — logistics.Shipments. Each shipment carries its own delivery timeline. Output — ProviderId, DeliveredAt, Id. Priority — ProviderId descending, then DeliveredAt earliest first (NULLs first), then ShippedAt latest first. Identify which field decides between rows tied on the first two priorities.

### I-TS-ORDER-A07 · Advanced

**Task** Inbound planning — inventory.PurchaseOrders. A purchase header can cover several intake lines. Output — ReceivedOn, DueOn, WarehouseId, Id. Priority — ReceivedOn earliest first, then DueOn earliest first, then WarehouseId ascending. Which two rows could exchange places without violating this contract? Give a hypothetical example or explain why none could.

### I-TS-ORDER-A08 · Advanced

**Task** Address register — core.Addresses. Buyers can supply multiple destinations. Output — IsPrimary, CustomerId, MarketId, Id. Priority — IsPrimary descending, then CustomerId descending, then MarketId ascending. Distinguish the first display column from the primary sort field.

### I-TS-ORDER-A09 · Advanced

**Task** Variant properties — catalog.AttributeValues. An option belongs to a particular variant and attribute. Output — VariantId, OptionValue, AttributeId, Id. Priority — VariantId ascending, then OptionValue forward database collation order, then AttributeId descending. State whether reversing only the last comparison affects records with different leading values.

### I-TS-ORDER-A10 · Advanced

**Task** Currency history — finance.ExchangeRates. Rates express local units per USD. Output — UnitsPerUSD, CurrencyId, Id. Priority — UnitsPerUSD descending, then CurrencyId ascending, then EffectiveOn latest first. If the leading values match, explain whether the third priority can override the second.

## Edge cases and logical traps

### I-TS-ORDER-E01 · Edge cases and logical traps

**Task** Line pricing — sales.OrderItems. The recorded discount applies to a line, and unit price is frozen at checkout. Output — Id, Qty, VariantId, UnitPrice. Priority — UnitPrice ascending. Preserve the full population even if the first priority repeats.

### I-TS-ORDER-E02 · Edge cases and logical traps

**Task** Stock coverage — inventory.Inventory. A stock position refers to a variant at a site. Output — Id, WarehouseId, VariantId, ReorderPoint. Priority — ReorderPoint descending. State whether a repeated run must preserve the relative order of equal values.

### I-TS-ORDER-E03 · Edge cases and logical traps

**Task** Basket conversion — sales.Carts. Include baskets without a purchase reference. Output — Id, CustomerId, ConvertedOrderId, CreatedAt. Priority — CreatedAt earliest first. Explain whether the first line alone identifies every record at the leading priority.

### I-TS-ORDER-E04 · Edge cases and logical traps

**Task** Market coverage — core.Markets. Use registered markets irrespective of customer counts. Output — Id, CurrencyId, Country, ZoneName. Priority — ZoneName reverse database collation order. Keep the priority field in its recorded type, even when it resembles a date or number.

### I-TS-ORDER-E05 · Edge cases and logical traps

**Task** Campaign response — marketing.Interactions. Repeated contact with the same buyer is in scope. Output — Id, EventType, CustomerId, OccurredAt. Priority — OccurredAt earliest first. Compare the promised order with what a client could infer from physical row placement.

### I-TS-ORDER-E06 · Edge cases and logical traps

**Task** Checkout milestones — sales.StatusHistory. Historical transitions remain in scope after a later change. Output — Id, Status, ChangedAt, OrderId. Priority — OrderId descending. Preserve the full population even if the first priority repeats.

### I-TS-ORDER-E07 · Edge cases and logical traps

**Task** Staff register — hr.Employees. A reporting assignment is part of an employee record. Output — Id, ManagerId, LeftOn, DepartmentId. Priority — DepartmentId ascending. State whether a repeated run must preserve the relative order of equal values.

### I-TS-ORDER-E08 · Edge cases and logical traps

**Task** Product range — catalog.Products. Model records form the population, independent of SKU count. Output — Id, BrandId, Label, CategoryId. Priority — CategoryId descending. Explain whether the first line alone identifies every record at the leading priority.

### I-TS-ORDER-E09 · Edge cases and logical traps

**Task** Campaign calendar — marketing.Campaigns. A campaign may exist without an interaction. Output — Id, EndsOn, Label, StartsOn. Priority — StartsOn earliest first. Keep the priority field in its recorded type, even when it resembles a date or number.

### I-TS-ORDER-E10 · Edge cases and logical traps

**Task** Catalog pricing — catalog.PriceHistory. Retain superseded quotes. Output — Id, UnitPrice, ProductId, EffectiveOn. Priority — EffectiveOn latest first. Compare the promised order with what a client could infer from physical row placement.
