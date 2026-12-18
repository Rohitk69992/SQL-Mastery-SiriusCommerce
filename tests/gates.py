from generator.load import *
from tests.edges import edges

# These queries return only violations.
rules={
'customer, address and order chronology':"""select o.Id from sales.Orders o join core.Customers c on c.Id=o.CustomerId join core.Addresses a on a.Id=o.AddressId where o.OrderedAt<c.JoinedAt or a.CustomerId<>o.CustomerId""",
'line prices':"""select l.Id from sales.OrderItems l join sales.Orders o on l.OrderId=o.Id join catalog.Variants v on l.VariantId=v.Id cross apply (select top 1 UnitPrice from catalog.PriceHistory where ProductId=v.ProductId and EffectiveOn<=o.OrderedAt order by EffectiveOn desc) x where l.UnitPrice<>x.UnitPrice""",
'order and discount totals':"""select o.Id from sales.Orders o left join (select OrderId,sum(Qty*UnitPrice-Discount) net,sum(Discount) saved from sales.OrderItems group by OrderId) x on o.Id=x.OrderId left join marketing.Redemptions r on r.OrderId=o.Id where x.net is null or x.net<>o.Total or x.saved<>isnull(r.Saved,0)""",
'coupon validity':"""select l.Id from marketing.Redemptions r join marketing.Coupons p on p.Id=r.CouponId join marketing.Campaigns c on c.Id=p.CampaignId join sales.Orders o on o.Id=r.OrderId join sales.OrderItems l on l.OrderId=o.Id where cast(o.OrderedAt as date) not between c.StartsOn and c.EndsOn or o.OrderedAt>p.ExpiresOn or l.Discount<>round(l.Qty*l.UnitPrice*p.PercentOff/100.0,2)""",
'payment coverage and invoice timing':"""select o.Id from sales.Orders o left join (select OrderId,sum(Amount) tender,sum(case when Status='Captured' then Amount else 0 end) paid,min(AttemptedAt) started,max(AttemptedAt) finished from finance.Payments group by OrderId) x on x.OrderId=o.Id left join finance.Invoices i on i.OrderId=o.Id where x.tender is null or x.tender<>o.Total or x.started<o.OrderedAt or i.IssuedAt<x.finished or isnull(i.Amount,0)<>x.paid or x.paid<>case when o.Status in ('Processing','Cancelled') then 0 else o.Total end""",
'processor events':"""select p.Id from finance.Payments p left join finance.PaymentTransactions t on t.PaymentId=p.Id and t.EventType=p.Status group by p.Id,p.Amount,p.AttemptedAt having count(t.Id)<>1 or sum(t.Amount)<>p.Amount or min(t.OccurredAt)<p.AttemptedAt""",
'dispatch eligibility and dates':"""select o.Id from sales.Orders o left join logistics.Shipments s on s.OrderId=o.Id left join finance.Invoices i on i.OrderId=o.Id where s.ShippedAt<i.IssuedAt or (s.Id is null and i.Id is not null) or (s.Id is not null and i.Id is null) or (o.Status='Delivered' and DeliveredAt is null) or (o.Status<>'Delivered' and DeliveredAt is not null)""",
'shipment allocation':"""select l.Id from logistics.Allocations a join sales.OrderItems l on a.OrderItemId=l.Id join logistics.Shipments s on a.ShipmentId=s.Id group by l.Id,l.Qty,l.OrderId having sum(a.Qty)>l.Qty or min(s.OrderId)<>l.OrderId or max(s.OrderId)<>l.OrderId""",
'returns and refund reconciliation':"""select r.Id from sales.Returns r left join logistics.Shipments s on s.OrderId=r.OrderId left join sales.ReturnItems i on i.ReturnId=r.Id left join sales.OrderItems l on l.Id=i.OrderItemId left join finance.Refunds f on f.ReturnId=r.Id left join finance.Payments p on p.Id=f.PaymentId where s.DeliveredAt is null or r.ReceivedAt<s.DeliveredAt or f.Id is null or i.Id is null or p.OrderId<>r.OrderId or p.Status<>'Captured' or f.RefundedAt<r.ReceivedAt or -f.Amount<>i.Credit or l.OrderId<>r.OrderId or i.Qty>l.Qty or i.Credit<>round((l.UnitPrice*l.Qty-l.Discount)*i.Qty/l.Qty,2)""",
'payment credit ceiling':"""select p.Id from finance.Payments p join finance.Refunds f on p.Id=f.PaymentId group by p.Id,p.Amount having -sum(f.Amount)>p.Amount""",
'stock balance':"""select i.Id from inventory.Inventory i left join inventory.Movements m on m.InventoryId=i.Id group by i.Id,i.OnHand having count(m.Id)=0 or sum(m.QtyDelta)<>i.OnHand""",
'nonnegative stock history':"""select * from (select sum(QtyDelta) over(partition by InventoryId order by PostedAt,Id rows unbounded preceding) balance from inventory.Movements) x where balance<0""",
'dispatch ledger tie-out':"""select * from (select VariantId,sum(a.Qty) qty from logistics.Allocations a join sales.OrderItems l on l.Id=a.OrderItemId group by VariantId) u full join (select i.VariantId,-sum(QtyDelta) qty from inventory.Inventory i join inventory.Movements m on m.InventoryId=i.Id where Reason='Dispatch' group by i.VariantId) d on u.VariantId=d.VariantId where isnull(u.qty,0)<>isnull(d.qty,0)""",
'sourcing terms and opening stock':"""select l.Id from inventory.PurchaseOrderItems l join inventory.PurchaseOrders o on o.Id=l.PurchaseOrderId join inventory.SupplierProducts p on p.Id=l.SupplyId join catalog.Variants v on v.Id=l.VariantId left join inventory.Inventory i on i.VariantId=v.Id and i.WarehouseId=o.WarehouseId left join inventory.Movements m on m.InventoryId=i.Id and m.Reason='Opening' where p.ProductId<>v.ProductId or p.SupplierId<>o.SupplierId or i.Id is null or m.Id is null or l.Qty<>m.QtyDelta or m.PostedAt<>o.ReceivedOn""",
'reviews after delivery':"""select r.Id from catalog.Reviews r join sales.OrderItems l on r.OrderItemId=l.Id left join logistics.Shipments s on s.OrderId=l.OrderId where s.DeliveredAt is null or r.SubmittedAt<s.DeliveredAt""",
'employee tree':"""select e.Id from hr.Employees e left join hr.Employees m on m.Id=e.ManagerId where (e.Id<>1 and m.Id is null) or e.Id<=m.Id or e.HiredOn<m.HiredOn""",
'campaign chronology':"""select i.Id from marketing.Interactions i join core.Customers c on c.Id=i.CustomerId join marketing.Campaigns p on p.Id=i.CampaignId where i.OccurredAt<c.JoinedAt or cast(i.OccurredAt as date) not between p.StartsOn and p.EndsOn""",
'loyalty attribution':"""select l.Id from core.LoyaltyTransactions l join core.LoyaltyAccounts a on l.AccountId=a.Id join sales.Orders o on o.Id=l.OrderId where a.CustomerId<>o.CustomerId or l.PostedAt<a.OpenedAt or o.Status<>'Delivered'""",
'customer activity chronology':"""select e.Id from analytics.AppEvents e join core.Customers c on e.CustomerId=c.Id where e.OccurredAt<c.JoinedAt""",
'campaign conversion attribution':"""select r.Id from marketing.Redemptions r join marketing.Coupons p on p.Id=r.CouponId join sales.Orders o on r.OrderId=o.Id where not exists(select 1 from marketing.Interactions i where i.CampaignId=p.CampaignId and i.CustomerId=o.CustomerId and i.EventType='Converted' and i.OccurredAt=o.OrderedAt)""",
}

def fingerprint(d):
    d.add_output_converter(-155, bytes)
    h=hashlib.sha256()
    for name in tables:
        h.update(name.encode())
        for row in d.execute(f'SELECT * FROM {name} ORDER BY Id'):
            h.update(repr(tuple(row)).encode())
    return h.hexdigest()

def dbcc(d,sql):
    cursor=d.execute(sql)
    while True:
        if cursor.description:
            require(cursor.fetchone() is None,sql)
        if not cursor.nextset():
            break

def validate(name,profile,seed,duration):
    d=connect(name)
    check_schema(d)
    dbcc(d,"DBCC CHECKCONSTRAINTS WITH ALL_CONSTRAINTS,NO_INFOMSGS")
    dbcc(d,'DBCC CHECKDB WITH NO_INFOMSGS, DATA_PURITY')
    sizes={n:scalar(d,'select count_big(*) from '+n) for n in tables}
    total=sum(sizes.values())
    low,high=profiles[profile][1:]
    log(f'{total} rows')
    require(low<=total<=high and min(sizes.values())>0,'profile or empty table')
    n,p,o,h,s,e,r=counts(profile)
    targets=dict(zip(['core.Customers','catalog.Products','sales.Orders','hr.Employees','inventory.Suppliers','analytics.AppEvents','catalog.Reviews','marketing.Interactions'],[n,p,o,h,s,e,r,e]))
    require(all(sizes[k]==v for k,v in targets.items()),'exact targets')
    for k,lo,hi in [('sales.OrderItems',3,3.4),('finance.PaymentTransactions',1.1,1.2),('inventory.Movements',1,2),('logistics.Shipments',.8,.85)]:
        require(lo*o<=sizes[k]<=hi*o,k)
    for label,q in rules.items():
        require(d.execute(q).fetchone() is None,label)
    for label,q in edges.items():
        require(scalar(d,'select case when exists('+q+') then 1 else 0 end'),label)
    years={str(row[0]):[row[1],float(row[2])] for row in d.execute('select year(OrderedAt),count(*),sum(Total) from sales.Orders group by year(OrderedAt) order by 1')}
    require(years['2022'][0]<years['2021'][0]<years['2025'][0],'trend')
    peak=scalar(d,'select count(*)*1.0/(select count(*) from sales.Orders) from sales.Orders where month(OrderedAt) in (11,12)')
    require(peak>0.30,'seasonality')
    for label,q in [('failed and successful payments','select count(distinct Status) from finance.Payments'),('supplier variability','select count(distinct sign(datediff(day,DueOn,ReceivedOn))) from inventory.PurchaseOrders'),('delays','select count(distinct sign(datediff(day,PromisedAt,DeliveredAt))) from logistics.Shipments'),('fx','select count(distinct UnitsPerUSD) from finance.ExchangeRates'),('salary','select count(distinct AnnualUSD) from hr.SalaryHistory where EmployeeId=1'),('campaign funnel','select count(distinct EventType) from marketing.Interactions')]:
        require(scalar(d,q)>=2,label)
    result=dict(name=name,profile=profile,seed=seed,seconds=duration,rows=sizes,total=total,years=years,nov_dec_share=float(peak),rules=len(rules),edges=len(edges))
    if profile=='small':
        result['sha256']=fingerprint(d)
    d.close()
    (REPORT/f'{profile}-{seed}-{name}.json').write_text(json.dumps(result,indent=2))
    note(f'{name}, {profile} seed {seed}: {total} rows. DBCC CHECKDB and CHECKCONSTRAINTS, all counts, {len(rules)} reconciliation checks, {len(edges)} edge probes and distribution checks passed.','validation_results.md')
    return result


