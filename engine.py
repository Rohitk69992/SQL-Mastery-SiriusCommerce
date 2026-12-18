"""Local-only SQL Server utilities. Refuse to adopt existing databases."""
from pathlib import Path
import os, re, json, shutil, time, datetime, hashlib
import pyodbc
from database.model import tables, schemas, ddl

ROOT=Path(__file__).resolve().parent
REPORT=ROOT/'reports'
RUNTIME=ROOT/'runtime'
BASE='SiriusCommerce'
SMALL=BASE+'Small'
CHECK=BASE+'Check'
PRACTICE=BASE+'Practice'
LAB=BASE+'Lab'
TARGETS=(BASE,SMALL,CHECK,PRACTICE,LAB)
INSTANCE=os.getenv('SIRIUS_INSTANCE','SQLEXPRESS03')
TIMEOUT=int(os.getenv('SIRIUS_TIMEOUT','600'))
SEED=int(os.getenv('SIRIUS_SEED','731'))
BATCH=int(os.getenv('SIRIUS_BATCH','2000'))
if not re.fullmatch('[A-Za-z0-9_]{1,16}',INSTANCE) or not (1<=BATCH<=10000 and 30<=TIMEOUT<=7200 and 0<=SEED<=999999):
    raise ValueError('Invalid configuration')
pyodbc.pooling=False

def log(msg):
    line=f"{datetime.datetime.now().isoformat(timespec='seconds')} {msg}"
    print(line,flush=True)
    with (RUNTIME/'build.log').open('a', encoding='utf8') as f:
        print(line,file=f)

def note(msg,file='phase1_progress.md'):
    with (REPORT/file).open('a',encoding='utf8') as f:
        print('\n- '+msg,file=f)
    log(msg)

def connect(name='master'):
    if name not in (*TARGETS,'master'):
        raise ValueError('Unexpected target')
    c=pyodbc.connect('Driver={ODBC Driver 18 for SQL Server};Server=lpc:.\\'+INSTANCE+
        ';Database='+name+';Trusted_Connection=yes;Encrypt=yes;TrustServerCertificate=yes;APP=SQL Mastery',autocommit=True, timeout=10)
    c.timeout=TIMEOUT
    c.execute('SET NOCOUNT ON; SET XACT_ABORT ON; SET LOCK_TIMEOUT 15000; SET DATEFORMAT ymd')
    return c

def require(condition, label):
    if not condition:
        raise ValueError(label)

def scalar(c,q,*args):
    return c.execute(q,*args).fetchval()

def master():
    c=connect()
    require(scalar(c,"SELECT CONVERT(varchar(50),CONNECTIONPROPERTY('net_transport'))")=='Shared memory','Local connection required')
    require(scalar(c,"SELECT CAST(SERVERPROPERTY('ProductMajorVersion') AS int)")>=16,'SQL Server 2022+ required')
    require(shutil.disk_usage(ROOT).free>8*1024**3,'Free space below guard')
    return c

def exists(c,name):
    return scalar(c,'SELECT DB_ID(?)',name) is not None

def owned(c,name):
    require(name in TARGETS and exists(c,name),'Unknown database')
    value=scalar(c,f"SELECT CONVERT(nvarchar(100),value) FROM [{name}].sys.extended_properties WHERE class=0 AND name='SiriusMastery'")
    require(value=='Phase1-'+BASE,'Refusing unmarked database')

def discard(c,name):
    require(name in [SMALL,CHECK,LAB,PRACTICE],'Protected target')
    if exists(c,name):
        owned(c,name)
        # Never force other connections out.
        c.execute(f'DROP DATABASE [{name}]')

def migrate(name):
    require(name in (BASE,SMALL,CHECK),'Invalid migration target')
    c=master()
    require(not exists(c,name),f'{name} already exists. Creation refused.')
    c.execute(f'CREATE DATABASE [{name}]')
    c.execute(f'ALTER DATABASE [{name}] SET RECOVERY SIMPLE')
    c.execute(f'ALTER DATABASE [{name}] SET QUERY_STORE = ON (MAX_STORAGE_SIZE_MB=64, QUERY_CAPTURE_MODE=AUTO)')
    c.close()
    d=connect(name)
    d.execute("EXEC sys.sp_addextendedproperty @name=N'SiriusMastery', @value=N'Phase1-SiriusCommerce'")
    d.execute('ALTER DATABASE SCOPED CONFIGURATION SET MAXDOP=2')
    d.execute('ALTER DATABASE SCOPED CONFIGURATION SET LEGACY_CARDINALITY_ESTIMATION=OFF')
    script=(ROOT/'database/001.sql').read_text(encoding='utf8')
    require(script.strip()=='\nGO\n'.join(ddl()).strip(),'Migration drift')
    d.execute('BEGIN TRANSACTION')
    for batch in script.split('\nGO\n'):
        d.execute(batch)
    d.execute('COMMIT')
    check_schema(d)
    d.close()
    try:
        migrate_refusal=master()
        require(exists(migrate_refusal,name),'Missing migration')
        migrate_refusal.close()
    except Exception:
        raise
    note(f'Created {name} using database/001.sql. Schema and negative constraint checks passed.')

def check_schema(d):
    actual={r[0] for r in d.execute("SELECT SCHEMA_NAME(schema_id)+'.'+name FROM sys.tables WHERE is_ms_shipped=0")}
    require(actual==set(tables),str(actual ^ set(tables)))
    require(set(schemas)<={r[0] for r in d.execute('select name from sys.schemas')},'schemas')
    require(scalar(d,'SELECT COUNT(*) FROM sys.foreign_keys WHERE is_disabled=0 AND is_not_trusted=0')==sum(bool(r) for _,f,_,_ in tables.values() for _,_,r in f.values()),'foreign keys')
    for stmt,code in [("INSERT finance.ExchangeRates VALUES(-1,-2,'20200101',1)",547),
                      ("INSERT finance.Currencies VALUES(-1,'A','Test')",547),
                      ("INSERT finance.Currencies VALUES(-1,'ZZZ','one'),(-2,'ZZZ','two')",2627),
                      ("INSERT finance.Currencies VALUES(-1,NULL,'error')",515)]:
        d.execute('BEGIN TRANSACTION')
        try:
            d.execute(stmt)
        except pyodbc.Error as e:
            if f'({code})' not in str(e):
                raise
        else:
            raise ValueError('Invalid insert accepted')
        finally:
            d.execute('IF @@TRANCOUNT>0 ROLLBACK')

if __name__=='__main__':
    migrate(SMALL)
    try:
        migrate(SMALL)
    except ValueError as e:
        require('already exists' in str(e),'Unexpected refusal')
        note('Gate B passed. python engine.py refused migration rerun on existing small database.')
    else:
        raise ValueError('Expected rerun refusal')

