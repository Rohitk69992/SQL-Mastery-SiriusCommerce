# 39 · OFFSET and FETCH

**Assessment** · I-TS-PAGE

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-PAGE-B01 · Basic

**Task** The promotion terms team needs a bounded report. Use marketing.Coupons. Return these fields in sequence — Id, PercentOff, CampaignId, Code. The review priority is PercentOff ascending, then Id descending. Provide page 1 at 4 rows per page. The first page is numbered 1. Do not wrap or pad a short page.

### I-TS-PAGE-B02 · Basic

**Task** The compensation review team needs a bounded report. Use hr.SalaryHistory. Return these fields in sequence — Id, AnnualUSD, EffectiveOn, EmployeeId. The review priority is AnnualUSD descending, then Id ascending. Provide page 2 at 7 rows per page. The first page is numbered 1. Do not wrap or pad a short page.

### I-TS-PAGE-B03 · Basic

**Task** The sourcing lead times team needs a bounded report. Use inventory.Suppliers. Return these fields in sequence — Id, MarketId, LeadDays, Label. The review priority is MarketId ascending, then Id ascending. Provide page 3 at 10 rows per page. The first page is numbered 1. Do not wrap or pad a short page.

### I-TS-PAGE-B04 · Basic

**Task** The risk review team needs a bounded report. Use support.FraudAlerts. Return these fields in sequence — Id, Score, ReviewedBy, PaymentId. The review priority is Score descending, then Id descending. Provide page 4 at 12 rows per page. The first page is numbered 1. Do not wrap or pad a short page.

### I-TS-PAGE-B05 · Basic

**Task** The rewards accrual team needs a bounded report. Use core.LoyaltyTransactions. Return these fields in sequence — Id, Points, AccountId, OrderId. The review priority is Points ascending, then Id ascending. Provide page 1 at 25 rows per page. The first page is numbered 1. Do not wrap or pad a short page.

### I-TS-PAGE-B06 · Basic

**Task** The application telemetry team needs a bounded report. Use analytics.AppEvents. Return these fields in sequence — Id, CustomerId, EventType, OccurredAt. The review priority is CustomerId descending (NULLs last), then Id ascending. Provide page 2 at 32 rows per page. The first page is numbered 1. Do not wrap or pad a short page.

### I-TS-PAGE-B07 · Basic

**Task** The regional credit coverage team needs a bounded report. Use core.Customers. Return these fields in sequence — Id, JoinedAt, MarketId, Nickname. The review priority is JoinedAt earliest first, then Id descending. Provide page 3 at 50 rows per page. The first page is numbered 1. Do not wrap or pad a short page.

### I-TS-PAGE-B08 · Basic

**Task** The support ownership team needs a bounded report. Use support.Tickets. Return these fields in sequence — Id, AgentId, ClosedAt, Subject. The review priority is AgentId descending (NULLs last), then Id ascending. Provide page 4 at 100 rows per page. The first page is numbered 1. Do not wrap or pad a short page.

### I-TS-PAGE-B09 · Basic

**Task** The membership lifecycle team needs a bounded report. Use sales.Subscriptions. Return these fields in sequence — Id, EndedAt, PlanId, CustomerId. The review priority is EndedAt earliest first (NULLs first), then Id ascending. Provide page 1 at 15 rows per page. The first page is numbered 1. Do not wrap or pad a short page.

### I-TS-PAGE-B10 · Basic

**Task** The source quality team needs a bounded report. Use staging.RawRecords. Return these fields in sequence — Id, RawStatus, RawCustomer, ExternalId. The review priority is RawStatus reverse database collation order (NULLs last), then Id descending. Provide page 2 at 20 rows per page. The first page is numbered 1. Do not wrap or pad a short page.

## Intermediate

### I-TS-PAGE-I01 · Intermediate

**Task** The returned merchandise team needs a bounded report. Use sales.Returns. Return these fields in sequence — Id, ReceivedAt, Reason, OrderId. The review priority is ReceivedAt earliest first, then Reason reverse database collation order, then Id ascending. The previous transfer ended after 31 rows. Supply the next 4 records with no overlap. Do not wrap or pad a short page.

### I-TS-PAGE-I02 · Intermediate

**Task** The basket composition team needs a bounded report. Use sales.CartItems. Return these fields in sequence — Id, VariantId, Qty, CartId. The review priority is VariantId descending, then Qty ascending, then Id ascending. The previous transfer ended after 34 rows. Supply the next 7 records with no overlap. Do not wrap or pad a short page.

### I-TS-PAGE-I03 · Intermediate

**Task** The payment acceptance team needs a bounded report. Use finance.Payments. Return these fields in sequence — Id, AttemptedAt, MethodId, Amount. The review priority is AttemptedAt earliest first, then MethodId descending, then Id descending. The previous transfer ended after 37 rows. Supply the next 10 records with no overlap. Do not wrap or pad a short page.

### I-TS-PAGE-I04 · Intermediate

**Task** The stock changes team needs a bounded report. Use inventory.Movements. Return these fields in sequence — Id, PostedAt, Reason, InventoryId. The review priority is PostedAt latest first, then Reason forward database collation order, then Id ascending. The previous transfer ended after 40 rows. Supply the next 12 records with no overlap. Do not wrap or pad a short page.

### I-TS-PAGE-I05 · Intermediate

**Task** The service correspondence team needs a bounded report. Use support.Messages. Return these fields in sequence — Id, TicketId, FromAgent, SentAt. The review priority is TicketId ascending, then FromAgent descending, then Id ascending. The previous transfer ended after 43 rows. Supply the next 25 records with no overlap. Do not wrap or pad a short page.

### I-TS-PAGE-I06 · Intermediate

**Task** The category hierarchy team needs a bounded report. Use catalog.Categories. Return these fields in sequence — Id, ParentId, Label. The review priority is ParentId descending (NULLs last), then Label forward database collation order, then Id descending. The previous transfer ended after 46 rows. Supply the next 32 records with no overlap. Do not wrap or pad a short page.

### I-TS-PAGE-I07 · Intermediate

**Task** The segment migration team needs a bounded report. Use core.SegmentHistory. Return these fields in sequence — Id, ValidFrom, SegmentId, CustomerId. The review priority is ValidFrom earliest first, then SegmentId descending, then Id ascending. The previous transfer ended after 49 rows. Supply the next 50 records with no overlap. Do not wrap or pad a short page.

### I-TS-PAGE-I08 · Intermediate

**Task** The invoice issue audit team needs a bounded report. Use finance.Invoices. Return these fields in sequence — Id, Amount, IssuedAt, OrderId. The review priority is Amount descending, then IssuedAt earliest first, then Id ascending. The previous transfer ended after 52 rows. Supply the next 100 records with no overlap. Do not wrap or pad a short page.

### I-TS-PAGE-I09 · Intermediate

**Task** The shift attendance patterns team needs a bounded report. Use hr.Attendance. Return these fields in sequence — Id, EmployeeId, MinutesWorked, WorkDate. The review priority is EmployeeId ascending, then MinutesWorked descending, then Id descending. The previous transfer ended after 55 rows. Supply the next 15 records with no overlap. Do not wrap or pad a short page.

### I-TS-PAGE-I10 · Intermediate

**Task** The product feedback team needs a bounded report. Use catalog.Reviews. Return these fields in sequence — Id, SubmittedAt, Rating, OrderItemId. The review priority is SubmittedAt latest first, then Rating ascending, then Id ascending. The previous transfer ended after 58 rows. Supply the next 20 records with no overlap. Do not wrap or pad a short page.

## Advanced

### I-TS-PAGE-A01 · Advanced

**Task** The processor audit team needs a bounded report. Use finance.PaymentTransactions. Return these fields in sequence — Id, OccurredAt, EventType, PaymentId. The review priority is OccurredAt earliest first, then Id ascending. An earlier run retained exactly 15373 rows. Resume at position 15374 and stop at position 15377, inclusive. Split equal first-priority groups when necessary. Do not wrap or pad a short page.

### I-TS-PAGE-A02 · Advanced

**Task** The checkout cancellations team needs a bounded report. Use sales.Cancellations. Return these fields in sequence — Id, CancelledAt, Reason, OrderId. The review priority is CancelledAt latest first, then Id descending. An earlier run retained exactly 7651 rows. Resume at position 7652 and stop at position 7658, inclusive. Split equal first-priority groups when necessary. Do not wrap or pad a short page.

### I-TS-PAGE-A03 · Advanced

**Task** The procurement quotes team needs a bounded report. Use inventory.SupplierProducts. Return these fields in sequence — Id, SupplierId, UnitCost, ProductId. The review priority is SupplierId ascending, then Id ascending. An earlier run retained exactly 81 rows. Resume at position 82 and stop at position 91, inclusive. Split equal first-priority groups when necessary. Do not wrap or pad a short page.

### I-TS-PAGE-A04 · Advanced

**Task** The buyer lifecycle register team needs a bounded report. Use sales.Orders. Return these fields in sequence — Id, OrderedAt, CustomerId, Total. The review priority is OrderedAt earliest first, then Id descending. An earlier run retained exactly 12738 rows. Resume at position 12739 and stop at position 12750, inclusive. Split equal first-priority groups when necessary. Do not wrap or pad a short page.

### I-TS-PAGE-A05 · Advanced

**Task** The carrier service review team needs a bounded report. Use logistics.Shipments. Return these fields in sequence — Id, ShippedAt, ProviderId, PromisedAt. The review priority is ShippedAt earliest first, then Id ascending. An earlier run retained exactly 3836 rows. Resume at position 3837 and stop at position 3861, inclusive. Split equal first-priority groups when necessary. Do not wrap or pad a short page.

### I-TS-PAGE-A06 · Advanced

**Task** The inbound scheduling team needs a bounded report. Use inventory.PurchaseOrders. Return these fields in sequence — Id, DueOn, WarehouseId, SupplierId. The review priority is DueOn earliest first, then Id descending. An earlier run retained exactly 1273 rows. Resume at position 1274 and stop at position 1305, inclusive. Split equal first-priority groups when necessary. Do not wrap or pad a short page.

### I-TS-PAGE-A07 · Advanced

**Task** The delivery coverage team needs a bounded report. Use core.Addresses. Return these fields in sequence — Id, MarketId, IsPrimary, CustomerId. The review priority is MarketId descending, then Id ascending. An earlier run retained exactly 36023 rows. Resume at position 36024 and stop at position 36073, inclusive. Split equal first-priority groups when necessary. Do not wrap or pad a short page.

### I-TS-PAGE-A08 · Advanced

**Task** The assortment options team needs a bounded report. Use catalog.AttributeValues. Return these fields in sequence — Id, VariantId, AttributeId, OptionValue. The review priority is VariantId ascending, then Id descending. An earlier run retained exactly 4 rows. Resume at position 5 and stop at position 104, inclusive. Split equal first-priority groups when necessary. Do not wrap or pad a short page.

### I-TS-PAGE-A09 · Advanced

**Task** The exchange rate coverage team needs a bounded report. Use finance.ExchangeRates. Return these fields in sequence — Id, CurrencyId, EffectiveOn, UnitsPerUSD. The review priority is CurrencyId descending, then Id ascending. An earlier run retained exactly 1 rows. Resume at position 2 and stop at position 16, inclusive. Split equal first-priority groups when necessary. Do not wrap or pad a short page.

### I-TS-PAGE-A10 · Advanced

**Task** The basket pricing behavior team needs a bounded report. Use sales.OrderItems. Return these fields in sequence — Id, VariantId, Qty, UnitPrice. The review priority is VariantId ascending, then Id descending. An earlier run retained exactly 582 rows. Resume at position 583 and stop at position 602, inclusive. Split equal first-priority groups when necessary. Do not wrap or pad a short page.

## Edge cases and logical traps

### I-TS-PAGE-E01 · Edge cases and logical traps

**Task** The site replenishment policy team needs a bounded report. Use inventory.Inventory. Return these fields in sequence — Id, OnHand, WarehouseId, VariantId. The review priority is OnHand ascending, then WarehouseId descending, then Id descending. The requested slice starts after 24,000 records and has capacity 4. If it starts past the end, return the empty result with the requested headings. Do not wrap or pad a short page.

### I-TS-PAGE-E02 · Edge cases and logical traps

**Task** The checkout conversion team needs a bounded report. Use sales.Carts. Return these fields in sequence — Id, CreatedAt, CustomerId, ConvertedOrderId. The review priority is CreatedAt latest first, then CustomerId ascending, then Id ascending. The requested slice starts after 9,676 records and has capacity 7. If it starts past the end, return the empty result with the requested headings. Do not wrap or pad a short page.

### I-TS-PAGE-E03 · Edge cases and logical traps

**Task** The market localization team needs a bounded report. Use core.Markets. Return these fields in sequence — Id, ZoneName, CurrencyId, Country. The review priority is ZoneName forward database collation order, then CurrencyId descending, then Id ascending. The requested slice starts after 1 records and has capacity 10. If it starts past the end, return the empty result with the requested headings. Do not wrap or pad a short page.

### I-TS-PAGE-E04 · Edge cases and logical traps

**Task** The campaign participation team needs a bounded report. Use marketing.Interactions. Return these fields in sequence — Id, OccurredAt, EventType, CustomerId. The review priority is OccurredAt latest first, then EventType forward database collation order, then Id descending. The requested slice starts after 500,001 records and has capacity 12. If it starts past the end, return the empty result with the requested headings. Do not wrap or pad a short page.

### I-TS-PAGE-E05 · Edge cases and logical traps

**Task** The order milestones team needs a bounded report. Use sales.StatusHistory. Return these fields in sequence — Id, ChangedAt, Status, OrderId. The review priority is ChangedAt earliest first, then Status reverse database collation order, then Id ascending. The requested slice starts after 0 records and has capacity 25. If it starts past the end, return the empty result with the requested headings. Do not wrap or pad a short page.

### I-TS-PAGE-E06 · Edge cases and logical traps

**Task** The staff reporting structure team needs a bounded report. Use hr.Employees. Return these fields in sequence — Id, DepartmentId, ManagerId, LeftOn. The review priority is DepartmentId descending, then ManagerId ascending (NULLs first), then Id ascending. The requested slice starts after 4,968 records and has capacity 32. If it starts past the end, return the empty result with the requested headings. Do not wrap or pad a short page.

### I-TS-PAGE-E07 · Edge cases and logical traps

**Task** The merchandise classification team needs a bounded report. Use catalog.Products. Return these fields in sequence — Id, CategoryId, BrandId, Label. The review priority is CategoryId ascending, then BrandId descending, then Id descending. The requested slice starts after 19,998 records and has capacity 50. If it starts past the end, return the empty result with the requested headings. Do not wrap or pad a short page.

### I-TS-PAGE-E08 · Edge cases and logical traps

**Task** The marketing investment team needs a bounded report. Use marketing.Campaigns. Return these fields in sequence — Id, StartsOn, EndsOn, Label. The review priority is StartsOn latest first, then EndsOn earliest first, then Id ascending. The requested slice starts after 130 records and has capacity 100. If it starts past the end, return the empty result with the requested headings. Do not wrap or pad a short page.

### I-TS-PAGE-E09 · Edge cases and logical traps

**Task** The catalog repricing team needs a bounded report. Use catalog.PriceHistory. Return these fields in sequence — Id, UnitPrice, EffectiveOn, ProductId. The review priority is UnitPrice ascending, then EffectiveOn latest first, then Id ascending. The requested slice starts after 39,997 records and has capacity 15. If it starts past the end, return the empty result with the requested headings. Do not wrap or pad a short page.

### I-TS-PAGE-E10 · Edge cases and logical traps

**Task** The parcel tracking team needs a bounded report. Use logistics.TrackingEvents. Return these fields in sequence — Id, ScannedAt, EventType, ShipmentId. The review priority is ScannedAt latest first, then EventType forward database collation order, then Id descending. The requested slice starts after 15,981 records and has capacity 20. If it starts past the end, return the empty result with the requested headings. Do not wrap or pad a short page.
