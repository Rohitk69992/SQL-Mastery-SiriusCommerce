# Edge-case evidence

Every automated probe below must return a row. Run the regression suite on the sealed baseline.

## A/B / NULL and missing optional attribute

    SELECT 1 FROM core.Customers WHERE Nickname IS NULL

## A/B / Empty versus NULL

    SELECT 1 FROM core.Customers WHERE DATALENGTH(Nickname)=0

## A/B / Whitespace only

    SELECT 1 FROM core.Customers WHERE DATALENGTH(Nickname)>0 AND LEN(TRIM(Nickname))=0

## A/B / Zero with nullable credit

    SELECT 1 FROM core.Customers WHERE CreditLimit=0

## A/B / Nullable expression and UNKNOWN comparison

    SELECT 1 FROM core.Customers WHERE CreditLimit+1 IS NULL AND CASE WHEN CreditLimit=0 OR CreditLimit<>0 THEN 1 ELSE 0 END=0

## A/B / Mixed case under sensitive collation

    SELECT 1 FROM core.Customers WHERE FullName COLLATE Latin1_General_100_CS_AS=N'JOSE' AND EXISTS(SELECT 1 FROM core.Customers WHERE FullName COLLATE Latin1_General_100_CS_AS='jose')

## A/B / Accent-sensitive and similar names

    SELECT 1 FROM core.Customers WHERE FullName COLLATE Latin1_General_100_CS_AS=N'José' AND EXISTS(SELECT 1 FROM core.Customers WHERE FullName COLLATE Latin1_General_100_CI_AI=N'José' AND FullName COLLATE Latin1_General_100_CI_AS=N'Jose')

## A/B / Unicode

    SELECT 1 FROM core.Customers WHERE CHARINDEX(N'李',FullName)>0

## A/B / Apostrophe

    SELECT 1 FROM core.Customers WHERE CHARINDEX(N'''',FullName)>0

## A/B / Leading, trailing and repeated spaces

    SELECT 1 FROM core.Customers WHERE LEFT(Nickname,1)=N' ' AND RIGHT(Nickname,1)=N' ' AND CHARINDEX(N'  ',TRIM(Nickname))>0 AND LEN(Nickname)>0

## A/B / Special characters and SQL wildcards

    SELECT 1 FROM core.Customers WHERE Nickname=N'%_[]#&!'

## A/B / Long strings

    SELECT 1 FROM core.Customers WHERE DATALENGTH(Nickname)=200

## A / Nullable FK and all-NULL group

    SELECT 1 FROM analytics.AppEvents WHERE EventType='Heartbeat' GROUP BY EventType HAVING COUNT(CustomerId)=0

## C / Negative adjustment

    SELECT 1 FROM finance.Refunds WHERE Amount<0

## C / Large credit outlier

    SELECT 1 FROM core.Customers WHERE CreditLimit>100000000

## C / Small exact decimal

    SELECT 1 FROM catalog.PriceHistory WHERE UnitPrice=0.01

## C / Half-cent rounding boundary

    SELECT 1 FROM analytics.AppEvents WHERE TRY_CONVERT(decimal(9,3),JSON_VALUE(Payload,'$.value'))=0.005

## C / Integer division with remainder

    SELECT 1 FROM inventory.Inventory WHERE ReorderPoint%2=1

## C / Zero denominator

    SELECT 1 FROM inventory.Inventory WHERE OnHand=0

## C/F / Repeated numerical values and tied ranks

    SELECT 1 FROM hr.SalaryHistory GROUP BY AnnualUSD HAVING COUNT(*)>1

## D / Leap day and month end

    SELECT 1 FROM analytics.AppEvents WHERE CAST(OccurredAt AS date)='20240229' AND EOMONTH(OccurredAt)='20240229'

## D / Midnight and year boundary

    SELECT 1 FROM analytics.AppEvents a JOIN analytics.AppEvents b ON a.Id=5 AND b.Id=6 WHERE DATEDIFF(millisecond,a.OccurredAt,b.OccurredAt)=1 AND YEAR(a.OccurredAt)<>YEAR(b.OccurredAt)

## D / Multiple time zones and daylight saving jump

    SELECT 1 FROM analytics.AppEvents a JOIN analytics.AppEvents b ON a.Id=3 AND b.Id=4 WHERE DATEPART(tzoffset,a.OccurredAt)=-300 AND DATEPART(tzoffset,b.OccurredAt)=-240 AND DATEDIFF(millisecond,a.OccurredAt,b.OccurredAt)=1

## D / Missing optional timestamp

    SELECT 1 FROM logistics.Shipments WHERE DeliveredAt IS NULL

## D / Historical span

    SELECT 1 FROM sales.Orders HAVING DATEDIFF(day,MIN(OrderedAt),MAX(OrderedAt))>1826

## D / Future-valid at snapshot 2026-01-01

    SELECT 1 FROM marketing.Coupons WHERE ExpiresOn>'20260101'

## D / Timestamp precision variants

    SELECT 1 FROM sys.columns a JOIN sys.columns b ON a.object_id=OBJECT_ID('sales.Orders') AND b.object_id=OBJECT_ID('analytics.AppEvents') WHERE a.name='OrderedAt' AND a.scale=0 AND b.name='OccurredAt' AND b.scale=3

## E / Customers without orders

    SELECT 1 FROM core.Customers c WHERE NOT EXISTS(SELECT 1 FROM sales.Orders o WHERE o.CustomerId=c.Id)

## E / Optional order relationship

    SELECT 1 FROM sales.Orders o WHERE NOT EXISTS(SELECT 1 FROM marketing.Redemptions r WHERE r.OrderId=o.Id)

## E / Products without sales

    SELECT 1 FROM catalog.Products p WHERE NOT EXISTS(SELECT 1 FROM catalog.Variants v JOIN sales.OrderItems l ON v.Id=l.VariantId WHERE v.ProductId=p.Id)

## E/F / Empty category

    SELECT 1 FROM catalog.Categories c WHERE NOT EXISTS(SELECT 1 FROM catalog.Products p WHERE p.CategoryId=c.Id)

## E / Warehouse without stock

    SELECT 1 FROM inventory.Warehouses w WHERE NOT EXISTS(SELECT 1 FROM inventory.Inventory i WHERE i.WarehouseId=w.Id)

## E / Hierarchy root

    SELECT 1 FROM hr.Employees WHERE ManagerId IS NULL

## E / Self-referencing reports

    SELECT 1 FROM hr.Employees e JOIN hr.Employees m ON e.ManagerId=m.Id

## E / Multiple addresses

    SELECT 1 FROM core.Addresses GROUP BY CustomerId HAVING COUNT(*)>1

## E / Multiple payments

    SELECT 1 FROM finance.Payments GROUP BY OrderId HAVING COUNT(*)>1

## E / Partial shipment

    SELECT 1 FROM logistics.Shipments s JOIN sales.Orders o ON o.Id=s.OrderId WHERE o.Status='Partial' AND (SELECT SUM(Qty) FROM logistics.ShipmentItems WHERE ShipmentId=s.Id)<(SELECT SUM(Qty) FROM sales.OrderItems WHERE OrderId=o.Id)

## E / Partial refunds

    SELECT 1 FROM finance.Refunds r JOIN finance.Payments p ON r.PaymentId=p.Id WHERE -r.Amount<p.Amount

## E / Many-to-many sourcing

    SELECT 1 FROM inventory.SupplierProducts a JOIN inventory.SupplierProducts b ON a.SupplierId=b.SupplierId AND a.ProductId<>b.ProductId JOIN inventory.SupplierProducts c ON c.ProductId=a.ProductId AND c.SupplierId<>a.SupplierId

## F / Repeated purchases, consecutive dates, gaps and islands

    SELECT 1 FROM sales.Orders WHERE CustomerId=1 AND Id IN (21,22,23,25) HAVING COUNT(DISTINCT CAST(OrderedAt AS date))=4 AND DATEDIFF(day,MIN(OrderedAt),MAX(OrderedAt))=4

## F / Inactivity

    SELECT 1 FROM sales.Orders GROUP BY CustomerId HAVING MAX(OrderedAt)<'20240101'

## F / Duplicate business events and identical timestamps

    SELECT 1 FROM analytics.AppEvents WHERE Id IN (6,7) GROUP BY OccurredAt,EventType,Payload,CustomerId HAVING COUNT(*)=2

## F / Cohorts and retention

    SELECT 1 FROM sales.Orders o JOIN core.Customers c ON c.Id=o.CustomerId GROUP BY c.Id,YEAR(c.JoinedAt) HAVING COUNT(DISTINCT YEAR(o.OrderedAt))>=3

## F / Churn and active membership

    SELECT 1 FROM sales.Subscriptions HAVING COUNT(EndedAt)>0 AND COUNT(*)>COUNT(EndedAt)

## F / Running totals and rolling windows

    SELECT 1 FROM sales.Orders GROUP BY CustomerId HAVING COUNT(DISTINCT OrderedAt)>=10

## F / Changing segments

    SELECT 1 FROM core.SegmentHistory GROUP BY CustomerId HAVING COUNT(DISTINCT SegmentId)>1

## F / Historical attributes

    SELECT 1 FROM catalog.PriceHistory GROUP BY ProductId HAVING MIN(UnitPrice)<>MAX(UnitPrice)

## F / Skew and unequal group sizes

    SELECT 1 FROM (SELECT CustomerId,COUNT(*) k FROM sales.Orders GROUP BY CustomerId) a HAVING MAX(k)>10*MIN(k)

## G / Raw duplicates

    SELECT 1 FROM staging.RawRecords GROUP BY ExternalId,RawDate,RawAmount,RawCustomer,RawStatus HAVING COUNT(*)>1

## G / Malformed numeric

    SELECT 1 FROM staging.RawRecords WHERE RawAmount IS NOT NULL AND TRY_CONVERT(decimal(19,2),RawAmount) IS NULL

## G / Invalid date

    SELECT 1 FROM staging.RawRecords WHERE RawDate IS NOT NULL AND TRY_CONVERT(date,RawDate,23) IS NULL

## G / Missing mandatory field

    SELECT 1 FROM staging.RawRecords WHERE ExternalId IS NULL

## G / Orphan

    SELECT 1 FROM staging.RawRecords r WHERE RawCustomer IS NOT NULL AND NOT EXISTS(SELECT 1 FROM core.Customers c WHERE c.Id=TRY_CONVERT(int,r.RawCustomer))

## G / Incorrect status

    SELECT 1 FROM staging.RawRecords WHERE RawStatus='Piad'

## G / Inconsistent formats

    SELECT 1 FROM staging.RawRecords WHERE RawDate LIKE '%/%' AND RawAmount LIKE '%,%'

## G / Incomplete records

    SELECT 1 FROM staging.RawRecords WHERE RawStatus IS NULL AND RawDate IS NULL
