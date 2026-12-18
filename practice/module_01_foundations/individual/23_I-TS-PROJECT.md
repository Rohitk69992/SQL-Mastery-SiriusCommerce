# 23 · Column selection

**Assessment** · I-TS-PROJECT

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-PROJECT-B01 · Basic

**Task** Create a name-only mailing proof without email addresses or account identifiers. Use core.Customers. Return FullName.

### I-TS-PROJECT-B02 · Basic

**Task** Build a trace of checkout identifiers with their original timestamps. Use sales.Orders. Return Id, then OrderedAt.

### I-TS-PROJECT-B03 · Basic

**Task** Prepare a public model-release sheet without internal category numbers. Use catalog.Products. Return Label, then ReleasedOn.

### I-TS-PROJECT-B04 · Basic

**Task** The service desk reads the subject before the lookup number. Use support.Tickets. Return Subject, then Id.

### I-TS-PROJECT-B05 · Basic

**Task** Provide billing amounts keyed by the sale rather than the invoice number. Use finance.Invoices. Return OrderId, then Amount.

### I-TS-PROJECT-B06 · Basic

**Task** The site directory needs the regional reference before the friendly name. Use inventory.Warehouses. Return MarketId, then Label.

## Intermediate

### I-TS-PROJECT-I01 · Intermediate

**Task** A reconciliation file must retain the full line discount alongside quantity while withholding the unit price and variant. Source — sales.OrderItems. Return OrderId, Qty, Discount.

### I-TS-PROJECT-I02 · Intermediate

**Task** Build a reporting tree without employee names. A missing supervisor must leave the worker visible. Source — hr.Employees. Return ManagerId, Id, DepartmentId.

### I-TS-PROJECT-I03 · Intermediate

**Task** A pricing archive must keep dates that distinguish successive quotes for a product. Source — catalog.PriceHistory. Return ProductId, EffectiveOn, UnitPrice.

### I-TS-PROJECT-I04 · Intermediate

**Task** Capture attempted payment amounts and decisions without processor event detail. Retain every outcome. Source — finance.Payments. Return MethodId, OrderId, Amount, Status.

### I-TS-PROJECT-I05 · Intermediate

**Task** The payroll reader requires the calendar day first. Preserve zero-minute shifts. Source — hr.Attendance. Return WorkDate, EmployeeId, MinutesWorked.

### I-TS-PROJECT-I06 · Intermediate

**Task** Supply an address ownership audit without revealing street or postal text. Source — core.Addresses. Return Id, CustomerId, IsPrimary.

## Advanced

### I-TS-PROJECT-A01 · Advanced

**Task** Create a parcel timeline with a promise between dispatch and actual delivery. Explain why an absent delivery alone cannot establish lateness. Source — logistics.Shipments. Return TrackingCode, ShippedAt, PromisedAt, DeliveredAt.

### I-TS-PROJECT-A02 · Advanced

**Task** The sourcing sheet ends with the price for one unit. Explain what would be lost if only product and cost survived. Source — inventory.SupplierProducts. Return ProductId, SupplierId, UnitCost.

### I-TS-PROJECT-A03 · Advanced

**Task** A legacy importer reads the end before the start and locates the campaign in the final position. Explain how interchanging the date fields could pass a type check yet misrepresent the campaign. Source — marketing.Campaigns. Return EndsOn, StartsOn, Budget, Id.

### I-TS-PROJECT-A04 · Advanced

**Task** A warehouse journal must preserve the stock position, posting instant, business reason and signed change. State which distinction would disappear if two postings at the same position and time were displayed without their reasons. Source — inventory.Movements. Return InventoryId, PostedAt, Reason, QtyDelta.

### I-TS-PROJECT-A05 · Advanced

**Task** The membership archive needs previous assignments as well as recent ones. Explain why repeated customers alone need not indicate duplicate assignments. Source — core.SegmentHistory. Return CustomerId, ValidFrom, SegmentId.

### I-TS-PROJECT-A06 · Advanced

**Task** Link each credit to its payment and return while retaining its original sign. State why these records alone cannot establish gross sales. Source — finance.Refunds. Return PaymentId, ReturnId, RefundedAt, Amount.

## Edge cases and logical traps

### I-TS-PROJECT-E01 · Edge cases and logical traps

**Task** The audit retains incoming text exactly as received. Explain how identical input lines should appear when internal occurrence identity is omitted. Source — staging.RawRecords. Return ExternalId, RawDate, RawAmount.

### I-TS-PROJECT-E02 · Edge cases and logical traps

**Task** The credit desk needs nickname and limit beside the customer identity. Explain which different values might look alike in blank text cells. Source — core.Customers. Return Id, Nickname, CreditLimit.

### I-TS-PROJECT-E03 · Edge cases and logical traps

**Task** Keep original event offsets and anonymous activity without exposing payloads. Explain whether equal instants prove a duplicated event. Source — analytics.AppEvents. Return OccurredAt, EventType, CustomerId.

### I-TS-PROJECT-E04 · Edge cases and logical traps

**Task** The catalog export must include roots. Distinguish an absent parent reference from an absent category record. Source — catalog.Categories. Return Label, ParentId.

### I-TS-PROJECT-E05 · Edge cases and logical traps

**Task** A moderation feed carries only ratings and comment text. Explain whether a missing comment permits dropping the rating or merging two matching entries. Source — catalog.Reviews. Return Rating, Body.

### I-TS-PROJECT-E06 · Edge cases and logical traps

**Task** The contract archive places an optional endpoint before the start. State how an ongoing contract should appear without inventing a date. Source — sales.Subscriptions. Return EndedAt, StartedAt, Id.
