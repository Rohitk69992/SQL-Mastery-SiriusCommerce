"""Scan tracked, staged, untracked nonignored content and all reachable Git blobs. Never print matches."""
from engine import *
import subprocess
def git(*args):
    return subprocess.check_output(['git',*args],cwd=ROOT)
patterns=[
    rb'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----',
    rb'(?:AKIA|ASIA)[A-Z0-9]{16}|gh[pousr]_[a-zA-Z0-9]{30,}|github_pat_[a-zA-Z0-9_]{30,}|sk-(?:proj-)?[a-zA-Z0-9_-]{32,}',
    rb'(?i)\b(?:pwd|password|api[_-]?key|client[_-]?secret|access[_-]?token)\s*[:=]\s*["\x27]?[^\s;"\x27]{5,}',
    rb'(?i)://[^/\s:]+:[^/\s@]+@'
]
def scan(data):
    require(not any(re.search(x,data) for x in patterns),'Potential secret. Inspect privately.')
def main():
    protected=['.env','.env.production','k.pem','test.key','cache/a.bak','runtime/x','file.mdf','backup.trn','trace.log','sample.csv','auth.pfx','data/x','backups/x','credentials.json']
    for item in protected:
        require(git('check-ignore','--no-index',item).strip(),'Git ignore gap')
    require(set((ROOT/'.gitignore').read_text().splitlines())<=set((ROOT/'.dockerignore').read_text().splitlines()),'Docker ignore gap')
    tracked=git('ls-files','-z').decode().split('\x00')[:-1]
    ignored=subprocess.run(['git','check-ignore','--no-index','--stdin'],cwd=ROOT,input='\n'.join(tracked).encode(),stdout=subprocess.PIPE)
    require(ignored.returncode==1,'Tracked protected file')
    files=set(tracked+git('ls-files','--others','--exclude-standard','-z').decode().split('\x00')[:-1])
    for f in files:
        scan((ROOT/f).read_bytes())
    for entry in git('ls-files','--stage').decode().splitlines():
        scan(git('cat-file','blob',entry.split()[1]))
    objects=git('rev-list','--all','--objects').decode().splitlines()
    for obj in objects:
        tag=obj.split()[0]
        scan(git('cat-file','-p',tag))
    d=connect(BASE)
    owned(master(),BASE)
    require(scalar(d,"SELECT COUNT(*) FROM sys.databases WHERE name IN (?,?,?) AND is_trustworthy_on=0 AND is_db_chaining_on=0",BASE,LAB,PRACTICE)==3,'DB security options')
    require(scalar(d,"SELECT COUNT(*) FROM sys.database_permissions WHERE grantee_principal_id=DATABASE_PRINCIPAL_ID('guest') AND permission_name='CONNECT' AND state IN ('G','W')")==0,'Guest access')
    require(scalar(d,"SELECT COUNT(*) FROM sys.dm_exec_connections WHERE session_id=@@SPID AND net_transport='Shared memory' AND encrypt_option='TRUE'")==1,'Local encryption')
    print('PASS',len(files),'working files,',len(tracked),'index files,',len(objects),'Git objects,',len(protected),'ignored probes. Guest disabled. No trust or chaining. Encrypted shared memory.')
if __name__=='__main__':
    main()
