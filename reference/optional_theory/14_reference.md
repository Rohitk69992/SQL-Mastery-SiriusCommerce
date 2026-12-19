# 14 · Mixed review

**Assessment** · A-01a5072bbc25bc

**Permitted environment for every item** · SSMS 22 / SQLEXPRESS02 / SiriusCommerce · read-only.

Use only this connection. Treat incident records, candidate layouts and policy changes as hypothetical. Report observations in words when asked. Do not change data, settings or connections.

**Contract** · Report the active labels in order on each nonexecuting review card. The line-break symbol ⏎ starts a new line. Use the dictionary for domains and the relationship register for references.

## Basic

### A-01a5072bbc25bc-B01 · Basic

**Task** Scenario — a campaign sends another message after an opening. A review card for marketing.Interactions labels CampaignId as A and OccurredAt as B. Its markup is “`A ; -- B`”. Report the domain of B and the parent endpoint of A.

### A-01a5072bbc25bc-B02 · Basic

**Task** Scenario — the same code is used for different purchases. A review card for marketing.Redemptions labels CouponId as A and Saved as B. Its markup is “`/* A */ B ;`”. Report the domain of B and the parent endpoint of A.

### A-01a5072bbc25bc-B03 · Basic

**Task** Scenario — a basket is abandoned without conversion. A review card for sales.Carts labels ConvertedOrderId as A and CreatedAt as B. Its markup is “`-- A ⏎ B ;`”. Report the domain of B and the parent endpoint of A.

### A-01a5072bbc25bc-B04 · Basic

**Task** Scenario — two different lines for one model receive equal ratings. A review card for catalog.Reviews labels OrderItemId as A and Rating as B. Its markup is “`A ; /* B */`”. Report the domain of B and the parent endpoint of A.

### A-01a5072bbc25bc-B05 · Basic

**Task** Scenario — one supplier is approved for three products. A review card for inventory.SupplierProducts labels SupplierId as A and UnitCost as B. Its markup is “`A ; -- note ⏎ B ;`”. Report the domain of B and the parent endpoint of A.

### A-01a5072bbc25bc-B06 · Basic

**Task** Scenario — one partial parcel includes a single unit from a larger line. A review card for logistics.ShipmentItems labels OrderItemId as A and Qty as B. Its markup is “`/* A ; B */`”. Report the domain of B and the parent endpoint of A.

### A-01a5072bbc25bc-B07 · Basic

**Task** Scenario — one buyer places two separate orders. A review card for sales.Orders labels CustomerId as A and OrderedAt as B. Its markup is “`A /* ; */ B ;`”. Report the domain of B and the parent endpoint of A.

### A-01a5072bbc25bc-B08 · Basic

**Task** Scenario — one buyer has no preference profile. A review card for core.Preferences labels CustomerId as A and LanguageCode as B. Its markup is “`A ; /* B ; */ A ;`”. Report the domain of B and the parent endpoint of A.

### A-01a5072bbc25bc-B09 · Basic

**Task** Scenario — one contract starts and later ends. A review card for sales.Subscriptions labels CustomerId as A and StartedAt as B. Its markup is “`-- B ⏎ A ; B ;`”. Report the domain of B and the parent endpoint of A.

### A-01a5072bbc25bc-B10 · Basic

**Task** Scenario — one file carries two identical source entries. A review card for staging.RawRecords labels BatchId as A and RawAmount as B. Its markup is “`/* A /* B */ */ B ;`”. Report the domain of B and the parent endpoint of A.

## Intermediate

### A-01a5072bbc25bc-I01 · Intermediate

**Task** Scenario — one customer and one agent each reply. A review card for support.Messages labels TicketId as A and SentAt as B. Its markup is “`A ; -- B`”. Assess A as a unique identifier and state whether B can be absent.

### A-01a5072bbc25bc-I02 · Intermediate

**Task** Scenario — a buyer leaves and later re-enters one band. A review card for core.SegmentHistory labels SegmentId as A and ValidFrom as B. Its markup is “`/* A */ B ;`”. Assess A as a unique identifier and state whether B can be absent.

### A-01a5072bbc25bc-I03 · Intermediate

**Task** Scenario — one worker has an observed zero-minute day and a worked day. A review card for hr.Attendance labels EmployeeId as A and MinutesWorked as B. Its markup is “`-- A ⏎ B ;`”. Assess A as a unique identifier and state whether B can be absent.

### A-01a5072bbc25bc-I04 · Intermediate

**Task** Scenario — a single billed order uses two payment methods. A review card for finance.Invoices labels OrderId as A and IssuedAt as B. Its markup is “`A ; /* B */`”. Assess A as a unique identifier and state whether B can be absent.

### A-01a5072bbc25bc-I05 · Intermediate

**Task** Scenario — one carrier collects three parcels. A review card for logistics.Shipments labels ProviderId as A and TrackingCode as B. Its markup is “`A ; -- note ⏎ B ;`”. Assess A as a unique identifier and state whether B can be absent.

### A-01a5072bbc25bc-I06 · Intermediate

**Task** Scenario — one stock position receives an opening and a dispatch. A review card for inventory.Movements labels InventoryId as A and QtyDelta as B. Its markup is “`/* A ; B */`”. Assess A as a unique identifier and state whether B can be absent.

### A-01a5072bbc25bc-I07 · Intermediate

**Task** Scenario — one enrollment earns points on separate orders. A review card for core.LoyaltyTransactions labels AccountId as A and Points as B. Its markup is “`A /* ; */ B ;`”. Assess A as a unique identifier and state whether B can be absent.

### A-01a5072bbc25bc-I08 · Intermediate

**Task** Scenario — one customer keeps home and office destinations. A review card for core.Addresses labels CustomerId as A and PostalCode as B. Its markup is “`A ; /* B ; */ A ;`”. Assess A as a unique identifier and state whether B can be absent.

### A-01a5072bbc25bc-I09 · Intermediate

**Task** Scenario — an employee earns the same rate on two effective dates. A review card for hr.SalaryHistory labels EmployeeId as A and AnnualUSD as B. Its markup is “`-- B ⏎ A ; B ;`”. Assess A as a unique identifier and state whether B can be absent.

### A-01a5072bbc25bc-I10 · Intermediate

**Task** Scenario — an agent manages several open issues. A review card for support.Tickets labels AgentId as A and ClosedAt as B. Its markup is “`/* A /* B */ */ B ;`”. Assess A as a unique identifier and state whether B can be absent.

## Advanced

### A-01a5072bbc25bc-A01 · Advanced

**Task** Scenario — a payment is flagged before any employee review. A review card for support.FraudAlerts labels ReviewedBy as A and Score as B. Its markup is “`A ; -- B`”. Check whether A and B together are a declared key and identify the relationship carried by A. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-A02 · Advanced

**Task** Scenario — one basket holds two variants. A review card for sales.CartItems labels CartId as A and Qty as B. Its markup is “`/* A */ B ;`”. Check whether A and B together are a declared key and identify the relationship carried by A. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-A03 · Advanced

**Task** Scenario — an order is placed and then dispatched. A review card for sales.StatusHistory labels OrderId as A and ChangedAt as B. Its markup is “`-- A ⏎ B ;`”. Check whether A and B together are a declared key and identify the relationship carried by A. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-A04 · Advanced

**Task** Scenario — two anonymous heartbeats share a timestamp. A review card for analytics.AppEvents labels CustomerId as A and OccurredAt as B. Its markup is “`A ; /* B */`”. Check whether A and B together are a declared key and identify the relationship carried by A. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-A05 · Advanced

**Task** Scenario — one root has child categories but no direct products. A review card for catalog.Categories labels ParentId as A and Label as B. Its markup is “`A ; -- note ⏎ B ;`”. Check whether A and B together are a declared key and identify the relationship carried by A. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-A06 · Advanced

**Task** Scenario — two members subscribe to the same plan. A review card for sales.Subscriptions labels PlanId as A and EndedAt as B. Its markup is “`/* A ; B */`”. Check whether A and B together are a declared key and identify the relationship carried by A. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-A07 · Advanced

**Task** Scenario — one tender is authorized and captured. A review card for finance.Payments labels OrderId as A and AttemptedAt as B. Its markup is “`A /* ; */ B ;`”. Check whether A and B together are a declared key and identify the relationship carried by A. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-A08 · Advanced

**Task** Scenario — one parcel is scanned at origin and destination. A review card for logistics.TrackingEvents labels ShipmentId as A and ScannedAt as B. Its markup is “`A ; /* B ; */ A ;`”. Check whether A and B together are a declared key and identify the relationship carried by A. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-A09 · Advanced

**Task** Scenario — two colors are sold under one model. A review card for catalog.Variants labels ProductId as A and SKU as B. Its markup is “`-- B ⏎ A ; B ;`”. Check whether A and B together are a declared key and identify the relationship carried by A. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-A10 · Advanced

**Task** Scenario — one purchase contains several incoming SKUs. A review card for inventory.PurchaseOrders labels SupplierId as A and ReceivedOn as B. Its markup is “`/* A /* B */ */ B ;`”. Check whether A and B together are a declared key and identify the relationship carried by A. State whether the active labels alone carry the primary identifier.

## Edge cases and logical traps

### A-01a5072bbc25bc-E01 · Edge cases and logical traps

**Task** Scenario — the same product is repriced for a new season. A review card for catalog.PriceHistory labels ProductId as A and UnitPrice as B. Its markup is “`A ; -- B`”. Identify the primary key, then distinguish the significance of an absent A from an absent B using declared constraints. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-E02 · Edge cases and logical traps

**Task** Scenario — a brand offers multiple models and some never sell. A review card for catalog.Products labels BrandId as A and ReleasedOn as B. Its markup is “`/* A */ B ;`”. Identify the primary key, then distinguish the significance of an absent A from an absent B using declared constraints. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-E03 · Edge cases and logical traps

**Task** Scenario — one currency has rates for two months. A review card for finance.ExchangeRates labels CurrencyId as A and UnitsPerUSD as B. Its markup is “`-- A ⏎ B ;`”. Identify the primary key, then distinguish the significance of an absent A from an absent B using declared constraints. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-E04 · Edge cases and logical traps

**Task** Scenario — one approved case includes two accepted items. A review card for sales.ReturnItems labels ReturnId as A and Credit as B. Its markup is “`A ; /* B */`”. Identify the primary key, then distinguish the significance of an absent A from an absent B using declared constraints. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-E05 · Edge cases and logical traps

**Task** Scenario — one SKU has both a color and a finish. A review card for catalog.AttributeValues labels VariantId as A and OptionValue as B. Its markup is “`A ; -- note ⏎ B ;`”. Identify the primary key, then distinguish the significance of an absent A from an absent B using declared constraints. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-E06 · Edge cases and logical traps

**Task** Scenario — a manager also reports to another manager. A review card for hr.Employees labels ManagerId as A and HiredOn as B. Its markup is “`/* A ; B */`”. Identify the primary key, then distinguish the significance of an absent A from an absent B using declared constraints. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-E07 · Edge cases and logical traps

**Task** Scenario — one order contains three differently discounted products. A review card for sales.OrderItems labels OrderId as A and Discount as B. Its markup is “`A /* ; */ B ;`”. Identify the primary key, then distinguish the significance of an absent A from an absent B using declared constraints. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-E08 · Edge cases and logical traps

**Task** Scenario — a site holds five products and one has zero units. A review card for inventory.Inventory labels WarehouseId as A and OnHand as B. Its markup is “`A ; /* B ; */ A ;`”. Identify the primary key, then distinguish the significance of an absent A from an absent B using declared constraints. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-E09 · Edge cases and logical traps

**Task** Scenario — a payment is credited for only part of its value. A review card for finance.Refunds labels PaymentId as A and Amount as B. Its markup is “`-- B ⏎ A ; B ;`”. Identify the primary key, then distinguish the significance of an absent A from an absent B using declared constraints. State whether the active labels alone carry the primary identifier.

### A-01a5072bbc25bc-E10 · Edge cases and logical traps

**Task** Scenario — a team hires two people on one day. A review card for hr.Employees labels DepartmentId as A and LeftOn as B. Its markup is “`/* A /* B */ */ B ;`”. Identify the primary key, then distinguish the significance of an absent A from an absent B using declared constraints. State whether the active labels alone carry the primary identifier.
