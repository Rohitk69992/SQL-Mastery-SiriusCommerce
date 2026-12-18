# 26 · Table aliases

**Assessment** · I-TS-TA

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

**Contract** · Use the local source name specified on each card for every stored field. Leave output headings unchanged.

## Basic

### I-TS-TA-B01 · Basic

**Task** In the checkout feed the order record represents the sale, independent of the invoice. Use sales.Orders. Local name — “sale”. Return Id, then Total.

### I-TS-TA-B02 · Basic

**Task** The source register is used in its directory role, including anonymous nicknames. Use core.Customers. Local name — “directory”. Return Id, then Nickname.

### I-TS-TA-B03 · Basic

**Task** Prepare the category-facing model lookup using the merchandising role. Use catalog.Products. Local name — “merch”. Return CategoryId, then Label.

### I-TS-TA-B04 · Basic

**Task** The brand display precedes its key in the label service. Use catalog.Brands. Local name — “badge”. Return Label, then Id.

## Intermediate

### I-TS-TA-I01 · Intermediate

**Task** Describe saved delivery locations under a destination role distinct from customer residence. Use core.Addresses. Local name — “destination”. Return CustomerId, then MarketId, then Street.

### I-TS-TA-I02 · Intermediate

**Task** Keep unassigned and open cases in the service queue. Use support.Tickets. Local name — “queue”. Return ClosedAt, then AgentId, then Id.

### I-TS-TA-I03 · Intermediate

**Task** The reporting feed describes each worker in their subordinate role. Use hr.Employees. Local name — “report”. Return ManagerId, then DepartmentId, then Id.

### I-TS-TA-I04 · Intermediate

**Task** The quote feed requires price first and no changes to validity dates. Use catalog.PriceHistory. Local name — “quote”. Return UnitPrice, then ProductId, then EffectiveOn.

## Advanced

### I-TS-TA-A01 · Advanced

**Task** Use the detail role to attribute unit price and quantity to the purchased SKU. Use sales.OrderItems. Local name — “detail”. Return VariantId, then OrderId, then Qty, then UnitPrice. Identify the field whose stored meaning prevents treating a unit price as a line total.

### I-TS-TA-A02 · Advanced

**Task** Retain the original carrier reference even for outstanding parcels. Use logistics.Shipments. Local name — “dispatch”. Return TrackingCode, then ProviderId, then DeliveredAt. Explain how to tell an outstanding delivery from a missing shipment row.

### I-TS-TA-A03 · Advanced

**Task** The retention extract needs both contract boundaries attributed to one membership source. Use sales.Subscriptions. Local name — “membership”. Return CustomerId, then PlanId, then StartedAt, then EndedAt. Explain why a missing end instant cannot be replaced with the start.

### I-TS-TA-A04 · Advanced

**Task** Provide the service deadline and receipt chronology with explicit incoming-source attribution. Use inventory.PurchaseOrders. Local name — “inbound”. Return DueOn, then ReceivedOn, then OrderedOn, then SupplierId. State whether a missing receipt alone establishes that a purchase is overdue.

## Edge cases and logical traps

### I-TS-TA-E01 · Edge cases and logical traps

**Task** Treat malformed references and repeated identifiers as received evidence. Use staging.RawRecords. Local name — “sourceFile”. Return RawCustomer, then RawAmount, then ExternalId. Explain whether two received rows with the same external reference must both appear.

### I-TS-TA-E02 · Edge cases and logical traps

**Task** Preserve anonymous activity and the recorded time zone under an event-stream role. Use analytics.AppEvents. Local name — “stream”. Return EventType, then CustomerId, then OccurredAt. Identify the two independent kinds of time information retained in the first field.

### I-TS-TA-E03 · Edge cases and logical traps

**Task** A stock journal must preserve signed corrections and name its single posting source consistently. Use inventory.Movements. Local name — “journal”. Return Reason, then QtyDelta, then InventoryId. State why dropping the sign would alter the purpose of the journal.

### I-TS-TA-E04 · Edge cases and logical traps

**Task** A financial export must distinguish its credit source from the referenced tender while preserving negative amounts. Use finance.Refunds. Local name — “credit”. Return Amount, then ReturnId, then PaymentId. Explain why a return identifier and a tender identifier cannot be exchanged.
