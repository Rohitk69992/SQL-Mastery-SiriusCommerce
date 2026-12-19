# Column aliases

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed.

## Basic

### Q001 — Orders · Order value

**Difficulty** · Basic

**Source** · `sales.Orders` · `Total decimal(19,2)`

**Problem** · Write a query. Name the checkout amount for an English-language statement. Return Total labeled “Order value”.

**Expected output** · Order value

### Q002 — Customers · Recipient

**Difficulty** · Basic

**Source** · `core.Customers` · `FullName nvarchar(100)` · `Email nvarchar(120)`

**Problem** · Write a query. Separate the printable name from the delivery contact in a mail merge. Return FullName labeled “Recipient”, then Email labeled “Email address”.

**Expected output** · Recipient → Email address

### Q003 — Employees · Staff number

**Difficulty** · Basic

**Source** · `hr.Employees` · `Id int` · `ManagerId int NULL`

**Problem** · Write a query. Make the worker and supervisor roles unambiguous. Return Id labeled “Staff number”, then ManagerId labeled “Reports to”.

**Expected output** · Staff number → Reports to

### Q004 — Inventory · Units available

**Difficulty** · Basic

**Source** · `inventory.Inventory` · `OnHand int` · `ReorderPoint int`

**Problem** · Write a query. Use separate shelf and replenishment labels on the stock card. Return OnHand labeled “Units available”, then ReorderPoint labeled “Restock threshold”.

**Expected output** · Units available → Restock threshold

### Q005 — Products · Product

**Difficulty** · Basic

**Source** · `catalog.Products` · `Label nvarchar(120)` · `BrandId int`

**Problem** · Write a query. The model name appears under a consumer heading and the internal brand code retains its original heading. Return Label labeled “Product”, then BrandId.

**Expected output** · Product → BrandId

## Intermediate

### Q006 — Payments · Amount (USD)

**Difficulty** · Intermediate

**Source** · `finance.Payments` · `Amount decimal(19,2)` · `AttemptedAt datetime2(0)`

**Problem** · Write a query. An international tender file needs units and timezone in its headings. Return Amount labeled “Amount (USD)”, then AttemptedAt labeled “Attempt time (UTC)”.

**Expected output** · Amount (USD) → Attempt time (UTC)

### Q007 — Order Items · Line discount

**Difficulty** · Intermediate

**Source** · `sales.OrderItems` · `Qty int` · `Discount decimal(19,2)`

**Problem** · Write a query. Avoid suggesting that the line discount is a per-unit amount. Return Discount labeled “Line discount”, then Qty labeled “Units”.

**Expected output** · Line discount → Units

### Q008 — Return reference and customer reason

**Difficulty** · Intermediate

**Source** · `sales.Returns` · `Id int` · `Reason nvarchar(60)`

**Problem** · Write a query. The receiving team wants its internal case reference to be visually distinct from the customer's explanation. Return Id labeled “Return #”, then Reason labeled “Customer's reason”.

**Expected output** · Return # → Customer's reason

### Q009 — Shipments · Due

**Difficulty** · Intermediate

**Source** · `logistics.Shipments` · `PromisedAt datetime2(0)` · `DeliveredAt datetime2(0) NULL`

**Problem** · Write a query. Make the difference between scheduled and observed events visible at a glance. Return PromisedAt labeled “Due”, then DeliveredAt labeled “Arrived”.

**Expected output** · Due → Arrived

### Q010 — Price History · Model

**Difficulty** · Intermediate

**Source** · `catalog.PriceHistory` · `ProductId int` · `EffectiveOn date` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. The price feed requires a date-specific title for the start of validity. Return ProductId labeled “Model”, then UnitPrice labeled “USD per unit”, then EffectiveOn labeled “Applies from”.

**Expected output** · Model → USD per unit → Applies from

## Advanced

### Q011 — Tickets · Related order

**Difficulty** · Advanced

**Source** · `support.Tickets` · `OrderId int NULL` · `AgentId int NULL` · `ClosedAt datetime2(0) NULL`

**Problem** · Write a query. Use precise role labels even when some cells are unassigned. Return OrderId labeled “Related order”, then AgentId labeled “Assigned agent”, then ClosedAt labeled “Closure time”.

**Expected output** · Related order → Assigned agent → Closure time

### Q012 — Salary History · Employé

**Difficulty** · Advanced

**Source** · `hr.SalaryHistory` · `EmployeeId int` · `AnnualUSD decimal(19,2)`

**Problem** · Write a query. A French payroll viewer requires accents and must identify annual rather than monthly amounts. Return EmployeeId labeled “Employé”, then AnnualUSD labeled “Salaire annuel”.

**Expected output** · Employé → Salaire annuel

### Q013 — Addresses · Owner ID

**Difficulty** · Advanced

**Source** · `core.Addresses` · `Id int` · `CustomerId int`

**Problem** · Write a query. The receiving system treats the second column as an address identity and expects literal punctuation. Return CustomerId labeled “Owner ID”, then Id labeled “Address.ID”.

**Expected output** · Owner ID → Address.ID

### Q014 — App Events · Visitor

**Difficulty** · Advanced

**Source** · `analytics.AppEvents` · `CustomerId int NULL` · `OccurredAt datetimeoffset(3)` · `EventType nvarchar(32)`

**Problem** · Write a query. Flag offset retention in the display contract while keeping anonymous events. Return CustomerId labeled “Visitor”, then OccurredAt labeled “Instant + offset”, then EventType labeled “Action”.

**Expected output** · Visitor → Instant + offset → Action

### Q015 — Invoices · Order

**Difficulty** · Advanced

**Source** · `finance.Invoices` · `Id int` · `OrderId int` · `Amount decimal(19,2)`

**Problem** · Write a query. The accounting sheet reserves the first heading for an order, the second for the bill and the third for the face amount. Return OrderId labeled “Order”, then Id labeled “Invoice”, then Amount labeled “Face value”.

**Expected output** · Order → Invoice → Face value

## Edge

### Q016 — Raw Records · Status (raw)

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `RawAmount nvarchar(40) NULL` · `RawStatus nvarchar(40) NULL`

**Problem** · Write a query. A reviewer wants warning labels that identify values as source text, including malformed entries. Return RawStatus labeled “Status (raw)”, then RawAmount labeled “Amount (raw)”.

**Expected output** · Status (raw) → Amount (raw)

### Q017 — Coupons · Discount %

**Difficulty** · Edge cases and logical traps

**Source** · `marketing.Coupons` · `PercentOff int` · `ExpiresOn date`

**Problem** · Write a query. Use a literal percent symbol in the discount heading and keep future-valid codes. Return PercentOff labeled “Discount %”, then ExpiresOn labeled “Valid through”.

**Expected output** · Discount % → Valid through

### Q018 — Messages · Agent flag

**Difficulty** · Edge cases and logical traps

**Source** · `support.Messages` · `FromAgent bit` · `Body nvarchar(400)`

**Problem** · Write a query. Present a sender-role heading without altering the underlying flag. Return FromAgent labeled “Agent flag”, then Body labeled “Message text”.

**Expected output** · Agent flag → Message text

### Q019 — Exchange Rates · Local units per USD

**Difficulty** · Edge cases and logical traps

**Source** · `finance.ExchangeRates` · `CurrencyId int` · `UnitsPerUSD decimal(19,6)`

**Problem** · Write a query. The currency board requires the quotation direction to remain explicit. Return UnitsPerUSD labeled “Local units per USD”, then CurrencyId labeled “Currency key”.

**Expected output** · Local units per USD → Currency key

### Q020 — Customers · Public name

**Difficulty** · Edge cases and logical traps

**Source** · `core.Customers` · `FullName nvarchar(100)` · `Nickname nvarchar(100) NULL`

**Problem** · Write a query. A display file needs both names in separate roles, even when the short label is empty or missing. Return Nickname labeled “Public name”, then FullName labeled “Registered name”.

**Expected output** · Public name → Registered name
