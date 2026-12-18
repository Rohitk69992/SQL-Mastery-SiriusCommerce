-- Seeded row source and dimensions
;WITH digits(v) AS (SELECT v FROM (VALUES(0),(1),(2),(3),(4),(5),(6),(7),(8),(9)) a(v)),
four(n) AS (SELECT 1 FROM digits a CROSS JOIN digits b CROSS JOIN digits c CROSS JOIN digits d),
series(n) AS (SELECT TOP (@e) CONVERT(int,ROW_NUMBER() OVER(ORDER BY (SELECT NULL))) FROM four a CROSS JOIN four b)
SELECT n,CONVERT(int,SUBSTRING(h,1,4))&2147483647 a,CONVERT(int,SUBSTRING(h,5,4))&2147483647 b,
 CONVERT(int,SUBSTRING(h,9,4))&2147483647 c,CONVERT(int,SUBSTRING(h,13,4))&2147483647 d
INTO #n FROM series CROSS APPLY (VALUES(HASHBYTES('SHA2_256',CONCAT(@seed,':',n)))) f(h);
CREATE UNIQUE CLUSTERED INDEX ix ON #n(n);
INSERT finance.Currencies VALUES (1,'USD','US Dollar'),(2,'INR','Indian Rupee'),(3,'GBP','Pound Sterling'),(4,'EUR','Euro'),(5,'JPY','Yen'),(6,'CAD','Canadian Dollar');
INSERT finance.ExchangeRates SELECT n,1+(n-1)%6,DATEADD(month,(n-1)/6,'20190101'),
 CASE (n-1)%6 WHEN 0 THEN 1 ELSE CHOOSE(1+(n-1)%6,1,82,0.78,0.93,145,1.36)*(0.94+a%1200*0.0001) END
 FROM #n WHERE n<=576;
INSERT core.Markets VALUES (1,'USA','New York','Eastern Standard Time',1),(2,'India','Pune','India Standard Time',2),
 (3,'UK','London','GMT Standard Time',3),(4,'France','Paris','Romance Standard Time',4),
 (5,'Japan','Tokyo','Tokyo Standard Time',5),(6,'Canada','Toronto','Eastern Standard Time',6);
INSERT core.Segments VALUES(1,'New'),(2,'Regular'),(3,'Premier'),(4,'Dormant');
INSERT core.Customers SELECT n,CASE n WHEN 1 THEN N'José O''Neil' WHEN 2 THEN N'JOSE' WHEN 3 THEN N'jose' WHEN 4 THEN N'Zoë 李' WHEN 5 THEN N'José' ELSE f.FullName END,
 CONCAT('buyer',n,'@example.invalid'),CASE WHEN b%10<4 THEN 1 WHEN b%10<7 THEN 2 ELSE 3+c%4 END,
 DATEADD(day,CONVERT(int,2110.0*(n-1)/@c),'20190101'),CASE WHEN n%12<>0 THEN DATEADD(day,-(18*365+a%16500),'20190101') END,
 CASE n WHEN 1 THEN N'' WHEN 2 THEN N'   ' WHEN 3 THEN N'  A  B  ' WHEN 4 THEN N'%_[]#&!' WHEN 5 THEN REPLICATE(N'界',100) WHEN 6 THEN N'Mira' WHEN 7 THEN N'Mirah' END,
 CASE WHEN n=1 THEN 0 WHEN n=3 THEN 999999999.99 WHEN n%5=0 THEN a%10000 END
 FROM #n JOIN staging.NamePool f ON f.Id=1+(n-1)%@pool WHERE n<=@c;
INSERT core.SegmentHistory SELECT Id,Id,1,JoinedAt FROM core.Customers;
INSERT core.SegmentHistory SELECT Id+@c,Id,2+Id%3,DATEADD(day,180,JoinedAt) FROM core.Customers WHERE Id%4=0;
INSERT core.Addresses SELECT Id,Id,MarketId,CONCAT(Id,' Orion Avenue'),CASE WHEN Id%9<>0 THEN CONCAT('Z',Id%50000) END,1 FROM core.Customers;
INSERT core.Addresses SELECT @c+Id,Id,MarketId,CONCAT(Id,' Moon Lane'),NULL,0 FROM core.Customers WHERE Id%5=0;
INSERT core.Preferences SELECT Id,Id,Id%2,Id%3/2,CHOOSE(MarketId,'en-US','hi-IN','en-GB','fr-FR','ja-JP','en-CA') FROM core.Customers WHERE Id%5=0;
INSERT core.LoyaltyAccounts SELECT Id,Id,JoinedAt FROM core.Customers WHERE Id%9=1;
GO
-- Human resources and catalog
INSERT hr.Departments VALUES (1,'Operations'),(2,'Finance'),(3,'Technology'),(4,'Support'),(5,'Marketing'),(6,'Legal'),(7,'Buying'),(8,'Logistics');
INSERT hr.Employees SELECT n,FullName,1+b%8,CASE WHEN n>1 THEN 1+(n-2)/6 END,DATEADD(day,n*900/@h,'20160101'),CASE WHEN n%11=0 AND n>@h/2 THEN '20251231' END
 FROM #n JOIN staging.NamePool f ON f.Id=1+(@c+n-1)%@pool WHERE n<=@h;
INSERT hr.SalaryHistory SELECT Id,Id,HiredOn,40000+Id%31*2000 FROM hr.Employees;
INSERT hr.SalaryHistory SELECT Id+@h,Id,'20220101',43200+Id%31*2160 FROM hr.Employees;
INSERT hr.Attendance SELECT Id+@h*v,Id,DATEADD(day,v,'20240226'),CASE WHEN Id%13=0 THEN 0 ELSE 480 END FROM hr.Employees CROSS JOIN (VALUES(0),(1),(2),(4),(7)) q(v);
INSERT catalog.Categories SELECT n,CONCAT(CHOOSE(1+(n-1)%6,'Home','Travel','Outdoors','Office','Audio','Lifestyle'),CASE WHEN n>6 THEN CONCAT(' series ',n) ELSE '' END),CASE WHEN n>6 THEN 1+(n-1)%6 END FROM #n WHERE n<=64;
INSERT catalog.Brands SELECT n,CONCAT(CHOOSE(1+n%5,'Vela','Nova','Arco','Lumen','Stella'),' ',n) FROM #n WHERE n<=55;
INSERT catalog.Products SELECT n,CONCAT(CHOOSE(1+b%6,'Organizer','Backpack','Lantern','Desk','Headset','Watch'),' model ',n),7+b%54,1+a%55,'20190101' FROM #n WHERE n<=@p;
INSERT catalog.Variants SELECT n,1+(n-1)%@p,CONCAT('SC-',n) FROM #n WHERE n<=@p+@p/5;
INSERT catalog.Attributes VALUES(1,'Color'),(2,'Finish');
INSERT catalog.AttributeValues SELECT Id,Id,1,CASE WHEN Id>@p THEN 'Gold' ELSE CHOOSE(1+Id%4,'Red','Green','Blue','Black') END FROM catalog.Variants;
INSERT catalog.AttributeValues SELECT Id+2*@p,Id,2,'Matte' FROM catalog.Variants WHERE Id%5=0;
INSERT catalog.PriceHistory SELECT n,n,'20190101',CASE n WHEN 1 THEN 0.01 WHEN @p THEN 50000.05 ELSE 5+(a%90000)*0.01 END FROM #n WHERE n<=@p;
INSERT catalog.PriceHistory SELECT Id+@p,Id,'20230101',ROUND(UnitPrice*CASE WHEN Id%4=0 THEN 0.91 ELSE 1.08 END,2) FROM catalog.PriceHistory;
INSERT inventory.Suppliers SELECT n,CONCAT('Vega Supply ',n),1+a%6,2+b%35 FROM #n WHERE n<=@s;
INSERT inventory.SupplierProducts SELECT ProductId,1+(ProductId-1)%@s,ProductId,IIF(UnitPrice<0.02,0.01,ROUND(UnitPrice*0.55,2)) FROM catalog.PriceHistory WHERE Id<=@p;
INSERT inventory.SupplierProducts SELECT Id+@p,1+SupplierId%@s,ProductId,UnitCost FROM inventory.SupplierProducts WHERE Id%4=0;
INSERT inventory.Warehouses SELECT n,CONCAT('Hub ',n),1+(n-1)%6 FROM #n WHERE n<=13;
INSERT inventory.Inventory SELECT Id,Id,1+(Id-1)%12,0,5+Id%10 FROM catalog.Variants;
INSERT inventory.PurchaseOrders SELECT v.Id,sp.SupplierId,i.WarehouseId,'20191001',DATEADD(day,s.LeadDays,'20191001'),DATEADD(day,s.LeadDays+CASE WHEN s.Id%3=0 THEN 10 ELSE -1 END,'20191001')
 FROM catalog.Variants v JOIN inventory.Inventory i ON i.Id=v.Id JOIN inventory.SupplierProducts sp ON sp.Id=v.ProductId JOIN inventory.Suppliers s ON s.Id=sp.SupplierId;
INSERT inventory.PurchaseOrderItems SELECT Id,Id,ProductId,Id,10+Id%25 FROM catalog.Variants;
INSERT marketing.Campaigns SELECT n,CONCAT('Orbit launch ',n),'20200101','20261231',5000+a%90000 FROM #n WHERE n<=30;
INSERT marketing.Coupons SELECT Id,Id,CONCAT('ORBIT',Id),5*(1+Id%5),'20271231' FROM marketing.Campaigns;
GO
-- Sales cohorts. Higher exposure in Q4, a contraction in 2022 and a recent open pipeline.
SELECT n,a,b,c,d,CASE WHEN n%100<12 THEN 'Cancelled' WHEN n%100<17 THEN 'Processing' WHEN n%100<19 THEN 'Partial' WHEN n%100<21 THEN 'Shipped' ELSE 'Delivered' END st,
 CASE WHEN n%100 BETWEEN 12 AND 20 THEN 2025 WHEN a%100<10 THEN 2020 WHEN a%100<25 THEN 2021 WHEN a%100<37 THEN 2022 WHEN a%100<55 THEN 2023 WHEN a%100<76 THEN 2024 ELSE 2025 END yr
 INTO #year FROM #n WHERE n<=@o;
SELECT n,a,b,c,d,st,DATEADD(second,d%86400,DATEADD(day,CASE WHEN st IN ('Processing','Partial','Shipped') THEN 350+b%8 WHEN b%10<3 THEN 304+c%35 ELSE c%340 END,CONVERT(datetime2(0),DATEFROMPARTS(yr,1,1)))) ts
 INTO #when FROM #year;
SELECT n,a,b,c,d,st,CASE WHEN n IN (21,22,23,25) THEN DATEADD(day,n,'20210101') ELSE ts END ts,CASE WHEN n IN (21,22,23,25) THEN 1 ELSE
 1+CONVERT(int,POWER((a/2147483648.0),1.55)*IIF(DATEDIFF(day,'20190101',ts)>=2000,0.94, DATEDIFF(day,'20190101',ts)/2110.0)*@c) END buyer,
 CASE WHEN d%8=0 AND st<>'Cancelled' THEN 1+c%30 END coupon
 INTO #orders FROM #when;
CREATE UNIQUE CLUSTERED INDEX ix ON #orders(n);
SELECT o.n*10+j line,o.n oid,sku variant,1+(o.b+j)%3 qty,ph.UnitPrice,
 CONVERT(decimal(19,2),ROUND(ph.UnitPrice*(1+(o.b+j)%3)*ISNULL(cp.PercentOff,0)/100.0,2)) discount
 INTO #lines FROM #orders o CROSS JOIN (VALUES(1),(2),(3),(4),(5)) z(j)
 CROSS APPLY (VALUES(CASE WHEN o.c%10<5 THEN (o.d%(@p/12)) ELSE o.d%(@p+@p/6) END)) v(base)
 CROSS APPLY (VALUES(1+(base+j-1)%(@p+@p/6-@p/40))) slot(rawsku)
 CROSS APPLY (VALUES(rawsku+IIF(rawsku>@p-@p/40,@p/40,0))) m(sku)
 JOIN catalog.PriceHistory ph ON ph.Id=1+(sku-1)%@p+IIF(o.ts>='20230101',@p,0)
 LEFT JOIN marketing.Coupons cp ON cp.Id=o.coupon
 WHERE j<=CASE WHEN st='Partial' THEN 3 ELSE 1+o.a%5+IIF(o.a%5=0,1,0) END;
CREATE UNIQUE CLUSTERED INDEX ix ON #lines(line);
INSERT sales.Orders SELECT o.n,buyer,buyer,ts,st,l.total FROM #orders o JOIN
 (SELECT oid,SUM(qty*UnitPrice-discount) total FROM #lines GROUP BY oid) l ON l.oid=o.n;
INSERT sales.OrderItems SELECT line,oid,variant,qty,UnitPrice,discount FROM #lines;
INSERT marketing.Redemptions SELECT o.n,coupon,o.n,SUM(discount) FROM #orders o JOIN #lines l ON o.n=l.oid WHERE coupon IS NOT NULL GROUP BY o.n,coupon HAVING SUM(discount)>0;
INSERT sales.Cancellations SELECT Id,Id,DATEADD(minute,5,OrderedAt),IIF(Id%2=0,'Declined','Buyer request') FROM sales.Orders WHERE Status='Cancelled';
INSERT sales.Carts SELECT Id,CustomerId,OrderedAt,IIF(Id%2=0,Id,NULL) FROM sales.Orders WHERE Id%31=0;
INSERT sales.CartItems SELECT l.Id,l.OrderId,l.VariantId,l.Qty FROM sales.OrderItems l JOIN sales.Carts ca ON ca.Id=l.OrderId;
GO
-- Billing, parcels, reviews and returns
INSERT finance.PaymentMethods VALUES(1,'Card'),(2,'Transfer'),(3,'Wallet'),(4,'Voucher');
INSERT finance.Payments SELECT Id,Id,1+Id%4,CASE WHEN Id%10=3 AND Status='Delivered' THEN ROUND(Total*0.6,2) ELSE Total END,
 CASE Status WHEN 'Cancelled' THEN 'Failed' WHEN 'Processing' THEN 'Pending' ELSE 'Captured' END,DATEADD(second,30,OrderedAt) FROM sales.Orders;
INSERT finance.Payments SELECT o.Id+@o,o.Id,2,o.Total-p.Amount,'Captured',DATEADD(second,60,OrderedAt) FROM sales.Orders o JOIN finance.Payments p ON p.Id=o.Id WHERE p.Amount<o.Total;
INSERT finance.PaymentTransactions SELECT Id,Id,Status,Amount,AttemptedAt FROM finance.Payments;
INSERT finance.PaymentTransactions SELECT Id+2*@o,Id,'Authorized',Amount,DATEADD(second,-1,AttemptedAt) FROM finance.Payments WHERE Status='Captured' AND Id%10=1;
INSERT finance.Invoices SELECT Id,Id,DATEADD(minute,2,OrderedAt),Total FROM sales.Orders WHERE Status NOT IN ('Cancelled','Processing');
INSERT logistics.Providers VALUES (1,'Orbit Air'),(2,'Comet Courier'),(3,'Vela Ground');
INSERT logistics.Shipments SELECT Id,Id,1+Id%3,DATEADD(day,1,OrderedAt),DATEADD(day,5,OrderedAt),
 CASE WHEN Status='Delivered' THEN DATEADD(day,2+Id%5,OrderedAt) END,CONCAT('TRACK-',Id) FROM sales.Orders WHERE Status NOT IN ('Cancelled','Processing');
INSERT logistics.ShipmentItems SELECT Id,Id,Id*10+1,1 FROM sales.Orders WHERE Status='Partial';
INSERT logistics.TrackingEvents SELECT Id,Id,ShippedAt,'Collected' FROM logistics.Shipments WHERE Id%15=0;
INSERT sales.StatusHistory SELECT Id,Id,'Placed',OrderedAt FROM sales.Orders WHERE Id%20=0;
INSERT sales.StatusHistory SELECT o.Id+@o,o.Id,o.Status,COALESCE(s.DeliveredAt,s.ShippedAt,c.CancelledAt,DATEADD(minute,2,o.OrderedAt)) FROM sales.Orders o LEFT JOIN logistics.Shipments s ON s.Id=o.Id LEFT JOIN sales.Cancellations c ON c.Id=o.Id WHERE o.Id%20=0;
INSERT sales.Returns SELECT Id,Id,DATEADD(day,4,DeliveredAt),'Unsuitable' FROM logistics.Shipments WHERE DeliveredAt IS NOT NULL AND Id%17=0 AND Id%10<>3;
INSERT sales.ReturnItems SELECT r.Id,r.Id,l.Id,1,ROUND((l.UnitPrice*l.Qty-l.Discount)/l.Qty,2) FROM sales.Returns r JOIN sales.OrderItems l ON l.Id=r.Id*10+1;
INSERT finance.Refunds SELECT r.Id,r.OrderId,r.Id,DATEADD(day,1,r.ReceivedAt),-i.Credit FROM sales.Returns r JOIN sales.ReturnItems i ON i.ReturnId=r.Id;
INSERT core.LoyaltyTransactions SELECT o.Id,o.CustomerId,o.Id,1+CONVERT(int,o.Total/10),DeliveredAt FROM sales.Orders o JOIN logistics.Shipments s ON s.Id=o.Id JOIN core.LoyaltyAccounts l ON l.Id=o.CustomerId WHERE DeliveredAt IS NOT NULL;
INSERT catalog.Reviews SELECT TOP (@r) s.Id,s.Id*10+1,CASE WHEN r.Id IS NOT NULL THEN 1 WHEN s.DeliveredAt>s.PromisedAt THEN 2 ELSE 3+s.Id%3 END,
 CASE WHEN s.Id%5<>0 THEN CHOOSE(1+s.Id%4,N'As described',N'Packaging could improve',N'Arrived safely',N'Good fit') END,DATEADD(day,8,s.DeliveredAt)
 FROM logistics.Shipments s LEFT JOIN sales.Returns r ON r.Id=s.Id WHERE s.DeliveredAt IS NOT NULL ORDER BY s.Id;
GO
-- Quarterly stock postings. Draw down initial stock before replenishing.
INSERT inventory.Movements SELECT i.Id,i.VariantId,p.ReceivedOn,'Opening',i.Qty FROM inventory.PurchaseOrderItems i JOIN inventory.PurchaseOrders p ON p.Id=i.PurchaseOrderId;
SELECT l.VariantId sku,CONVERT(datetime2(0),DATETRUNC(quarter,s.ShippedAt)) q,SUM(a.Qty) units
 INTO #usage FROM logistics.Allocations a JOIN logistics.Shipments s ON s.Id=a.ShipmentId JOIN sales.OrderItems l ON l.Id=a.OrderItemId GROUP BY l.VariantId,DATETRUNC(quarter,s.ShippedAt);
SELECT ROW_NUMBER() OVER (ORDER BY sku,q) k,sku,q,units,SUM(units) OVER(PARTITION BY sku ORDER BY q ROWS UNBOUNDED PRECEDING) running
 INTO #stock FROM #usage;
INSERT inventory.Movements SELECT 200000+k,sku,DATEADD(second,-1,DATEADD(quarter,1,q)),'Dispatch',-units FROM #stock;
INSERT inventory.Movements SELECT 5000000+k,sku,q,'Receipt',LEAST(units,running-i.Qty) FROM #stock JOIN inventory.PurchaseOrderItems i ON i.Id=sku WHERE running>i.Qty;
INSERT inventory.Movements SELECT 10000000+MIN(r.Id),l.VariantId,r.ReceivedAt,'Return',SUM(i.Qty) FROM sales.ReturnItems i JOIN sales.Returns r ON i.ReturnId=r.Id JOIN sales.OrderItems l ON i.OrderItemId=l.Id GROUP BY l.VariantId,r.ReceivedAt;
UPDATE i SET OnHand=x.balance FROM inventory.Inventory i JOIN (SELECT InventoryId,SUM(QtyDelta) balance FROM inventory.Movements GROUP BY InventoryId) x ON x.InventoryId=i.Id;
GO
-- Memberships, campaign activity, service and application journal
INSERT sales.Plans VALUES(1,'Starter',0),(2,'Plus',9.99),(3,'Premier',29.95);
INSERT sales.Subscriptions SELECT Id,Id,1+Id%3,DATEADD(day,10,JoinedAt),CASE WHEN Id%5=0 THEN DATEADD(day,210,JoinedAt) END FROM core.Customers WHERE Id%7=0;
INSERT sales.SubscriptionHistory SELECT Id,Id,StartedAt,'Active' FROM sales.Subscriptions;
INSERT sales.SubscriptionHistory SELECT Id+@c,Id,EndedAt,'Ended' FROM sales.Subscriptions WHERE EndedAt IS NOT NULL;
INSERT marketing.Interactions SELECT n,1+((n-1)/4)%30,cu.Id,
 CASE WHEN n%4=1 THEN 'Sent' WHEN n%4=2 THEN 'Opened' WHEN n%4=3 AND ((n-1)/4)%5 IN (0,2,3) THEN 'Clicked' ELSE 'Sent' END,
 DATEADD(minute,(n-1)%4,DATEADD(day,400+((n-1)/4)%90,cu.JoinedAt))
 FROM #n JOIN core.Customers cu ON cu.Id=1+((n-1)/4)%(@c*3/4)
 WHERE n<=@e-(SELECT COUNT(*) FROM marketing.Redemptions);
INSERT marketing.Interactions SELECT @e+r.Id,r.CouponId,o.CustomerId,'Converted',o.OrderedAt FROM marketing.Redemptions r JOIN sales.Orders o ON r.Id=o.Id;
INSERT support.Tickets SELECT Id,CustomerId,Id,CASE WHEN Id%4<>0 THEN 1+Id%(@h/2) END,DATEADD(day,7,OrderedAt),
 CASE WHEN Id%4<>0 THEN DATEADD(day,9,OrderedAt) END,IIF(Status='Cancelled','Payment query','Delivery query') FROM sales.Orders WHERE Id%29=0;
INSERT support.Messages SELECT Id,Id,OpenedAt,0,N'Please check the status.' FROM support.Tickets;
INSERT support.Messages SELECT Id+@o,Id,DATEADD(hour,3,OpenedAt),1,N'We are reviewing the order.' FROM support.Tickets WHERE AgentId IS NOT NULL;
INSERT support.FraudAlerts SELECT Id,Id,65+Id%35,AttemptedAt,CASE WHEN Id%2=0 THEN 1 END FROM finance.Payments WHERE Status='Failed' AND Id%4=0;
INSERT analytics.CustomerEvents SELECT Id,Id,JoinedAt,'Registered' FROM core.Customers WHERE Id%4=0;
INSERT analytics.CustomerEvents SELECT @c+Id,CustomerId,OrderedAt,'Checkout' FROM sales.Orders WHERE Id%15=0;
INSERT analytics.AuditLogs SELECT Id,1,DATEADD(minute,10,OrderedAt),'sales.Orders',Id,CONVERT(xml,'<change action="created"/>') FROM sales.Orders WHERE Id%25=0;
INSERT analytics.AppEvents SELECT n,CASE WHEN n%8<>0 THEN cu.Id END,TODATETIMEOFFSET(DATEADD(second,b%86400,DATEADD(day,1+a%400,cu.JoinedAt)),'+00:00'),
 CHOOSE(1+c%4,'Search','Browse','AddToCart','Exit'),CONCAT('{"channel":"',CHOOSE(1+d%3,'mobile','web','partner'),'","latency":',a%800,'}')
 FROM #n JOIN core.Customers cu ON cu.Id=1+c%@c WHERE n BETWEEN 9 AND @e;
INSERT analytics.AppEvents VALUES
 (1,NULL,'2024-02-29T23:59:59.999+00:00','Heartbeat','{"value":0.005}'),
 (2,NULL,'2024-03-01T00:00:00.000+00:00','Heartbeat','{"value":0}'),
 (3,NULL,'2024-03-10T01:59:59.999-05:00','Heartbeat','{}'),
 (4,NULL,'2024-03-10T03:00:00.000-04:00','Heartbeat','{}'),
 (5,NULL,'2023-12-31T23:59:59.999+05:30','Heartbeat','{}'),
 (6,NULL,'2024-01-01T00:00:00.000+05:30','Heartbeat','{}'),
 (7,NULL,'2024-01-01T00:00:00.000+05:30','Heartbeat','{}'),
 (8,NULL,'2024-11-03T01:30:00.000-05:00','Heartbeat','{}');
INSERT staging.Batches VALUES(1,'Fictional legacy extract','20260101');
INSERT staging.RawRecords VALUES
 (1,1,'ABC','2024-02-29','10.20','1','Paid'),(2,1,'ABC','2024-02-29','10.20','1','Paid'),
 (3,1,'XYZ','2023-02-29','N/A','999999999','Piad'),(4,1,NULL,NULL,NULL,NULL,NULL),
 (5,1,'abc','29/02/2024','10,20','0001','PAID '),(6,1,'-','broken','?','-1',NULL);
INSERT sandbox.Notes(Body,RecordedAt) VALUES(N'Disposable copy workspace','20260101');




