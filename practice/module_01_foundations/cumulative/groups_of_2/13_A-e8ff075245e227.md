# 13 · Mixed review

**Assessment** · A-e8ff075245e227

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

**Contract** · The cards are annotations, never commands. In each card left denotes the referencing side and right the referenced side. The line-break symbol ⏎ starts a new line. Check relationships against the register.

## Basic

### A-e8ff075245e227-B01 · Basic

**Task** inventory.PurchaseOrders.SupplierId — “`left ; -- right`”. State which side remains active. Identify the parent endpoint of this column.

### A-e8ff075245e227-B02 · Basic

**Task** sales.Subscriptions.CustomerId — “`/* left */ right ;`”. State which side is outside the comment. Identify the parent endpoint of this column.

### A-e8ff075245e227-B03 · Basic

**Task** logistics.TrackingEvents.ShipmentId — “`left ; /* right ; */`”. State how many active labels remain. Identify the parent endpoint of this column.

### A-e8ff075245e227-B04 · Basic

**Task** sales.Orders.CustomerId — “`-- left ⏎ right ;`”. State which side survives the line break. Identify the parent endpoint of this column.

### A-e8ff075245e227-B05 · Basic

**Task** sales.Subscriptions.PlanId — “`left /* ; */ right ;`”. State whether the visible inner semicolon separates the labels. Identify the parent endpoint of this column.

### A-e8ff075245e227-B06 · Basic

**Task** inventory.SupplierProducts.SupplierId — “`/* left ⏎ right */`”. State whether either label is active. Identify the parent endpoint of this column.

### A-e8ff075245e227-B07 · Basic

**Task** analytics.AppEvents.CustomerId — “`left ; -- note ⏎ right ;`”. State whether the note suppresses the second label. Identify the parent endpoint of this column.

### A-e8ff075245e227-B08 · Basic

**Task** sales.Carts.ConvertedOrderId — “`left ; /* right`”. State whether the block is closed. Identify the parent endpoint of this column.

### A-e8ff075245e227-B09 · Basic

**Task** sales.CartItems.CartId — “`left ; -- right ; ⏎ left ;`”. State which side is mentioned twice outside commentary. Identify the parent endpoint of this column.

### A-e8ff075245e227-B10 · Basic

**Task** marketing.Interactions.CampaignId — “`/* left /* right */ left */ right ;`”. State which label survives the nested commentary. Identify the parent endpoint of this column.

## Intermediate

### A-e8ff075245e227-I01 · Intermediate

**Task** support.Tickets.AgentId — “`left ; -- right`”. State which side remains active. Determine whether this column permits an absent reference.

### A-e8ff075245e227-I02 · Intermediate

**Task** finance.Refunds.PaymentId — “`/* left */ right ;`”. State which side is outside the comment. Determine whether this column permits an absent reference.

### A-e8ff075245e227-I03 · Intermediate

**Task** core.Addresses.CustomerId — “`left ; /* right ; */`”. State how many active labels remain. Determine whether this column permits an absent reference.

### A-e8ff075245e227-I04 · Intermediate

**Task** sales.OrderItems.OrderId — “`-- left ⏎ right ;`”. State which side survives the line break. Determine whether this column permits an absent reference.

### A-e8ff075245e227-I05 · Intermediate

**Task** inventory.Movements.InventoryId — “`left /* ; */ right ;`”. State whether the visible inner semicolon separates the labels. Determine whether this column permits an absent reference.

### A-e8ff075245e227-I06 · Intermediate

**Task** catalog.AttributeValues.VariantId — “`/* left ⏎ right */`”. State whether either label is active. Determine whether this column permits an absent reference.

### A-e8ff075245e227-I07 · Intermediate

**Task** finance.Invoices.OrderId — “`left ; -- note ⏎ right ;`”. State whether the note suppresses the second label. Determine whether this column permits an absent reference.

### A-e8ff075245e227-I08 · Intermediate

**Task** finance.ExchangeRates.CurrencyId — “`left ; /* right`”. State whether the block is closed. Determine whether this column permits an absent reference.

### A-e8ff075245e227-I09 · Intermediate

**Task** core.SegmentHistory.SegmentId — “`left ; -- right ; ⏎ left ;`”. State which side is mentioned twice outside commentary. Determine whether this column permits an absent reference.

### A-e8ff075245e227-I10 · Intermediate

**Task** catalog.PriceHistory.ProductId — “`/* left /* right */ left */ right ;`”. State which label survives the nested commentary. Determine whether this column permits an absent reference.

## Advanced

### A-e8ff075245e227-A01 · Advanced

**Task** staging.RawRecords.BatchId — “`left ; -- right`”. State which side remains active. For this column, can multiple child rows reference the same parent under the declared keys? Report both endpoints in child-first order.

### A-e8ff075245e227-A02 · Advanced

**Task** catalog.Variants.ProductId — “`/* left */ right ;`”. State which side is outside the comment. For this column, can multiple child rows reference the same parent under the declared keys? State the record unit on each side.

### A-e8ff075245e227-A03 · Advanced

**Task** core.Preferences.CustomerId — “`left ; /* right ; */`”. State how many active labels remain. For this column, can multiple child rows reference the same parent under the declared keys? Identify the constrained table in the catalog.

### A-e8ff075245e227-A04 · Advanced

**Task** finance.Payments.OrderId — “`-- left ⏎ right ;`”. State which side survives the line break. For this column, can multiple child rows reference the same parent under the declared keys? Give the number of permitted parent matches for a populated value.

### A-e8ff075245e227-A05 · Advanced

**Task** logistics.ShipmentItems.OrderItemId — “`left /* ; */ right ;`”. State whether the visible inner semicolon separates the labels. For this column, can multiple child rows reference the same parent under the declared keys? Cite the relevant key or absence of one.

### A-e8ff075245e227-A06 · Advanced

**Task** catalog.Categories.ParentId — “`/* left ⏎ right */`”. State whether either label is active. For this column, can multiple child rows reference the same parent under the declared keys? Report both endpoints in child-first order.

### A-e8ff075245e227-A07 · Advanced

**Task** catalog.Reviews.OrderItemId — “`left ; -- note ⏎ right ;`”. State whether the note suppresses the second label. For this column, can multiple child rows reference the same parent under the declared keys? State the record unit on each side.

### A-e8ff075245e227-A08 · Advanced

**Task** sales.StatusHistory.OrderId — “`left ; /* right`”. State whether the block is closed. For this column, can multiple child rows reference the same parent under the declared keys? Identify the constrained table in the catalog.

### A-e8ff075245e227-A09 · Advanced

**Task** marketing.Redemptions.CouponId — “`left ; -- right ; ⏎ left ;`”. State which side is mentioned twice outside commentary. For this column, can multiple child rows reference the same parent under the declared keys? Give the number of permitted parent matches for a populated value.

### A-e8ff075245e227-A10 · Advanced

**Task** support.FraudAlerts.ReviewedBy — “`/* left /* right */ left */ right ;`”. State which label survives the nested commentary. For this column, can multiple child rows reference the same parent under the declared keys? Cite the relevant key or absence of one.

## Edge cases and logical traps

### A-e8ff075245e227-E01 · Edge cases and logical traps

**Task** hr.Employees.DepartmentId — “`left ; -- right`”. State which side remains active. For this column, distinguish a missing reference from a reference to a nonexistent record. State which is legal. Report both endpoints in child-first order.

### A-e8ff075245e227-E02 · Edge cases and logical traps

**Task** hr.SalaryHistory.EmployeeId — “`/* left */ right ;`”. State which side is outside the comment. For this column, distinguish a missing reference from a reference to a nonexistent record. State which is legal. State the record unit on each side.

### A-e8ff075245e227-E03 · Edge cases and logical traps

**Task** inventory.Inventory.WarehouseId — “`left ; /* right ; */`”. State how many active labels remain. For this column, distinguish a missing reference from a reference to a nonexistent record. State which is legal. Identify the constrained table in the catalog.

### A-e8ff075245e227-E04 · Edge cases and logical traps

**Task** core.LoyaltyTransactions.AccountId — “`-- left ⏎ right ;`”. State which side survives the line break. For this column, distinguish a missing reference from a reference to a nonexistent record. State which is legal. Give the number of permitted parent matches for a populated value.

### A-e8ff075245e227-E05 · Edge cases and logical traps

**Task** hr.Employees.ManagerId — “`left /* ; */ right ;`”. State whether the visible inner semicolon separates the labels. For this column, distinguish a missing reference from a reference to a nonexistent record. State which is legal. Cite the relevant key or absence of one.

### A-e8ff075245e227-E06 · Edge cases and logical traps

**Task** logistics.Shipments.ProviderId — “`/* left ⏎ right */`”. State whether either label is active. For this column, distinguish a missing reference from a reference to a nonexistent record. State which is legal. Report both endpoints in child-first order.

### A-e8ff075245e227-E07 · Edge cases and logical traps

**Task** sales.ReturnItems.ReturnId — “`left ; -- note ⏎ right ;`”. State whether the note suppresses the second label. For this column, distinguish a missing reference from a reference to a nonexistent record. State which is legal. State the record unit on each side.

### A-e8ff075245e227-E08 · Edge cases and logical traps

**Task** hr.Attendance.EmployeeId — “`left ; /* right`”. State whether the block is closed. For this column, distinguish a missing reference from a reference to a nonexistent record. State which is legal. Identify the constrained table in the catalog.

### A-e8ff075245e227-E09 · Edge cases and logical traps

**Task** catalog.Products.BrandId — “`left ; -- right ; ⏎ left ;`”. State which side is mentioned twice outside commentary. For this column, distinguish a missing reference from a reference to a nonexistent record. State which is legal. Give the number of permitted parent matches for a populated value.

### A-e8ff075245e227-E10 · Edge cases and logical traps

**Task** support.Messages.TicketId — “`/* left /* right */ left */ right ;`”. State which label survives the nested commentary. For this column, distinguish a missing reference from a reference to a nonexistent record. State which is legal. Cite the relevant key or absence of one.
