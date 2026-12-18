# 36 · TOP WITH TIES

**Assessment** · I-TS-WITHTIES

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-WITHTIES-B01 · Basic

**Task** Equality at the cutoff takes precedence over capacity for basket composition. Use sales.CartItems. Return these fields in sequence — Id, VariantId, Qty, CartId. The review priority is VariantId ascending. The nominal shortlist contains 50 records. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted.

### I-TS-WITHTIES-B02 · Basic

**Task** Equality at the cutoff takes precedence over capacity for promotion terms. Use marketing.Coupons. Return these fields in sequence — Id, PercentOff, CampaignId, Code. The review priority is PercentOff ascending. The award line is at one-based position 14. Include the leading group through this line. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted.

### I-TS-WITHTIES-B03 · Basic

**Task** Equality at the cutoff takes precedence over capacity for basket pricing behavior. Use sales.OrderItems. Return these fields in sequence — Id, UnitPrice, Qty, VariantId. The review priority is UnitPrice ascending. The first 133 places define the qualifying cutoff. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted.

### I-TS-WITHTIES-B04 · Basic

**Task** Equality at the cutoff takes precedence over capacity for shift attendance patterns. Use hr.Attendance. Return these fields in sequence — Id, EmployeeId, MinutesWorked, WorkDate. The review priority is EmployeeId ascending. The initial capacity is 34, with overflow permitted solely for boundary peers. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted.

### I-TS-WITHTIES-B05 · Basic

**Task** Equality at the cutoff takes precedence over capacity for support ownership. Use support.Tickets. Return these fields in sequence — Id, ClosedAt, AgentId, Subject. The review priority is ClosedAt earliest first (NULLs first). The nominal shortlist contains 1 records. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted.

### I-TS-WITHTIES-B06 · Basic

**Task** Equality at the cutoff takes precedence over capacity for merchandise classification. Use catalog.Products. Return these fields in sequence — Id, CategoryId, BrandId, Label. The review priority is CategoryId ascending. The award line is at one-based position 2. Include the leading group through this line. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted.

## Intermediate

### I-TS-WITHTIES-I01 · Intermediate

**Task** Equality at the cutoff takes precedence over capacity for inbound scheduling. Use inventory.PurchaseOrders. Return these fields in sequence — Id, DueOn, WarehouseId, SupplierId. The review priority is DueOn earliest first. The first 1,923 places define the qualifying cutoff. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted.

### I-TS-WITHTIES-I02 · Intermediate

**Task** Equality at the cutoff takes precedence over capacity for service correspondence. Use support.Messages. Return these fields in sequence — Id, Body, FromAgent, TicketId. The review priority is Body reverse database collation order. The initial capacity is 4, with overflow permitted solely for boundary peers. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted.

### I-TS-WITHTIES-I03 · Intermediate

**Task** Equality at the cutoff takes precedence over capacity for risk review. Use support.FraudAlerts. Return these fields in sequence — Id, Score, ReviewedBy, PaymentId. The review priority is Score ascending. The nominal shortlist contains 3,000 records. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted.

### I-TS-WITHTIES-I04 · Intermediate

**Task** Equality at the cutoff takes precedence over capacity for market localization. Use core.Markets. Return these fields in sequence — Id, ZoneName, CurrencyId, Country. The review priority is ZoneName forward database collation order. The award line is at one-based position 1. Include the leading group through this line. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted.

### I-TS-WITHTIES-I05 · Intermediate

**Task** Equality at the cutoff takes precedence over capacity for checkout cancellations. Use sales.Cancellations. Return these fields in sequence — Id, Reason, CancelledAt, OrderId. The review priority is Reason reverse database collation order. The first 3 places define the qualifying cutoff. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted. Explain whether the final file can exceed the nominal size.

### I-TS-WITHTIES-I06 · Intermediate

**Task** Equality at the cutoff takes precedence over capacity for returned merchandise. Use sales.Returns. Return these fields in sequence — Id, ReceivedAt, Reason, OrderId. The review priority is ReceivedAt latest first. The initial capacity is 3,523, with overflow permitted solely for boundary peers. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted. Explain whether the final file can exceed the nominal size.

## Advanced

### I-TS-WITHTIES-A01 · Advanced

**Task** Equality at the cutoff takes precedence over capacity for parcel tracking. Use logistics.TrackingEvents. Return these fields in sequence — Id, ScannedAt, EventType, ShipmentId. The review priority is ScannedAt latest first. The nominal shortlist contains 486 records. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted. Explain whether the final file can exceed the nominal size.

### I-TS-WITHTIES-A02 · Advanced

**Task** Equality at the cutoff takes precedence over capacity for exchange rate coverage. Use finance.ExchangeRates. Return these fields in sequence — Id, UnitsPerUSD, CurrencyId, EffectiveOn. The review priority is UnitsPerUSD ascending. The award line is at one-based position 79. Include the leading group through this line. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted. Explain whether the final file can exceed the nominal size.

### I-TS-WITHTIES-A03 · Advanced

**Task** Equality at the cutoff takes precedence over capacity for invoice issue audit. Use finance.Invoices. Return these fields in sequence — Id, IssuedAt, Amount, OrderId. The review priority is IssuedAt earliest first. The first 4,890 places define the qualifying cutoff. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted. Explain whether the final file can exceed the nominal size.

### I-TS-WITHTIES-A04 · Advanced

**Task** Equality at the cutoff takes precedence over capacity for regional credit coverage. Use core.Customers. Return these fields in sequence — Id, JoinedAt, MarketId, Nickname. The review priority is JoinedAt earliest first. The initial capacity is 99, with overflow permitted solely for boundary peers. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted. Explain whether the final file can exceed the nominal size.

### I-TS-WITHTIES-A05 · Advanced

**Task** Equality at the cutoff takes precedence over capacity for staff reporting structure. Use hr.Employees. Return these fields in sequence — Id, DepartmentId, ManagerId, LeftOn. The review priority is DepartmentId descending. The nominal shortlist contains 645 records. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted. Explain whether the final file can exceed the nominal size.

### I-TS-WITHTIES-A06 · Advanced

**Task** Equality at the cutoff takes precedence over capacity for carrier service review. Use logistics.Shipments. Return these fields in sequence — Id, DeliveredAt, ProviderId, ShippedAt. The review priority is DeliveredAt earliest first (NULLs first). The award line is at one-based position 12,802. Include the leading group through this line. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted. Explain whether the final file can exceed the nominal size.

## Edge cases and logical traps

### I-TS-WITHTIES-E01 · Edge cases and logical traps

**Task** Equality at the cutoff takes precedence over capacity for stock changes. Use inventory.Movements. Return these fields in sequence — Id, PostedAt, Reason, InventoryId. The review priority is PostedAt earliest first. The first 3 places define the qualifying cutoff. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted. Explain whether the final file can exceed the nominal size.

### I-TS-WITHTIES-E02 · Edge cases and logical traps

**Task** Equality at the cutoff takes precedence over capacity for sourcing lead times. Use inventory.Suppliers. Return these fields in sequence — Id, LeadDays, MarketId, Label. The review priority is LeadDays ascending. The initial capacity is 31, with overflow permitted solely for boundary peers. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted. Explain whether the final file can exceed the nominal size.

### I-TS-WITHTIES-E03 · Edge cases and logical traps

**Task** Equality at the cutoff takes precedence over capacity for checkout conversion. Use sales.Carts. Return these fields in sequence — Id, CreatedAt, CustomerId, ConvertedOrderId. The review priority is CreatedAt latest first. The nominal shortlist contains 1,352 records. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted. Would using identity as an additional qualification criterion preserve the specified peer rule?

### I-TS-WITHTIES-E04 · Edge cases and logical traps

**Task** Equality at the cutoff takes precedence over capacity for processor audit. Use finance.PaymentTransactions. Return these fields in sequence — Id, EventType, Amount, PaymentId. The review priority is EventType forward database collation order. The award line is at one-based position 2. Include the leading group through this line. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted. Would using identity as an additional qualification criterion preserve the specified peer rule?

### I-TS-WITHTIES-E05 · Edge cases and logical traps

**Task** Equality at the cutoff takes precedence over capacity for source quality. Use staging.RawRecords. Return these fields in sequence — Id, RawStatus, RawCustomer, ExternalId. The review priority is RawStatus forward database collation order (NULLs first). The first position defines the qualifying cutoff. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted. Would using identity as an additional qualification criterion preserve the specified peer rule?

### I-TS-WITHTIES-E06 · Edge cases and logical traps

**Task** Equality at the cutoff takes precedence over capacity for catalog repricing. Use catalog.PriceHistory. Return these fields in sequence — Id, ProductId, EffectiveOn, UnitPrice. The review priority is ProductId ascending. The initial capacity is 9, with overflow permitted solely for boundary peers. Include every additional row level with the final qualifying value. Ordering inside a tied group is unrestricted. Would using identity as an additional qualification criterion preserve the specified peer rule?
