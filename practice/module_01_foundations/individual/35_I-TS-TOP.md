# 35 · TOP

**Assessment** · I-TS-TOP

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-TOP-B01 · Basic

**Task** Currency history — finance.ExchangeRates. Rates express local units per USD. Output — Id, CurrencyId, EffectiveOn, UnitsPerUSD. Priority — CurrencyId ascending, then Id descending. Hard limit of 3 rows.

### I-TS-TOP-B02 · Basic

**Task** Line pricing — sales.OrderItems. The recorded discount applies to a line, and unit price is frozen at checkout. Output — Id, Discount, Qty, VariantId. Priority — Discount descending, then Id ascending. Hard limit of 6 rows.

### I-TS-TOP-B03 · Basic

**Task** Stock coverage — inventory.Inventory. A stock position refers to a variant at a site. Output — Id, OnHand, WarehouseId, VariantId. Priority — OnHand descending, then Id descending. Hard limit of 10 rows.

### I-TS-TOP-B04 · Basic

**Task** Basket conversion — sales.Carts. Include baskets without a purchase reference. Output — Id, CreatedAt, CustomerId, ConvertedOrderId. Priority — CreatedAt latest first, then Id ascending. Hard limit of 15 rows.

### I-TS-TOP-B05 · Basic

**Task** Market coverage — core.Markets. Use registered markets irrespective of customer counts. Output — Id, ZoneName, CurrencyId, Country. Priority — ZoneName forward database collation order, then Id descending. Hard limit of 7 rows.

### I-TS-TOP-B06 · Basic

**Task** Campaign response — marketing.Interactions. Repeated contact with the same buyer is in scope. Output — Id, EventType, CampaignId, CustomerId. Priority — EventType forward database collation order, then Id ascending. Hard limit of 1 row.

### I-TS-TOP-B07 · Basic

**Task** Checkout milestones — sales.StatusHistory. Historical transitions remain in scope after a later change. Output — Id, ChangedAt, Status, OrderId. Priority — ChangedAt latest first, then Id descending. Hard limit of 9 rows.

### I-TS-TOP-B08 · Basic

**Task** Staff register — hr.Employees. A reporting assignment is part of an employee record. Output — Id, HiredOn, DepartmentId, LeftOn. Priority — HiredOn earliest first, then Id ascending. Hard limit of 4 rows.

### I-TS-TOP-B09 · Basic

**Task** Product range — catalog.Products. Model records form the population, independent of SKU count. Output — Id, CategoryId, BrandId, Label. Priority — CategoryId ascending, then Id descending. Hard limit of 12 rows.

### I-TS-TOP-B10 · Basic

**Task** Campaign calendar — marketing.Campaigns. A campaign may exist without an interaction. Output — Id, StartsOn, EndsOn, Label. Priority — StartsOn earliest first, then Id ascending. Hard limit of 8 rows.

## Intermediate

### I-TS-TOP-I01 · Intermediate

**Task** Catalog pricing — catalog.PriceHistory. Retain superseded quotes. Output — Id, ProductId, EffectiveOn, UnitPrice. Priority — ProductId ascending, then Id descending. Hard limit of 0.25% of the source, with fractional row counts rounded up.

### I-TS-TOP-I02 · Intermediate

**Task** Carrier scans — logistics.TrackingEvents. Use individual scans regardless of parcel count. Output — Id, ScannedAt, EventType, ShipmentId. Priority — ScannedAt latest first, then Id ascending. Hard limit of 1.5% of the source, with fractional row counts rounded up.

### I-TS-TOP-I03 · Intermediate

**Task** Voucher terms — marketing.Coupons. An offered discount need never be redeemed. Output — Id, PercentOff, CampaignId, Code. Priority — PercentOff ascending, then Id descending. Hard limit of 2.75% of the source, with fractional row counts rounded up.

### I-TS-TOP-I04 · Intermediate

**Task** Pay history — hr.SalaryHistory. Keep historical rates in scope after a revision. Output — Id, AnnualUSD, EffectiveOn, EmployeeId. Priority — AnnualUSD ascending, then Id ascending. Hard limit of 10% of the source, with fractional row counts rounded up.

### I-TS-TOP-I05 · Intermediate

**Task** Sourcing directory — inventory.Suppliers. The population is the supplier directory, independent of its product offers. Output — Id, MarketId, LeadDays, Label. Priority — MarketId ascending, then Id descending. Hard limit of 12.5% of the source, with fractional row counts rounded up.

### I-TS-TOP-I06 · Intermediate

**Task** Risk review — support.FraudAlerts. An alert is evidence of a flag only. Output — Id, Score, ReviewedBy, PaymentId. Priority — Score ascending, then Id ascending. Hard limit of 5% of the source, with fractional row counts rounded up.

### I-TS-TOP-I07 · Intermediate

**Task** Reward postings — core.LoyaltyTransactions. Posted points measure activity before subsequent returns. Output — Id, Points, AccountId, OrderId. Priority — Points ascending, then Id descending. Hard limit of 3.125% of the source, with fractional row counts rounded up.

### I-TS-TOP-I08 · Intermediate

**Task** Application telemetry — analytics.AppEvents. Anonymous activity remains in scope. Output — Id, CustomerId, EventType, OccurredAt. Priority — CustomerId ascending (NULLs first), then Id ascending. Hard limit of 8.5% of the source, with fractional row counts rounded up.

### I-TS-TOP-I09 · Intermediate

**Task** Customer profiles — core.Customers. Separate the profile grain from the buyer’s order history. Output — Id, JoinedAt, MarketId, Nickname. Priority — JoinedAt earliest first, then Id descending. Hard limit of 15% of the source, with fractional row counts rounded up.

### I-TS-TOP-I10 · Intermediate

**Task** Service queue — support.Tickets. Keep unresolved and unassigned tickets in scope. Output — Id, AgentId, ClosedAt, Subject. Priority — AgentId ascending (NULLs first), then Id ascending. Hard limit of 0.5% of the source, with fractional row counts rounded up.

## Advanced

### I-TS-TOP-A01 · Advanced

**Task** Contract terms — sales.Subscriptions. Include contracts without an end date. Output — Id, EndedAt, PlanId, CustomerId. Priority — EndedAt latest first (NULLs last), then PlanId ascending, then Id descending. Hard limit of 3 rows. Explain whether the visible result can prove the source has no further records.

### I-TS-TOP-A02 · Advanced

**Task** Import audit — staging.RawRecords. Keep invalid and padded input in its stored form. Output — Id, RawStatus, RawCustomer, ExternalId. Priority — RawStatus reverse database collation order (NULLs last), then RawCustomer reverse database collation order (NULLs last), then Id ascending. Hard limit of 6 rows. When all earlier comparisons tie, state which Id has priority.

### I-TS-TOP-A03 · Advanced

**Task** Return intake — sales.Returns. Use return headers independent of refund amount. Output — Id, ReceivedAt, Reason, OrderId. Priority — ReceivedAt latest first, then Reason forward database collation order, then Id descending. Hard limit of 10 rows. If two candidates share ReceivedAt, state when only one could qualify.

### I-TS-TOP-A04 · Advanced

**Task** Basket contents — sales.CartItems. Each line belongs to one basket and one variant. Output — Id, VariantId, Qty, CartId. Priority — VariantId ascending, then Qty descending, then Id ascending. Hard limit of 15 rows. Would an extra row below the cutoff necessarily enter this file? Explain.

### I-TS-TOP-A05 · Advanced

**Task** Tender attempts — finance.Payments. Retain failed attempts alongside captures. Output — Id, AttemptedAt, MethodId, Amount. Priority — AttemptedAt earliest first, then MethodId ascending, then Id descending. Hard limit of 7 rows. Name the evidence in this result that distinguishes records with equal first priorities.

### I-TS-TOP-A06 · Advanced

**Task** Warehouse postings — inventory.Movements. Preserve the posting grain even for consolidated dispatches. Output — Id, PostedAt, Reason, InventoryId. Priority — PostedAt earliest first, then Reason reverse database collation order, then Id ascending. Hard limit of 1 row. Report the number of unused places if the file ends early.

### I-TS-TOP-A07 · Advanced

**Task** Service transcript — support.Messages. A ticket may contribute multiple replies. Output — Id, TicketId, FromAgent, SentAt. Priority — TicketId ascending, then FromAgent ascending, then Id descending. Hard limit of 9 rows. If a record exactly matches the first priority at the boundary, does that guarantee admission?

### I-TS-TOP-A08 · Advanced

**Task** Category tree — catalog.Categories. Include top-level nodes. Output — Id, ParentId, Label. Priority — ParentId ascending (NULLs first), then Label reverse database collation order, then Id ascending. Hard limit of 4 rows. Explain how the priority on Id affects repeated runs.

### I-TS-TOP-A09 · Advanced

**Task** Membership archive — core.SegmentHistory. Include previous assignments as well as recent ones. Output — Id, ValidFrom, SegmentId, CustomerId. Priority — ValidFrom earliest first, then SegmentId ascending, then Id descending. Hard limit of 12 rows. Would reversing the display column order change membership under this contract?

### I-TS-TOP-A10 · Advanced

**Task** Issued bills — finance.Invoices. Invoice value belongs to the bill irrespective of the number of payments. Output — Id, Amount, IssuedAt, OrderId. Priority — Amount ascending, then IssuedAt latest first, then Id ascending. Hard limit of 8 rows. State whether a hard capacity permits a final incomplete priority group.

## Edge cases and logical traps

### I-TS-TOP-E01 · Edge cases and logical traps

**Task** Shift records — hr.Attendance. Only recorded shifts count as observations. Output — Id, EmployeeId, MinutesWorked, WorkDate. Priority — EmployeeId ascending, then MinutesWorked ascending, then Id descending. Return the requested headings with capacity zero. Explain how the result differs from an absent grid.

### I-TS-TOP-E02 · Edge cases and logical traps

**Task** Feedback — catalog.Reviews. A score remains a review even without a comment. Output — Id, SubmittedAt, Rating, OrderItemId. Priority — SubmittedAt earliest first, then Rating descending, then Id ascending. Hard limit of 1.5% of the source, with fractional row counts rounded up. When all earlier comparisons tie, state which Id has priority.

### I-TS-TOP-E03 · Edge cases and logical traps

**Task** Processor activity — finance.PaymentTransactions. An authorization and a capture can relate to one tender. Output — Id, OccurredAt, EventType, PaymentId. Priority — OccurredAt earliest first, then EventType forward database collation order, then Id descending. Hard limit of 500 rows. If two candidates share OccurredAt, state when only one could qualify.

### I-TS-TOP-E04 · Edge cases and logical traps

**Task** Withdrawals — sales.Cancellations. Each observation is a recorded cancellation. Output — Id, CancelledAt, Reason, OrderId. Priority — CancelledAt latest first, then Reason reverse database collation order, then Id ascending. Hard limit of 500 rows. Would an extra row below the cutoff necessarily enter this file? Explain.

### I-TS-TOP-E05 · Edge cases and logical traps

**Task** Supply offers — inventory.SupplierProducts. A product can have competing quotes. Output — Id, SupplierId, UnitCost, ProductId. Priority — SupplierId ascending, then UnitCost ascending, then Id descending. Hard limit of 81 rows. Name the evidence in this result that distinguishes records with equal first priorities.

### I-TS-TOP-E06 · Edge cases and logical traps

**Task** Checkout audit — sales.Orders. A checkout is recorded even if it never becomes a captured payment. Output — Id, OrderedAt, CustomerId, Total. Priority — OrderedAt earliest first, then CustomerId descending, then Id ascending. Hard limit of 5% of the source, with fractional row counts rounded up. Report the number of unused places if the file ends early.

### I-TS-TOP-E07 · Edge cases and logical traps

**Task** Parcel handoff — logistics.Shipments. Each shipment carries its own delivery timeline. Output — Id, ShippedAt, ProviderId, PromisedAt. Priority — ShippedAt earliest first, then ProviderId ascending, then Id descending. Hard limit of 500 rows. If a record exactly matches the first priority at the boundary, does that guarantee admission?

### I-TS-TOP-E08 · Edge cases and logical traps

**Task** Inbound planning — inventory.PurchaseOrders. A purchase header can cover several intake lines. Output — Id, DueOn, WarehouseId, SupplierId. Priority — DueOn earliest first, then WarehouseId descending, then Id ascending. Hard limit of 500 rows. Explain how the priority on Id affects repeated runs.

### I-TS-TOP-E09 · Edge cases and logical traps

**Task** Address register — core.Addresses. Buyers can supply multiple destinations. Output — Id, MarketId, IsPrimary, CustomerId. Priority — MarketId descending, then IsPrimary ascending, then Id descending. Hard limit of 500 rows. Would reversing the display column order change membership under this contract?

### I-TS-TOP-E10 · Edge cases and logical traps

**Task** Variant properties — catalog.AttributeValues. An option belongs to a particular variant and attribute. Output — Id, VariantId, AttributeId, OptionValue. Priority — VariantId ascending, then AttributeId descending, then Id ascending. Hard limit of 0.5% of the source, with fractional row counts rounded up. State whether a hard capacity permits a final incomplete priority group.
