# 28 · Mixed review

**Assessment** · A-39af02f94dbcef

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

## Basic

### A-39af02f94dbcef-B01 · Basic

**Task** Prepare a vocabulary of observed values for stock changes. Use inventory.Movements. The local source name for every stored field must be “PostingFeed”. Return PostedAt. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-B02 · Basic

**Task** Supply the category codes actually in use for procurement quotes. Use inventory.SupplierProducts. The local source name for every stored field must be “OfferFeed”. Return SupplierId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-B03 · Basic

**Task** Prepare a field-level coverage list for compensation review. Use hr.SalaryHistory. The local source name for every stored field must be “RateFeed”. Return AnnualUSD. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-B04 · Basic

**Task** Design a compact lookup extract for category hierarchy. Use catalog.Categories. The local source name for every stored field must be “FamilyFeed”. Return ParentId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-B05 · Basic

**Task** Publish a list of represented values for merchandise classification. Use catalog.Products. The local source name for every stored field must be “ModelFeed”. Return BrandId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-B06 · Basic

**Task** Provide a source-driven menu of choices for checkout cancellations. Use sales.Cancellations. The local source name for every stored field must be “WithdrawalFeed”. Return Reason. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-B07 · Basic

**Task** Build the observed domain for inbound scheduling. Use inventory.PurchaseOrders. The local source name for every stored field must be “PurchaseFeed”. Return DueOn. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-B08 · Basic

**Task** Document the recorded alternatives for invoice issue audit. Use finance.Invoices. The local source name for every stored field must be “BillFeed”. Return Amount. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-B09 · Basic

**Task** Prepare input options drawn from actual records for basket pricing behavior. Use sales.OrderItems. The local source name for every stored field must be “LineFeed”. Return OrderId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-B10 · Basic

**Task** Produce a one-field comparison list for carrier service review. Use logistics.Shipments. The local source name for every stored field must be “ParcelFeed”. Return DeliveredAt. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

## Intermediate

### A-39af02f94dbcef-I01 · Intermediate

**Task** Report actual pairings rather than all possible combinations for basket composition. Use sales.CartItems. The local source name for every stored field must be “EntryFeed”. Return Qty, then CartId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-I02 · Intermediate

**Task** Capture only the profiles that occurred together in payment acceptance. Use finance.Payments. The local source name for every stored field must be “TenderFeed”. Return MethodId, then Amount. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-I03 · Intermediate

**Task** Keep the second attribute attached to its first-field context for buyer lifecycle register. Use sales.Orders. The local source name for every stored field must be “CheckoutFeed”. Return Status, then Total. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-I04 · Intermediate

**Task** Distinguish the recorded combinations available for delivery coverage. Use core.Addresses. The local source name for every stored field must be “DestinationFeed”. Return IsPrimary, then PostalCode. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-I05 · Intermediate

**Task** Show the observed associations required for exchange rate coverage. Use finance.ExchangeRates. The local source name for every stored field must be “ConversionFeed”. Return CurrencyId, then UnitsPerUSD. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-I06 · Intermediate

**Task** Keep separate entries when either field changes in campaign participation. Use marketing.Interactions. The local source name for every stored field must be “ContactFeed”. Return EventType, then CampaignId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-I07 · Intermediate

**Task** Describe the recorded field pairings for product feedback. Use catalog.Reviews. The local source name for every stored field must be “ReviewFeed”. Return Rating, then Body. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-I08 · Intermediate

**Task** Deliver a compact cross-reference for promotion terms. Use marketing.Coupons. The local source name for every stored field must be “VoucherFeed”. Return PercentOff, then ExpiresOn. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-I09 · Intermediate

**Task** Remove repeated combinations without losing the final field in membership lifecycle. Use sales.Subscriptions. The local source name for every stored field must be “ContractFeed”. Return EndedAt, then StartedAt. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

### A-39af02f94dbcef-I10 · Intermediate

**Task** Create a coverage register at the requested joint grain for checkout conversion. Use sales.Carts. The local source name for every stored field must be “BasketFeed”. Return ConvertedOrderId, then CreatedAt. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation.

## Advanced

### A-39af02f94dbcef-A01 · Advanced

**Task** Preserve all combinations needed to reconcile site replenishment policy. Use inventory.Inventory. The local source name for every stored field must be “PositionFeed”. Return WarehouseId, then ReorderPoint, then OnHand. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. A reviewer wants a record identifier added to each entry. State how that would affect the report grain.

### A-39af02f94dbcef-A02 · Advanced

**Task** Model a reference file that excludes unrequested source details for staff reporting structure. Use hr.Employees. The local source name for every stored field must be “WorkerFeed”. Return DepartmentId, then HiredOn, then LeftOn. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Explain whether the file could also serve as a count of the source observations without further evidence.

### A-39af02f94dbcef-A03 · Advanced

**Task** Treat every displayed dimension as part of the signature for support ownership. Use support.Tickets. The local source name for every stored field must be “CaseFeed”. Return AgentId, then ClosedAt, then CustomerId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. If an incoming source row repeats all displayed values, specify whether the published coverage changes.

### A-39af02f94dbcef-A04 · Advanced

**Task** The audit needs a lossless list of observed profiles for regional credit coverage. Use core.Customers. The local source name for every stored field must be “ProfileFeed”. Return MarketId, then Nickname, then FullName. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Describe how one newly observed displayed value would affect this directory.

### A-39af02f94dbcef-A05 · Advanced

**Task** An integration contract defines equality across all requested cells for source quality. Use staging.RawRecords. The local source name for every stored field must be “ImportFeed”. Return RawStatus, then RawCustomer, then RawDate. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. State whether two equal-looking records can be distinguished from this report alone.

### A-39af02f94dbcef-A06 · Advanced

**Task** Retain complete shared patterns even across different source records in application telemetry. Use analytics.AppEvents. The local source name for every stored field must be “SignalFeed”. Return EventType, then CustomerId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. A downstream consumer reads only the first field. Decide whether the entire required layout is preserved by that choice.

### A-39af02f94dbcef-A07 · Advanced

**Task** Build a nonredundant classification register for marketing investment. Use marketing.Campaigns. The local source name for every stored field must be “PromotionFeed”. Return StartsOn, then EndsOn. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Determine whether the output can certify the original order of occurrence.

### A-39af02f94dbcef-A08 · Advanced

**Task** Represent every recorded profile at the published grain for service correspondence. Use support.Messages. The local source name for every stored field must be “ReplyFeed”. Return FromAgent, then Body. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Explain whether the number of returned entries is guaranteed to equal the number of source records.

### A-39af02f94dbcef-A09 · Advanced

**Task** The analyst needs a complete menu of observed field combinations for inbound scheduling. Use inventory.PurchaseOrders. The local source name for every stored field must be “PurchaseFeed”. Return WarehouseId, then ReceivedOn, then DueOn. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Two submissions differ only in their internal row numbers. Decide whether the contract requires separate lines.

### A-39af02f94dbcef-A10 · Advanced

**Task** Produce a consolidated field signature list for stock changes. Use inventory.Movements. The local source name for every stored field must be “PostingFeed”. Return Reason, then PostedAt, then QtyDelta. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Specify whether two records with different omitted details can contribute the same displayed entry.

## Edge cases and logical traps

### A-39af02f94dbcef-E01 · Edge cases and logical traps

**Task** Keep missing attributes distinct from actual zeroes or text in processor audit. Use finance.PaymentTransactions. The local source name for every stored field must be “EventFeed”. Return Amount. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Explain whether the file could also serve as a count of the source observations without further evidence.

### A-39af02f94dbcef-E02 · Edge cases and logical traps

**Task** Preserve observed boundaries without substituting sentinel values in risk review. Use support.FraudAlerts. The local source name for every stored field must be “AlertFeed”. Return Score. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. If an incoming source row repeats all displayed values, specify whether the published coverage changes.

### A-39af02f94dbcef-E03 · Edge cases and logical traps

**Task** Publish values as recorded without cleaning the input for parcel tracking. Use logistics.TrackingEvents. The local source name for every stored field must be “ScanFeed”. Return EventType. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Describe how one newly observed displayed value would affect this directory.

### A-39af02f94dbcef-E04 · Edge cases and logical traps

**Task** Avoid assuming equal visible entries have equal source identities in segment migration. Use core.SegmentHistory. The local source name for every stored field must be “MembershipFeed”. Return ValidFrom. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. State whether two equal-looking records can be distinguished from this report alone.

### A-39af02f94dbcef-E05 · Edge cases and logical traps

**Task** Retain incomplete profiles where present in rewards accrual. Use core.LoyaltyTransactions. The local source name for every stored field must be “AwardFeed”. Return PostedAt. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. A downstream consumer reads only the first field. Decide whether the entire required layout is preserved by that choice.

### A-39af02f94dbcef-E06 · Edge cases and logical traps

**Task** Separate missing cells from literal placeholder strings in order milestones. Use sales.StatusHistory. The local source name for every stored field must be “TransitionFeed”. Return Status. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Determine whether the output can certify the original order of occurrence.

### A-39af02f94dbcef-E07 · Edge cases and logical traps

**Task** Use stored comparison behavior for shift attendance patterns. Use hr.Attendance. The local source name for every stored field must be “ShiftFeed”. Return MinutesWorked. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Explain whether the number of returned entries is guaranteed to equal the number of source records.

### A-39af02f94dbcef-E08 · Edge cases and logical traps

**Task** Prepare a review list without inventing unobserved pairings for assortment options. Use catalog.AttributeValues. The local source name for every stored field must be “OptionFeed”. Return AttributeId. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Two submissions differ only in their internal row numbers. Decide whether the contract requires separate lines.

### A-39af02f94dbcef-E09 · Edge cases and logical traps

**Task** Avoid silently excluding unusual values from sourcing lead times. Use inventory.Suppliers. The local source name for every stored field must be “PartnerFeed”. Return LeadDays. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. Specify whether two records with different omitted details can contribute the same displayed entry.

### A-39af02f94dbcef-E10 · Edge cases and logical traps

**Task** Retain every observed combination including sparse cases for catalog repricing. Use catalog.PriceHistory. The local source name for every stored field must be “QuoteFeed”. Return EffectiveOn. Keep one row per different combination of the displayed values, including any missing values. Compare text under the database collation. A reviewer wants a record identifier added to each entry. State how that would affect the report grain.
