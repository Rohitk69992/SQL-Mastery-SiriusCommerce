# 10 · Mixed review

**Assessment** · A-047c7df0b7e0de

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

## Basic

### A-047c7df0b7e0de-B01 · Basic

**Task** In sales.OrderItems, inspect Discount. Report its type and determine whether it alone is the declared primary identifier.

### A-047c7df0b7e0de-B02 · Basic

**Task** An extract of sales.ReturnItems keeps only ReturnId and Credit. Report their domains and assess whether this layout retains a declared unique key.

### A-047c7df0b7e0de-B03 · Basic

**Task** In this case, the same product is repriced for a new season. In catalog.PriceHistory, name the primary identifier and determine whether the recorded UnitPrice value could be missing under its definition.

### A-047c7df0b7e0de-B04 · Basic

**Task** For logistics.TrackingEvents, the team proposes the combination ShipmentId, ScannedAt as a candidate business key. Check whether the dictionary guarantees uniqueness and list the component types.

### A-047c7df0b7e0de-B05 · Basic

**Task** An export casts every field from catalog.Categories to text. Identify the original domains of Id and Label and distinguish the primary identity from the descriptive or business value.

### A-047c7df0b7e0de-B06 · Basic

**Task** A correction changes Qty in sales.CartItems. Is that field part of any documented primary or alternate key? State the domain a corrected value must fit.

### A-047c7df0b7e0de-B07 · Basic

**Task** For hr.SalaryHistory, compare the declared nullability of EmployeeId and AnnualUSD. Which, if either, is guaranteed individually unique by a declared key?

### A-047c7df0b7e0de-B08 · Basic

**Task** Two inventory.Movements records display the same QtyDelta. Decide whether this value alone proves a repeated key. Cite its declared storage type and the relevant identity rule.

### A-047c7df0b7e0de-B09 · Basic

**Task** A data file from hr.Attendance drops Id. Determine whether another declared key can be retained and whether a missing MinutesWorked would be legal in the source.

### A-047c7df0b7e0de-B10 · Basic

**Task** A transfer from staging.RawRecords proposes to store RawAmount in a whole-number field and treat it as a permanent row identifier. Assess storage compatibility and declared uniqueness separately.

## Intermediate

### A-047c7df0b7e0de-I01 · Intermediate

**Task** In sales.Orders, inspect OrderedAt. Report its type and determine whether it alone is the declared primary identifier.

### A-047c7df0b7e0de-I02 · Intermediate

**Task** An extract of catalog.Reviews keeps only OrderItemId and Rating. Report their domains and assess whether this layout retains a declared unique key.

### A-047c7df0b7e0de-I03 · Intermediate

**Task** In this case, a campaign sends another message after an opening. In marketing.Interactions, name the primary identifier and determine whether the recorded OccurredAt value could be missing under its definition.

### A-047c7df0b7e0de-I04 · Intermediate

**Task** For inventory.Inventory, the team proposes the combination VariantId, WarehouseId as a candidate business key. Check whether the dictionary guarantees uniqueness and list the component types.

### A-047c7df0b7e0de-I05 · Intermediate

**Task** An export casts every field from catalog.AttributeValues to text. Identify the original domains of Id and OptionValue and distinguish the primary identity from the descriptive or business value.

### A-047c7df0b7e0de-I06 · Intermediate

**Task** A correction changes ReleasedOn in catalog.Products. Is that field part of any documented primary or alternate key? State the domain a corrected value must fit.

### A-047c7df0b7e0de-I07 · Intermediate

**Task** For catalog.Variants, compare the declared nullability of ProductId and SKU. Which, if either, is guaranteed individually unique by a declared key?

### A-047c7df0b7e0de-I08 · Intermediate

**Task** Two sales.Subscriptions records display the same EndedAt. Decide whether this value alone proves a repeated key. Cite its declared storage type and the relevant identity rule.

### A-047c7df0b7e0de-I09 · Intermediate

**Task** A data file from sales.StatusHistory drops Id. Determine whether another declared key can be retained and whether a missing ChangedAt would be legal in the source.

### A-047c7df0b7e0de-I10 · Intermediate

**Task** A transfer from support.Tickets proposes to store ClosedAt in a whole-number field and treat it as a permanent row identifier. Assess storage compatibility and declared uniqueness separately.

## Advanced

### A-047c7df0b7e0de-A01 · Advanced

**Task** In core.LoyaltyTransactions, inspect Points. Report its type and determine whether it alone is the declared primary identifier.

### A-047c7df0b7e0de-A02 · Advanced

**Task** An extract of finance.Invoices keeps only OrderId and IssuedAt. Report their domains and assess whether this layout retains a declared unique key.

### A-047c7df0b7e0de-A03 · Advanced

**Task** In this case, one customer and one agent each reply. In support.Messages, name the primary identifier and determine whether the recorded SentAt value could be missing under its definition.

### A-047c7df0b7e0de-A04 · Advanced

**Task** For core.Preferences, the team proposes the combination CustomerId as a candidate business key. Check whether the dictionary guarantees uniqueness and list the component types.

### A-047c7df0b7e0de-A05 · Advanced

**Task** An export casts every field from inventory.SupplierProducts to text. Identify the original domains of Id and UnitCost and distinguish the primary identity from the descriptive or business value.

### A-047c7df0b7e0de-A06 · Advanced

**Task** A correction changes Saved in marketing.Redemptions. Is that field part of any documented primary or alternate key? State the domain a corrected value must fit.

### A-047c7df0b7e0de-A07 · Advanced

**Task** For finance.Refunds, compare the declared nullability of PaymentId and Amount. Which, if either, is guaranteed individually unique by a declared key?

### A-047c7df0b7e0de-A08 · Advanced

**Task** Two hr.Employees records display the same HiredOn. Decide whether this value alone proves a repeated key. Cite its declared storage type and the relevant identity rule.

### A-047c7df0b7e0de-A09 · Advanced

**Task** A data file from finance.ExchangeRates drops Id. Determine whether another declared key can be retained and whether a missing UnitsPerUSD would be legal in the source.

### A-047c7df0b7e0de-A10 · Advanced

**Task** A transfer from inventory.PurchaseOrders proposes to store ReceivedOn in a whole-number field and treat it as a permanent row identifier. Assess storage compatibility and declared uniqueness separately.

## Edge cases and logical traps

### A-047c7df0b7e0de-E01 · Edge cases and logical traps

**Task** In finance.Payments, inspect AttemptedAt. Report its type and determine whether it alone is the declared primary identifier.

### A-047c7df0b7e0de-E02 · Edge cases and logical traps

**Task** An extract of analytics.AppEvents keeps only CustomerId and OccurredAt. Report their domains and assess whether this layout retains a declared unique key.

### A-047c7df0b7e0de-E03 · Edge cases and logical traps

**Task** In this case, a payment is flagged before any employee review. In support.FraudAlerts, name the primary identifier and determine whether the recorded Score value could be missing under its definition.

### A-047c7df0b7e0de-E04 · Edge cases and logical traps

**Task** For core.Addresses, the team proposes CustomerId and PostalCode together as a proposed export identifier. Check whether the dictionary guarantees uniqueness and list the component types.

### A-047c7df0b7e0de-E05 · Edge cases and logical traps

**Task** An export casts every field from logistics.Shipments to text. Identify the original domains of Id and TrackingCode and distinguish the primary identity from the descriptive or business value.

### A-047c7df0b7e0de-E06 · Edge cases and logical traps

**Task** A correction changes ValidFrom in core.SegmentHistory. Is that field part of any documented primary or alternate key? State the domain a corrected value must fit.

### A-047c7df0b7e0de-E07 · Edge cases and logical traps

**Task** For sales.Subscriptions, compare the declared nullability of CustomerId and StartedAt. Which, if either, is guaranteed individually unique by a declared key?

### A-047c7df0b7e0de-E08 · Edge cases and logical traps

**Task** Two logistics.ShipmentItems records display the same Qty. Decide whether this value alone proves a repeated key. Cite its declared storage type and the relevant identity rule.

### A-047c7df0b7e0de-E09 · Edge cases and logical traps

**Task** A data file from sales.Carts drops Id. Determine whether another declared key can be retained and whether a missing CreatedAt would be legal in the source.

### A-047c7df0b7e0de-E10 · Edge cases and logical traps

**Task** A transfer from hr.Employees proposes to store LeftOn in a whole-number field and treat it as a permanent row identifier. Assess storage compatibility and declared uniqueness separately.
