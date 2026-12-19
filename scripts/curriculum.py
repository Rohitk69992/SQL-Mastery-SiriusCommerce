"""Offline compiler for the Phase 2 planning data. No SQL connections."""
import csv, json, hashlib, sys
from pathlib import Path
from collections import Counter
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
OUT=ROOT/'curriculum'
sys.path.insert(0,str(ROOT))
from database.model import tables
from tests.edges import edges

def lines(name):
    return (HERE/name).read_text(encoding='utf8').splitlines()

def write(path,text):
    path.write_text(text.rstrip()+'\n',encoding='utf8',newline='\n')

def compact(obj):
    return json.dumps(obj,ensure_ascii=False,separators=(',',':'))

def emit(name,records):
    write(OUT/(name+'.json'),'[\n'+',\n'.join(map(compact,records))+'\n]')

def sheet(name,records,fields):
    with (OUT/(name+'.csv')).open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore',lineterminator='\n')
        w.writeheader()
        for row in records:
            data={k:compact(v) if isinstance(v,(list,dict)) else v for k,v in row.items()}
            for col,val in data.items():
                if str(val).startswith(('=','+','-','@')):
                    data[col]="'"+val
            w.writerow(data)

def named(key):
    return 'TS-'+key.upper()

def split4(n):
    return dict.fromkeys(['basic','intermediate','advanced','edge'],n//4)

def mappings():
    tnames={t.split('.')[1]:t for t in tables}
    result={}
    for item in lines('mapping.txt'):
        k,objects,ids,scenario=item.split('|')
        cols={}
        for obj in objects.split():
            short,fields=obj.split('.')
            t=tnames[short]
            cols[t]=['Id',*fields.split(',')]
            assert set(cols[t][1:])<=set(tables[t][1]),(k,t)
        links=[]
        for t,fields in cols.items():
            for field in fields[1:]:
                parent=tables[t][1][field][2]
                if parent in cols:
                    links.append(f'{t}.{field} -> {parent}.Id')
        if k in ['reconcile','orphan']:
            links=['logical: staging.RawRecords.RawCustomer to core.Customers.Id after conversion']
        if k=='times':
            links=['logical: compare temporal domains separately without an event-to-order join']
        if k=='grid':
            links=['logical: independent category and warehouse domains']
        if k=='prices':
            links.append('logical: price effective at checkout within each product')
        if k=='fx':
            links.append('logical: rate month equals order month within market currency')
        result[k]=dict(columns=cols,relationships=links,edge_ids=[] if ids=='-' else [f'E{int(i):02}' for i in ids.split()],boundary=scenario)
    return result

LEVELS={'full':'Fully supported','partial':'Partially supported','fixture':'Requires additional controlled fixtures','unavailable':'Unavailable on detected edition or build','lab':'Requires an isolated laboratory exercise'}
LOC={'Baseline':'SiriusCommerce','Practice':'SiriusCommercePractice','Lab':'SiriusCommerceLab','Isolated':'Separate disposable SQL Server lab','External':'Deferred compatible SQL Server lab'}
SCOPE={a:(b,c,d) for a,b,c,d in (l.split('|') for l in lines('readiness.txt'))}
REASONS={12:'Narrow inspection or syntax skill. Three distinct contexts per difficulty avoid cosmetic variations.',16:'Bounded operator or attribute. Four cases per band cover typical inputs, boundaries, interactions and misinterpretation.',20:'Focused behavior with five contexts per band. Broader composition belongs in mixed sets.',24:'Limited independent variants. Six contexts per band leave cross-feature reasoning to mixed sets.',40:'Full allocation across independent use, composition, trade-offs and failure boundaries.'}

from practical_plan import align, slots

def inventory():
    maps=mappings()
    result={}
    modules={}
    for line in lines('topics.txt'):
        if line.startswith('## '):
            mod=line[3:]
            modules[mod]=[]
            continue
        if line.startswith('@'):
            group,options=line[1:].split('|')
            anchor,*defaults=options.split()
            continue
        label,goal,mistake,*rest=line.split('|')
        key,_,title=label.partition(' ')
        name=title or key
        cid=named(key)
        mapping=anchor
        mode='ready'
        version='core'
        n=40
        prereq=[]
        for x in defaults+' '.join(rest).split():
            if x.startswith(':'): mapping=x[1:]
            elif x.startswith('!'):mode=x[1:]
            elif x.startswith('~'):version=x[1:]
            elif x.isdigit():n=int(x)
            else:prereq.append(named(x))
        assert cid not in result and all(p in result for p in prereq),(cid,prereq)
        state,place,condition=SCOPE[mode]
        m=maps[mapping].copy()
        if key.lower() in ['self','recursive','cycle','path','depth','hierarchyid','hiermove']:
            assert 'hr.Employees.ManagerId -> hr.Employees.Id' in m['relationships']
        if len(m['columns'])==1 and cid=='TS-ISLANDS':
            m['relationships']=m['relationships']+['logical: compare observations within the same business key']
        if cid=='TS-BASKET':
            m['relationships']=m['relationships']+['logical: distinct variant pairs within each order']
        if cid in {'TS-ENGINE','TS-CONTEXT','TS-NOTATION','TS-SCHEMA','TS-NAMES','TS-SELECT','TS-SOURCE','TS-PROJECT','TS-ALIAS','TS-TA','TS-KEY','TS-GRAIN','TS-COLUMN'}:
            m.update(edge_ids=[],boundary='A valid qualified name, a missing object and an empty result shape, restricted to introduced vocabulary')
        specific={'UNICODE':[8],'LOWER':[6,7],'UPPER':[6,7],'ASCII':[6,8],'LEN':[2,3,10,12],'DATALENGTH':[3,8,10,12],'ESCAPE':[9,11],'LIKE':[6,11],'BRACKET':[11],'WILD':[11],'LTRIM':[3,10],'RTRIM':[3,10],'COALESCE':[1,2,3],'DATEADD':[21,22],'ZONE':[23],'DST':[23],'ISNULLPRED':[1,5],'NOTNULL':[1,4],'ISLANDS':[40],'ROLLING':[40,45],'COHORT':[43],'CHURN':[41,43],'PRICE':[47]}
        if key.upper() in specific:m['edge_ids']=[f'E{i:02}' for i in specific[key.upper()]]
        version='SQL Server 17.x / compatibility 170'+('' if version=='core' else f' · {version}.x feature family')
        if mode in ('fuzzy','edition','preview','fts','external','jsonlab','newbuild'):version+=' · '+condition
        alt=REASONS[n]
        if n<40:alt=goal+'. '+alt
        row=dict(id=cid,position=len(result)+1,module=len(modules),category=mod,subcategory=group,name=name,
                 prerequisites=list(dict.fromkeys(prereq)),objective=goal,difficulty='basic through advanced and edge',mistakes=[mistake],
                 requirements=version,database=LOC[place],support=LEVELS[state],readiness=mode,
                 **m,scenario=condition+'. '+goal+'. Guard against '+mistake[0].lower()+mistake[1:]+'.',
                 allocation=split4(n),allocation_basis=alt,individual='I-'+cid,cumulative=[],revision=[],other_assessments=[],
                 status='planned' if state=='full' else 'planned-gated')
        result[cid]=row
        modules[mod].append(cid)
    return result,modules

def topics():
    return align(*inventory(), split4)

def schedule(data,modules):
    by_id={}
    seen={}
    ids=list(data)
    def add(kind,keys,purpose,*,identifier=None,width=None,scope=None,tail=False,focus=None):
        members=tuple(dict.fromkeys(keys))
        assert members
        sig=hashlib.sha256(','.join(members).encode()).hexdigest()[:14]
        ident=identifier or 'A-'+sig
        if kind in ('cumulative','module'):
            ident=seen.setdefault(members,ident)
        if ident not in by_id:
            by_id[ident]=dict(id=ident,kind=kind,members=list(members),after=max(data[k]['position'] for k in members),
                allocation=data[members[0]]['allocation'] if kind=='individual' else split4(40),
                purpose=purpose,coverage=[],gates=sorted({data[k]['readiness'] for k in members if data[k]['status']=='planned-gated'}))
        item=by_id[ident]
        assert item['members']==list(members)
        if width:
            item['coverage'].append(dict(width=width,scope=scope,tail=tail,focus=list(focus) if focus else []))
        if kind=='module':
            item['module_end']=data[members[-1]]['module']
            item['purpose']='Synthesize the complete module at a shared business grain'
        return ident
    for cid in ids:
        add('individual',[cid],data[cid]['objective'],identifier='I-'+cid)
    # Global alignment keeps every second, fourth, eighth, ... checkpoint intact.
    width=2
    while width<=len(ids):
        for start in range(0,len(ids),width):
            block=ids[start:start+width]
            tail=len(block)<width
            keys=block if len(block)>1 else [ids[start-1],*block]
            add('cumulative',keys,'Combine covered skills at a common checkpoint',width=width,scope='course',tail=tail,focus=block if tail else None)
        width*=2
    groups=list(modules.values())
    for i,group in enumerate(groups):
        # Close module-local remainders without restarting the global sequence.
        size=2
        while size<=len(group):
            remaining=len(group)%size
            if remaining:
                focus=group[-remaining:]
                block=focus if remaining>1 else group[-2:]
                add('cumulative',block,'Close an unfinished block before leaving the module',width=size,scope='module',tail=True,focus=focus)
            size*=2
        add('module',group,'Module synthesis')
        if i:
            def sample(g,n):
                return [g[j*(len(g)-1)//(n-1)] for j in range(n)]
            older=[groups[i-lag] for lag in (1,3,7,15) if i>=lag]
            rev=[k for g in reversed(older[1:]) for k in sample(g,3)]+older[0]+(group if i==len(groups)-1 else sample(group,5))
            add('revision',rev,'Retrieve earlier skills without cues alongside the newest skills')
            add('cross',groups[i-1]+group,'Reconcile outputs across adjacent modules and their different failure modes')
    challenges=[
        ('Commercial close','bookings realized invoice splitpay decline returnrate fxrate discount margin reconcile'),
        ('Lifecycle and marketing','cohort retentioncurve churn mrr changes funnel attribution roi ltv lift'),
        ('Fulfillment and service','ontime fillrate turnover stockout supplier sla headcount comp absence'),
        ('Decision quality','anomaly forecast accuracy features split confusion precision threshold driftmetric privacy'),
        ('Operational resilience','restart upsert retry api queue leastpriv audit recoverytest checkdb benchmark qsforce'),
        ('Enterprise reporting','star asof additivity preagg calendar growth running pareto share realized cohort fillrate')]
    for j,(purpose,keys) in enumerate(challenges,1):
        concepts=[named(x) for x in keys.split()]
        ident=add('enterprise',concepts,purpose,identifier=f'F-{j:02}')
        by_id[ident]['after']=len(ids)
    revisit = add('revisit',groups[0][8:], 'Revisit bounded retrieval after the complete arithmetic sequence')
    by_id[revisit]['unlock_after'] = len(groups[0])
    for a in by_id.values():
        if a['kind'] != 'individual':
            a['allocation'] = split4(slots(a))
        a['delivery'] = 'executable T-SQL'
        if a['kind']=='individual':continue
        for k in a['members']:
            if a['coverage']:data[k]['cumulative'].append(a['id'])
            if a['kind']=='revision':data[k]['revision'].append(a['id'])
            if a['kind'] in ('cross','enterprise','revisit') or 'module_end' in a:data[k]['other_assessments'].append(a['id'])
    order=['individual','cumulative','module','revisit','cross','revision','enterprise']
    return sorted(by_id.values(),key=lambda a:(a['after'],order.index(a['kind']),len(a['members']),a['id']))

def build():
    data,modules=topics()
    rows=list(data.values())
    plans=schedule(data,modules)
    raw,_ = inventory()
    emit('optional_concepts',[dict(id=k,name=v['name'],previous_position=v['position'],track='optional') for k,v in raw.items() if k not in data])
    emit('concept_inventory',rows)
    sheet('concept_inventory',rows,list(rows[0]))
    sheet('database_coverage_matrix',rows,'id name database support readiness columns relationships edge_ids boundary scenario requirements'.split())
    write(OUT/'concept_dependencies.json',compact({k:r['prerequisites'] for k,r in data.items()}))
    emit('assessment_manifest',plans)
    write(OUT/'edge_index.md','# Phase 1 edge references\n\nIDs reference the exact named witnesses in [the verified manifest](../docs/edge_manifest.md). They identify relevant records. Further boundaries are specified separately.\n\n'+'\n'.join(f'- E{i:02} · {label}' for i,label in enumerate(edges,1)))
    print(len(data),len(plans),Counter(p['kind'] for p in plans))
    return data,modules,plans
if __name__=='__main__':build()
