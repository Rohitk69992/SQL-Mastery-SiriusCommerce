# 24 · Column aliases

**Assessment** · I-TS-ALIAS

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-ALIAS-B01 · Basic

**Task** Name the checkout amount for an English-language statement. Use sales.Orders. Return Total labeled “Order value”.

### I-TS-ALIAS-B02 · Basic

**Task** Separate the printable name from the delivery contact in a mail merge. Use core.Customers. Return FullName labeled “Recipient”, then Email labeled “Email address”.

### I-TS-ALIAS-B03 · Basic

**Task** Make the worker and supervisor roles unambiguous. Use hr.Employees. Return Id labeled “Staff number”, then ManagerId labeled “Reports to”.

### I-TS-ALIAS-B04 · Basic

**Task** Use separate shelf and replenishment labels on the stock card. Use inventory.Inventory. Return OnHand labeled “Units available”, then ReorderPoint labeled “Restock threshold”.

### I-TS-ALIAS-B05 · Basic

**Task** The model name appears under a consumer heading and the internal brand code retains its original heading. Use catalog.Products. Return Label labeled “Product”, then BrandId.

## Intermediate

### I-TS-ALIAS-I01 · Intermediate

**Task** An international tender file needs units and timezone in its headings. Use finance.Payments. Return Amount labeled “Amount (USD)”, then AttemptedAt labeled “Attempt time (UTC)”.

### I-TS-ALIAS-I02 · Intermediate

**Task** Avoid suggesting that the line discount is a per-unit amount. Use sales.OrderItems. Return Discount labeled “Line discount”, then Qty labeled “Units”.

### I-TS-ALIAS-I03 · Intermediate

**Task** The receiving team wants its internal case reference to be visually distinct from the customer's explanation. Use sales.Returns. Return Id labeled “Return #”, then Reason labeled “Customer's reason”.

### I-TS-ALIAS-I04 · Intermediate

**Task** Make the difference between scheduled and observed events visible at a glance. Use logistics.Shipments. Return PromisedAt labeled “Due”, then DeliveredAt labeled “Arrived”.

### I-TS-ALIAS-I05 · Intermediate

**Task** The price feed requires a date-specific title for the start of validity. Use catalog.PriceHistory. Return ProductId labeled “Model”, then UnitPrice labeled “USD per unit”, then EffectiveOn labeled “Applies from”.

## Advanced

### I-TS-ALIAS-A01 · Advanced

**Task** Use precise role labels even when some cells are unassigned. Use support.Tickets. Return OrderId labeled “Related order”, then AgentId labeled “Assigned agent”, then ClosedAt labeled “Closure time”.

### I-TS-ALIAS-A02 · Advanced

**Task** A French payroll viewer requires accents and must identify annual rather than monthly amounts. Use hr.SalaryHistory. Return EmployeeId labeled “Employé”, then AnnualUSD labeled “Salaire annuel”.

### I-TS-ALIAS-A03 · Advanced

**Task** The receiving system treats the second column as an address identity and expects literal punctuation. Use core.Addresses. Return CustomerId labeled “Owner ID”, then Id labeled “Address.ID”.

### I-TS-ALIAS-A04 · Advanced

**Task** Flag offset retention in the display contract while keeping anonymous events. Use analytics.AppEvents. Return CustomerId labeled “Visitor”, then OccurredAt labeled “Instant + offset”, then EventType labeled “Action”.

### I-TS-ALIAS-A05 · Advanced

**Task** The accounting sheet reserves the first heading for an order, the second for the bill and the third for the face amount. Use finance.Invoices. Return OrderId labeled “Order”, then Id labeled “Invoice”, then Amount labeled “Face value”.

## Edge cases and logical traps

### I-TS-ALIAS-E01 · Edge cases and logical traps

**Task** A reviewer wants warning labels that identify values as source text, including malformed entries. Use staging.RawRecords. Return RawStatus labeled “Status (raw)”, then RawAmount labeled “Amount (raw)”.

### I-TS-ALIAS-E02 · Edge cases and logical traps

**Task** Use a literal percent symbol in the discount heading and keep future-valid codes. Use marketing.Coupons. Return PercentOff labeled “Discount %”, then ExpiresOn labeled “Valid through”.

### I-TS-ALIAS-E03 · Edge cases and logical traps

**Task** Present a question-like yes/no heading without altering the underlying flag. Use support.Messages. Return FromAgent labeled “Agent flag”, then Body labeled “Message text”.

### I-TS-ALIAS-E04 · Edge cases and logical traps

**Task** The currency board requires the quotation direction to remain explicit. Use finance.ExchangeRates. Return UnitsPerUSD labeled “Local units per USD”, then CurrencyId labeled “Currency key”.

### I-TS-ALIAS-E05 · Edge cases and logical traps

**Task** A display file needs both names in separate roles, even when the short label is empty or missing. Use core.Customers. Return Nickname labeled “Public name”, then FullName labeled “Registered name”.
