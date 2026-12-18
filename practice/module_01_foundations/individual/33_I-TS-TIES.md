# 33 · Deterministic tie breaking

**Assessment** · I-TS-TIES

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-TIES-B01 · Basic

**Task** A repeatable line-by-line audit is needed for procurement quotes. Use inventory.SupplierProducts. Return these fields in sequence — Id, ProductId, SupplierId. The review priority is SupplierId ascending, then Id ascending.

### I-TS-TIES-B02 · Basic

**Task** A repeatable line-by-line audit is needed for compensation review. Use hr.SalaryHistory. Return these fields in sequence — Id, EmployeeId, EffectiveOn. The review priority is EffectiveOn latest first, then Id ascending.

### I-TS-TIES-B03 · Basic

**Task** A repeatable line-by-line audit is needed for processor audit. Use finance.PaymentTransactions. Return these fields in sequence — Id, PaymentId, OccurredAt. The review priority is OccurredAt earliest first, then Id descending.

### I-TS-TIES-B04 · Basic

**Task** A repeatable line-by-line audit is needed for parcel tracking. Use logistics.TrackingEvents. Return these fields in sequence — Id, ShipmentId, ScannedAt. The review priority is ScannedAt earliest first, then Id ascending.

### I-TS-TIES-B05 · Basic

**Task** A repeatable line-by-line audit is needed for shift attendance patterns. Use hr.Attendance. Return these fields in sequence — Id, EmployeeId, WorkDate. The review priority is WorkDate earliest first, then Id descending.

### I-TS-TIES-B06 · Basic

**Task** A repeatable line-by-line audit is needed for marketing investment. Use marketing.Campaigns. Return these fields in sequence — Id, Label, StartsOn. The review priority is StartsOn latest first, then Id ascending.

### I-TS-TIES-B07 · Basic

**Task** A repeatable line-by-line audit is needed for segment migration. Use core.SegmentHistory. Return these fields in sequence — Id, CustomerId, SegmentId. The review priority is SegmentId ascending, then Id ascending.

### I-TS-TIES-B08 · Basic

**Task** A repeatable line-by-line audit is needed for staff reporting structure. Use hr.Employees. Return these fields in sequence — Id, HiredOn, LeftOn. The review priority is LeftOn latest first (NULLs last), then Id ascending.

### I-TS-TIES-B09 · Basic

**Task** A repeatable line-by-line audit is needed for service correspondence. Use support.Messages. Return these fields in sequence — Id, TicketId, FromAgent. The review priority is FromAgent ascending, then Id descending.

### I-TS-TIES-B10 · Basic

**Task** A repeatable line-by-line audit is needed for campaign participation. Use marketing.Interactions. Return these fields in sequence — Id, CustomerId, CampaignId. The review priority is CampaignId ascending, then Id ascending.

## Intermediate

### I-TS-TIES-I01 · Intermediate

**Task** A deterministic export for comparing two runs is needed for payment acceptance. Use finance.Payments. Return these fields in sequence — Id, AttemptedAt, Amount, MethodId. The review priority is Amount ascending, then MethodId descending, then Id ascending.

### I-TS-TIES-I02 · Intermediate

**Task** A deterministic export for comparing two runs is needed for checkout conversion. Use sales.Carts. Return these fields in sequence — Id, ConvertedOrderId, CreatedAt, CustomerId. The review priority is CreatedAt latest first, then CustomerId ascending, then Id descending.

### I-TS-TIES-I03 · Intermediate

**Task** A deterministic export for comparing two runs is needed for returned merchandise. Use sales.Returns. Return these fields in sequence — Id, OrderId, ReceivedAt, Reason. The review priority is ReceivedAt earliest first, then Reason forward database collation order, then Id ascending.

### I-TS-TIES-I04 · Intermediate

**Task** A deterministic export for comparing two runs is needed for basket pricing behavior. Use sales.OrderItems. Return these fields in sequence — Id, VariantId, Discount, Qty. The review priority is Discount descending, then Qty ascending, then Id descending.

### I-TS-TIES-I05 · Intermediate

**Task** A deterministic export for comparing two runs is needed for membership lifecycle. Use sales.Subscriptions. Return these fields in sequence — Id, CustomerId, StartedAt, PlanId. The review priority is StartedAt earliest first, then PlanId descending, then Id ascending.

### I-TS-TIES-I06 · Intermediate

**Task** A deterministic export for comparing two runs is needed for assortment options. Use catalog.AttributeValues. Return these fields in sequence — Id, VariantId, AttributeId, OptionValue. The review priority is AttributeId ascending, then OptionValue forward database collation order, then Id ascending.

### I-TS-TIES-I07 · Intermediate

**Task** A deterministic export for comparing two runs is needed for regional credit coverage. Use core.Customers. Return these fields in sequence — Id, Nickname, MarketId, CreditLimit. The review priority is MarketId ascending, then CreditLimit descending (NULLs last), then Id ascending.

### I-TS-TIES-I08 · Intermediate

**Task** A deterministic export for comparing two runs is needed for inbound scheduling. Use inventory.PurchaseOrders. Return these fields in sequence — Id, SupplierId, ReceivedOn, WarehouseId. The review priority is ReceivedOn latest first, then WarehouseId ascending, then Id descending.

### I-TS-TIES-I09 · Intermediate

**Task** A deterministic export for comparing two runs is needed for rewards accrual. Use core.LoyaltyTransactions. Return these fields in sequence — Id, OrderId, Points, AccountId. The review priority is Points ascending, then AccountId ascending, then Id ascending.

### I-TS-TIES-I10 · Intermediate

**Task** A deterministic export for comparing two runs is needed for buyer lifecycle register. Use sales.Orders. Return these fields in sequence — Id, OrderedAt, Total, CustomerId. The review priority is Total descending, then CustomerId ascending, then Id descending.

## Advanced

### I-TS-TIES-A01 · Advanced

**Task** An exact replay of the intake queue is needed for sourcing lead times. Use inventory.Suppliers. Return these fields in sequence — Id, Label, MarketId, LeadDays. The review priority is MarketId ascending, then LeadDays descending, then Label forward database collation order, then Id descending.

### I-TS-TIES-A02 · Advanced

**Task** An exact replay of the intake queue is needed for checkout cancellations. Use sales.Cancellations. Return these fields in sequence — Id, OrderId, CancelledAt, Reason. The review priority is CancelledAt earliest first, then Reason forward database collation order, then OrderId ascending, then Id ascending.

### I-TS-TIES-A03 · Advanced

**Task** An exact replay of the intake queue is needed for promotion terms. Use marketing.Coupons. Return these fields in sequence — Id, Code, PercentOff, CampaignId. The review priority is PercentOff ascending, then CampaignId descending, then Code forward database collation order, then Id descending.

### I-TS-TIES-A04 · Advanced

**Task** An exact replay of the intake queue is needed for product feedback. Use catalog.Reviews. Return these fields in sequence — Id, OrderItemId, SubmittedAt, Rating. The review priority is SubmittedAt latest first, then Rating ascending, then OrderItemId descending, then Id ascending.

### I-TS-TIES-A05 · Advanced

**Task** An exact replay of the intake queue is needed for catalog repricing. Use catalog.PriceHistory. Return these fields in sequence — Id, ProductId, EffectiveOn, UnitPrice. The review priority is EffectiveOn earliest first, then UnitPrice ascending, then ProductId ascending, then Id ascending.

### I-TS-TIES-A06 · Advanced

**Task** An exact replay of the intake queue is needed for invoice issue audit. Use finance.Invoices. Return these fields in sequence — Id, OrderId, IssuedAt, Amount. The review priority is IssuedAt latest first, then Amount ascending, then OrderId descending, then Id ascending.

### I-TS-TIES-A07 · Advanced

**Task** An exact replay of the intake queue is needed for merchandise classification. Use catalog.Products. Return these fields in sequence — Id, Label, BrandId, CategoryId. The review priority is BrandId ascending, then CategoryId descending, then Label forward database collation order, then Id descending.

### I-TS-TIES-A08 · Advanced

**Task** An exact replay of the intake queue is needed for category hierarchy. Use catalog.Categories. Return these fields in sequence — Id, Label, ParentId. The review priority is ParentId ascending (NULLs first), then Label forward database collation order, then Id ascending.

### I-TS-TIES-A09 · Advanced

**Task** An exact replay of the intake queue is needed for order milestones. Use sales.StatusHistory. Return these fields in sequence — Id, OrderId, ChangedAt, Status. The review priority is ChangedAt earliest first, then Status reverse database collation order, then OrderId ascending, then Id descending.

### I-TS-TIES-A10 · Advanced

**Task** An exact replay of the intake queue is needed for stock changes. Use inventory.Movements. Return these fields in sequence — Id, InventoryId, PostedAt, Reason. The review priority is PostedAt latest first, then Reason forward database collation order, then InventoryId descending, then Id ascending.

## Edge cases and logical traps

### I-TS-TIES-E01 · Edge cases and logical traps

**Task** A reproducible register despite equal first priorities is needed for market localization. Use core.Markets. Return these fields in sequence — Id, Country, ZoneName. The review priority is ZoneName forward database collation order, then Id ascending. Explain the effect on reproducibility of discarding the final priority.

### I-TS-TIES-E02 · Edge cases and logical traps

**Task** A reproducible register despite equal first priorities is needed for basket composition. Use sales.CartItems. Return these fields in sequence — Id, CartId, VariantId. The review priority is VariantId descending, then Id ascending. Explain the effect on reproducibility of discarding the final priority.

### I-TS-TIES-E03 · Edge cases and logical traps

**Task** A reproducible register despite equal first priorities is needed for site replenishment policy. Use inventory.Inventory. Return these fields in sequence — Id, VariantId, OnHand. The review priority is OnHand ascending, then Id descending. Explain the effect on reproducibility of discarding the final priority.

### I-TS-TIES-E04 · Edge cases and logical traps

**Task** A reproducible register despite equal first priorities is needed for source quality. Use staging.RawRecords. Return these fields in sequence — Id, ExternalId, RawCustomer. The review priority is RawCustomer forward database collation order (NULLs first), then Id ascending. Explain the effect on reproducibility of discarding the final priority.

### I-TS-TIES-E05 · Edge cases and logical traps

**Task** A reproducible register despite equal first priorities is needed for exchange rate coverage. Use finance.ExchangeRates. Return these fields in sequence — Id, UnitsPerUSD, EffectiveOn. The review priority is EffectiveOn earliest first, then Id descending. Explain the effect on reproducibility of discarding the final priority.

### I-TS-TIES-E06 · Edge cases and logical traps

**Task** A reproducible register despite equal first priorities is needed for support ownership. Use support.Tickets. Return these fields in sequence — Id, OpenedAt, Subject. The review priority is Subject reverse database collation order, then Id ascending. Explain the effect on reproducibility of discarding the final priority.

### I-TS-TIES-E07 · Edge cases and logical traps

**Task** A reproducible register despite equal first priorities is needed for delivery coverage. Use core.Addresses. Return these fields in sequence — Id, CustomerId, MarketId. The review priority is MarketId ascending, then Id ascending. Explain the effect on reproducibility of discarding the final priority.

### I-TS-TIES-E08 · Edge cases and logical traps

**Task** A reproducible register despite equal first priorities is needed for application telemetry. Use analytics.AppEvents. Return these fields in sequence — Id, OccurredAt, CustomerId. The review priority is CustomerId descending (NULLs last), then Id ascending. Explain the effect on reproducibility of discarding the final priority.

### I-TS-TIES-E09 · Edge cases and logical traps

**Task** A reproducible register despite equal first priorities is needed for carrier service review. Use logistics.Shipments. Return these fields in sequence — Id, ShippedAt, PromisedAt. The review priority is PromisedAt earliest first, then Id descending. Explain the effect on reproducibility of discarding the final priority.

### I-TS-TIES-E10 · Edge cases and logical traps

**Task** A reproducible register despite equal first priorities is needed for risk review. Use support.FraudAlerts. Return these fields in sequence — Id, PaymentId, RaisedAt. The review priority is RaisedAt earliest first, then Id ascending. Explain the effect on reproducibility of discarding the final priority.
