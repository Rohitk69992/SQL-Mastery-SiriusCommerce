# 33 · Deterministic tie breaking

**Assessment** · I-TS-TIES

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

**Contract** · The same snapshot must produce the same row sequence on every run. Report any requested justification separately from the result.

## Basic

### I-TS-TIES-B01 · Basic

**Task** Supply offers — inventory.SupplierProducts. A product can have competing quotes. Output — Id, ProductId, SupplierId. Priority — SupplierId ascending, then Id ascending.

### I-TS-TIES-B02 · Basic

**Task** Pay history — hr.SalaryHistory. Keep historical rates in scope after a revision. Output — Id, EmployeeId, EffectiveOn. Priority — EffectiveOn latest first, then Id ascending.

### I-TS-TIES-B03 · Basic

**Task** Processor activity — finance.PaymentTransactions. An authorization and a capture can relate to one tender. Output — Id, PaymentId, OccurredAt. Priority — OccurredAt earliest first, then Id descending.

### I-TS-TIES-B04 · Basic

**Task** Carrier scans — logistics.TrackingEvents. Use individual scans regardless of parcel count. Output — Id, ShipmentId, ScannedAt. Priority — ScannedAt earliest first, then Id ascending.

### I-TS-TIES-B05 · Basic

**Task** Shift records — hr.Attendance. Only recorded shifts count as observations. Output — Id, EmployeeId, WorkDate. Priority — WorkDate earliest first, then Id descending.

### I-TS-TIES-B06 · Basic

**Task** Campaign calendar — marketing.Campaigns. A campaign may exist without an interaction. Output — Id, Label, StartsOn. Priority — StartsOn latest first, then Id ascending.

### I-TS-TIES-B07 · Basic

**Task** Membership archive — core.SegmentHistory. Include previous assignments as well as recent ones. Output — Id, CustomerId, SegmentId. Priority — SegmentId ascending, then Id ascending.

### I-TS-TIES-B08 · Basic

**Task** Staff register — hr.Employees. A reporting assignment is part of an employee record. Output — Id, HiredOn, LeftOn. Priority — LeftOn latest first (NULLs last), then Id ascending.

### I-TS-TIES-B09 · Basic

**Task** Service transcript — support.Messages. A ticket may contribute multiple replies. Output — Id, TicketId, FromAgent. Priority — FromAgent ascending, then Id descending.

### I-TS-TIES-B10 · Basic

**Task** Campaign response — marketing.Interactions. Repeated contact with the same buyer is in scope. Output — Id, CustomerId, CampaignId. Priority — CampaignId ascending, then Id ascending.

## Intermediate

### I-TS-TIES-I01 · Intermediate

**Task** Tender attempts — finance.Payments. Retain failed attempts alongside captures. Output — Id, AttemptedAt, Amount, MethodId. Priority — Amount ascending, then MethodId descending, then Id ascending.

### I-TS-TIES-I02 · Intermediate

**Task** Basket conversion — sales.Carts. Include baskets without a purchase reference. Output — Id, ConvertedOrderId, CreatedAt, CustomerId. Priority — CreatedAt latest first, then CustomerId ascending, then Id descending.

### I-TS-TIES-I03 · Intermediate

**Task** Return intake — sales.Returns. Use return headers independent of refund amount. Output — Id, OrderId, ReceivedAt, Reason. Priority — ReceivedAt earliest first, then Reason forward database collation order, then Id ascending.

### I-TS-TIES-I04 · Intermediate

**Task** Line pricing — sales.OrderItems. The recorded discount applies to a line, and unit price is frozen at checkout. Output — Id, VariantId, Discount, Qty. Priority — Discount descending, then Qty ascending, then Id descending.

### I-TS-TIES-I05 · Intermediate

**Task** Contract terms — sales.Subscriptions. Include contracts without an end date. Output — Id, CustomerId, StartedAt, PlanId. Priority — StartedAt earliest first, then PlanId descending, then Id ascending.

### I-TS-TIES-I06 · Intermediate

**Task** Variant properties — catalog.AttributeValues. An option belongs to a particular variant and attribute. Output — Id, VariantId, AttributeId, OptionValue. Priority — AttributeId ascending, then OptionValue forward database collation order, then Id ascending.

### I-TS-TIES-I07 · Intermediate

**Task** Customer profiles — core.Customers. Separate the profile grain from the buyer’s order history. Output — Id, Nickname, MarketId, CreditLimit. Priority — MarketId ascending, then CreditLimit descending (NULLs last), then Id ascending.

### I-TS-TIES-I08 · Intermediate

**Task** Inbound planning — inventory.PurchaseOrders. A purchase header can cover several intake lines. Output — Id, SupplierId, ReceivedOn, WarehouseId. Priority — ReceivedOn latest first, then WarehouseId ascending, then Id descending.

### I-TS-TIES-I09 · Intermediate

**Task** Reward postings — core.LoyaltyTransactions. Posted points measure activity before subsequent returns. Output — Id, OrderId, Points, AccountId. Priority — Points ascending, then AccountId ascending, then Id ascending.

### I-TS-TIES-I10 · Intermediate

**Task** Checkout audit — sales.Orders. A checkout is recorded even if it never becomes a captured payment. Output — Id, OrderedAt, Total, CustomerId. Priority — Total descending, then CustomerId ascending, then Id descending.

## Advanced

### I-TS-TIES-A01 · Advanced

**Task** Sourcing directory — inventory.Suppliers. The population is the supplier directory, independent of its product offers. Output — Label, MarketId, LeadDays. Priority — MarketId ascending, then LeadDays descending, then Label forward database collation order, then Id descending. Keep Id out of the file. Explain whether equal displayed rows can still occupy stable positions.

### I-TS-TIES-A02 · Advanced

**Task** Withdrawals — sales.Cancellations. Each observation is a recorded cancellation. Output — Id, OrderId, CancelledAt, Reason. Priority — CancelledAt earliest first, then Reason forward database collation order, then OrderId ascending, then Id ascending. Give the earliest comparison that could separate two rows with the same CancelledAt.

### I-TS-TIES-A03 · Advanced

**Task** Voucher terms — marketing.Coupons. An offered discount need never be redeemed. Output — Code, PercentOff, CampaignId. Priority — PercentOff ascending, then CampaignId descending, then Code forward database collation order, then Id descending. Keep Id out of the file. State whether omitting a sort field from the display changes the population.

### I-TS-TIES-A04 · Advanced

**Task** Feedback — catalog.Reviews. A score remains a review even without a comment. Output — Id, OrderItemId, SubmittedAt, Rating. Priority — SubmittedAt latest first, then Rating ascending, then OrderItemId descending, then Id ascending. If SubmittedAt is repeated, explain what a receiver can safely infer from the first row.

### I-TS-TIES-A05 · Advanced

**Task** Catalog pricing — catalog.PriceHistory. Retain superseded quotes. Output — ProductId, EffectiveOn, UnitPrice. Priority — EffectiveOn earliest first, then UnitPrice ascending, then ProductId ascending, then Id ascending. Keep Id out of the file. Name the ordering information a reader cannot recover from the visible fields.

### I-TS-TIES-A06 · Advanced

**Task** Issued bills — finance.Invoices. Invoice value belongs to the bill irrespective of the number of payments. Output — Id, OrderId, IssuedAt, Amount. Priority — IssuedAt latest first, then Amount ascending, then OrderId descending, then Id ascending. Could reversing only Id change the leading group? Explain.

### I-TS-TIES-A07 · Advanced

**Task** Product range — catalog.Products. Model records form the population, independent of SKU count. Output — Label, BrandId, CategoryId. Priority — BrandId ascending, then CategoryId descending, then Label forward database collation order, then Id descending. Keep Id out of the file. Explain whether equal displayed rows can still occupy stable positions.

### I-TS-TIES-A08 · Advanced

**Task** Category tree — catalog.Categories. Include top-level nodes. Output — Id, Label, ParentId. Priority — ParentId ascending (NULLs first), then Label forward database collation order, then Id ascending. Which part of the contract would fail if the client used a different order for equal ParentId values?

### I-TS-TIES-A09 · Advanced

**Task** Checkout milestones — sales.StatusHistory. Historical transitions remain in scope after a later change. Output — OrderId, ChangedAt, Status. Priority — ChangedAt earliest first, then Status reverse database collation order, then OrderId ascending, then Id descending. Keep Id out of the file. State whether omitting a sort field from the display changes the population.

### I-TS-TIES-A10 · Advanced

**Task** Warehouse postings — inventory.Movements. Preserve the posting grain even for consolidated dispatches. Output — Id, InventoryId, PostedAt, Reason. Priority — PostedAt latest first, then Reason forward database collation order, then InventoryId descending, then Id ascending. If every comparison before Id tied, which value would win? State the direction.

## Edge cases and logical traps

### I-TS-TIES-E01 · Edge cases and logical traps

**Task** Market coverage — core.Markets. Use registered markets irrespective of customer counts. Output — Country, ZoneName. Priority — ZoneName forward database collation order, then Id ascending. Keep Id out of the file. Name the ordering information a reader cannot recover from the visible fields.

### I-TS-TIES-E02 · Edge cases and logical traps

**Task** Basket contents — sales.CartItems. Each line belongs to one basket and one variant. Output — Id, CartId, VariantId. Priority — VariantId descending, then Id ascending. Give the earliest comparison that could separate two rows with the same VariantId.

### I-TS-TIES-E03 · Edge cases and logical traps

**Task** Stock coverage — inventory.Inventory. A stock position refers to a variant at a site. Output — VariantId, OnHand. Priority — OnHand ascending, then Id descending. Keep Id out of the file. Explain whether equal displayed rows can still occupy stable positions.

### I-TS-TIES-E04 · Edge cases and logical traps

**Task** Import audit — staging.RawRecords. Keep invalid and padded input in its stored form. Output — Id, ExternalId, RawCustomer. Priority — RawCustomer forward database collation order (NULLs first), then Id ascending. If RawCustomer is repeated, explain what a receiver can safely infer from the first row. Describe the position of missing RawCustomer values and how ties among them are resolved.

### I-TS-TIES-E05 · Edge cases and logical traps

**Task** Currency history — finance.ExchangeRates. Rates express local units per USD. Output — UnitsPerUSD, EffectiveOn. Priority — EffectiveOn earliest first, then Id descending. Keep Id out of the file. State whether omitting a sort field from the display changes the population.

### I-TS-TIES-E06 · Edge cases and logical traps

**Task** Service queue — support.Tickets. Keep unresolved and unassigned tickets in scope. Output — Id, OpenedAt, Subject. Priority — Subject reverse database collation order, then Id ascending. Could reversing only Id change the leading group? Explain.

### I-TS-TIES-E07 · Edge cases and logical traps

**Task** Address register — core.Addresses. Buyers can supply multiple destinations. Output — CustomerId, MarketId. Priority — MarketId ascending, then Id ascending. Keep Id out of the file. Name the ordering information a reader cannot recover from the visible fields.

### I-TS-TIES-E08 · Edge cases and logical traps

**Task** Application telemetry — analytics.AppEvents. Anonymous activity remains in scope. Output — Id, OccurredAt, CustomerId. Priority — CustomerId descending (NULLs last), then Id ascending. Which part of the contract would fail if the client used a different order for equal CustomerId values? Describe the position of missing CustomerId values and how ties among them are resolved.

### I-TS-TIES-E09 · Edge cases and logical traps

**Task** Parcel handoff — logistics.Shipments. Each shipment carries its own delivery timeline. Output — ShippedAt, PromisedAt. Priority — PromisedAt earliest first, then Id descending. Keep Id out of the file. Explain whether equal displayed rows can still occupy stable positions.

### I-TS-TIES-E10 · Edge cases and logical traps

**Task** Risk review — support.FraudAlerts. An alert is evidence of a flag only. Output — Id, PaymentId, RaisedAt. Priority — RaisedAt earliest first, then Id ascending. If every comparison before Id tied, which value would win? State the direction.
