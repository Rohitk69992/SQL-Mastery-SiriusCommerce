"""Ordered SQL Server schema. ? marks nullable, @ marks a referenced table."""
types = dict(i='int', b='bit', d='date', t='datetime2(0)', z='datetimeoffset(3)',
             m='decimal(19,2)', r='decimal(19,6)', u='uniqueidentifier', x='xml')
tables = {}
def table(name, description, columns, unique='', check=''):
    fields = {}
    for item in columns.split():
        field, token = item.split(':')
        kind = token.rstrip('?')
        ref = kind[1:] if kind.startswith('@') else None
        dtype = 'int' if ref else types.get(kind, f'nvarchar({kind})')
        fields[field] = (dtype, token.endswith('?'), ref)
    tables[name] = (description, fields, unique, check)

table('finance.Currencies','Reporting denominations','Code:3 Label:40','Code','LEN(Code)=3')
table('finance.ExchangeRates','Monthly local units per USD','CurrencyId:@finance.Currencies EffectiveOn:d UnitsPerUSD:r','CurrencyId,EffectiveOn','UnitsPerUSD>0')
table('core.Markets','Customer home geography and display currency','Country:40 City:60 ZoneName:64 CurrencyId:@finance.Currencies','Country,City')
table('core.Segments','Customer lifecycle bands','Label:40','Label')
table('core.Customers','Fictional customer identities and acquisition cohorts','FullName:100 Email:120 MarketId:@core.Markets JoinedAt:t BirthDate:d? Nickname:100? CreditLimit:m?','Email','BirthDate IS NULL OR BirthDate<JoinedAt')
table('core.SegmentHistory','Effective dated segment membership','CustomerId:@core.Customers SegmentId:@core.Segments ValidFrom:t','CustomerId,ValidFrom')
table('core.Addresses','Delivery address book','CustomerId:@core.Customers MarketId:@core.Markets Street:150 PostalCode:15? IsPrimary:b')
table('core.Preferences','Optional communication choices','CustomerId:@core.Customers EmailOptIn:b SmsOptIn:b LanguageCode:8','CustomerId')
table('core.LoyaltyAccounts','Rewards program enrollments','CustomerId:@core.Customers OpenedAt:t','CustomerId')
table('hr.Departments','Organizational units','Label:50','Label')
table('hr.Employees','Staff reporting tree','FullName:100 DepartmentId:@hr.Departments ManagerId:@hr.Employees? HiredOn:d LeftOn:d?','','(ManagerId IS NULL OR ManagerId<Id) AND (LeftOn IS NULL OR LeftOn>=HiredOn)')
table('hr.SalaryHistory','Annual base compensation changes','EmployeeId:@hr.Employees EffectiveOn:d AnnualUSD:m','EmployeeId,EffectiveOn','AnnualUSD>0')
table('hr.Attendance','Sample shift time sheets','EmployeeId:@hr.Employees WorkDate:d MinutesWorked:i','EmployeeId,WorkDate','MinutesWorked BETWEEN 0 AND 1440')
table('catalog.Categories','Product family tree','Label:70 ParentId:@catalog.Categories?','Label','ParentId IS NULL OR ParentId<Id')
table('catalog.Brands','Private labels','Label:50','Label')
table('catalog.Products','Catalog products','Label:120 CategoryId:@catalog.Categories BrandId:@catalog.Brands ReleasedOn:d','Label')
table('catalog.Variants','Orderable SKUs','ProductId:@catalog.Products SKU:30','SKU')
table('catalog.Attributes','Variant property definitions','Label:40','Label')
table('catalog.AttributeValues','Typed-by-definition variant options','VariantId:@catalog.Variants AttributeId:@catalog.Attributes OptionValue:50','VariantId,AttributeId')
table('catalog.PriceHistory','Effective dated USD unit prices','ProductId:@catalog.Products EffectiveOn:d UnitPrice:m','ProductId,EffectiveOn','UnitPrice>0')
table('inventory.Suppliers','Procurement partners','Label:90 MarketId:@core.Markets LeadDays:i','Label','LeadDays>0')
table('inventory.SupplierProducts','Approved sourcing terms','SupplierId:@inventory.Suppliers ProductId:@catalog.Products UnitCost:m','SupplierId,ProductId','UnitCost>0')
table('inventory.Warehouses','Fulfillment sites and planned sites','Label:60 MarketId:@core.Markets','Label')
table('inventory.Inventory','Stock by SKU and site','VariantId:@catalog.Variants WarehouseId:@inventory.Warehouses OnHand:i ReorderPoint:i','VariantId,WarehouseId','OnHand>=0 AND ReorderPoint>=0')
table('inventory.PurchaseOrders','Initial stock orders','SupplierId:@inventory.Suppliers WarehouseId:@inventory.Warehouses OrderedOn:d DueOn:d ReceivedOn:d','','DueOn>=OrderedOn AND ReceivedOn>=OrderedOn')
table('inventory.PurchaseOrderItems','Contract lines for initial stock','PurchaseOrderId:@inventory.PurchaseOrders SupplyId:@inventory.SupplierProducts VariantId:@catalog.Variants Qty:i','PurchaseOrderId,VariantId','Qty>0')
table('marketing.Campaigns','Promotion flight windows','Label:80 StartsOn:d EndsOn:d Budget:m','Label','EndsOn>=StartsOn AND Budget>=0')
table('marketing.Coupons','Campaign discount codes','CampaignId:@marketing.Campaigns Code:24 PercentOff:i ExpiresOn:d','Code','PercentOff BETWEEN 1 AND 90')
table('sales.Orders','Checkout header with discounted USD total','CustomerId:@core.Customers AddressId:@core.Addresses OrderedAt:t Status:16 Total:m','','Total>0 AND Status IN (\'Delivered\',\'Cancelled\',\'Processing\',\'Shipped\',\'Partial\')')
table('sales.OrderItems','Frozen checkout price, quantity and line discount','OrderId:@sales.Orders VariantId:@catalog.Variants Qty:i UnitPrice:m Discount:m','OrderId,VariantId','Qty>0 AND UnitPrice>0 AND Discount>=0 AND Discount<Qty*UnitPrice')
table('sales.StatusHistory','Selected order lifecycle transitions','OrderId:@sales.Orders Status:16 ChangedAt:t','OrderId,ChangedAt',"Status IN ('Placed','Paid','Delivered','Cancelled','Shipped','Partial','Processing')")
table('sales.Cancellations','Checkout cancellation reasons','OrderId:@sales.Orders CancelledAt:t Reason:60','OrderId')
table('sales.Carts','Saved and abandoned baskets','CustomerId:@core.Customers CreatedAt:t ConvertedOrderId:@sales.Orders?')
table('sales.CartItems','Basket contents','CartId:@sales.Carts VariantId:@catalog.Variants Qty:i','CartId,VariantId','Qty>0')
table('finance.PaymentMethods','Supported payment instruments without credentials','Label:30','Label')
table('finance.Payments','Tender allocations and failed attempts','OrderId:@sales.Orders MethodId:@finance.PaymentMethods Amount:m Status:16 AttemptedAt:t','',"Amount>0 AND Status IN ('Captured','Failed','Pending')")
table('finance.PaymentTransactions','Processor events including authorizations','PaymentId:@finance.Payments EventType:16 Amount:m OccurredAt:t','',"Amount>0 AND EventType IN ('Captured','Failed','Pending','Authorized')")
table('finance.Invoices','Issued invoices with immutable order line references','OrderId:@sales.Orders IssuedAt:t Amount:m','OrderId','Amount>0')
table('logistics.Providers','Parcel carriers','Label:40','Label')
table('logistics.Shipments','Dispatch and delivery milestones','OrderId:@sales.Orders ProviderId:@logistics.Providers ShippedAt:t PromisedAt:t DeliveredAt:t? TrackingCode:40','TrackingCode','PromisedAt>=ShippedAt AND (DeliveredAt IS NULL OR DeliveredAt>=ShippedAt)')
table('logistics.ShipmentItems','Explicit partial shipment allocations','ShipmentId:@logistics.Shipments OrderItemId:@sales.OrderItems Qty:i','ShipmentId,OrderItemId','Qty>0')
table('logistics.TrackingEvents','Selected carrier scans','ShipmentId:@logistics.Shipments ScannedAt:t EventType:30','ShipmentId,ScannedAt')
table('sales.Returns','Approved merchandise returns','OrderId:@sales.Orders ReceivedAt:t Reason:60','OrderId')
table('sales.ReturnItems','Accepted quantities and prorated credits','ReturnId:@sales.Returns OrderItemId:@sales.OrderItems Qty:i Credit:m','ReturnId,OrderItemId','Qty>0 AND Credit>0')
table('finance.Refunds','Negative credits to the original tender','PaymentId:@finance.Payments ReturnId:@sales.Returns RefundedAt:t Amount:m','ReturnId','Amount<0')
table('inventory.Movements','Stock receipts, consolidated issues and restocks','InventoryId:@inventory.Inventory PostedAt:t Reason:20 QtyDelta:i','InventoryId,PostedAt,Reason',"(Reason='Dispatch' AND QtyDelta<0) OR (Reason IN ('Opening','Receipt','Return') AND QtyDelta>0)")
table('core.LoyaltyTransactions','Earned rewards on completed orders','AccountId:@core.LoyaltyAccounts OrderId:@sales.Orders Points:i PostedAt:t','OrderId','Points>0')
table('catalog.Reviews','Verified purchaser product feedback','OrderItemId:@sales.OrderItems Rating:i Body:500? SubmittedAt:t','OrderItemId','Rating BETWEEN 1 AND 5')
table('marketing.Redemptions','Applied order promotions','CouponId:@marketing.Coupons OrderId:@sales.Orders Saved:m','OrderId','Saved>0')
table('marketing.Interactions','Contact and campaign funnel events','CampaignId:@marketing.Campaigns CustomerId:@core.Customers EventType:20 OccurredAt:t','',"EventType IN ('Sent','Opened','Clicked','Converted')")
table('sales.Plans','Recurring service offers','Label:40 MonthlyFee:m','Label','MonthlyFee>=0')
table('sales.Subscriptions','Membership contracts and churn','CustomerId:@core.Customers PlanId:@sales.Plans StartedAt:t EndedAt:t?','CustomerId,StartedAt','EndedAt IS NULL OR EndedAt>StartedAt')
table('sales.SubscriptionHistory','Subscription lifecycle events','SubscriptionId:@sales.Subscriptions ChangedAt:t Status:20','SubscriptionId,ChangedAt',"Status IN ('Active','Ended')")
table('support.Tickets','Customer service cases','CustomerId:@core.Customers OrderId:@sales.Orders? AgentId:@hr.Employees? OpenedAt:t ClosedAt:t? Subject:90','','ClosedAt IS NULL OR ClosedAt>=OpenedAt')
table('support.Messages','Case conversation entries','TicketId:@support.Tickets SentAt:t FromAgent:b Body:400')
table('support.FraudAlerts','Risk flags on payment attempts','PaymentId:@finance.Payments Score:i RaisedAt:t ReviewedBy:@hr.Employees?','PaymentId','Score BETWEEN 0 AND 100')
table('analytics.CustomerEvents','Customer activity timeline','CustomerId:@core.Customers OccurredAt:t EventType:30')
table('analytics.AuditLogs','Application entity change journal','ActorId:@hr.Employees? RecordedAt:t Entity:60 EntityId:i Detail:x')
table('analytics.AppEvents','Offset-aware telemetry with JSON payload','CustomerId:@core.Customers? OccurredAt:z EventType:32 Payload:1000','','ISJSON(Payload)=1')
table('staging.Batches','Incoming file provenance','SourceName:80 ImportedAt:t','SourceName')
table('staging.RawRecords','Untrusted external fields preserved verbatim','BatchId:@staging.Batches ExternalId:40? RawDate:40? RawAmount:40? RawCustomer:40? RawStatus:40?')
table('sandbox.Notes','Writable scratchpad in restored copies','Body:500? RecordedAt:t')
schemas = dict(core='Identities, geography and loyalty',catalog='Products, merchandising and feedback',
               sales='Checkout, returns and memberships',finance='USD billing, tender and conversion',
               inventory='Purchasing and stock ledger',logistics='Outbound fulfillment',
               marketing='Promotion attribution',hr='Organization and staffing',
               support='Service and fraud operations',analytics='Application observations',
               staging='Quarantined imports',sandbox='Disposable experiments')

def ddl():
    for schema in schemas:
        yield f'CREATE SCHEMA [{schema}] AUTHORIZATION dbo'
    for name, (_,fields,unique,check) in tables.items():
        short = name.split('.')[1]
        identity = ' IDENTITY(1,1)' if name=='sandbox.Notes' else ''
        defs = [f'Id int{identity} NOT NULL CONSTRAINT PK_{short} PRIMARY KEY CLUSTERED']
        for col,(kind,null,ref) in fields.items():
            default = ' DEFAULT SYSUTCDATETIME()' if col=='RecordedAt' else (' DEFAULT 0' if kind=='b' else '')
            defs.append(f"[{col}] {kind} {'NULL' if null else 'NOT NULL'}{default}")
            if ref:
                defs.append(f'CONSTRAINT FK_{short}_{col} FOREIGN KEY([{col}]) REFERENCES {ref}(Id)')
        if unique:
            defs.append(f'CONSTRAINT UQ_{short} UNIQUE ({unique})')
        if check:
            defs.append(f'CONSTRAINT CK_{short} CHECK ({check})')
        yield f'CREATE TABLE {name} (\n  '+',\n  '.join(defs)+'\n)'
    for name,(_,fields,unique,_) in tables.items():
        for col,(_,_,ref) in fields.items():
            if ref and unique.split(',')[0]!=col and (name,col) not in [('sales.Orders','CustomerId'),('analytics.AppEvents','CustomerId')]:
                yield f"CREATE INDEX IX_{name.split('.')[1]}_{col} ON {name}([{col}])"
    yield 'CREATE UNIQUE INDEX UX_PrimaryAddress ON core.Addresses(CustomerId) WHERE IsPrimary=1'
    yield 'CREATE INDEX IX_CustomerTime ON sales.Orders(CustomerId,OrderedAt) INCLUDE(Total,Status)'
    yield 'CREATE INDEX IX_OpenTickets ON support.Tickets(OpenedAt) INCLUDE(AgentId) WHERE ClosedAt IS NULL'
    yield 'CREATE SEQUENCE sandbox.ReferenceNumber AS bigint START WITH 1000'
    yield 'CREATE VIEW finance.InvoiceItems AS SELECT i.Id InvoiceId,l.Id OrderItemId,l.Qty,l.UnitPrice,l.Discount FROM finance.Invoices i JOIN sales.OrderItems l ON i.OrderId=l.OrderId'
    yield 'CREATE VIEW logistics.Allocations AS SELECT s.Id ShipmentId,l.Id OrderItemId,COALESCE(a.Qty,l.Qty) Qty FROM logistics.Shipments s JOIN sales.Orders o ON o.Id=s.OrderId JOIN sales.OrderItems l ON l.OrderId=o.Id LEFT JOIN logistics.ShipmentItems a ON a.ShipmentId=s.Id AND a.OrderItemId=l.Id WHERE o.Status<>\'Partial\' OR a.Id IS NOT NULL'
    for role in ['Analyst','Practitioner','Experimenter']:
        yield f'CREATE ROLE {role}'
        yield f'CREATE USER Test{role} WITHOUT LOGIN'
        yield f'ALTER ROLE {role} ADD MEMBER Test{role}'
    yield 'GRANT SELECT TO Analyst'
    yield 'GRANT SHOWPLAN TO Analyst'
    yield 'ALTER ROLE Analyst ADD MEMBER Practitioner'
    yield 'GRANT INSERT, UPDATE, DELETE TO Practitioner'
    yield 'ALTER ROLE Practitioner ADD MEMBER Experimenter'
    yield 'GRANT CREATE TABLE, CREATE VIEW, CREATE PROCEDURE, CREATE FUNCTION TO Experimenter'
    yield 'CREATE USER SandboxOwner WITHOUT LOGIN'
    yield 'ALTER AUTHORIZATION ON SCHEMA::sandbox TO SandboxOwner'
    yield 'GRANT ALTER, REFERENCES, EXECUTE ON SCHEMA::sandbox TO Experimenter'

