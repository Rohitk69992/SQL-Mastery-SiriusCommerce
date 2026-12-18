# 27 · DISTINCT

**Assessment** · I-TS-DISTINCT

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

**Contract** · Return one row per different combination of the displayed values. Retain a missing value as a possible category. Text follows database equality, including case, accents and padding. Any stored representative of an equal group is acceptable.

## Basic

### I-TS-DISTINCT-B01 · Basic

**Task** Currency history — finance.ExchangeRates. Rates express local units per USD. Which values are represented in the source? Return CurrencyId.

### I-TS-DISTINCT-B02 · Basic

**Task** Voucher terms — marketing.Coupons. An offered discount need never be redeemed. Build a selector of offered discount percentages. Exclude voucher identifiers. Return PercentOff.

### I-TS-DISTINCT-B03 · Basic

**Task** Customer profiles — core.Customers. Separate the profile grain from the buyer’s order history. Build the single-field selector for the export. Return MarketId.

### I-TS-DISTINCT-B04 · Basic

**Task** Market coverage — core.Markets. Use registered markets irrespective of customer counts. List the available choices without assigning frequencies. Return ZoneName.

### I-TS-DISTINCT-B05 · Basic

**Task** Stock coverage — inventory.Inventory. A stock position refers to a variant at a site. Record the observed range of choices as individual entries. Return ReorderPoint.

### I-TS-DISTINCT-B06 · Basic

**Task** Contract terms — sales.Subscriptions. Include contracts without an end date. Prepare a directory of possible matches drawn only from the file. Return StartedAt.

### I-TS-DISTINCT-B07 · Basic

**Task** Basket conversion — sales.Carts. Include baskets without a purchase reference. Identify which entries have supporting records. Return CreatedAt.

### I-TS-DISTINCT-B08 · Basic

**Task** Feedback — catalog.Reviews. A score remains a review even without a comment. List the recorded choices. Return Rating.

### I-TS-DISTINCT-B09 · Basic

**Task** Service queue — support.Tickets. Keep unresolved and unassigned tickets in scope. Create the lookup column used to reconcile the next import. Return Subject.

### I-TS-DISTINCT-B10 · Basic

**Task** Address register — core.Addresses. Buyers can supply multiple destinations. Supply the values that can actually occur in this extract. Return MarketId.

## Intermediate

### I-TS-DISTINCT-I01 · Intermediate

**Task** Import audit — staging.RawRecords. Keep invalid and padded input in its stored form. Keep each second value attached to its original first value. Return RawCustomer, then RawDate.

### I-TS-DISTINCT-I02 · Intermediate

**Task** Product range — catalog.Products. Model records form the population, independent of SKU count. Show which combinations actually occurred. Do not manufacture pairings. Return BrandId, then CategoryId.

### I-TS-DISTINCT-I03 · Intermediate

**Task** Checkout audit — sales.Orders. A checkout is recorded even if it never becomes a captured payment. A two-part lookup must preserve each field’s context. Return Status, then AddressId.

### I-TS-DISTINCT-I04 · Intermediate

**Task** Line pricing — sales.OrderItems. The recorded discount applies to a line, and unit price is frozen at checkout. The shared first value must not erase a different second value. Return Qty, then OrderId.

### I-TS-DISTINCT-I05 · Intermediate

**Task** Inbound planning — inventory.PurchaseOrders. A purchase header can cover several intake lines. An exporter merged records on the final stored field alone. Rebuild the intended pairs. Return DueOn, then SupplierId.

### I-TS-DISTINCT-I06 · Intermediate

**Task** Warehouse postings — inventory.Movements. Preserve the posting grain even for consolidated dispatches. A selection menu needs both dimensions together. Return PostedAt, then QtyDelta.

### I-TS-DISTINCT-I07 · Intermediate

**Task** Processor activity — finance.PaymentTransactions. An authorization and a capture can relate to one tender. Preserve differences in either field, even when one value dominates. Return EventType, then Amount.

### I-TS-DISTINCT-I08 · Intermediate

**Task** Campaign response — marketing.Interactions. Repeated contact with the same buyer is in scope. The receiving system stores a pair as one choice. Return EventType, then CustomerId.

### I-TS-DISTINCT-I09 · Intermediate

**Task** Staff register — hr.Employees. A reporting assignment is part of an employee record. The auditor needs matched pairs, never two independent lists. Return HiredOn, then LeftOn.

### I-TS-DISTINCT-I10 · Intermediate

**Task** Basket contents — sales.CartItems. Each line belongs to one basket and one variant. Provide the profiles needed to reconcile these two fields. Return Qty, then VariantId.

## Advanced

### I-TS-DISTINCT-A01 · Advanced

**Task** Tender attempts — finance.Payments. Retain failed attempts alongside captures. Return MethodId, then Status, then Amount. Explain when suppressing the final stored field could change the number of entries.

### I-TS-DISTINCT-A02 · Advanced

**Task** Application telemetry — analytics.AppEvents. Anonymous activity remains in scope. Return EventType, then CustomerId, then OccurredAt. Identify two records in a hypothetical feed that the proposed layout would combine despite different source identities.

### I-TS-DISTINCT-A03 · Advanced

**Task** Risk review — support.FraudAlerts. An alert is evidence of a flag only. Return ReviewedBy, then Score. If the last value alone changed, decide whether both profiles could survive.

### I-TS-DISTINCT-A04 · Advanced

**Task** Variant properties — catalog.AttributeValues. An option belongs to a particular variant and attribute. Return AttributeId, then OptionValue. A reviewer retained only the first value. Describe the information lost when the second differs.

### I-TS-DISTINCT-A05 · Advanced

**Task** Membership archive — core.SegmentHistory. Include previous assignments as well as recent ones. Return SegmentId, then ValidFrom. Explain whether swapping the first two displayed columns would change the number of entries.

### I-TS-DISTINCT-A06 · Advanced

**Task** Parcel handoff — logistics.Shipments. Each shipment carries its own delivery timeline. Return ProviderId, then DeliveredAt. The destination proposes comparing only the first stored field. Describe one way this could lose information.

### I-TS-DISTINCT-A07 · Advanced

**Task** Catalog pricing — catalog.PriceHistory. Retain superseded quotes. Return EffectiveOn, then UnitPrice. Identify what would change if a source occurrence number became part of every displayed profile.

### I-TS-DISTINCT-A08 · Advanced

**Task** Sourcing directory — inventory.Suppliers. The population is the supplier directory, independent of its product offers. Return MarketId, then LeadDays. Explain whether this file can recover the original frequency of each profile.

### I-TS-DISTINCT-A09 · Advanced

**Task** Shift records — hr.Attendance. Only recorded shifts count as observations. Return MinutesWorked, then WorkDate. A reviewer proposes dropping the first stored field after combining records. Could duplicate rows reappear?

### I-TS-DISTINCT-A10 · Advanced

**Task** Reward postings — core.LoyaltyTransactions. Posted points measure activity before subsequent returns. Return Points, then AccountId. Explain why a new source occurrence can leave this register unchanged.

## Edge cases and logical traps

### I-TS-DISTINCT-E01 · Edge cases and logical traps

**Task** Customer profiles — core.Customers. Separate the profile grain from the buyer’s order history. Return Nickname. Explain how the empty nickname and the all-space nickname behave under the source comparison rules.

### I-TS-DISTINCT-E02 · Edge cases and logical traps

**Task** Import audit — staging.RawRecords. Keep invalid and padded input in its stored form. Return RawStatus. Check how the original spellings Paid and PAID followed by a space are represented as comparison classes.

### I-TS-DISTINCT-E03 · Edge cases and logical traps

**Task** Customer profiles — core.Customers. Separate the profile grain from the buyer’s order history. Return FullName. Compare the visible membership of JOSE, jose and José under the active text rules.

### I-TS-DISTINCT-E04 · Edge cases and logical traps

**Task** Import audit — staging.RawRecords. Keep invalid and padded input in its stored form. Return ExternalId. State whether ABC and abc occupy separate comparison classes.

### I-TS-DISTINCT-E05 · Edge cases and logical traps

**Task** Application telemetry — analytics.AppEvents. Anonymous activity remains in scope. Return CustomerId. Account for anonymous event references without treating absence as a numeric customer.

### I-TS-DISTINCT-E06 · Edge cases and logical traps

**Task** Staff register — hr.Employees. A reporting assignment is part of an employee record. Return ManagerId. Keep the root reporting relationship observable.

### I-TS-DISTINCT-E07 · Edge cases and logical traps

**Task** Customer profiles — core.Customers. Separate the profile grain from the buyer’s order history. Return CreditLimit. Explain whether the missing-limit case can still be distinguished from zero.

### I-TS-DISTINCT-E08 · Edge cases and logical traps

**Task** Import audit — staging.RawRecords. Keep invalid and padded input in its stored form. Return RawCustomer. Treat the reference as supplied text. Explain whether 1 and 0001 are interchangeable here.

### I-TS-DISTINCT-E09 · Edge cases and logical traps

**Task** Stock coverage — inventory.Inventory. A stock position refers to a variant at a site. Return OnHand. Preserve known zero stock rather than treating it as an unknown quantity.

### I-TS-DISTINCT-E10 · Edge cases and logical traps

**Task** Service queue — support.Tickets. Keep unresolved and unassigned tickets in scope. Return ClosedAt. Retain the absence of a closing time without assigning a calendar date.
