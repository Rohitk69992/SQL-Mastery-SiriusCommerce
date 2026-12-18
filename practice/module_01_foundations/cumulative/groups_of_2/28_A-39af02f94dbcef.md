# 28 · Mixed review

**Assessment** · A-39af02f94dbcef

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

For query tasks, submit a single read-only result. Unless specified, use every source row once, keep duplicate rows, NULLs, empty strings and stored precision, and leave row order unrestricted. Return only the requested fields, in the stated sequence. Derived columns need no particular label unless requested.

**Contract** · Return one row per different combination of the displayed values. Retain a missing value as a possible category. Text follows database equality, including case, accents and padding. Any stored representative of an equal group is acceptable. Attribute all stored fields to the local source name on the card.

## Basic

### A-39af02f94dbcef-B01 · Basic

**Task** Warehouse postings — inventory.Movements. Preserve the posting grain even for consolidated dispatches. Which values are represented in the source? Local name “PostingFeed”. Return PostedAt.

### A-39af02f94dbcef-B02 · Basic

**Task** Supply offers — inventory.SupplierProducts. A product can have competing quotes. Which values belong on the business register? Local name “OfferFeed”. Return SupplierId.

### A-39af02f94dbcef-B03 · Basic

**Task** Pay history — hr.SalaryHistory. Keep historical rates in scope after a revision. Build the single-field selector for the export. Local name “RateFeed”. Return AnnualUSD.

### A-39af02f94dbcef-B04 · Basic

**Task** Category tree — catalog.Categories. Include top-level nodes. List the available choices without assigning frequencies. Local name “FamilyFeed”. Return ParentId.

### A-39af02f94dbcef-B05 · Basic

**Task** Product range — catalog.Products. Model records form the population, independent of SKU count. Record the observed range of choices as individual entries. Local name “ModelFeed”. Return BrandId.

### A-39af02f94dbcef-B06 · Basic

**Task** Withdrawals — sales.Cancellations. Each observation is a recorded cancellation. Prepare a directory of possible matches drawn only from the file. Local name “WithdrawalFeed”. Return Reason.

### A-39af02f94dbcef-B07 · Basic

**Task** Inbound planning — inventory.PurchaseOrders. A purchase header can cover several intake lines. Identify which entries have supporting records. Local name “PurchaseFeed”. Return DueOn.

### A-39af02f94dbcef-B08 · Basic

**Task** Issued bills — finance.Invoices. Invoice value belongs to the bill irrespective of the number of payments. Supply the comparison vocabulary requested by the receiving team. Local name “BillFeed”. Return Amount.

### A-39af02f94dbcef-B09 · Basic

**Task** Line pricing — sales.OrderItems. The recorded discount applies to a line, and unit price is frozen at checkout. Create the lookup column used to reconcile the next import. Local name “LineFeed”. Return OrderId.

### A-39af02f94dbcef-B10 · Basic

**Task** Parcel handoff — logistics.Shipments. Each shipment carries its own delivery timeline. Supply the values that can actually occur in this extract. Local name “ParcelFeed”. Return DeliveredAt.

## Intermediate

### A-39af02f94dbcef-I01 · Intermediate

**Task** Basket contents — sales.CartItems. Each line belongs to one basket and one variant. Keep each second value attached to its original first value. Local name “EntryFeed”. Return Qty, then CartId. State whether the local name changes the published headings.

### A-39af02f94dbcef-I02 · Intermediate

**Task** Tender attempts — finance.Payments. Retain failed attempts alongside captures. Show which combinations actually occurred. Do not manufacture pairings. Local name “TenderFeed”. Return MethodId, then Amount. State whether the local name changes the published headings.

### A-39af02f94dbcef-I03 · Intermediate

**Task** Checkout audit — sales.Orders. A checkout is recorded even if it never becomes a captured payment. A two-part lookup must preserve each field’s context. Local name “CheckoutFeed”. Return Status, then Total. State whether the local name changes the published headings.

### A-39af02f94dbcef-I04 · Intermediate

**Task** Address register — core.Addresses. Buyers can supply multiple destinations. The shared first value must not erase a different second value. Local name “DestinationFeed”. Return IsPrimary, then PostalCode. State whether the local name changes the published headings.

### A-39af02f94dbcef-I05 · Intermediate

**Task** Currency history — finance.ExchangeRates. Rates express local units per USD. An exporter merged records on the final stored field alone. Rebuild the intended pairs. Local name “ConversionFeed”. Return CurrencyId, then UnitsPerUSD. State whether the local name changes the published headings.

### A-39af02f94dbcef-I06 · Intermediate

**Task** Campaign response — marketing.Interactions. Repeated contact with the same buyer is in scope. A selection menu needs both dimensions together. Local name “ContactFeed”. Return EventType, then CampaignId. State whether the local name changes the published headings.

### A-39af02f94dbcef-I07 · Intermediate

**Task** Feedback — catalog.Reviews. A score remains a review even without a comment. Preserve differences in either field, even when one value dominates. Local name “ReviewFeed”. Return Rating, then Body. State whether the local name changes the published headings.

### A-39af02f94dbcef-I08 · Intermediate

**Task** Voucher terms — marketing.Coupons. An offered discount need never be redeemed. The receiving system stores a pair as one choice. Local name “VoucherFeed”. Return PercentOff, then ExpiresOn. State whether the local name changes the published headings.

### A-39af02f94dbcef-I09 · Intermediate

**Task** Contract terms — sales.Subscriptions. Include contracts without an end date. The auditor needs matched pairs, never two independent lists. Local name “ContractFeed”. Return EndedAt, then StartedAt. State whether the local name changes the published headings.

### A-39af02f94dbcef-I10 · Intermediate

**Task** Basket conversion — sales.Carts. Include baskets without a purchase reference. Provide the profiles needed to reconcile these two fields. Local name “BasketFeed”. Return ConvertedOrderId, then CreatedAt. State whether the local name changes the published headings.

## Advanced

### A-39af02f94dbcef-A01 · Advanced

**Task** Stock coverage — inventory.Inventory. A stock position refers to a variant at a site. Local name “PositionFeed”. Return WarehouseId, then ReorderPoint, then OnHand. Explain when suppressing the final stored field could change the number of entries.

### A-39af02f94dbcef-A02 · Advanced

**Task** Staff register — hr.Employees. A reporting assignment is part of an employee record. Local name “WorkerFeed”. Return DepartmentId, then HiredOn, then LeftOn. Identify two records in a hypothetical feed that the proposed layout would combine despite different source identities.

### A-39af02f94dbcef-A03 · Advanced

**Task** Service queue — support.Tickets. Keep unresolved and unassigned tickets in scope. Local name “CaseFeed”. Return AgentId, then ClosedAt, then CustomerId. If the second stored value alone changed, decide whether both profiles could survive.

### A-39af02f94dbcef-A04 · Advanced

**Task** Customer profiles — core.Customers. Separate the profile grain from the buyer’s order history. Local name “ProfileFeed”. Return MarketId, then Nickname, then FullName. Decide whether matching first and last stored fields would suffice to combine records.

### A-39af02f94dbcef-A05 · Advanced

**Task** Import audit — staging.RawRecords. Keep invalid and padded input in its stored form. Local name “ImportFeed”. Return RawStatus, then RawCustomer, then RawDate. Explain whether swapping the first two displayed columns would change the number of entries.

### A-39af02f94dbcef-A06 · Advanced

**Task** Application telemetry — analytics.AppEvents. Anonymous activity remains in scope. Local name “SignalFeed”. Return EventType, then CustomerId. The destination proposes comparing only the first stored field. Describe one way this could lose information.

### A-39af02f94dbcef-A07 · Advanced

**Task** Campaign calendar — marketing.Campaigns. A campaign may exist without an interaction. Local name “PromotionFeed”. Return StartsOn, then EndsOn. Identify what would change if a source occurrence number became part of every displayed profile.

### A-39af02f94dbcef-A08 · Advanced

**Task** Service transcript — support.Messages. A ticket may contribute multiple replies. Local name “ReplyFeed”. Return FromAgent, then Body. Explain whether this file can recover the original frequency of each profile.

### A-39af02f94dbcef-A09 · Advanced

**Task** Inbound planning — inventory.PurchaseOrders. A purchase header can cover several intake lines. Local name “PurchaseFeed”. Return WarehouseId, then ReceivedOn, then DueOn. A reviewer proposes dropping the first stored field after combining records. Could duplicate rows reappear?

### A-39af02f94dbcef-A10 · Advanced

**Task** Warehouse postings — inventory.Movements. Preserve the posting grain even for consolidated dispatches. Local name “PostingFeed”. Return Reason, then PostedAt, then QtyDelta. Explain why a new source occurrence can leave this register unchanged.

## Edge cases and logical traps

### A-39af02f94dbcef-E01 · Edge cases and logical traps

**Task** Processor activity — finance.PaymentTransactions. An authorization and a capture can relate to one tender. Local name “EventFeed”. Return Amount. Assess whether two Amount values that look the same at whole-unit precision must represent a single entry.

### A-39af02f94dbcef-E02 · Edge cases and logical traps

**Task** Risk review — support.FraudAlerts. An alert is evidence of a flag only. Local name “AlertFeed”. Return Score. Two source records share Score. Identify whether any other displayed input could keep them apart and whether source identity alone matters.

### A-39af02f94dbcef-E03 · Edge cases and logical traps

**Task** Carrier scans — logistics.TrackingEvents. Use individual scans regardless of parcel count. Local name “ScanFeed”. Return EventType. Consider two otherwise matching inputs whose EventType spellings differ only by case. Explain which comparison policy governs them.

### A-39af02f94dbcef-E04 · Edge cases and logical traps

**Task** Membership archive — core.SegmentHistory. Include previous assignments as well as recent ones. Local name “MembershipFeed”. Return ValidFrom. Would displaying only the calendar year of ValidFrom be enough to establish that two entries match? Explain.

### A-39af02f94dbcef-E05 · Edge cases and logical traps

**Task** Reward postings — core.LoyaltyTransactions. Posted points measure activity before subsequent returns. Local name “AwardFeed”. Return PostedAt. Would displaying only the calendar year of PostedAt be enough to establish that two entries match? Explain.

### A-39af02f94dbcef-E06 · Edge cases and logical traps

**Task** Checkout milestones — sales.StatusHistory. Historical transitions remain in scope after a later change. Local name “TransitionFeed”. Return Status. Consider two otherwise matching inputs whose Status spellings differ only by case. Explain which comparison policy governs them.

### A-39af02f94dbcef-E07 · Edge cases and logical traps

**Task** Shift records — hr.Attendance. Only recorded shifts count as observations. Local name “ShiftFeed”. Return MinutesWorked. Two source records share MinutesWorked. Identify whether any other displayed input could keep them apart and whether source identity alone matters.

### A-39af02f94dbcef-E08 · Edge cases and logical traps

**Task** Variant properties — catalog.AttributeValues. An option belongs to a particular variant and attribute. Local name “OptionFeed”. Return AttributeId. Two source records share AttributeId. Identify whether any other displayed input could keep them apart and whether source identity alone matters.

### A-39af02f94dbcef-E09 · Edge cases and logical traps

**Task** Sourcing directory — inventory.Suppliers. The population is the supplier directory, independent of its product offers. Local name “PartnerFeed”. Return LeadDays. Two source records share LeadDays. Identify whether any other displayed input could keep them apart and whether source identity alone matters.

### A-39af02f94dbcef-E10 · Edge cases and logical traps

**Task** Catalog pricing — catalog.PriceHistory. Retain superseded quotes. Local name “QuoteFeed”. Return EffectiveOn. Would displaying only the calendar year of EffectiveOn be enough to establish that two entries match? Explain.
