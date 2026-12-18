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

**Task** Show quantities and total discount at line grain without exposing unit prices. Use sales.OrderItems. Return OrderId, then Qty, then Discount.

### I-TS-PROJECT-I02 · Intermediate

**Task** Prepare a reporting hierarchy input without personal names or hire dates. Use hr.Employees. Return ManagerId, then Id, then DepartmentId.

### I-TS-PROJECT-I03 · Intermediate

**Task** Keep historical pricing intelligible by retaining the start date of each quote. Use catalog.PriceHistory. Return ProductId, then EffectiveOn, then UnitPrice.

### I-TS-PROJECT-I04 · Intermediate

**Task** Capture tender allocation and its decision without processor event detail. Use finance.Payments. Return MethodId, then OrderId, then Amount, then Status.

### I-TS-PROJECT-I05 · Intermediate

**Task** Supply payroll inputs with the calendar day as the first field, keeping zero-minute records. Use hr.Attendance. Return WorkDate, then EmployeeId, then MinutesWorked.

### I-TS-PROJECT-I06 · Intermediate

**Task** Identify saved address roles while withholding street and postal information. Use core.Addresses. Return Id, then CustomerId, then IsPrimary.

## Advanced

### I-TS-PROJECT-A01 · Advanced

**Task** Build a parcel timeline that preserves the difference between a promise and an actual delivery. Use logistics.Shipments. Return TrackingCode, then ShippedAt, then PromisedAt, then DeliveredAt.

### I-TS-PROJECT-A02 · Advanced

**Task** Prepare the product-first sourcing grid with every available supplier quote. Use inventory.SupplierProducts. Return ProductId, then SupplierId, then UnitCost.

### I-TS-PROJECT-A03 · Advanced

**Task** Match a legacy import that reads closing date before opening date and identifies each flight at the end. Use marketing.Campaigns. Return EndsOn, then StartsOn, then Budget, then Id.

### I-TS-PROJECT-A04 · Advanced

**Task** Give the ledger team a signed posting history that distinguishes simultaneous reasons. Use inventory.Movements. Return InventoryId, then PostedAt, then Reason, then QtyDelta.

### I-TS-PROJECT-A05 · Advanced

**Task** Preserve multiple effective memberships for the same buyer and place the segment after its start time. Use core.SegmentHistory. Return CustomerId, then ValidFrom, then SegmentId.

### I-TS-PROJECT-A06 · Advanced

**Task** Expose both sides of the refund reference and retain the original credit sign. Use finance.Refunds. Return PaymentId, then ReturnId, then RefundedAt, then Amount.

## Edge cases and logical traps

### I-TS-PROJECT-E01 · Edge cases and logical traps

**Task** Prepare a field audit with repeated external codes and invalid source forms left intact. Use staging.RawRecords. Return ExternalId, then RawDate, then RawAmount.

### I-TS-PROJECT-E02 · Edge cases and logical traps

**Task** Preserve the difference between unassigned and zero credit and between empty and missing nicknames. Use core.Customers. Return Id, then Nickname, then CreditLimit.

### I-TS-PROJECT-E03 · Edge cases and logical traps

**Task** Retain anonymous heartbeats, repeated instants and original offsets without exposing the payload. Use analytics.AppEvents. Return OccurredAt, then EventType, then CustomerId.

### I-TS-PROJECT-E04 · Edge cases and logical traps

**Task** Give the taxonomy team all families, including those without a parent reference. Use catalog.Categories. Return Label, then ParentId.

### I-TS-PROJECT-E05 · Edge cases and logical traps

**Task** Keep unreviewed text cells alongside scores even when many rows will look alike. Use catalog.Reviews. Return Rating, then Body.

### I-TS-PROJECT-E06 · Edge cases and logical traps

**Task** A legacy archive requires the optional end before the required start, followed by the contract identifier. Use sales.Subscriptions. Return EndedAt, then StartedAt, then Id.
