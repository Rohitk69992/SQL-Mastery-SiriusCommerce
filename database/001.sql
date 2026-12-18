CREATE SCHEMA [core] AUTHORIZATION dbo
GO
CREATE SCHEMA [catalog] AUTHORIZATION dbo
GO
CREATE SCHEMA [sales] AUTHORIZATION dbo
GO
CREATE SCHEMA [finance] AUTHORIZATION dbo
GO
CREATE SCHEMA [inventory] AUTHORIZATION dbo
GO
CREATE SCHEMA [logistics] AUTHORIZATION dbo
GO
CREATE SCHEMA [marketing] AUTHORIZATION dbo
GO
CREATE SCHEMA [hr] AUTHORIZATION dbo
GO
CREATE SCHEMA [support] AUTHORIZATION dbo
GO
CREATE SCHEMA [analytics] AUTHORIZATION dbo
GO
CREATE SCHEMA [staging] AUTHORIZATION dbo
GO
CREATE SCHEMA [sandbox] AUTHORIZATION dbo
GO
CREATE TABLE finance.Currencies (
  Id int NOT NULL CONSTRAINT PK_Currencies PRIMARY KEY CLUSTERED,
  [Code] nvarchar(3) NOT NULL,
  [Label] nvarchar(40) NOT NULL,
  CONSTRAINT UQ_Currencies UNIQUE (Code),
  CONSTRAINT CK_Currencies CHECK (LEN(Code)=3)
)
GO
CREATE TABLE finance.ExchangeRates (
  Id int NOT NULL CONSTRAINT PK_ExchangeRates PRIMARY KEY CLUSTERED,
  [CurrencyId] int NOT NULL,
  CONSTRAINT FK_ExchangeRates_CurrencyId FOREIGN KEY([CurrencyId]) REFERENCES finance.Currencies(Id),
  [EffectiveOn] date NOT NULL,
  [UnitsPerUSD] decimal(19,6) NOT NULL,
  CONSTRAINT UQ_ExchangeRates UNIQUE (CurrencyId,EffectiveOn),
  CONSTRAINT CK_ExchangeRates CHECK (UnitsPerUSD>0)
)
GO
CREATE TABLE core.Markets (
  Id int NOT NULL CONSTRAINT PK_Markets PRIMARY KEY CLUSTERED,
  [Country] nvarchar(40) NOT NULL,
  [City] nvarchar(60) NOT NULL,
  [ZoneName] nvarchar(64) NOT NULL,
  [CurrencyId] int NOT NULL,
  CONSTRAINT FK_Markets_CurrencyId FOREIGN KEY([CurrencyId]) REFERENCES finance.Currencies(Id),
  CONSTRAINT UQ_Markets UNIQUE (Country,City)
)
GO
CREATE TABLE core.Segments (
  Id int NOT NULL CONSTRAINT PK_Segments PRIMARY KEY CLUSTERED,
  [Label] nvarchar(40) NOT NULL,
  CONSTRAINT UQ_Segments UNIQUE (Label)
)
GO
CREATE TABLE core.Customers (
  Id int NOT NULL CONSTRAINT PK_Customers PRIMARY KEY CLUSTERED,
  [FullName] nvarchar(100) NOT NULL,
  [Email] nvarchar(120) NOT NULL,
  [MarketId] int NOT NULL,
  CONSTRAINT FK_Customers_MarketId FOREIGN KEY([MarketId]) REFERENCES core.Markets(Id),
  [JoinedAt] datetime2(0) NOT NULL,
  [BirthDate] date NULL,
  [Nickname] nvarchar(100) NULL,
  [CreditLimit] decimal(19,2) NULL,
  CONSTRAINT UQ_Customers UNIQUE (Email),
  CONSTRAINT CK_Customers CHECK (BirthDate IS NULL OR BirthDate<JoinedAt)
)
GO
CREATE TABLE core.SegmentHistory (
  Id int NOT NULL CONSTRAINT PK_SegmentHistory PRIMARY KEY CLUSTERED,
  [CustomerId] int NOT NULL,
  CONSTRAINT FK_SegmentHistory_CustomerId FOREIGN KEY([CustomerId]) REFERENCES core.Customers(Id),
  [SegmentId] int NOT NULL,
  CONSTRAINT FK_SegmentHistory_SegmentId FOREIGN KEY([SegmentId]) REFERENCES core.Segments(Id),
  [ValidFrom] datetime2(0) NOT NULL,
  CONSTRAINT UQ_SegmentHistory UNIQUE (CustomerId,ValidFrom)
)
GO
CREATE TABLE core.Addresses (
  Id int NOT NULL CONSTRAINT PK_Addresses PRIMARY KEY CLUSTERED,
  [CustomerId] int NOT NULL,
  CONSTRAINT FK_Addresses_CustomerId FOREIGN KEY([CustomerId]) REFERENCES core.Customers(Id),
  [MarketId] int NOT NULL,
  CONSTRAINT FK_Addresses_MarketId FOREIGN KEY([MarketId]) REFERENCES core.Markets(Id),
  [Street] nvarchar(150) NOT NULL,
  [PostalCode] nvarchar(15) NULL,
  [IsPrimary] bit NOT NULL
)
GO
CREATE TABLE core.Preferences (
  Id int NOT NULL CONSTRAINT PK_Preferences PRIMARY KEY CLUSTERED,
  [CustomerId] int NOT NULL,
  CONSTRAINT FK_Preferences_CustomerId FOREIGN KEY([CustomerId]) REFERENCES core.Customers(Id),
  [EmailOptIn] bit NOT NULL,
  [SmsOptIn] bit NOT NULL,
  [LanguageCode] nvarchar(8) NOT NULL,
  CONSTRAINT UQ_Preferences UNIQUE (CustomerId)
)
GO
CREATE TABLE core.LoyaltyAccounts (
  Id int NOT NULL CONSTRAINT PK_LoyaltyAccounts PRIMARY KEY CLUSTERED,
  [CustomerId] int NOT NULL,
  CONSTRAINT FK_LoyaltyAccounts_CustomerId FOREIGN KEY([CustomerId]) REFERENCES core.Customers(Id),
  [OpenedAt] datetime2(0) NOT NULL,
  CONSTRAINT UQ_LoyaltyAccounts UNIQUE (CustomerId)
)
GO
CREATE TABLE hr.Departments (
  Id int NOT NULL CONSTRAINT PK_Departments PRIMARY KEY CLUSTERED,
  [Label] nvarchar(50) NOT NULL,
  CONSTRAINT UQ_Departments UNIQUE (Label)
)
GO
CREATE TABLE hr.Employees (
  Id int NOT NULL CONSTRAINT PK_Employees PRIMARY KEY CLUSTERED,
  [FullName] nvarchar(100) NOT NULL,
  [DepartmentId] int NOT NULL,
  CONSTRAINT FK_Employees_DepartmentId FOREIGN KEY([DepartmentId]) REFERENCES hr.Departments(Id),
  [ManagerId] int NULL,
  CONSTRAINT FK_Employees_ManagerId FOREIGN KEY([ManagerId]) REFERENCES hr.Employees(Id),
  [HiredOn] date NOT NULL,
  [LeftOn] date NULL,
  CONSTRAINT CK_Employees CHECK ((ManagerId IS NULL OR ManagerId<Id) AND (LeftOn IS NULL OR LeftOn>=HiredOn))
)
GO
CREATE TABLE hr.SalaryHistory (
  Id int NOT NULL CONSTRAINT PK_SalaryHistory PRIMARY KEY CLUSTERED,
  [EmployeeId] int NOT NULL,
  CONSTRAINT FK_SalaryHistory_EmployeeId FOREIGN KEY([EmployeeId]) REFERENCES hr.Employees(Id),
  [EffectiveOn] date NOT NULL,
  [AnnualUSD] decimal(19,2) NOT NULL,
  CONSTRAINT UQ_SalaryHistory UNIQUE (EmployeeId,EffectiveOn),
  CONSTRAINT CK_SalaryHistory CHECK (AnnualUSD>0)
)
GO
CREATE TABLE hr.Attendance (
  Id int NOT NULL CONSTRAINT PK_Attendance PRIMARY KEY CLUSTERED,
  [EmployeeId] int NOT NULL,
  CONSTRAINT FK_Attendance_EmployeeId FOREIGN KEY([EmployeeId]) REFERENCES hr.Employees(Id),
  [WorkDate] date NOT NULL,
  [MinutesWorked] int NOT NULL,
  CONSTRAINT UQ_Attendance UNIQUE (EmployeeId,WorkDate),
  CONSTRAINT CK_Attendance CHECK (MinutesWorked BETWEEN 0 AND 1440)
)
GO
CREATE TABLE catalog.Categories (
  Id int NOT NULL CONSTRAINT PK_Categories PRIMARY KEY CLUSTERED,
  [Label] nvarchar(70) NOT NULL,
  [ParentId] int NULL,
  CONSTRAINT FK_Categories_ParentId FOREIGN KEY([ParentId]) REFERENCES catalog.Categories(Id),
  CONSTRAINT UQ_Categories UNIQUE (Label),
  CONSTRAINT CK_Categories CHECK (ParentId IS NULL OR ParentId<Id)
)
GO
CREATE TABLE catalog.Brands (
  Id int NOT NULL CONSTRAINT PK_Brands PRIMARY KEY CLUSTERED,
  [Label] nvarchar(50) NOT NULL,
  CONSTRAINT UQ_Brands UNIQUE (Label)
)
GO
CREATE TABLE catalog.Products (
  Id int NOT NULL CONSTRAINT PK_Products PRIMARY KEY CLUSTERED,
  [Label] nvarchar(120) NOT NULL,
  [CategoryId] int NOT NULL,
  CONSTRAINT FK_Products_CategoryId FOREIGN KEY([CategoryId]) REFERENCES catalog.Categories(Id),
  [BrandId] int NOT NULL,
  CONSTRAINT FK_Products_BrandId FOREIGN KEY([BrandId]) REFERENCES catalog.Brands(Id),
  [ReleasedOn] date NOT NULL,
  CONSTRAINT UQ_Products UNIQUE (Label)
)
GO
CREATE TABLE catalog.Variants (
  Id int NOT NULL CONSTRAINT PK_Variants PRIMARY KEY CLUSTERED,
  [ProductId] int NOT NULL,
  CONSTRAINT FK_Variants_ProductId FOREIGN KEY([ProductId]) REFERENCES catalog.Products(Id),
  [SKU] nvarchar(30) NOT NULL,
  CONSTRAINT UQ_Variants UNIQUE (SKU)
)
GO
CREATE TABLE catalog.Attributes (
  Id int NOT NULL CONSTRAINT PK_Attributes PRIMARY KEY CLUSTERED,
  [Label] nvarchar(40) NOT NULL,
  CONSTRAINT UQ_Attributes UNIQUE (Label)
)
GO
CREATE TABLE catalog.AttributeValues (
  Id int NOT NULL CONSTRAINT PK_AttributeValues PRIMARY KEY CLUSTERED,
  [VariantId] int NOT NULL,
  CONSTRAINT FK_AttributeValues_VariantId FOREIGN KEY([VariantId]) REFERENCES catalog.Variants(Id),
  [AttributeId] int NOT NULL,
  CONSTRAINT FK_AttributeValues_AttributeId FOREIGN KEY([AttributeId]) REFERENCES catalog.Attributes(Id),
  [OptionValue] nvarchar(50) NOT NULL,
  CONSTRAINT UQ_AttributeValues UNIQUE (VariantId,AttributeId)
)
GO
CREATE TABLE catalog.PriceHistory (
  Id int NOT NULL CONSTRAINT PK_PriceHistory PRIMARY KEY CLUSTERED,
  [ProductId] int NOT NULL,
  CONSTRAINT FK_PriceHistory_ProductId FOREIGN KEY([ProductId]) REFERENCES catalog.Products(Id),
  [EffectiveOn] date NOT NULL,
  [UnitPrice] decimal(19,2) NOT NULL,
  CONSTRAINT UQ_PriceHistory UNIQUE (ProductId,EffectiveOn),
  CONSTRAINT CK_PriceHistory CHECK (UnitPrice>0)
)
GO
CREATE TABLE inventory.Suppliers (
  Id int NOT NULL CONSTRAINT PK_Suppliers PRIMARY KEY CLUSTERED,
  [Label] nvarchar(90) NOT NULL,
  [MarketId] int NOT NULL,
  CONSTRAINT FK_Suppliers_MarketId FOREIGN KEY([MarketId]) REFERENCES core.Markets(Id),
  [LeadDays] int NOT NULL,
  CONSTRAINT UQ_Suppliers UNIQUE (Label),
  CONSTRAINT CK_Suppliers CHECK (LeadDays>0)
)
GO
CREATE TABLE inventory.SupplierProducts (
  Id int NOT NULL CONSTRAINT PK_SupplierProducts PRIMARY KEY CLUSTERED,
  [SupplierId] int NOT NULL,
  CONSTRAINT FK_SupplierProducts_SupplierId FOREIGN KEY([SupplierId]) REFERENCES inventory.Suppliers(Id),
  [ProductId] int NOT NULL,
  CONSTRAINT FK_SupplierProducts_ProductId FOREIGN KEY([ProductId]) REFERENCES catalog.Products(Id),
  [UnitCost] decimal(19,2) NOT NULL,
  CONSTRAINT UQ_SupplierProducts UNIQUE (SupplierId,ProductId),
  CONSTRAINT CK_SupplierProducts CHECK (UnitCost>0)
)
GO
CREATE TABLE inventory.Warehouses (
  Id int NOT NULL CONSTRAINT PK_Warehouses PRIMARY KEY CLUSTERED,
  [Label] nvarchar(60) NOT NULL,
  [MarketId] int NOT NULL,
  CONSTRAINT FK_Warehouses_MarketId FOREIGN KEY([MarketId]) REFERENCES core.Markets(Id),
  CONSTRAINT UQ_Warehouses UNIQUE (Label)
)
GO
CREATE TABLE inventory.Inventory (
  Id int NOT NULL CONSTRAINT PK_Inventory PRIMARY KEY CLUSTERED,
  [VariantId] int NOT NULL,
  CONSTRAINT FK_Inventory_VariantId FOREIGN KEY([VariantId]) REFERENCES catalog.Variants(Id),
  [WarehouseId] int NOT NULL,
  CONSTRAINT FK_Inventory_WarehouseId FOREIGN KEY([WarehouseId]) REFERENCES inventory.Warehouses(Id),
  [OnHand] int NOT NULL,
  [ReorderPoint] int NOT NULL,
  CONSTRAINT UQ_Inventory UNIQUE (VariantId,WarehouseId),
  CONSTRAINT CK_Inventory CHECK (OnHand>=0 AND ReorderPoint>=0)
)
GO
CREATE TABLE inventory.PurchaseOrders (
  Id int NOT NULL CONSTRAINT PK_PurchaseOrders PRIMARY KEY CLUSTERED,
  [SupplierId] int NOT NULL,
  CONSTRAINT FK_PurchaseOrders_SupplierId FOREIGN KEY([SupplierId]) REFERENCES inventory.Suppliers(Id),
  [WarehouseId] int NOT NULL,
  CONSTRAINT FK_PurchaseOrders_WarehouseId FOREIGN KEY([WarehouseId]) REFERENCES inventory.Warehouses(Id),
  [OrderedOn] date NOT NULL,
  [DueOn] date NOT NULL,
  [ReceivedOn] date NOT NULL,
  CONSTRAINT CK_PurchaseOrders CHECK (DueOn>=OrderedOn AND ReceivedOn>=OrderedOn)
)
GO
CREATE TABLE inventory.PurchaseOrderItems (
  Id int NOT NULL CONSTRAINT PK_PurchaseOrderItems PRIMARY KEY CLUSTERED,
  [PurchaseOrderId] int NOT NULL,
  CONSTRAINT FK_PurchaseOrderItems_PurchaseOrderId FOREIGN KEY([PurchaseOrderId]) REFERENCES inventory.PurchaseOrders(Id),
  [SupplyId] int NOT NULL,
  CONSTRAINT FK_PurchaseOrderItems_SupplyId FOREIGN KEY([SupplyId]) REFERENCES inventory.SupplierProducts(Id),
  [VariantId] int NOT NULL,
  CONSTRAINT FK_PurchaseOrderItems_VariantId FOREIGN KEY([VariantId]) REFERENCES catalog.Variants(Id),
  [Qty] int NOT NULL,
  CONSTRAINT UQ_PurchaseOrderItems UNIQUE (PurchaseOrderId,VariantId),
  CONSTRAINT CK_PurchaseOrderItems CHECK (Qty>0)
)
GO
CREATE TABLE marketing.Campaigns (
  Id int NOT NULL CONSTRAINT PK_Campaigns PRIMARY KEY CLUSTERED,
  [Label] nvarchar(80) NOT NULL,
  [StartsOn] date NOT NULL,
  [EndsOn] date NOT NULL,
  [Budget] decimal(19,2) NOT NULL,
  CONSTRAINT UQ_Campaigns UNIQUE (Label),
  CONSTRAINT CK_Campaigns CHECK (EndsOn>=StartsOn AND Budget>=0)
)
GO
CREATE TABLE marketing.Coupons (
  Id int NOT NULL CONSTRAINT PK_Coupons PRIMARY KEY CLUSTERED,
  [CampaignId] int NOT NULL,
  CONSTRAINT FK_Coupons_CampaignId FOREIGN KEY([CampaignId]) REFERENCES marketing.Campaigns(Id),
  [Code] nvarchar(24) NOT NULL,
  [PercentOff] int NOT NULL,
  [ExpiresOn] date NOT NULL,
  CONSTRAINT UQ_Coupons UNIQUE (Code),
  CONSTRAINT CK_Coupons CHECK (PercentOff BETWEEN 1 AND 90)
)
GO
CREATE TABLE sales.Orders (
  Id int NOT NULL CONSTRAINT PK_Orders PRIMARY KEY CLUSTERED,
  [CustomerId] int NOT NULL,
  CONSTRAINT FK_Orders_CustomerId FOREIGN KEY([CustomerId]) REFERENCES core.Customers(Id),
  [AddressId] int NOT NULL,
  CONSTRAINT FK_Orders_AddressId FOREIGN KEY([AddressId]) REFERENCES core.Addresses(Id),
  [OrderedAt] datetime2(0) NOT NULL,
  [Status] nvarchar(16) NOT NULL,
  [Total] decimal(19,2) NOT NULL,
  CONSTRAINT CK_Orders CHECK (Total>0 AND Status IN ('Delivered','Cancelled','Processing','Shipped','Partial'))
)
GO
CREATE TABLE sales.OrderItems (
  Id int NOT NULL CONSTRAINT PK_OrderItems PRIMARY KEY CLUSTERED,
  [OrderId] int NOT NULL,
  CONSTRAINT FK_OrderItems_OrderId FOREIGN KEY([OrderId]) REFERENCES sales.Orders(Id),
  [VariantId] int NOT NULL,
  CONSTRAINT FK_OrderItems_VariantId FOREIGN KEY([VariantId]) REFERENCES catalog.Variants(Id),
  [Qty] int NOT NULL,
  [UnitPrice] decimal(19,2) NOT NULL,
  [Discount] decimal(19,2) NOT NULL,
  CONSTRAINT UQ_OrderItems UNIQUE (OrderId,VariantId),
  CONSTRAINT CK_OrderItems CHECK (Qty>0 AND UnitPrice>0 AND Discount>=0 AND Discount<Qty*UnitPrice)
)
GO
CREATE TABLE sales.StatusHistory (
  Id int NOT NULL CONSTRAINT PK_StatusHistory PRIMARY KEY CLUSTERED,
  [OrderId] int NOT NULL,
  CONSTRAINT FK_StatusHistory_OrderId FOREIGN KEY([OrderId]) REFERENCES sales.Orders(Id),
  [Status] nvarchar(16) NOT NULL,
  [ChangedAt] datetime2(0) NOT NULL,
  CONSTRAINT UQ_StatusHistory UNIQUE (OrderId,ChangedAt),
  CONSTRAINT CK_StatusHistory CHECK (Status IN ('Placed','Paid','Delivered','Cancelled','Shipped','Partial','Processing'))
)
GO
CREATE TABLE sales.Cancellations (
  Id int NOT NULL CONSTRAINT PK_Cancellations PRIMARY KEY CLUSTERED,
  [OrderId] int NOT NULL,
  CONSTRAINT FK_Cancellations_OrderId FOREIGN KEY([OrderId]) REFERENCES sales.Orders(Id),
  [CancelledAt] datetime2(0) NOT NULL,
  [Reason] nvarchar(60) NOT NULL,
  CONSTRAINT UQ_Cancellations UNIQUE (OrderId)
)
GO
CREATE TABLE sales.Carts (
  Id int NOT NULL CONSTRAINT PK_Carts PRIMARY KEY CLUSTERED,
  [CustomerId] int NOT NULL,
  CONSTRAINT FK_Carts_CustomerId FOREIGN KEY([CustomerId]) REFERENCES core.Customers(Id),
  [CreatedAt] datetime2(0) NOT NULL,
  [ConvertedOrderId] int NULL,
  CONSTRAINT FK_Carts_ConvertedOrderId FOREIGN KEY([ConvertedOrderId]) REFERENCES sales.Orders(Id)
)
GO
CREATE TABLE sales.CartItems (
  Id int NOT NULL CONSTRAINT PK_CartItems PRIMARY KEY CLUSTERED,
  [CartId] int NOT NULL,
  CONSTRAINT FK_CartItems_CartId FOREIGN KEY([CartId]) REFERENCES sales.Carts(Id),
  [VariantId] int NOT NULL,
  CONSTRAINT FK_CartItems_VariantId FOREIGN KEY([VariantId]) REFERENCES catalog.Variants(Id),
  [Qty] int NOT NULL,
  CONSTRAINT UQ_CartItems UNIQUE (CartId,VariantId),
  CONSTRAINT CK_CartItems CHECK (Qty>0)
)
GO
CREATE TABLE finance.PaymentMethods (
  Id int NOT NULL CONSTRAINT PK_PaymentMethods PRIMARY KEY CLUSTERED,
  [Label] nvarchar(30) NOT NULL,
  CONSTRAINT UQ_PaymentMethods UNIQUE (Label)
)
GO
CREATE TABLE finance.Payments (
  Id int NOT NULL CONSTRAINT PK_Payments PRIMARY KEY CLUSTERED,
  [OrderId] int NOT NULL,
  CONSTRAINT FK_Payments_OrderId FOREIGN KEY([OrderId]) REFERENCES sales.Orders(Id),
  [MethodId] int NOT NULL,
  CONSTRAINT FK_Payments_MethodId FOREIGN KEY([MethodId]) REFERENCES finance.PaymentMethods(Id),
  [Amount] decimal(19,2) NOT NULL,
  [Status] nvarchar(16) NOT NULL,
  [AttemptedAt] datetime2(0) NOT NULL,
  CONSTRAINT CK_Payments CHECK (Amount>0 AND Status IN ('Captured','Failed','Pending'))
)
GO
CREATE TABLE finance.PaymentTransactions (
  Id int NOT NULL CONSTRAINT PK_PaymentTransactions PRIMARY KEY CLUSTERED,
  [PaymentId] int NOT NULL,
  CONSTRAINT FK_PaymentTransactions_PaymentId FOREIGN KEY([PaymentId]) REFERENCES finance.Payments(Id),
  [EventType] nvarchar(16) NOT NULL,
  [Amount] decimal(19,2) NOT NULL,
  [OccurredAt] datetime2(0) NOT NULL,
  CONSTRAINT CK_PaymentTransactions CHECK (Amount>0 AND EventType IN ('Captured','Failed','Pending','Authorized'))
)
GO
CREATE TABLE finance.Invoices (
  Id int NOT NULL CONSTRAINT PK_Invoices PRIMARY KEY CLUSTERED,
  [OrderId] int NOT NULL,
  CONSTRAINT FK_Invoices_OrderId FOREIGN KEY([OrderId]) REFERENCES sales.Orders(Id),
  [IssuedAt] datetime2(0) NOT NULL,
  [Amount] decimal(19,2) NOT NULL,
  CONSTRAINT UQ_Invoices UNIQUE (OrderId),
  CONSTRAINT CK_Invoices CHECK (Amount>0)
)
GO
CREATE TABLE logistics.Providers (
  Id int NOT NULL CONSTRAINT PK_Providers PRIMARY KEY CLUSTERED,
  [Label] nvarchar(40) NOT NULL,
  CONSTRAINT UQ_Providers UNIQUE (Label)
)
GO
CREATE TABLE logistics.Shipments (
  Id int NOT NULL CONSTRAINT PK_Shipments PRIMARY KEY CLUSTERED,
  [OrderId] int NOT NULL,
  CONSTRAINT FK_Shipments_OrderId FOREIGN KEY([OrderId]) REFERENCES sales.Orders(Id),
  [ProviderId] int NOT NULL,
  CONSTRAINT FK_Shipments_ProviderId FOREIGN KEY([ProviderId]) REFERENCES logistics.Providers(Id),
  [ShippedAt] datetime2(0) NOT NULL,
  [PromisedAt] datetime2(0) NOT NULL,
  [DeliveredAt] datetime2(0) NULL,
  [TrackingCode] nvarchar(40) NOT NULL,
  CONSTRAINT UQ_Shipments UNIQUE (TrackingCode),
  CONSTRAINT CK_Shipments CHECK (PromisedAt>=ShippedAt AND (DeliveredAt IS NULL OR DeliveredAt>=ShippedAt))
)
GO
CREATE TABLE logistics.ShipmentItems (
  Id int NOT NULL CONSTRAINT PK_ShipmentItems PRIMARY KEY CLUSTERED,
  [ShipmentId] int NOT NULL,
  CONSTRAINT FK_ShipmentItems_ShipmentId FOREIGN KEY([ShipmentId]) REFERENCES logistics.Shipments(Id),
  [OrderItemId] int NOT NULL,
  CONSTRAINT FK_ShipmentItems_OrderItemId FOREIGN KEY([OrderItemId]) REFERENCES sales.OrderItems(Id),
  [Qty] int NOT NULL,
  CONSTRAINT UQ_ShipmentItems UNIQUE (ShipmentId,OrderItemId),
  CONSTRAINT CK_ShipmentItems CHECK (Qty>0)
)
GO
CREATE TABLE logistics.TrackingEvents (
  Id int NOT NULL CONSTRAINT PK_TrackingEvents PRIMARY KEY CLUSTERED,
  [ShipmentId] int NOT NULL,
  CONSTRAINT FK_TrackingEvents_ShipmentId FOREIGN KEY([ShipmentId]) REFERENCES logistics.Shipments(Id),
  [ScannedAt] datetime2(0) NOT NULL,
  [EventType] nvarchar(30) NOT NULL,
  CONSTRAINT UQ_TrackingEvents UNIQUE (ShipmentId,ScannedAt)
)
GO
CREATE TABLE sales.Returns (
  Id int NOT NULL CONSTRAINT PK_Returns PRIMARY KEY CLUSTERED,
  [OrderId] int NOT NULL,
  CONSTRAINT FK_Returns_OrderId FOREIGN KEY([OrderId]) REFERENCES sales.Orders(Id),
  [ReceivedAt] datetime2(0) NOT NULL,
  [Reason] nvarchar(60) NOT NULL,
  CONSTRAINT UQ_Returns UNIQUE (OrderId)
)
GO
CREATE TABLE sales.ReturnItems (
  Id int NOT NULL CONSTRAINT PK_ReturnItems PRIMARY KEY CLUSTERED,
  [ReturnId] int NOT NULL,
  CONSTRAINT FK_ReturnItems_ReturnId FOREIGN KEY([ReturnId]) REFERENCES sales.Returns(Id),
  [OrderItemId] int NOT NULL,
  CONSTRAINT FK_ReturnItems_OrderItemId FOREIGN KEY([OrderItemId]) REFERENCES sales.OrderItems(Id),
  [Qty] int NOT NULL,
  [Credit] decimal(19,2) NOT NULL,
  CONSTRAINT UQ_ReturnItems UNIQUE (ReturnId,OrderItemId),
  CONSTRAINT CK_ReturnItems CHECK (Qty>0 AND Credit>0)
)
GO
CREATE TABLE finance.Refunds (
  Id int NOT NULL CONSTRAINT PK_Refunds PRIMARY KEY CLUSTERED,
  [PaymentId] int NOT NULL,
  CONSTRAINT FK_Refunds_PaymentId FOREIGN KEY([PaymentId]) REFERENCES finance.Payments(Id),
  [ReturnId] int NOT NULL,
  CONSTRAINT FK_Refunds_ReturnId FOREIGN KEY([ReturnId]) REFERENCES sales.Returns(Id),
  [RefundedAt] datetime2(0) NOT NULL,
  [Amount] decimal(19,2) NOT NULL,
  CONSTRAINT UQ_Refunds UNIQUE (ReturnId),
  CONSTRAINT CK_Refunds CHECK (Amount<0)
)
GO
CREATE TABLE inventory.Movements (
  Id int NOT NULL CONSTRAINT PK_Movements PRIMARY KEY CLUSTERED,
  [InventoryId] int NOT NULL,
  CONSTRAINT FK_Movements_InventoryId FOREIGN KEY([InventoryId]) REFERENCES inventory.Inventory(Id),
  [PostedAt] datetime2(0) NOT NULL,
  [Reason] nvarchar(20) NOT NULL,
  [QtyDelta] int NOT NULL,
  CONSTRAINT UQ_Movements UNIQUE (InventoryId,PostedAt,Reason),
  CONSTRAINT CK_Movements CHECK ((Reason='Dispatch' AND QtyDelta<0) OR (Reason IN ('Opening','Receipt','Return') AND QtyDelta>0))
)
GO
CREATE TABLE core.LoyaltyTransactions (
  Id int NOT NULL CONSTRAINT PK_LoyaltyTransactions PRIMARY KEY CLUSTERED,
  [AccountId] int NOT NULL,
  CONSTRAINT FK_LoyaltyTransactions_AccountId FOREIGN KEY([AccountId]) REFERENCES core.LoyaltyAccounts(Id),
  [OrderId] int NOT NULL,
  CONSTRAINT FK_LoyaltyTransactions_OrderId FOREIGN KEY([OrderId]) REFERENCES sales.Orders(Id),
  [Points] int NOT NULL,
  [PostedAt] datetime2(0) NOT NULL,
  CONSTRAINT UQ_LoyaltyTransactions UNIQUE (OrderId),
  CONSTRAINT CK_LoyaltyTransactions CHECK (Points>0)
)
GO
CREATE TABLE catalog.Reviews (
  Id int NOT NULL CONSTRAINT PK_Reviews PRIMARY KEY CLUSTERED,
  [OrderItemId] int NOT NULL,
  CONSTRAINT FK_Reviews_OrderItemId FOREIGN KEY([OrderItemId]) REFERENCES sales.OrderItems(Id),
  [Rating] int NOT NULL,
  [Body] nvarchar(500) NULL,
  [SubmittedAt] datetime2(0) NOT NULL,
  CONSTRAINT UQ_Reviews UNIQUE (OrderItemId),
  CONSTRAINT CK_Reviews CHECK (Rating BETWEEN 1 AND 5)
)
GO
CREATE TABLE marketing.Redemptions (
  Id int NOT NULL CONSTRAINT PK_Redemptions PRIMARY KEY CLUSTERED,
  [CouponId] int NOT NULL,
  CONSTRAINT FK_Redemptions_CouponId FOREIGN KEY([CouponId]) REFERENCES marketing.Coupons(Id),
  [OrderId] int NOT NULL,
  CONSTRAINT FK_Redemptions_OrderId FOREIGN KEY([OrderId]) REFERENCES sales.Orders(Id),
  [Saved] decimal(19,2) NOT NULL,
  CONSTRAINT UQ_Redemptions UNIQUE (OrderId),
  CONSTRAINT CK_Redemptions CHECK (Saved>0)
)
GO
CREATE TABLE marketing.Interactions (
  Id int NOT NULL CONSTRAINT PK_Interactions PRIMARY KEY CLUSTERED,
  [CampaignId] int NOT NULL,
  CONSTRAINT FK_Interactions_CampaignId FOREIGN KEY([CampaignId]) REFERENCES marketing.Campaigns(Id),
  [CustomerId] int NOT NULL,
  CONSTRAINT FK_Interactions_CustomerId FOREIGN KEY([CustomerId]) REFERENCES core.Customers(Id),
  [EventType] nvarchar(20) NOT NULL,
  [OccurredAt] datetime2(0) NOT NULL,
  CONSTRAINT CK_Interactions CHECK (EventType IN ('Sent','Opened','Clicked','Converted'))
)
GO
CREATE TABLE sales.Plans (
  Id int NOT NULL CONSTRAINT PK_Plans PRIMARY KEY CLUSTERED,
  [Label] nvarchar(40) NOT NULL,
  [MonthlyFee] decimal(19,2) NOT NULL,
  CONSTRAINT UQ_Plans UNIQUE (Label),
  CONSTRAINT CK_Plans CHECK (MonthlyFee>=0)
)
GO
CREATE TABLE sales.Subscriptions (
  Id int NOT NULL CONSTRAINT PK_Subscriptions PRIMARY KEY CLUSTERED,
  [CustomerId] int NOT NULL,
  CONSTRAINT FK_Subscriptions_CustomerId FOREIGN KEY([CustomerId]) REFERENCES core.Customers(Id),
  [PlanId] int NOT NULL,
  CONSTRAINT FK_Subscriptions_PlanId FOREIGN KEY([PlanId]) REFERENCES sales.Plans(Id),
  [StartedAt] datetime2(0) NOT NULL,
  [EndedAt] datetime2(0) NULL,
  CONSTRAINT UQ_Subscriptions UNIQUE (CustomerId,StartedAt),
  CONSTRAINT CK_Subscriptions CHECK (EndedAt IS NULL OR EndedAt>StartedAt)
)
GO
CREATE TABLE sales.SubscriptionHistory (
  Id int NOT NULL CONSTRAINT PK_SubscriptionHistory PRIMARY KEY CLUSTERED,
  [SubscriptionId] int NOT NULL,
  CONSTRAINT FK_SubscriptionHistory_SubscriptionId FOREIGN KEY([SubscriptionId]) REFERENCES sales.Subscriptions(Id),
  [ChangedAt] datetime2(0) NOT NULL,
  [Status] nvarchar(20) NOT NULL,
  CONSTRAINT UQ_SubscriptionHistory UNIQUE (SubscriptionId,ChangedAt),
  CONSTRAINT CK_SubscriptionHistory CHECK (Status IN ('Active','Ended'))
)
GO
CREATE TABLE support.Tickets (
  Id int NOT NULL CONSTRAINT PK_Tickets PRIMARY KEY CLUSTERED,
  [CustomerId] int NOT NULL,
  CONSTRAINT FK_Tickets_CustomerId FOREIGN KEY([CustomerId]) REFERENCES core.Customers(Id),
  [OrderId] int NULL,
  CONSTRAINT FK_Tickets_OrderId FOREIGN KEY([OrderId]) REFERENCES sales.Orders(Id),
  [AgentId] int NULL,
  CONSTRAINT FK_Tickets_AgentId FOREIGN KEY([AgentId]) REFERENCES hr.Employees(Id),
  [OpenedAt] datetime2(0) NOT NULL,
  [ClosedAt] datetime2(0) NULL,
  [Subject] nvarchar(90) NOT NULL,
  CONSTRAINT CK_Tickets CHECK (ClosedAt IS NULL OR ClosedAt>=OpenedAt)
)
GO
CREATE TABLE support.Messages (
  Id int NOT NULL CONSTRAINT PK_Messages PRIMARY KEY CLUSTERED,
  [TicketId] int NOT NULL,
  CONSTRAINT FK_Messages_TicketId FOREIGN KEY([TicketId]) REFERENCES support.Tickets(Id),
  [SentAt] datetime2(0) NOT NULL,
  [FromAgent] bit NOT NULL,
  [Body] nvarchar(400) NOT NULL
)
GO
CREATE TABLE support.FraudAlerts (
  Id int NOT NULL CONSTRAINT PK_FraudAlerts PRIMARY KEY CLUSTERED,
  [PaymentId] int NOT NULL,
  CONSTRAINT FK_FraudAlerts_PaymentId FOREIGN KEY([PaymentId]) REFERENCES finance.Payments(Id),
  [Score] int NOT NULL,
  [RaisedAt] datetime2(0) NOT NULL,
  [ReviewedBy] int NULL,
  CONSTRAINT FK_FraudAlerts_ReviewedBy FOREIGN KEY([ReviewedBy]) REFERENCES hr.Employees(Id),
  CONSTRAINT UQ_FraudAlerts UNIQUE (PaymentId),
  CONSTRAINT CK_FraudAlerts CHECK (Score BETWEEN 0 AND 100)
)
GO
CREATE TABLE analytics.CustomerEvents (
  Id int NOT NULL CONSTRAINT PK_CustomerEvents PRIMARY KEY CLUSTERED,
  [CustomerId] int NOT NULL,
  CONSTRAINT FK_CustomerEvents_CustomerId FOREIGN KEY([CustomerId]) REFERENCES core.Customers(Id),
  [OccurredAt] datetime2(0) NOT NULL,
  [EventType] nvarchar(30) NOT NULL
)
GO
CREATE TABLE analytics.AuditLogs (
  Id int NOT NULL CONSTRAINT PK_AuditLogs PRIMARY KEY CLUSTERED,
  [ActorId] int NULL,
  CONSTRAINT FK_AuditLogs_ActorId FOREIGN KEY([ActorId]) REFERENCES hr.Employees(Id),
  [RecordedAt] datetime2(0) NOT NULL DEFAULT SYSUTCDATETIME(),
  [Entity] nvarchar(60) NOT NULL,
  [EntityId] int NOT NULL,
  [Detail] xml NOT NULL
)
GO
CREATE TABLE analytics.AppEvents (
  Id int NOT NULL CONSTRAINT PK_AppEvents PRIMARY KEY CLUSTERED,
  [CustomerId] int NULL,
  CONSTRAINT FK_AppEvents_CustomerId FOREIGN KEY([CustomerId]) REFERENCES core.Customers(Id),
  [OccurredAt] datetimeoffset(3) NOT NULL,
  [EventType] nvarchar(32) NOT NULL,
  [Payload] nvarchar(1000) NOT NULL,
  CONSTRAINT CK_AppEvents CHECK (ISJSON(Payload)=1)
)
GO
CREATE TABLE staging.Batches (
  Id int NOT NULL CONSTRAINT PK_Batches PRIMARY KEY CLUSTERED,
  [SourceName] nvarchar(80) NOT NULL,
  [ImportedAt] datetime2(0) NOT NULL,
  CONSTRAINT UQ_Batches UNIQUE (SourceName)
)
GO
CREATE TABLE staging.RawRecords (
  Id int NOT NULL CONSTRAINT PK_RawRecords PRIMARY KEY CLUSTERED,
  [BatchId] int NOT NULL,
  CONSTRAINT FK_RawRecords_BatchId FOREIGN KEY([BatchId]) REFERENCES staging.Batches(Id),
  [ExternalId] nvarchar(40) NULL,
  [RawDate] nvarchar(40) NULL,
  [RawAmount] nvarchar(40) NULL,
  [RawCustomer] nvarchar(40) NULL,
  [RawStatus] nvarchar(40) NULL
)
GO
CREATE TABLE sandbox.Notes (
  Id int IDENTITY(1,1) NOT NULL CONSTRAINT PK_Notes PRIMARY KEY CLUSTERED,
  [Body] nvarchar(500) NULL,
  [RecordedAt] datetime2(0) NOT NULL DEFAULT SYSUTCDATETIME()
)
GO
CREATE INDEX IX_Markets_CurrencyId ON core.Markets([CurrencyId])
GO
CREATE INDEX IX_Customers_MarketId ON core.Customers([MarketId])
GO
CREATE INDEX IX_SegmentHistory_SegmentId ON core.SegmentHistory([SegmentId])
GO
CREATE INDEX IX_Addresses_CustomerId ON core.Addresses([CustomerId])
GO
CREATE INDEX IX_Addresses_MarketId ON core.Addresses([MarketId])
GO
CREATE INDEX IX_Employees_DepartmentId ON hr.Employees([DepartmentId])
GO
CREATE INDEX IX_Employees_ManagerId ON hr.Employees([ManagerId])
GO
CREATE INDEX IX_Categories_ParentId ON catalog.Categories([ParentId])
GO
CREATE INDEX IX_Products_CategoryId ON catalog.Products([CategoryId])
GO
CREATE INDEX IX_Products_BrandId ON catalog.Products([BrandId])
GO
CREATE INDEX IX_Variants_ProductId ON catalog.Variants([ProductId])
GO
CREATE INDEX IX_AttributeValues_AttributeId ON catalog.AttributeValues([AttributeId])
GO
CREATE INDEX IX_Suppliers_MarketId ON inventory.Suppliers([MarketId])
GO
CREATE INDEX IX_SupplierProducts_ProductId ON inventory.SupplierProducts([ProductId])
GO
CREATE INDEX IX_Warehouses_MarketId ON inventory.Warehouses([MarketId])
GO
CREATE INDEX IX_Inventory_WarehouseId ON inventory.Inventory([WarehouseId])
GO
CREATE INDEX IX_PurchaseOrders_SupplierId ON inventory.PurchaseOrders([SupplierId])
GO
CREATE INDEX IX_PurchaseOrders_WarehouseId ON inventory.PurchaseOrders([WarehouseId])
GO
CREATE INDEX IX_PurchaseOrderItems_SupplyId ON inventory.PurchaseOrderItems([SupplyId])
GO
CREATE INDEX IX_PurchaseOrderItems_VariantId ON inventory.PurchaseOrderItems([VariantId])
GO
CREATE INDEX IX_Coupons_CampaignId ON marketing.Coupons([CampaignId])
GO
CREATE INDEX IX_Orders_AddressId ON sales.Orders([AddressId])
GO
CREATE INDEX IX_OrderItems_VariantId ON sales.OrderItems([VariantId])
GO
CREATE INDEX IX_Carts_CustomerId ON sales.Carts([CustomerId])
GO
CREATE INDEX IX_Carts_ConvertedOrderId ON sales.Carts([ConvertedOrderId])
GO
CREATE INDEX IX_CartItems_VariantId ON sales.CartItems([VariantId])
GO
CREATE INDEX IX_Payments_OrderId ON finance.Payments([OrderId])
GO
CREATE INDEX IX_Payments_MethodId ON finance.Payments([MethodId])
GO
CREATE INDEX IX_PaymentTransactions_PaymentId ON finance.PaymentTransactions([PaymentId])
GO
CREATE INDEX IX_Shipments_OrderId ON logistics.Shipments([OrderId])
GO
CREATE INDEX IX_Shipments_ProviderId ON logistics.Shipments([ProviderId])
GO
CREATE INDEX IX_ShipmentItems_OrderItemId ON logistics.ShipmentItems([OrderItemId])
GO
CREATE INDEX IX_ReturnItems_OrderItemId ON sales.ReturnItems([OrderItemId])
GO
CREATE INDEX IX_Refunds_PaymentId ON finance.Refunds([PaymentId])
GO
CREATE INDEX IX_LoyaltyTransactions_AccountId ON core.LoyaltyTransactions([AccountId])
GO
CREATE INDEX IX_Redemptions_CouponId ON marketing.Redemptions([CouponId])
GO
CREATE INDEX IX_Interactions_CampaignId ON marketing.Interactions([CampaignId])
GO
CREATE INDEX IX_Interactions_CustomerId ON marketing.Interactions([CustomerId])
GO
CREATE INDEX IX_Subscriptions_PlanId ON sales.Subscriptions([PlanId])
GO
CREATE INDEX IX_Tickets_CustomerId ON support.Tickets([CustomerId])
GO
CREATE INDEX IX_Tickets_OrderId ON support.Tickets([OrderId])
GO
CREATE INDEX IX_Tickets_AgentId ON support.Tickets([AgentId])
GO
CREATE INDEX IX_Messages_TicketId ON support.Messages([TicketId])
GO
CREATE INDEX IX_FraudAlerts_ReviewedBy ON support.FraudAlerts([ReviewedBy])
GO
CREATE INDEX IX_CustomerEvents_CustomerId ON analytics.CustomerEvents([CustomerId])
GO
CREATE INDEX IX_AuditLogs_ActorId ON analytics.AuditLogs([ActorId])
GO
CREATE INDEX IX_RawRecords_BatchId ON staging.RawRecords([BatchId])
GO
CREATE UNIQUE INDEX UX_PrimaryAddress ON core.Addresses(CustomerId) WHERE IsPrimary=1
GO
CREATE INDEX IX_CustomerTime ON sales.Orders(CustomerId,OrderedAt) INCLUDE(Total,Status)
GO
CREATE INDEX IX_OpenTickets ON support.Tickets(OpenedAt) INCLUDE(AgentId) WHERE ClosedAt IS NULL
GO
CREATE SEQUENCE sandbox.ReferenceNumber AS bigint START WITH 1000
GO
CREATE VIEW finance.InvoiceItems AS SELECT i.Id InvoiceId,l.Id OrderItemId,l.Qty,l.UnitPrice,l.Discount FROM finance.Invoices i JOIN sales.OrderItems l ON i.OrderId=l.OrderId
GO
CREATE VIEW logistics.Allocations AS SELECT s.Id ShipmentId,l.Id OrderItemId,COALESCE(a.Qty,l.Qty) Qty FROM logistics.Shipments s JOIN sales.Orders o ON o.Id=s.OrderId JOIN sales.OrderItems l ON l.OrderId=o.Id LEFT JOIN logistics.ShipmentItems a ON a.ShipmentId=s.Id AND a.OrderItemId=l.Id WHERE o.Status<>'Partial' OR a.Id IS NOT NULL
GO
CREATE ROLE Analyst
GO
CREATE USER TestAnalyst WITHOUT LOGIN
GO
ALTER ROLE Analyst ADD MEMBER TestAnalyst
GO
CREATE ROLE Practitioner
GO
CREATE USER TestPractitioner WITHOUT LOGIN
GO
ALTER ROLE Practitioner ADD MEMBER TestPractitioner
GO
CREATE ROLE Experimenter
GO
CREATE USER TestExperimenter WITHOUT LOGIN
GO
ALTER ROLE Experimenter ADD MEMBER TestExperimenter
GO
GRANT SELECT TO Analyst
GO
GRANT SHOWPLAN TO Analyst
GO
ALTER ROLE Analyst ADD MEMBER Practitioner
GO
GRANT INSERT, UPDATE, DELETE TO Practitioner
GO
ALTER ROLE Practitioner ADD MEMBER Experimenter
GO
GRANT CREATE TABLE, CREATE VIEW, CREATE PROCEDURE, CREATE FUNCTION TO Experimenter
GO
CREATE USER SandboxOwner WITHOUT LOGIN
GO
ALTER AUTHORIZATION ON SCHEMA::sandbox TO SandboxOwner
GO
GRANT ALTER, REFERENCES, EXECUTE ON SCHEMA::sandbox TO Experimenter