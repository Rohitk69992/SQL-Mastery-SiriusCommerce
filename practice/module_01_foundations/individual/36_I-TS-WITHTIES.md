# 36 · TOP WITH TIES

**Assessment** · I-TS-WITHTIES

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

**Contract** · A cutoff group consists of all rows equal on the listed priority. Preserve the group even when it exceeds the nominal capacity. Peer order is free.

## Basic

### I-TS-WITHTIES-B01 · Basic

**Task** Basket contents — sales.CartItems. Each line belongs to one basket and one variant. Output — Id, VariantId, Qty, CartId. Priority — VariantId ascending. Cover position 50 and all preceding records. Keep the entire cutoff group.

### I-TS-WITHTIES-B02 · Basic

**Task** Voucher terms — marketing.Coupons. An offered discount need never be redeemed. Output — Id, PercentOff, CampaignId, Code. Priority — PercentOff ascending. Cover position 14 and all preceding records. Keep the entire cutoff group.

### I-TS-WITHTIES-B03 · Basic

**Task** Line pricing — sales.OrderItems. The recorded discount applies to a line, and unit price is frozen at checkout. Output — Id, UnitPrice, Qty, VariantId. Priority — UnitPrice ascending. Cover position 133 and all preceding records. Keep the entire cutoff group.

### I-TS-WITHTIES-B04 · Basic

**Task** Shift records — hr.Attendance. Only recorded shifts count as observations. Output — Id, EmployeeId, MinutesWorked, WorkDate. Priority — EmployeeId ascending. Cover position 34 and all preceding records. Keep the entire cutoff group.

### I-TS-WITHTIES-B05 · Basic

**Task** Service queue — support.Tickets. Keep unresolved and unassigned tickets in scope. Output — Id, ClosedAt, AgentId, Subject. Priority — ClosedAt earliest first (NULLs first). Cover position 1 and all preceding records. Keep the entire cutoff group.

### I-TS-WITHTIES-B06 · Basic

**Task** Product range — catalog.Products. Model records form the population, independent of SKU count. Output — Id, CategoryId, BrandId, Label. Priority — CategoryId ascending. Cover position 2 and all preceding records. Keep the entire cutoff group.

## Intermediate

### I-TS-WITHTIES-I01 · Intermediate

**Task** Inbound planning — inventory.PurchaseOrders. A purchase header can cover several intake lines. Output — Id, DueOn, WarehouseId, SupplierId. Priority — DueOn earliest first. Cover position 1,923 and all preceding records. Keep the entire cutoff group. Would an additional comparison on Id change eligibility here? Explain.

### I-TS-WITHTIES-I02 · Intermediate

**Task** Service transcript — support.Messages. A ticket may contribute multiple replies. Output — Id, Body, FromAgent, TicketId. Priority — Body reverse database collation order. Cover position 4 and all preceding records. Keep the entire cutoff group. Report the last admitted Body and whether it appears more than once in the result.

### I-TS-WITHTIES-I03 · Intermediate

**Task** Risk review — support.FraudAlerts. An alert is evidence of a flag only. Output — Id, Score, ReviewedBy, PaymentId. Priority — Score ascending. Cover position 3,000 and all preceding records. Keep the entire cutoff group. Give the number of places required beyond the nominal capacity, using the grid as evidence.

### I-TS-WITHTIES-I04 · Intermediate

**Task** Market coverage — core.Markets. Use registered markets irrespective of customer counts. Output — Id, ZoneName, CurrencyId, Country. Priority — ZoneName forward database collation order. Cover position 1 and all preceding records. Keep the entire cutoff group. Would moving a boundary peer earlier change which observations qualify?

### I-TS-WITHTIES-I05 · Intermediate

**Task** Withdrawals — sales.Cancellations. Each observation is a recorded cancellation. Output — Id, Reason, CancelledAt, OrderId. Priority — Reason reverse database collation order. Cover position 3 and all preceding records. Keep the entire cutoff group. Explain whether an extra record with the same cutoff priorities could displace an existing peer.

### I-TS-WITHTIES-I06 · Intermediate

**Task** Return intake — sales.Returns. Use return headers independent of refund amount. Output — Id, ReceivedAt, Reason, OrderId. Priority — ReceivedAt latest first. Cover position 3,523 and all preceding records. Keep the entire cutoff group. Could a recipient reconstruct a unique last row from the priorities alone?

## Advanced

### I-TS-WITHTIES-A01 · Advanced

**Task** Carrier scans — logistics.TrackingEvents. Use individual scans regardless of parcel count. Output — Id, ScannedAt, EventType, ShipmentId. Priority — ScannedAt latest first. Cover position 486 and all preceding records. Keep the entire cutoff group. Would an additional comparison on Id change eligibility here? Explain.

### I-TS-WITHTIES-A02 · Advanced

**Task** Currency history — finance.ExchangeRates. Rates express local units per USD. Output — Id, UnitsPerUSD, CurrencyId, EffectiveOn. Priority — UnitsPerUSD ascending. Cover position 79 and all preceding records. Keep the entire cutoff group. Report the last admitted UnitsPerUSD and whether it appears more than once in the result.

### I-TS-WITHTIES-A03 · Advanced

**Task** Issued bills — finance.Invoices. Invoice value belongs to the bill irrespective of the number of payments. Output — Id, IssuedAt, Amount, OrderId. Priority — IssuedAt earliest first. Cover position 4,890 and all preceding records. Keep the entire cutoff group. Give the number of places required beyond the nominal capacity, using the grid as evidence.

### I-TS-WITHTIES-A04 · Advanced

**Task** Customer profiles — core.Customers. Separate the profile grain from the buyer’s order history. Output — Id, JoinedAt, MarketId, Nickname. Priority — JoinedAt earliest first. Cover position 99 and all preceding records. Keep the entire cutoff group. Would moving a boundary peer earlier change which observations qualify?

### I-TS-WITHTIES-A05 · Advanced

**Task** Staff register — hr.Employees. A reporting assignment is part of an employee record. Output — Id, DepartmentId, ManagerId, LeftOn. Priority — DepartmentId descending. Cover position 645 and all preceding records. Keep the entire cutoff group. Explain whether an extra record with the same cutoff priorities could displace an existing peer.

### I-TS-WITHTIES-A06 · Advanced

**Task** Parcel handoff — logistics.Shipments. Each shipment carries its own delivery timeline. Output — Id, DeliveredAt, ProviderId, ShippedAt. Priority — DeliveredAt earliest first (NULLs first). Cover position 12,802 and all preceding records. Keep the entire cutoff group. Could a recipient reconstruct a unique last row from the priorities alone?

## Edge cases and logical traps

### I-TS-WITHTIES-E01 · Edge cases and logical traps

**Task** Warehouse postings — inventory.Movements. Preserve the posting grain even for consolidated dispatches. Output — Id, PostedAt, Reason, InventoryId. Priority — PostedAt earliest first. Cover position 3 and all preceding records. Keep the entire cutoff group. Would an additional comparison on Id change eligibility here? Explain.

### I-TS-WITHTIES-E02 · Edge cases and logical traps

**Task** Sourcing directory — inventory.Suppliers. The population is the supplier directory, independent of its product offers. Output — Id, LeadDays, MarketId, Label. Priority — LeadDays ascending. Cover position 31 and all preceding records. Keep the entire cutoff group. Report the last admitted LeadDays and whether it appears more than once in the result.

### I-TS-WITHTIES-E03 · Edge cases and logical traps

**Task** Basket conversion — sales.Carts. Include baskets without a purchase reference. Output — Id, CreatedAt, CustomerId, ConvertedOrderId. Priority — CreatedAt latest first. Cover position 1,352 and all preceding records. Keep the entire cutoff group. Give the number of places required beyond the nominal capacity, using the grid as evidence.

### I-TS-WITHTIES-E04 · Edge cases and logical traps

**Task** Processor activity — finance.PaymentTransactions. An authorization and a capture can relate to one tender. Output — Id, EventType, Amount, PaymentId. Priority — EventType forward database collation order. Cover position 2 and all preceding records. Keep the entire cutoff group. Would moving a boundary peer earlier change which observations qualify?

### I-TS-WITHTIES-E05 · Edge cases and logical traps

**Task** Import audit — staging.RawRecords. Keep invalid and padded input in its stored form. Output — Id, RawStatus, RawCustomer, ExternalId. Priority — RawStatus forward database collation order (NULLs first). Cover position 1 and all preceding records. Keep the entire cutoff group. Explain whether an extra record with the same cutoff priorities could displace an existing peer.

### I-TS-WITHTIES-E06 · Edge cases and logical traps

**Task** Catalog pricing — catalog.PriceHistory. Retain superseded quotes. Output — Id, ProductId, EffectiveOn, UnitPrice. Priority — ProductId ascending. Cover position 9 and all preceding records. Keep the entire cutoff group. Could a recipient reconstruct a unique last row from the priorities alone?
