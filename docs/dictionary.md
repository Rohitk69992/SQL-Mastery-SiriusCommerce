# Sirius Commerce data dictionary

Generated from SQL Server metadata. Id is always a clustered primary key. Amounts are USD except exchange rates. Timestamps without an offset are UTC. FK actions are NO ACTION for both updates and deletes.

## core

Identities, geography and loyalty

### core.Markets

Customer home geography and display currency.

Unique key on Country,City.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| Country | nvarchar(40) | No |  |
| City | nvarchar(60) | No |  |
| ZoneName | nvarchar(64) | No |  |
| CurrencyId | int | No | FK to finance.Currencies.Id |

### core.Segments

Customer lifecycle bands.

Unique key on Label.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| Label | nvarchar(40) | No |  |

### core.Customers

Fictional customer identities and acquisition cohorts.

Unique key on Email.

Check constraint

    ([BirthDate] IS NULL OR [BirthDate]<[JoinedAt])

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| FullName | nvarchar(100) | No |  |
| Email | nvarchar(120) | No |  |
| MarketId | int | No | FK to core.Markets.Id |
| JoinedAt | datetime2(0) | No |  |
| BirthDate | date | Yes |  |
| Nickname | nvarchar(100) | Yes |  |
| CreditLimit | decimal(19,2) | Yes |  |

### core.SegmentHistory

Effective dated segment membership.

Unique key on CustomerId,ValidFrom.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| CustomerId | int | No | FK to core.Customers.Id |
| SegmentId | int | No | FK to core.Segments.Id |
| ValidFrom | datetime2(0) | No |  |

### core.Addresses

Delivery address book.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| CustomerId | int | No | FK to core.Customers.Id |
| MarketId | int | No | FK to core.Markets.Id |
| Street | nvarchar(150) | No |  |
| PostalCode | nvarchar(15) | Yes |  |
| IsPrimary | bit | No |  |

### core.Preferences

Optional communication choices.

Unique key on CustomerId.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| CustomerId | int | No | FK to core.Customers.Id |
| EmailOptIn | bit | No |  |
| SmsOptIn | bit | No |  |
| LanguageCode | nvarchar(8) | No |  |

### core.LoyaltyAccounts

Rewards program enrollments.

Unique key on CustomerId.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| CustomerId | int | No | FK to core.Customers.Id |
| OpenedAt | datetime2(0) | No |  |

### core.LoyaltyTransactions

Earned rewards on completed orders.

Unique key on OrderId.

Check constraint

    ([Points]>(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| AccountId | int | No | FK to core.LoyaltyAccounts.Id |
| OrderId | int | No | FK to sales.Orders.Id |
| Points | int | No |  |
| PostedAt | datetime2(0) | No |  |

## catalog

Products, merchandising and feedback

### catalog.Categories

Product family tree.

Unique key on Label.

Check constraint

    ([ParentId] IS NULL OR [ParentId]<[Id])

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| Label | nvarchar(70) | No |  |
| ParentId | int | Yes | FK to catalog.Categories.Id |

### catalog.Brands

Private labels.

Unique key on Label.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| Label | nvarchar(50) | No |  |

### catalog.Products

Catalog products.

Unique key on Label.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| Label | nvarchar(120) | No |  |
| CategoryId | int | No | FK to catalog.Categories.Id |
| BrandId | int | No | FK to catalog.Brands.Id |
| ReleasedOn | date | No |  |

### catalog.Variants

Orderable SKUs.

Unique key on SKU.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| ProductId | int | No | FK to catalog.Products.Id |
| SKU | nvarchar(30) | No |  |

### catalog.Attributes

Variant property definitions.

Unique key on Label.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| Label | nvarchar(40) | No |  |

### catalog.AttributeValues

Typed-by-definition variant options.

Unique key on VariantId,AttributeId.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| VariantId | int | No | FK to catalog.Variants.Id |
| AttributeId | int | No | FK to catalog.Attributes.Id |
| OptionValue | nvarchar(50) | No |  |

### catalog.PriceHistory

Effective dated USD unit prices.

Unique key on ProductId,EffectiveOn.

Check constraint

    ([UnitPrice]>(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| ProductId | int | No | FK to catalog.Products.Id |
| EffectiveOn | date | No |  |
| UnitPrice | decimal(19,2) | No |  |

### catalog.Reviews

Verified purchaser product feedback.

Unique key on OrderItemId.

Check constraint

    ([Rating]>=(1) AND [Rating]<=(5))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| OrderItemId | int | No | FK to sales.OrderItems.Id |
| Rating | int | No |  |
| Body | nvarchar(500) | Yes |  |
| SubmittedAt | datetime2(0) | No |  |

## sales

Checkout, returns and memberships

### sales.Orders

Checkout header with discounted USD total.

Check constraint

    ([Total]>(0) AND ([Status]='Partial' OR [Status]='Shipped' OR [Status]='Processing' OR [Status]='Cancelled' OR [Status]='Delivered'))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| CustomerId | int | No | FK to core.Customers.Id |
| AddressId | int | No | FK to core.Addresses.Id |
| OrderedAt | datetime2(0) | No |  |
| Status | nvarchar(16) | No |  |
| Total | decimal(19,2) | No |  |

### sales.OrderItems

Frozen checkout price, quantity and line discount.

Unique key on OrderId,VariantId.

Check constraint

    ([Qty]>(0) AND [UnitPrice]>(0) AND [Discount]>=(0) AND [Discount]<[Qty]*[UnitPrice])

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| OrderId | int | No | FK to sales.Orders.Id |
| VariantId | int | No | FK to catalog.Variants.Id |
| Qty | int | No |  |
| UnitPrice | decimal(19,2) | No |  |
| Discount | decimal(19,2) | No |  |

### sales.StatusHistory

Selected order lifecycle transitions.

Unique key on OrderId,ChangedAt.

Check constraint

    ([Status]='Processing' OR [Status]='Partial' OR [Status]='Shipped' OR [Status]='Cancelled' OR [Status]='Delivered' OR [Status]='Paid' OR [Status]='Placed')

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| OrderId | int | No | FK to sales.Orders.Id |
| Status | nvarchar(16) | No |  |
| ChangedAt | datetime2(0) | No |  |

### sales.Cancellations

Checkout cancellation reasons.

Unique key on OrderId.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| OrderId | int | No | FK to sales.Orders.Id |
| CancelledAt | datetime2(0) | No |  |
| Reason | nvarchar(60) | No |  |

### sales.Carts

Saved and abandoned baskets.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| CustomerId | int | No | FK to core.Customers.Id |
| CreatedAt | datetime2(0) | No |  |
| ConvertedOrderId | int | Yes | FK to sales.Orders.Id |

### sales.CartItems

Basket contents.

Unique key on CartId,VariantId.

Check constraint

    ([Qty]>(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| CartId | int | No | FK to sales.Carts.Id |
| VariantId | int | No | FK to catalog.Variants.Id |
| Qty | int | No |  |

### sales.Returns

Approved merchandise returns.

Unique key on OrderId.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| OrderId | int | No | FK to sales.Orders.Id |
| ReceivedAt | datetime2(0) | No |  |
| Reason | nvarchar(60) | No |  |

### sales.ReturnItems

Accepted quantities and prorated credits.

Unique key on ReturnId,OrderItemId.

Check constraint

    ([Qty]>(0) AND [Credit]>(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| ReturnId | int | No | FK to sales.Returns.Id |
| OrderItemId | int | No | FK to sales.OrderItems.Id |
| Qty | int | No |  |
| Credit | decimal(19,2) | No |  |

### sales.Plans

Recurring service offers.

Unique key on Label.

Check constraint

    ([MonthlyFee]>=(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| Label | nvarchar(40) | No |  |
| MonthlyFee | decimal(19,2) | No |  |

### sales.Subscriptions

Membership contracts and churn.

Unique key on CustomerId,StartedAt.

Check constraint

    ([EndedAt] IS NULL OR [EndedAt]>[StartedAt])

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| CustomerId | int | No | FK to core.Customers.Id |
| PlanId | int | No | FK to sales.Plans.Id |
| StartedAt | datetime2(0) | No |  |
| EndedAt | datetime2(0) | Yes |  |

### sales.SubscriptionHistory

Subscription lifecycle events.

Unique key on SubscriptionId,ChangedAt.

Check constraint

    ([Status]='Ended' OR [Status]='Active')

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| SubscriptionId | int | No | FK to sales.Subscriptions.Id |
| ChangedAt | datetime2(0) | No |  |
| Status | nvarchar(20) | No |  |

## finance

USD billing, tender and conversion

### finance.Currencies

Reporting denominations.

Unique key on Code.

Check constraint

    (len([Code])=(3))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| Code | nvarchar(3) | No |  |
| Label | nvarchar(40) | No |  |

### finance.ExchangeRates

Monthly local units per USD.

Unique key on CurrencyId,EffectiveOn.

Check constraint

    ([UnitsPerUSD]>(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| CurrencyId | int | No | FK to finance.Currencies.Id |
| EffectiveOn | date | No |  |
| UnitsPerUSD | decimal(19,6) | No |  |

### finance.PaymentMethods

Supported payment instruments without credentials.

Unique key on Label.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| Label | nvarchar(30) | No |  |

### finance.Payments

Tender allocations and failed attempts.

Check constraint

    ([Amount]>(0) AND ([Status]='Pending' OR [Status]='Failed' OR [Status]='Captured'))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| OrderId | int | No | FK to sales.Orders.Id |
| MethodId | int | No | FK to finance.PaymentMethods.Id |
| Amount | decimal(19,2) | No |  |
| Status | nvarchar(16) | No |  |
| AttemptedAt | datetime2(0) | No |  |

### finance.PaymentTransactions

Processor events including authorizations.

Check constraint

    ([Amount]>(0) AND ([EventType]='Authorized' OR [EventType]='Pending' OR [EventType]='Failed' OR [EventType]='Captured'))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| PaymentId | int | No | FK to finance.Payments.Id |
| EventType | nvarchar(16) | No |  |
| Amount | decimal(19,2) | No |  |
| OccurredAt | datetime2(0) | No |  |

### finance.Invoices

Issued invoices with immutable order line references.

Unique key on OrderId.

Check constraint

    ([Amount]>(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| OrderId | int | No | FK to sales.Orders.Id |
| IssuedAt | datetime2(0) | No |  |
| Amount | decimal(19,2) | No |  |

### finance.Refunds

Negative credits to the original tender.

Unique key on ReturnId.

Check constraint

    ([Amount]<(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| PaymentId | int | No | FK to finance.Payments.Id |
| ReturnId | int | No | FK to sales.Returns.Id |
| RefundedAt | datetime2(0) | No |  |
| Amount | decimal(19,2) | No |  |

## inventory

Purchasing and stock ledger

### inventory.Suppliers

Procurement partners.

Unique key on Label.

Check constraint

    ([LeadDays]>(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| Label | nvarchar(90) | No |  |
| MarketId | int | No | FK to core.Markets.Id |
| LeadDays | int | No |  |

### inventory.SupplierProducts

Approved sourcing terms.

Unique key on SupplierId,ProductId.

Check constraint

    ([UnitCost]>(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| SupplierId | int | No | FK to inventory.Suppliers.Id |
| ProductId | int | No | FK to catalog.Products.Id |
| UnitCost | decimal(19,2) | No |  |

### inventory.Warehouses

Fulfillment sites and planned sites.

Unique key on Label.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| Label | nvarchar(60) | No |  |
| MarketId | int | No | FK to core.Markets.Id |

### inventory.Inventory

Stock by SKU and site.

Unique key on VariantId,WarehouseId.

Check constraint

    ([OnHand]>=(0) AND [ReorderPoint]>=(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| VariantId | int | No | FK to catalog.Variants.Id |
| WarehouseId | int | No | FK to inventory.Warehouses.Id |
| OnHand | int | No |  |
| ReorderPoint | int | No |  |

### inventory.PurchaseOrders

Initial stock orders.

Check constraint

    ([DueOn]>=[OrderedOn] AND [ReceivedOn]>=[OrderedOn])

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| SupplierId | int | No | FK to inventory.Suppliers.Id |
| WarehouseId | int | No | FK to inventory.Warehouses.Id |
| OrderedOn | date | No |  |
| DueOn | date | No |  |
| ReceivedOn | date | No |  |

### inventory.PurchaseOrderItems

Contract lines for initial stock.

Unique key on PurchaseOrderId,VariantId.

Check constraint

    ([Qty]>(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| PurchaseOrderId | int | No | FK to inventory.PurchaseOrders.Id |
| SupplyId | int | No | FK to inventory.SupplierProducts.Id |
| VariantId | int | No | FK to catalog.Variants.Id |
| Qty | int | No |  |

### inventory.Movements

Stock receipts, consolidated issues and restocks.

Unique key on InventoryId,PostedAt,Reason.

Check constraint

    ([Reason]='Dispatch' AND [QtyDelta]<(0) OR ([Reason]='Return' OR [Reason]='Receipt' OR [Reason]='Opening') AND [QtyDelta]>(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| InventoryId | int | No | FK to inventory.Inventory.Id |
| PostedAt | datetime2(0) | No |  |
| Reason | nvarchar(20) | No |  |
| QtyDelta | int | No |  |

## logistics

Outbound fulfillment

### logistics.Providers

Parcel carriers.

Unique key on Label.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| Label | nvarchar(40) | No |  |

### logistics.Shipments

Dispatch and delivery milestones.

Unique key on TrackingCode.

Check constraint

    ([PromisedAt]>=[ShippedAt] AND ([DeliveredAt] IS NULL OR [DeliveredAt]>=[ShippedAt]))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| OrderId | int | No | FK to sales.Orders.Id |
| ProviderId | int | No | FK to logistics.Providers.Id |
| ShippedAt | datetime2(0) | No |  |
| PromisedAt | datetime2(0) | No |  |
| DeliveredAt | datetime2(0) | Yes |  |
| TrackingCode | nvarchar(40) | No |  |

### logistics.ShipmentItems

Explicit partial shipment allocations.

Unique key on ShipmentId,OrderItemId.

Check constraint

    ([Qty]>(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| ShipmentId | int | No | FK to logistics.Shipments.Id |
| OrderItemId | int | No | FK to sales.OrderItems.Id |
| Qty | int | No |  |

### logistics.TrackingEvents

Selected carrier scans.

Unique key on ShipmentId,ScannedAt.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| ShipmentId | int | No | FK to logistics.Shipments.Id |
| ScannedAt | datetime2(0) | No |  |
| EventType | nvarchar(30) | No |  |

## marketing

Promotion attribution

### marketing.Campaigns

Promotion flight windows.

Unique key on Label.

Check constraint

    ([EndsOn]>=[StartsOn] AND [Budget]>=(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| Label | nvarchar(80) | No |  |
| StartsOn | date | No |  |
| EndsOn | date | No |  |
| Budget | decimal(19,2) | No |  |

### marketing.Coupons

Campaign discount codes.

Unique key on Code.

Check constraint

    ([PercentOff]>=(1) AND [PercentOff]<=(90))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| CampaignId | int | No | FK to marketing.Campaigns.Id |
| Code | nvarchar(24) | No |  |
| PercentOff | int | No |  |
| ExpiresOn | date | No |  |

### marketing.Redemptions

Applied order promotions.

Unique key on OrderId.

Check constraint

    ([Saved]>(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| CouponId | int | No | FK to marketing.Coupons.Id |
| OrderId | int | No | FK to sales.Orders.Id |
| Saved | decimal(19,2) | No |  |

### marketing.Interactions

Contact and campaign funnel events.

Check constraint

    ([EventType]='Converted' OR [EventType]='Clicked' OR [EventType]='Opened' OR [EventType]='Sent')

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| CampaignId | int | No | FK to marketing.Campaigns.Id |
| CustomerId | int | No | FK to core.Customers.Id |
| EventType | nvarchar(20) | No |  |
| OccurredAt | datetime2(0) | No |  |

## hr

Organization and staffing

### hr.Departments

Organizational units.

Unique key on Label.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| Label | nvarchar(50) | No |  |

### hr.Employees

Staff reporting tree.

Check constraint

    (([ManagerId] IS NULL OR [ManagerId]<[Id]) AND ([LeftOn] IS NULL OR [LeftOn]>=[HiredOn]))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| FullName | nvarchar(100) | No |  |
| DepartmentId | int | No | FK to hr.Departments.Id |
| ManagerId | int | Yes | FK to hr.Employees.Id |
| HiredOn | date | No |  |
| LeftOn | date | Yes |  |

### hr.SalaryHistory

Annual base compensation changes.

Unique key on EmployeeId,EffectiveOn.

Check constraint

    ([AnnualUSD]>(0))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| EmployeeId | int | No | FK to hr.Employees.Id |
| EffectiveOn | date | No |  |
| AnnualUSD | decimal(19,2) | No |  |

### hr.Attendance

Sample shift time sheets.

Unique key on EmployeeId,WorkDate.

Check constraint

    ([MinutesWorked]>=(0) AND [MinutesWorked]<=(1440))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| EmployeeId | int | No | FK to hr.Employees.Id |
| WorkDate | date | No |  |
| MinutesWorked | int | No |  |

## support

Service and fraud operations

### support.Tickets

Customer service cases.

Check constraint

    ([ClosedAt] IS NULL OR [ClosedAt]>=[OpenedAt])

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| CustomerId | int | No | FK to core.Customers.Id |
| OrderId | int | Yes | FK to sales.Orders.Id |
| AgentId | int | Yes | FK to hr.Employees.Id |
| OpenedAt | datetime2(0) | No |  |
| ClosedAt | datetime2(0) | Yes |  |
| Subject | nvarchar(90) | No |  |

### support.Messages

Case conversation entries.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| TicketId | int | No | FK to support.Tickets.Id |
| SentAt | datetime2(0) | No |  |
| FromAgent | bit | No |  |
| Body | nvarchar(400) | No |  |

### support.FraudAlerts

Risk flags on payment attempts.

Unique key on PaymentId.

Check constraint

    ([Score]>=(0) AND [Score]<=(100))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| PaymentId | int | No | FK to finance.Payments.Id |
| Score | int | No |  |
| RaisedAt | datetime2(0) | No |  |
| ReviewedBy | int | Yes | FK to hr.Employees.Id |

## analytics

Application observations

### analytics.CustomerEvents

Customer activity timeline.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| CustomerId | int | No | FK to core.Customers.Id |
| OccurredAt | datetime2(0) | No |  |
| EventType | nvarchar(30) | No |  |

### analytics.AuditLogs

Application entity change journal.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| ActorId | int | Yes | FK to hr.Employees.Id |
| RecordedAt | datetime2(0) | No |  Default (sysutcdatetime()) |
| Entity | nvarchar(60) | No |  |
| EntityId | int | No |  |
| Detail | xml | No |  |

### analytics.AppEvents

Offset-aware telemetry with JSON payload.

Check constraint

    (isjson([Payload])=(1))

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| CustomerId | int | Yes | FK to core.Customers.Id |
| OccurredAt | datetimeoffset(3) | No |  |
| EventType | nvarchar(32) | No |  |
| Payload | nvarchar(1000) | No |  |

## staging

Quarantined imports

### staging.Batches

Incoming file provenance.

Unique key on SourceName.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| SourceName | nvarchar(80) | No |  |
| ImportedAt | datetime2(0) | No |  |

### staging.RawRecords

Untrusted external fields preserved verbatim.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK |
| BatchId | int | No | FK to staging.Batches.Id |
| ExternalId | nvarchar(40) | Yes |  |
| RawDate | nvarchar(40) | Yes |  |
| RawAmount | nvarchar(40) | Yes |  |
| RawCustomer | nvarchar(40) | Yes |  |
| RawStatus | nvarchar(40) | Yes |  |

## sandbox

Disposable experiments

### sandbox.Notes

Writable scratchpad in restored copies.

| Column | SQL type | Nullable | Key, reference or default |
|---|---|---|---|
| Id | int | No | PK IDENTITY(1,1) |
| Body | nvarchar(500) | Yes |  |
| RecordedAt | datetime2(0) | No |  Default (sysutcdatetime()) |
