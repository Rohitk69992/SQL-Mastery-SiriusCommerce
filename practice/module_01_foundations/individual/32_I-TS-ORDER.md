# 32 · ORDER BY

**Assessment** · I-TS-ORDER

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-ORDER-B01 · Basic

**Task** The receiving clerk reads the leading field first for parcel tracking. Use logistics.TrackingEvents. Return these fields in sequence — EventType, ScannedAt, Id. The review priority is EventType forward database collation order. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-B02 · Basic

**Task** An archive must reverse the usual low-to-high review for promotion terms. Use marketing.Coupons. Return these fields in sequence — PercentOff, CampaignId, Id. The review priority is PercentOff descending. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-B03 · Basic

**Task** The receiving clerk reads the leading field first for compensation review. Use hr.SalaryHistory. Return these fields in sequence — EffectiveOn, EmployeeId, AnnualUSD, Id. The review priority is EffectiveOn earliest first. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-B04 · Basic

**Task** An archive must reverse the usual low-to-high review for sourcing lead times. Use inventory.Suppliers. Return these fields in sequence — LeadDays, MarketId, Id. The review priority is LeadDays descending. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-B05 · Basic

**Task** The receiving clerk reads the leading field first for risk review. Use support.FraudAlerts. Return these fields in sequence — RaisedAt, Score, ReviewedBy, Id. The review priority is RaisedAt earliest first. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-B06 · Basic

**Task** An archive must reverse the usual low-to-high review for rewards accrual. Use core.LoyaltyTransactions. Return these fields in sequence — PostedAt, Points, Id. The review priority is PostedAt latest first. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-B07 · Basic

**Task** The receiving clerk reads the leading field first for application telemetry. Use analytics.AppEvents. Return these fields in sequence — OccurredAt, EventType, CustomerId, Id. The review priority is OccurredAt earliest first. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-B08 · Basic

**Task** An archive must reverse the usual low-to-high review for regional credit coverage. Use core.Customers. Return these fields in sequence — Nickname, MarketId, Id. The review priority is Nickname reverse database collation order (NULLs last). Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-B09 · Basic

**Task** The receiving clerk reads the leading field first for support ownership. Use support.Tickets. Return these fields in sequence — AgentId, Subject, Id. The review priority is AgentId ascending (NULLs first). Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-B10 · Basic

**Task** An archive must reverse the usual low-to-high review for membership lifecycle. Use sales.Subscriptions. Return these fields in sequence — PlanId, EndedAt, Id. The review priority is PlanId descending. Rows equal on all stated priorities may appear in any relative order.

## Intermediate

### I-TS-ORDER-I01 · Intermediate

**Task** Allow a second priority only inside a shared first priority for source quality. Use staging.RawRecords. Return these fields in sequence — RawCustomer, RawDate, RawStatus, Id. The review priority is RawCustomer forward database collation order (NULLs first), then RawDate forward database collation order (NULLs first). Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-I02 · Intermediate

**Task** Allow a second priority only inside a shared first priority for returned merchandise. Use sales.Returns. Return these fields in sequence — ReceivedAt, Reason, Id. The review priority is ReceivedAt latest first, then Reason forward database collation order. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-I03 · Intermediate

**Task** Allow a second priority only inside a shared first priority for basket composition. Use sales.CartItems. Return these fields in sequence — CartId, Qty, VariantId, Id. The review priority is CartId ascending, then Qty descending. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-I04 · Intermediate

**Task** Allow a second priority only inside a shared first priority for payment acceptance. Use finance.Payments. Return these fields in sequence — Amount, Status, MethodId, Id. The review priority is Amount descending, then Status forward database collation order. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-I05 · Intermediate

**Task** Allow a second priority only inside a shared first priority for stock changes. Use inventory.Movements. Return these fields in sequence — InventoryId, QtyDelta, Reason, Id. The review priority is InventoryId ascending, then QtyDelta ascending. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-I06 · Intermediate

**Task** Allow a second priority only inside a shared first priority for service correspondence. Use support.Messages. Return these fields in sequence — TicketId, FromAgent, Id. The review priority is TicketId descending, then FromAgent descending. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-I07 · Intermediate

**Task** Allow a second priority only inside a shared first priority for category hierarchy. Use catalog.Categories. Return these fields in sequence — ParentId, Label, Id. The review priority is ParentId ascending (NULLs first), then Label forward database collation order. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-I08 · Intermediate

**Task** Allow a second priority only inside a shared first priority for segment migration. Use core.SegmentHistory. Return these fields in sequence — SegmentId, CustomerId, Id. The review priority is SegmentId descending, then CustomerId ascending. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-I09 · Intermediate

**Task** Allow a second priority only inside a shared first priority for invoice issue audit. Use finance.Invoices. Return these fields in sequence — IssuedAt, Amount, Id. The review priority is IssuedAt earliest first, then Amount descending. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-I10 · Intermediate

**Task** Allow a second priority only inside a shared first priority for shift attendance patterns. Use hr.Attendance. Return these fields in sequence — WorkDate, MinutesWorked, Id. The review priority is WorkDate latest first, then MinutesWorked ascending. Rows equal on all stated priorities may appear in any relative order.

## Advanced

### I-TS-ORDER-A01 · Advanced

**Task** A supervisor needs a multilevel inspection list for product feedback. Use catalog.Reviews. Return these fields in sequence — SubmittedAt, Rating, Id. The review priority is SubmittedAt earliest first, then Rating ascending, then OrderItemId descending. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-A02 · Advanced

**Task** A supervisor needs a multilevel inspection list for processor audit. Use finance.PaymentTransactions. Return these fields in sequence — OccurredAt, Amount, EventType, Id. The review priority is OccurredAt latest first, then Amount descending, then EventType reverse database collation order. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-A03 · Advanced

**Task** A supervisor needs a multilevel inspection list for checkout cancellations. Use sales.Cancellations. Return these fields in sequence — Id, Reason, CancelledAt. The review priority is Id ascending, then Reason forward database collation order, then CancelledAt earliest first.

### I-TS-ORDER-A04 · Advanced

**Task** A supervisor needs a multilevel inspection list for procurement quotes. Use inventory.SupplierProducts. Return these fields in sequence — Id, ProductId, SupplierId. The review priority is Id descending, then ProductId ascending, then SupplierId ascending.

### I-TS-ORDER-A05 · Advanced

**Task** A supervisor needs a multilevel inspection list for buyer lifecycle register. Use sales.Orders. Return these fields in sequence — CustomerId, Status, Id. The review priority is CustomerId ascending, then Status reverse database collation order, then Total descending. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-A06 · Advanced

**Task** A supervisor needs a multilevel inspection list for carrier service review. Use logistics.Shipments. Return these fields in sequence — ProviderId, DeliveredAt, Id. The review priority is ProviderId descending, then DeliveredAt earliest first (NULLs first), then ShippedAt latest first. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-A07 · Advanced

**Task** A supervisor needs a multilevel inspection list for inbound scheduling. Use inventory.PurchaseOrders. Return these fields in sequence — ReceivedOn, DueOn, WarehouseId, Id. The review priority is ReceivedOn earliest first, then DueOn earliest first, then WarehouseId ascending. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-A08 · Advanced

**Task** A supervisor needs a multilevel inspection list for delivery coverage. Use core.Addresses. Return these fields in sequence — IsPrimary, CustomerId, MarketId, Id. The review priority is IsPrimary descending, then CustomerId descending, then MarketId ascending. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-A09 · Advanced

**Task** A supervisor needs a multilevel inspection list for assortment options. Use catalog.AttributeValues. Return these fields in sequence — VariantId, OptionValue, AttributeId, Id. The review priority is VariantId ascending, then OptionValue forward database collation order, then AttributeId descending. Rows equal on all stated priorities may appear in any relative order.

### I-TS-ORDER-A10 · Advanced

**Task** A supervisor needs a multilevel inspection list for exchange rate coverage. Use finance.ExchangeRates. Return these fields in sequence — UnitsPerUSD, CurrencyId, Id. The review priority is UnitsPerUSD descending, then CurrencyId ascending, then EffectiveOn latest first. Rows equal on all stated priorities may appear in any relative order.

## Edge cases and logical traps

### I-TS-ORDER-E01 · Edge cases and logical traps

**Task** Keep the original detail, including equal-looking records for basket pricing behavior. Use sales.OrderItems. Return these fields in sequence — Id, Qty, VariantId, UnitPrice. The review priority is UnitPrice ascending. Rows equal on all stated priorities may appear in any relative order. Preserve the full population even if the first priority repeats.

### I-TS-ORDER-E02 · Edge cases and logical traps

**Task** Keep the original detail, including equal-looking records for site replenishment policy. Use inventory.Inventory. Return these fields in sequence — Id, WarehouseId, VariantId, ReorderPoint. The review priority is ReorderPoint descending. Rows equal on all stated priorities may appear in any relative order. State whether a repeated run must preserve the relative order of equal values.

### I-TS-ORDER-E03 · Edge cases and logical traps

**Task** Keep the original detail, including equal-looking records for checkout conversion. Use sales.Carts. Return these fields in sequence — Id, CustomerId, ConvertedOrderId, CreatedAt. The review priority is CreatedAt earliest first. Rows equal on all stated priorities may appear in any relative order. Explain whether the first line alone identifies every record at the leading priority.

### I-TS-ORDER-E04 · Edge cases and logical traps

**Task** Keep the original detail, including equal-looking records for market localization. Use core.Markets. Return these fields in sequence — Id, CurrencyId, Country, ZoneName. The review priority is ZoneName reverse database collation order. Rows equal on all stated priorities may appear in any relative order. Keep the priority field in its recorded type, even when it resembles a date or number.

### I-TS-ORDER-E05 · Edge cases and logical traps

**Task** Keep the original detail, including equal-looking records for campaign participation. Use marketing.Interactions. Return these fields in sequence — Id, EventType, CustomerId, OccurredAt. The review priority is OccurredAt earliest first. Rows equal on all stated priorities may appear in any relative order. Compare the promised order with what a client could infer from physical row placement.

### I-TS-ORDER-E06 · Edge cases and logical traps

**Task** Keep the original detail, including equal-looking records for order milestones. Use sales.StatusHistory. Return these fields in sequence — Id, Status, ChangedAt, OrderId. The review priority is OrderId descending. Rows equal on all stated priorities may appear in any relative order. Preserve the full population even if the first priority repeats.

### I-TS-ORDER-E07 · Edge cases and logical traps

**Task** Keep the original detail, including equal-looking records for staff reporting structure. Use hr.Employees. Return these fields in sequence — Id, ManagerId, LeftOn, DepartmentId. The review priority is DepartmentId ascending. Rows equal on all stated priorities may appear in any relative order. State whether a repeated run must preserve the relative order of equal values.

### I-TS-ORDER-E08 · Edge cases and logical traps

**Task** Keep the original detail, including equal-looking records for merchandise classification. Use catalog.Products. Return these fields in sequence — Id, BrandId, Label, CategoryId. The review priority is CategoryId descending. Rows equal on all stated priorities may appear in any relative order. Explain whether the first line alone identifies every record at the leading priority.

### I-TS-ORDER-E09 · Edge cases and logical traps

**Task** Keep the original detail, including equal-looking records for marketing investment. Use marketing.Campaigns. Return these fields in sequence — Id, EndsOn, Label, StartsOn. The review priority is StartsOn earliest first. Rows equal on all stated priorities may appear in any relative order. Keep the priority field in its recorded type, even when it resembles a date or number.

### I-TS-ORDER-E10 · Edge cases and logical traps

**Task** Keep the original detail, including equal-looking records for catalog repricing. Use catalog.PriceHistory. Return these fields in sequence — Id, UnitPrice, ProductId, EffectiveOn. The review priority is EffectiveOn latest first. Rows equal on all stated priorities may appear in any relative order. Compare the promised order with what a client could infer from physical row placement.
