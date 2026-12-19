# Table aliases

[Practice index](../practice_index.md) · SSMS 22 · SiriusCommerce · read-only

Submit and execute one read-only T-SQL query per challenge. Return only the requested columns in sequence. Keep stored types, duplicates and missing values unless the problem changes the grain. No row order is required unless stated. Positions labelled Value or described as calculations need no particular heading. Named output fields retain their headings unless renamed.

## Basic

### Q001 — Orders · Id

**Difficulty** · Basic

**Source** · `sales.Orders` · `Id int` · `Total decimal(19,2)`

**Problem** · Write a query. In the checkout feed the order record represents the sale, independent of the invoice. Attribute each output field to the local source name “sale”.

**Expected output** · Id → Total

### Q002 — Customers · Id

**Difficulty** · Basic

**Source** · `core.Customers` · `Id int` · `Nickname nvarchar(100) NULL`

**Problem** · Write a query. The source register is used in its directory role, including anonymous nicknames. Attribute each output field to the local source name “directory”.

**Expected output** · Id → Nickname

### Q003 — Products · Category ID

**Difficulty** · Basic

**Source** · `catalog.Products` · `Label nvarchar(120)` · `CategoryId int`

**Problem** · Write a query. Prepare the category-facing model lookup using the merchandising role. Attribute each output field to the local source name “merch”.

**Expected output** · CategoryId → Label

### Q004 — Brands · Label

**Difficulty** · Basic

**Source** · `catalog.Brands` · `Id int` · `Label nvarchar(50)`

**Problem** · Write a query. The brand display precedes its key in the label service. Attribute each output field to the local source name “badge”.

**Expected output** · Label → Id

## Intermediate

### Q005 — Addresses · Customer ID

**Difficulty** · Intermediate

**Source** · `core.Addresses` · `CustomerId int` · `MarketId int` · `Street nvarchar(150)`

**Problem** · Write a query. Export saved delivery locations under a destination role distinct from customer residence. Attribute each output field to the local source name “destination”.

**Expected output** · CustomerId → MarketId → Street

### Q006 — Tickets · Closed At

**Difficulty** · Intermediate

**Source** · `support.Tickets` · `Id int` · `AgentId int NULL` · `ClosedAt datetime2(0) NULL`

**Problem** · Write a query. Keep unassigned and open cases in the service queue. Attribute each output field to the local source name “queue”.

**Expected output** · ClosedAt → AgentId → Id

### Q007 — Employees · Manager ID

**Difficulty** · Intermediate

**Source** · `hr.Employees` · `Id int` · `DepartmentId int` · `ManagerId int NULL`

**Problem** · Write a query. The reporting feed describes each worker in their subordinate role. Attribute each output field to the local source name “report”.

**Expected output** · ManagerId → DepartmentId → Id

### Q008 — Price History · Unit Price

**Difficulty** · Intermediate

**Source** · `catalog.PriceHistory` · `ProductId int` · `EffectiveOn date` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. The quote feed requires price first and no changes to validity dates. Attribute each output field to the local source name “quote”.

**Expected output** · UnitPrice → ProductId → EffectiveOn

## Advanced

### Q009 — Order Items · Variant ID

**Difficulty** · Advanced

**Source** · `sales.OrderItems` · `OrderId int` · `VariantId int` · `Qty int` · `UnitPrice decimal(19,2)`

**Problem** · Write a query. Use the detail role to attribute unit price and quantity to the purchased SKU. Attribute each output field to the local source name “detail”.

**Expected output** · VariantId → OrderId → Qty → UnitPrice

### Q010 — Shipments · Tracking Code

**Difficulty** · Advanced

**Source** · `logistics.Shipments` · `ProviderId int` · `DeliveredAt datetime2(0) NULL` · `TrackingCode nvarchar(40)`

**Problem** · Write a query. Retain the original carrier reference even for outstanding parcels. Attribute each output field to the local source name “dispatch”.

**Expected output** · TrackingCode → ProviderId → DeliveredAt

### Q011 — Subscriptions · Customer ID

**Difficulty** · Advanced

**Source** · `sales.Subscriptions` · `CustomerId int` · `PlanId int` · `StartedAt datetime2(0)` · `EndedAt datetime2(0) NULL`

**Problem** · Write a query. The retention extract needs both contract boundaries attributed to one membership source. Attribute each output field to the local source name “membership”.

**Expected output** · CustomerId → PlanId → StartedAt → EndedAt

### Q012 — Purchase Orders · Due On

**Difficulty** · Advanced

**Source** · `inventory.PurchaseOrders` · `SupplierId int` · `OrderedOn date` · `DueOn date` · `ReceivedOn date`

**Problem** · Write a query. Provide the service deadline and receipt chronology with explicit incoming-source attribution. Attribute each output field to the local source name “inbound”.

**Expected output** · DueOn → ReceivedOn → OrderedOn → SupplierId

## Edge

### Q013 — Raw Records · Raw Customer

**Difficulty** · Edge cases and logical traps

**Source** · `staging.RawRecords` · `ExternalId nvarchar(40) NULL` · `RawAmount nvarchar(40) NULL` · `RawCustomer nvarchar(40) NULL`

**Problem** · Write a query. Treat malformed references and repeated identifiers as received evidence. Attribute each output field to the local source name “sourceFile”.

**Expected output** · RawCustomer → RawAmount → ExternalId

### Q014 — App Events · Event Type

**Difficulty** · Edge cases and logical traps

**Source** · `analytics.AppEvents` · `CustomerId int NULL` · `OccurredAt datetimeoffset(3)` · `EventType nvarchar(32)`

**Problem** · Write a query. Preserve anonymous activity and the recorded time zone under an event-stream role. Attribute each output field to the local source name “stream”.

**Expected output** · EventType → CustomerId → OccurredAt

### Q015 — Movements · Reason

**Difficulty** · Edge cases and logical traps

**Source** · `inventory.Movements` · `InventoryId int` · `Reason nvarchar(20)` · `QtyDelta int`

**Problem** · Write a query. A stock journal must preserve signed corrections and name its single posting source consistently. Attribute each output field to the local source name “journal”.

**Expected output** · Reason → QtyDelta → InventoryId

### Q016 — Refunds · Amount

**Difficulty** · Edge cases and logical traps

**Source** · `finance.Refunds` · `PaymentId int` · `ReturnId int` · `Amount decimal(19,2)`

**Problem** · Write a query. A financial export must distinguish its credit source from the referenced tender while preserving negative amounts. Attribute each output field to the local source name “credit”.

**Expected output** · Amount → ReturnId → PaymentId
