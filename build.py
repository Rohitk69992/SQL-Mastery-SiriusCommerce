"""Standalone, logged build. No replacement of the baseline."""
import argparse
from tests.gates import *

def fresh_small(name,seed):
    c=master()
    discard(c,name)
    c.close()
    migrate(name)
    return validate(name,'small',seed,populate(name,'small',seed))

def signature():
    return hashlib.sha256(b''.join((ROOT/p).read_bytes() for p in ['database/001.sql','generator/load.sql','generator/load.py','tests/gates.py','tests/edges.py','engine.py','build.py'])+str(SEED).encode()).hexdigest()

def small_gate():
    first=fresh_small(SMALL,SEED)
    second=fresh_small(CHECK,SEED)
    require(first['sha256']==second['sha256'],'Repeated seed mismatch')
    other=fresh_small(CHECK,(SEED+1)%1000000)
    require(first['sha256']!=other['sha256'],'Alternate seed unchanged')
    discard(master(),CHECK)
    (RUNTIME/'small.pass').write_text(signature())
    note('Gate C passed. python build.py small. All rows compared using ordered SHA-256, two identical loads and a distinct alternate seed. Standard is eligible.')

def baseline(profile):
    require((RUNTIME/'small.pass').read_text()==signature(),'Run small gate with this version first')
    if profile=='large':
        require(shutil.disk_usage(ROOT).free>25*1024**3,'Large needs 25 GiB free')
    migrate(BASE)
    duration=populate(BASE,profile,SEED)
    (RUNTIME/'load.json').write_text(json.dumps([profile,SEED,duration]))
    finish()

def finish():
    profile,seed,seconds=json.loads((RUNTIME/'load.json').read_text())
    m=master()
    owned(m,BASE)
    validate(BASE,profile,seed,seconds)
    owned(m,BASE)
    m.execute(f'ALTER DATABASE [{BASE}] SET READ_ONLY WITH NO_WAIT')
    require(scalar(m,'SELECT is_read_only FROM sys.databases WHERE name=?',BASE)==1,'seal failed')
    note(f'Gate D passed for {profile}. Baseline sealed READ_ONLY. Next backup, restore, isolation and final audit.')

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('action',choices=['small','standard','large','finish'])
    action=ap.parse_args().action
    try:
        if action=='small':
            small_gate()
        elif action=='finish':
            finish()
        else:
            baseline(action)
    except Exception as err:
        log(f'{action} failed: {type(err).__name__}. See local traceback.')
        raise
