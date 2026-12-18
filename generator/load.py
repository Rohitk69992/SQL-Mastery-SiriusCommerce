from faker import Faker
from engine import *

# Counts scale together to preserve join density. Unit = 1/60 of Standard.
profiles={'small':(1,50000,100000),'standard':(60,3000000,5000000),'large':(180,10000000,17000000)}

def counts(profile):
    k=profiles[profile][0]
    return [round(x*k/60) for x in (100000,20000,300000,5000,1000,500000,100000)]

def populate(name,profile,seed):
    require(0<=seed<=999999 and name in (SMALL,CHECK,BASE),'Invalid load')
    c=master()
    owned(c,name)
    c.close()
    d=connect(name)
    require(not scalar(d,'select count(*) from finance.Currencies'),'Load requires fresh schema')
    start=time.perf_counter()
    n,p,o,h,s,e,r=counts(profile)
    log(f'Loading {name} {profile} seed {seed}')
    fake=Faker('en_US')
    fake.seed_instance(seed)
    cur=d.cursor()
    cur.fast_executemany=True
    # Normal table avoids driver metadata issues with local temporary tables.
    d.execute('CREATE TABLE staging.NamePool (Id int PRIMARY KEY, FullName nvarchar(100) NOT NULL)')
    size=min(n+h,12000)
    for offset in range(0,size,BATCH):
        cur.executemany('INSERT staging.NamePool VALUES (?,?)',
            [(j,fake.name()) for j in range(offset+1,min(offset+BATCH,size)+1)])
    header=f"DECLARE @c int={n},@p int={p},@o int={o},@h int={h},@s int={s},@e int={e},@r int={r},@seed int={seed},@pool int={size};\n"
    for section in (ROOT/'generator/load.sql').read_text(encoding='utf8').split('\nGO\n'):
        log(section.splitlines()[0])
        cur.execute(header+section)
        while cur.nextset():
            pass
        d.execute('CHECKPOINT')
    d.execute('DROP TABLE staging.NamePool')
    for prop,value in [('DatasetSeed',seed),('DatasetProfile',profile)]:
        d.execute(f"EXEC sys.sp_addextendedproperty @name=N'{prop}',@value=N'{value}'")
    # SQL Server edition support is checked via actual index creation.
    d.execute('CREATE NONCLUSTERED COLUMNSTORE INDEX NCCI_Events ON analytics.AppEvents(Id,CustomerId,OccurredAt,EventType)')
    d.execute('CHECKPOINT')
    d.close()
    duration=round(time.perf_counter()-start,2)
    note(f'{name} loaded {profile}, seed {seed}, {duration}s including Faker, bulk insert, set operations and columnstore.')
    return duration
