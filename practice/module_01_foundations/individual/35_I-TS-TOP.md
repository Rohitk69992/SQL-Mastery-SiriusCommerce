# 35 · TOP

**Assessment** · I-TS-TOP

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-TOP-B01 · Basic

**Task** An export for exchange rate coverage has a hard row ceiling. A tie must not increase its size. Use finance.ExchangeRates. Return these fields in sequence — Id, CurrencyId, EffectiveOn, UnitsPerUSD. The review priority is CurrencyId ascending, then Id descending. Return at most the first 3 rows.

### I-TS-TOP-B02 · Basic

**Task** An export for basket pricing behavior has a hard row ceiling. A tie must not increase its size. Use sales.OrderItems. Return these fields in sequence — Id, Discount, Qty, VariantId. The review priority is Discount descending, then Id ascending. Return at most the first 6 rows.

### I-TS-TOP-B03 · Basic

**Task** An export for site replenishment policy has a hard row ceiling. A tie must not increase its size. Use inventory.Inventory. Return these fields in sequence — Id, OnHand, WarehouseId, VariantId. The review priority is OnHand descending, then Id descending. Return at most the first 10 rows.

### I-TS-TOP-B04 · Basic

**Task** An export for checkout conversion has a hard row ceiling. A tie must not increase its size. Use sales.Carts. Return these fields in sequence — Id, CreatedAt, CustomerId, ConvertedOrderId. The review priority is CreatedAt latest first, then Id ascending. Return at most the first 15 rows.

### I-TS-TOP-B05 · Basic

**Task** An export for market localization has a hard row ceiling. A tie must not increase its size. Use core.Markets. Return these fields in sequence — Id, ZoneName, CurrencyId, Country. The review priority is ZoneName forward database collation order, then Id descending. Return at most the first 7 rows.

### I-TS-TOP-B06 · Basic

**Task** An export for campaign participation has a hard row ceiling. A tie must not increase its size. Use marketing.Interactions. Return these fields in sequence — Id, EventType, CampaignId, CustomerId. The review priority is EventType forward database collation order, then Id ascending. Return only the first row.

### I-TS-TOP-B07 · Basic

**Task** An export for order milestones has a hard row ceiling. A tie must not increase its size. Use sales.StatusHistory. Return these fields in sequence — Id, ChangedAt, Status, OrderId. The review priority is ChangedAt latest first, then Id descending. Return at most the first 9 rows.

### I-TS-TOP-B08 · Basic

**Task** An export for staff reporting structure has a hard row ceiling. A tie must not increase its size. Use hr.Employees. Return these fields in sequence — Id, HiredOn, DepartmentId, LeftOn. The review priority is HiredOn earliest first, then Id ascending. Return at most the first 4 rows.

### I-TS-TOP-B09 · Basic

**Task** An export for merchandise classification has a hard row ceiling. A tie must not increase its size. Use catalog.Products. Return these fields in sequence — Id, CategoryId, BrandId, Label. The review priority is CategoryId ascending, then Id descending. Return at most the first 12 rows.

### I-TS-TOP-B10 · Basic

**Task** An export for marketing investment has a hard row ceiling. A tie must not increase its size. Use marketing.Campaigns. Return these fields in sequence — Id, StartsOn, EndsOn, Label. The review priority is StartsOn earliest first, then Id ascending. Return at most the first 8 rows.

## Intermediate

### I-TS-TOP-I01 · Intermediate

**Task** Apply a proportional review budget to catalog repricing without expanding boundary ties. Use catalog.PriceHistory. Return these fields in sequence — Id, ProductId, EffectiveOn, UnitPrice. The review priority is ProductId ascending, then Id descending. Take the first 0.25% of all records, rounding any fractional row up.

### I-TS-TOP-I02 · Intermediate

**Task** Apply a proportional review budget to parcel tracking without expanding boundary ties. Use logistics.TrackingEvents. Return these fields in sequence — Id, ScannedAt, EventType, ShipmentId. The review priority is ScannedAt latest first, then Id ascending. Take the first 1.5% of all records, rounding any fractional row up.

### I-TS-TOP-I03 · Intermediate

**Task** Apply a proportional review budget to promotion terms without expanding boundary ties. Use marketing.Coupons. Return these fields in sequence — Id, PercentOff, CampaignId, Code. The review priority is PercentOff ascending, then Id descending. Take the first 2.75% of all records, rounding any fractional row up.

### I-TS-TOP-I04 · Intermediate

**Task** Apply a proportional review budget to compensation review without expanding boundary ties. Use hr.SalaryHistory. Return these fields in sequence — Id, AnnualUSD, EffectiveOn, EmployeeId. The review priority is AnnualUSD ascending, then Id ascending. Take the first 10% of all records, rounding any fractional row up.

### I-TS-TOP-I05 · Intermediate

**Task** Apply a proportional review budget to sourcing lead times without expanding boundary ties. Use inventory.Suppliers. Return these fields in sequence — Id, MarketId, LeadDays, Label. The review priority is MarketId ascending, then Id descending. Take the first 12.5% of all records, rounding any fractional row up.

### I-TS-TOP-I06 · Intermediate

**Task** Apply a proportional review budget to risk review without expanding boundary ties. Use support.FraudAlerts. Return these fields in sequence — Id, Score, ReviewedBy, PaymentId. The review priority is Score ascending, then Id ascending. Take the first 5% of all records, rounding any fractional row up.

### I-TS-TOP-I07 · Intermediate

**Task** Apply a proportional review budget to rewards accrual without expanding boundary ties. Use core.LoyaltyTransactions. Return these fields in sequence — Id, Points, AccountId, OrderId. The review priority is Points ascending, then Id descending. Take the first 3.125% of all records, rounding any fractional row up.

### I-TS-TOP-I08 · Intermediate

**Task** Apply a proportional review budget to application telemetry without expanding boundary ties. Use analytics.AppEvents. Return these fields in sequence — Id, CustomerId, EventType, OccurredAt. The review priority is CustomerId ascending (NULLs first), then Id ascending. Take the first 8.5% of all records, rounding any fractional row up.

### I-TS-TOP-I09 · Intermediate

**Task** Apply a proportional review budget to regional credit coverage without expanding boundary ties. Use core.Customers. Return these fields in sequence — Id, JoinedAt, MarketId, Nickname. The review priority is JoinedAt earliest first, then Id descending. Take the first 15% of all records, rounding any fractional row up.

### I-TS-TOP-I10 · Intermediate

**Task** Apply a proportional review budget to support ownership without expanding boundary ties. Use support.Tickets. Return these fields in sequence — Id, AgentId, ClosedAt, Subject. The review priority is AgentId ascending (NULLs first), then Id ascending. Take the first 0.5% of all records, rounding any fractional row up.

## Advanced

### I-TS-TOP-A01 · Advanced

**Task** An export for membership lifecycle has a hard row ceiling. A tie must not increase its size. Use sales.Subscriptions. Return these fields in sequence — Id, EndedAt, PlanId, CustomerId. The review priority is EndedAt latest first (NULLs last), then PlanId ascending, then Id descending. Return at most the first 3 rows.

### I-TS-TOP-A02 · Advanced

**Task** An export for source quality has a hard row ceiling. A tie must not increase its size. Use staging.RawRecords. Return these fields in sequence — Id, RawStatus, RawCustomer, ExternalId. The review priority is RawStatus reverse database collation order (NULLs last), then RawCustomer reverse database collation order (NULLs last), then Id ascending. Return at most the first 6 rows.

### I-TS-TOP-A03 · Advanced

**Task** An export for returned merchandise has a hard row ceiling. A tie must not increase its size. Use sales.Returns. Return these fields in sequence — Id, ReceivedAt, Reason, OrderId. The review priority is ReceivedAt latest first, then Reason forward database collation order, then Id descending. Return at most the first 10 rows.

### I-TS-TOP-A04 · Advanced

**Task** An export for basket composition has a hard row ceiling. A tie must not increase its size. Use sales.CartItems. Return these fields in sequence — Id, VariantId, Qty, CartId. The review priority is VariantId ascending, then Qty descending, then Id ascending. Return at most the first 15 rows.

### I-TS-TOP-A05 · Advanced

**Task** An export for payment acceptance has a hard row ceiling. A tie must not increase its size. Use finance.Payments. Return these fields in sequence — Id, AttemptedAt, MethodId, Amount. The review priority is AttemptedAt earliest first, then MethodId ascending, then Id descending. Return at most the first 7 rows.

### I-TS-TOP-A06 · Advanced

**Task** An export for stock changes has a hard row ceiling. A tie must not increase its size. Use inventory.Movements. Return these fields in sequence — Id, PostedAt, Reason, InventoryId. The review priority is PostedAt earliest first, then Reason reverse database collation order, then Id ascending. Return only the first row.

### I-TS-TOP-A07 · Advanced

**Task** An export for service correspondence has a hard row ceiling. A tie must not increase its size. Use support.Messages. Return these fields in sequence — Id, TicketId, FromAgent, SentAt. The review priority is TicketId ascending, then FromAgent ascending, then Id descending. Return at most the first 9 rows.

### I-TS-TOP-A08 · Advanced

**Task** An export for category hierarchy has a hard row ceiling. A tie must not increase its size. Use catalog.Categories. Return these fields in sequence — Id, ParentId, Label. The review priority is ParentId ascending (NULLs first), then Label reverse database collation order, then Id ascending. Return at most the first 4 rows.

### I-TS-TOP-A09 · Advanced

**Task** An export for segment migration has a hard row ceiling. A tie must not increase its size. Use core.SegmentHistory. Return these fields in sequence — Id, ValidFrom, SegmentId, CustomerId. The review priority is ValidFrom earliest first, then SegmentId ascending, then Id descending. Return at most the first 12 rows.

### I-TS-TOP-A10 · Advanced

**Task** An export for invoice issue audit has a hard row ceiling. A tie must not increase its size. Use finance.Invoices. Return these fields in sequence — Id, Amount, IssuedAt, OrderId. The review priority is Amount ascending, then IssuedAt latest first, then Id ascending. Return at most the first 8 rows.

## Edge cases and logical traps

### I-TS-TOP-E01 · Edge cases and logical traps

**Task** An export for shift attendance patterns has a hard row ceiling. A tie must not increase its size. Use hr.Attendance. Return these fields in sequence — Id, EmployeeId, MinutesWorked, WorkDate. The review priority is EmployeeId ascending, then MinutesWorked ascending, then Id descending. Return at most the first 0 rows.

### I-TS-TOP-E02 · Edge cases and logical traps

**Task** Apply a proportional review budget to product feedback without expanding boundary ties. Use catalog.Reviews. Return these fields in sequence — Id, SubmittedAt, Rating, OrderItemId. The review priority is SubmittedAt earliest first, then Rating descending, then Id ascending. Take the first 1.5% of all records, rounding any fractional row up.

### I-TS-TOP-E03 · Edge cases and logical traps

**Task** An export for processor audit has a hard row ceiling. A tie must not increase its size. Use finance.PaymentTransactions. Return these fields in sequence — Id, OccurredAt, EventType, PaymentId. The review priority is OccurredAt earliest first, then EventType forward database collation order, then Id descending. Return at most the first 500 rows.

### I-TS-TOP-E04 · Edge cases and logical traps

**Task** An export for checkout cancellations has a hard row ceiling. A tie must not increase its size. Use sales.Cancellations. Return these fields in sequence — Id, CancelledAt, Reason, OrderId. The review priority is CancelledAt latest first, then Reason reverse database collation order, then Id ascending. Return at most the first 500 rows.

### I-TS-TOP-E05 · Edge cases and logical traps

**Task** An export for procurement quotes has a hard row ceiling. A tie must not increase its size. Use inventory.SupplierProducts. Return these fields in sequence — Id, SupplierId, UnitCost, ProductId. The review priority is SupplierId ascending, then UnitCost ascending, then Id descending. Return at most the first 81 rows.

### I-TS-TOP-E06 · Edge cases and logical traps

**Task** Apply a proportional review budget to buyer lifecycle register without expanding boundary ties. Use sales.Orders. Return these fields in sequence — Id, OrderedAt, CustomerId, Total. The review priority is OrderedAt earliest first, then CustomerId descending, then Id ascending. Take the first 5% of all records, rounding any fractional row up.

### I-TS-TOP-E07 · Edge cases and logical traps

**Task** An export for carrier service review has a hard row ceiling. A tie must not increase its size. Use logistics.Shipments. Return these fields in sequence — Id, ShippedAt, ProviderId, PromisedAt. The review priority is ShippedAt earliest first, then ProviderId ascending, then Id descending. Return at most the first 500 rows.

### I-TS-TOP-E08 · Edge cases and logical traps

**Task** An export for inbound scheduling has a hard row ceiling. A tie must not increase its size. Use inventory.PurchaseOrders. Return these fields in sequence — Id, DueOn, WarehouseId, SupplierId. The review priority is DueOn earliest first, then WarehouseId descending, then Id ascending. Return at most the first 500 rows.

### I-TS-TOP-E09 · Edge cases and logical traps

**Task** An export for delivery coverage has a hard row ceiling. A tie must not increase its size. Use core.Addresses. Return these fields in sequence — Id, MarketId, IsPrimary, CustomerId. The review priority is MarketId descending, then IsPrimary ascending, then Id descending. Return at most the first 500 rows.

### I-TS-TOP-E10 · Edge cases and logical traps

**Task** Apply a proportional review budget to assortment options without expanding boundary ties. Use catalog.AttributeValues. Return these fields in sequence — Id, VariantId, AttributeId, OptionValue. The review priority is VariantId ascending, then AttributeId descending, then Id ascending. Take the first 0.5% of all records, rounding any fractional row up.
