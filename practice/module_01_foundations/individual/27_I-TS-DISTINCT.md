# 27 · DISTINCT

**Assessment** · I-TS-DISTINCT

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### I-TS-DISTINCT-B01 · Basic

**Task** Prepare a vocabulary of observed values for exchange rate coverage. Use finance.ExchangeRates. Return CurrencyId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-B02 · Basic

**Task** Supply the category codes actually in use for promotion terms. Use marketing.Coupons. Return PercentOff. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-B03 · Basic

**Task** Prepare a field-level coverage list for regional credit coverage. Use core.Customers. Return MarketId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-B04 · Basic

**Task** Design a compact lookup extract for market localization. Use core.Markets. Return ZoneName. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-B05 · Basic

**Task** Publish a list of represented values for site replenishment policy. Use inventory.Inventory. Return ReorderPoint. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-B06 · Basic

**Task** Provide a source-driven menu of choices for membership lifecycle. Use sales.Subscriptions. Return StartedAt. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-B07 · Basic

**Task** Build the observed domain for checkout conversion. Use sales.Carts. Return CreatedAt. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-B08 · Basic

**Task** Document the recorded alternatives for product feedback. Use catalog.Reviews. Return Rating. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-B09 · Basic

**Task** Prepare input options drawn from actual records for support ownership. Use support.Tickets. Return Subject. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-B10 · Basic

**Task** Produce a one-field comparison list for delivery coverage. Use core.Addresses. Return MarketId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

## Intermediate

### I-TS-DISTINCT-I01 · Intermediate

**Task** Report actual pairings rather than all possible combinations for source quality. Use staging.RawRecords. Return RawCustomer, then RawDate. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-I02 · Intermediate

**Task** Capture only the profiles that occurred together in merchandise classification. Use catalog.Products. Return BrandId, then CategoryId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-I03 · Intermediate

**Task** Keep the second attribute attached to its first-field context for buyer lifecycle register. Use sales.Orders. Return Status, then AddressId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-I04 · Intermediate

**Task** Distinguish the recorded combinations available for basket pricing behavior. Use sales.OrderItems. Return Qty, then OrderId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-I05 · Intermediate

**Task** Show the observed associations required for inbound scheduling. Use inventory.PurchaseOrders. Return DueOn, then SupplierId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-I06 · Intermediate

**Task** Keep separate entries when either field changes in stock changes. Use inventory.Movements. Return PostedAt, then QtyDelta. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-I07 · Intermediate

**Task** Describe the recorded field pairings for processor audit. Use finance.PaymentTransactions. Return EventType, then Amount. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-I08 · Intermediate

**Task** Deliver a compact cross-reference for campaign participation. Use marketing.Interactions. Return EventType, then CustomerId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-I09 · Intermediate

**Task** Remove repeated combinations without losing the final field in staff reporting structure. Use hr.Employees. Return HiredOn, then LeftOn. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-I10 · Intermediate

**Task** Create a coverage register at the requested joint grain for basket composition. Use sales.CartItems. Return Qty, then VariantId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

## Advanced

### I-TS-DISTINCT-A01 · Advanced

**Task** Preserve all combinations needed to reconcile payment acceptance. Use finance.Payments. Return MethodId, then Status, then Amount. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-A02 · Advanced

**Task** Model a reference file that excludes unrequested source details for application telemetry. Use analytics.AppEvents. Return EventType, then CustomerId, then OccurredAt. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-A03 · Advanced

**Task** Treat every displayed dimension as part of the signature for risk review. Use support.FraudAlerts. Return ReviewedBy, then Score. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-A04 · Advanced

**Task** The audit needs a lossless list of observed profiles for assortment options. Use catalog.AttributeValues. Return AttributeId, then OptionValue. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-A05 · Advanced

**Task** An integration contract defines equality across all requested cells for segment migration. Use core.SegmentHistory. Return SegmentId, then ValidFrom. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-A06 · Advanced

**Task** Retain complete shared patterns even across different source records in carrier service review. Use logistics.Shipments. Return ProviderId, then DeliveredAt. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-A07 · Advanced

**Task** Build a nonredundant classification register for catalog repricing. Use catalog.PriceHistory. Return EffectiveOn, then UnitPrice. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-A08 · Advanced

**Task** Represent every recorded profile at the published grain for sourcing lead times. Use inventory.Suppliers. Return MarketId, then LeadDays. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-A09 · Advanced

**Task** The analyst needs a complete menu of observed field combinations for shift attendance patterns. Use hr.Attendance. Return MinutesWorked, then WorkDate. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### I-TS-DISTINCT-A10 · Advanced

**Task** Produce a consolidated field signature list for rewards accrual. Use core.LoyaltyTransactions. Return Points, then AccountId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

## Edge cases and logical traps

### I-TS-DISTINCT-E01 · Edge cases and logical traps

**Task** Keep missing attributes distinct from actual zeroes or text in regional credit coverage. Use core.Customers. Return Nickname. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Explain how the empty nickname and the all-space nickname behave under the source comparison rules.

### I-TS-DISTINCT-E02 · Edge cases and logical traps

**Task** Preserve observed boundaries without substituting sentinel values in source quality. Use staging.RawRecords. Return RawStatus. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Check how the original spellings Paid and PAID followed by a space are represented as comparison classes.

### I-TS-DISTINCT-E03 · Edge cases and logical traps

**Task** Publish values as recorded without cleaning the input for regional credit coverage. Use core.Customers. Return FullName. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Compare the visible membership of JOSE, jose and José under the active text rules.

### I-TS-DISTINCT-E04 · Edge cases and logical traps

**Task** Avoid assuming equal visible entries have equal source identities in source quality. Use staging.RawRecords. Return ExternalId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. State whether ABC and abc occupy separate comparison classes.

### I-TS-DISTINCT-E05 · Edge cases and logical traps

**Task** Retain incomplete profiles where present in application telemetry. Use analytics.AppEvents. Return CustomerId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Account for anonymous event references without treating absence as a numeric customer.

### I-TS-DISTINCT-E06 · Edge cases and logical traps

**Task** Separate missing cells from literal placeholder strings in staff reporting structure. Use hr.Employees. Return ManagerId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Keep the root reporting relationship observable.

### I-TS-DISTINCT-E07 · Edge cases and logical traps

**Task** Use stored comparison behavior for regional credit coverage. Use core.Customers. Return CreditLimit. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Explain whether the missing-limit case can still be distinguished from zero.

### I-TS-DISTINCT-E08 · Edge cases and logical traps

**Task** Prepare a review list without inventing unobserved pairings for source quality. Use staging.RawRecords. Return RawCustomer. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Treat the reference as supplied text. Explain whether 1 and 0001 are interchangeable here.

### I-TS-DISTINCT-E09 · Edge cases and logical traps

**Task** Avoid silently excluding unusual values from site replenishment policy. Use inventory.Inventory. Return OnHand. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Preserve known zero stock rather than treating it as an unknown quantity.

### I-TS-DISTINCT-E10 · Edge cases and logical traps

**Task** Retain every observed combination including sparse cases for support ownership. Use support.Tickets. Return ClosedAt. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Retain the absence of a closing time without assigning a calendar date.
