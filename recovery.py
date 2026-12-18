"""Backup, restore, and explicit reset of disposable databases only."""
import argparse, uuid
from tests.gates import *

def root_path(m,kind):
    return scalar(m,"SELECT CONVERT(nvarchar(4000),SERVERPROPERTY('InstanceDefault"+kind+"Path'))").rstrip('\\')+'\\'

def complete(cursor):
    while cursor.nextset():
        pass

def backup():
    m=master()
    owned(m,BASE)
    require(scalar(m,'SELECT is_read_only FROM sys.databases WHERE name=?',BASE)==1,'Only a sealed baseline may be archived')
    file=BASE+'_'+uuid.uuid4().hex+'.bak'
    path=root_path(m,'Backup')+file
    complete(m.execute(f'BACKUP DATABASE [{BASE}] TO DISK=? WITH COPY_ONLY,CHECKSUM',path))
    complete(m.execute('RESTORE VERIFYONLY FROM DISK=? WITH CHECKSUM',path))
    (RUNTIME/'backup.txt').write_text(file)
    note(f'Backup verified with checksum in SQL Server default backup directory, {file}.')
    return file

def restore(target,reset=False,file=None):
    m=master()
    require(target in [BASE,PRACTICE,LAB],'Forbidden target')
    if not file:
        file=(RUNTIME/'backup.txt').read_text().strip()
    require(re.fullmatch(BASE+r'_[0-9a-f]{32}\.bak',file),'Invalid backup name')
    path=root_path(m,'Backup')+file
    exists_before=exists(m,target)
    if exists_before:
        require(reset and target in [PRACTICE,LAB],'Reset requires a disposable target and explicit flag')
        owned(m,target)
    complete(m.execute('RESTORE VERIFYONLY FROM DISK=? WITH CHECKSUM',path))
    header=m.execute('RESTORE HEADERONLY FROM DISK=?',path).fetchall()
    require(len(header)==1 and header[0].DatabaseName==BASE and header[0].IsReadOnly,'Not a baseline backup')
    files=m.execute('RESTORE FILELISTONLY FROM DISK=?',path).fetchall()
    require({r.LogicalName for r in files}=={BASE,BASE+'_log'} and len(files)==2,'Unexpected files')
    if exists_before:
        discard(m,target)
    data=root_path(m,'Data')+target+'.mdf'
    logpath=root_path(m,'Log')+target+'_log.ldf'
    complete(m.execute(f"RESTORE DATABASE [{target}] FROM DISK=? WITH CHECKSUM,RECOVERY,MOVE '{BASE}' TO ?, MOVE '{BASE}_log' TO ?",path,data,logpath))
    owned(m,target)
    if target!=BASE:
        m.execute(f'ALTER DATABASE [{target}] SET READ_WRITE WITH NO_WAIT')
    d=connect(target)
    dbcc(d,'DBCC CHECKDB WITH NO_INFOMSGS, DATA_PURITY')
    d.close()
    note(f'{"Reset" if reset else "Restored"} {target} with checksum. DBCC CHECKDB passed.')

def denied(d,statement,code):
    try:
        d.execute(statement)
    except pyodbc.Error as e:
        require(f'({code})' in str(e),f'Unexpected denial for {statement}: {e.args[0]}')
    else:
        raise ValueError('Write succeeded unexpectedly')

def isolation():
    m=master()
    for name in (BASE,PRACTICE,LAB):
        owned(m,name)
    b=connect(BASE)
    denied(b,"INSERT sandbox.Notes(Body) VALUES('blocked')",3906)
    p=connect(PRACTICE)
    p.execute("EXECUTE AS USER='TestAnalyst'")
    require(scalar(p,'SELECT COUNT(*) FROM sales.Orders')>0,'reader')
    denied(p,"INSERT sandbox.Notes(Body) VALUES('blocked')",229)
    p.execute('REVERT')
    p.execute("EXECUTE AS USER='TestPractitioner'")
    p.execute("INSERT sandbox.Notes(Body) VALUES('practice probe')")
    p.execute('REVERT')
    lab=connect(LAB)
    require(scalar(lab,'select count(*) from sandbox.Notes')==1,'practice leakage')
    lab.execute("EXECUTE AS USER='TestExperimenter'")
    lab.execute('CREATE TABLE sandbox.ResetProbe (Id int NOT NULL PRIMARY KEY)')
    lab.execute('INSERT sandbox.ResetProbe VALUES (7)')
    lab.execute('REVERT')
    require(scalar(p,"select OBJECT_ID('sandbox.ResetProbe')") is None,'lab leakage')
    require(scalar(b,'select count(*) from sandbox.Notes')==1 and scalar(b,"select OBJECT_ID('sandbox.ResetProbe')") is None,'baseline leakage')
    for d in [p,lab,b]:
        d.close()
    for target in [PRACTICE,LAB]:
        restore(target,True)
        d=connect(target)
        require(scalar(d,'select count(*) from sandbox.Notes')==1 and scalar(d,"select OBJECT_ID('sandbox.ResetProbe')") is None,'reset failed')
        counts_before=json.loads((REPORT/f'standard-{SEED}-{BASE}.json').read_text())['rows']
        require(all(scalar(d,f'SELECT COUNT(*) FROM {t}')==k for t,k in counts_before.items()),'restore counts')
        d.close()
    note('Gate E passed. SQL error 3906 on baseline write, 229 for analyst on writable clone. Practitioner DML and Experimenter DDL isolated. Both resets removed probes, restored every count and passed CHECKDB.','validation_results.md')
    note('Gate E passed. python recovery.py verify-isolation. Both disposable databases ready.')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('operation',choices=['backup','restore','reset','verify-isolation'])
    parser.add_argument('target',nargs='?',choices=[BASE,PRACTICE,LAB])
    parser.add_argument('--file')
    parser.add_argument('--discard-practice-changes',action='store_true')
    args=parser.parse_args()
    if args.operation=='backup':
        backup()
    elif args.operation=='verify-isolation':
        require(args.discard_practice_changes,'This test resets both copies')
        isolation()
    else:
        require(args.operation!='reset' or args.discard_practice_changes,'Explicit discard flag required')
        restore(args.target,args.operation=='reset',args.file)
