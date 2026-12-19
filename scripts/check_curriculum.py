"""Offline checks on curriculum artifacts only. Never runs student submissions."""
import csv,json,re
from collections import Counter, defaultdict
from itertools import chain
from practical_plan import slots, FOUNDATIONS, BUDGETS
from curriculum import ROOT,OUT,LEVELS,LOC,SCOPE,topics,split4,edges,tables,named
if not __debug__:
    raise RuntimeError('Run without Python optimization')
def read(name):
    return json.loads((OUT/(name+'.json')).read_text(encoding='utf8'))

def check():
    rows=read('concept_inventory')
    plans=read('assessment_manifest')
    graph=read('concept_dependencies')
    ids=[x['id'] for x in rows]
    index={k:i for i,k in enumerate(ids,1)}
    assert len(ids)==len(index)==len(set(x['name'].lower() for x in rows))
    assert list(graph)==ids and all(re.fullmatch('TS-[A-Z0-9_]+',key) for key in ids)
    # A strict descending index on every prerequisite path proves acyclicity.
    assert all(len(deps)==len(set(deps)) and all(index[p]<index[k] for p in deps) for k,deps in graph.items())
    assert [k for k,v in graph.items() if not v]==[ids[0]]
    source,modules=topics()
    assert list(source)==ids
    for file in ['concept_inventory','database_coverage_matrix']:
        with (OUT/(file+'.csv')).open(encoding='utf8',newline='') as f:
            exported=list(csv.DictReader(f))
        assert len(exported)==len(rows)
        for x,r in zip(exported,rows):
            assert x['id']==r['id']
            if file=='concept_inventory':assert set(x)==set(r)
            else:assert {'support','database','columns','relationships','scenario','edge_ids'}<=set(x)
            for k,v in x.items():
                assert not v.startswith(('@','=','+','-'))
                if isinstance(r[k],(dict,list)):assert json.loads(v)==r[k]
                else:assert v.removeprefix("'")==str(r[k])
    blocked='edit_distance edit_distance_similarity jaro_winkler_distance jaro_winkler_similarity any_value medianfn quantile approx_median approx_quantile optlock vectorsearch session_id online resumable adaptive feedback autotune tde backupzip backupcrypt adr agent ha shipping replication cdc broker resource'
    assert {named(k) for k in blocked.split()}=={x['id'] for x in rows if x['support']==LEVELS['unavailable']}
    assert all(source[named(k)]['readiness']=='fts' for k in 'fulltext contains freetext fttable freetable ftcat ftlang'.split())
    for key in 'select project distinct alias where order top page and or not eq ne between in notin like notlike isnullpred unknown dateslice collate inner leftjoin rightjoin full cross self crossapply outerapply exists anti union unionall intersect except recursive pivot unpivot cte rows range bounds running rolling islands cohort retentioncurve funnel'.split():
        assert named(key) in graph
    for r in rows:
        key=r['id']
        assert r['position']==index[key] and r['prerequisites']==graph[key]
        assert all(v==r[k] for k,v in source[key].items() if k not in ('cumulative','revision','other_assessments'))
        assert all(r[k] for k in ('objective','mistakes','requirements','boundary','scenario','columns','allocation_basis','difficulty','support'))
        count=sum(r['allocation'].values())
        assert count in (12,16,20,24,32,40) and count==BUDGETS.get(key,count) and r['allocation']==split4(count)
        assert all(1<=int(e[1:])<=len(edges) for e in r['edge_ids'])
        assert len(r['columns'])==1 or r['relationships']
        for t,fields in r['columns'].items():
            assert t in tables and set(fields)<={'Id',*tables[t][1]}
        for rel in r['relationships']:
            if rel.startswith('logical:'):continue
            col,parent=rel.split(' -> ')
            t,f=col.rsplit('.',1)
            assert f in r['columns'][t] and parent==tables[t][1][f][2]+'.Id' and parent[:-3] in r['columns']
        if r['support']==LEVELS['full']:
            assert r['readiness'] in ('ready','write') and r['database'] in (LOC['Baseline'],LOC['Practice'])
            assert not any(source[p]['support']==LEVELS['unavailable'] for p in graph[key])
        else:assert r['status']=='planned-gated'
    assert set(tables)=={t for r in rows for t in r['columns']}
    assert {f'E{i:02}' for i in range(1,len(edges)+1)}=={k for r in rows for k in r['edge_ids']}
    assert len({a['id'] for a in plans})==len({tuple(a['members']) for a in plans})==len(plans)
    expected=Counter()
    width=2
    while width<=len(ids):
        for end in range(width,len(ids)+1,width):
            expected['course',width,False,tuple(ids[end-width:end])]+=1
        if len(ids)%width:expected['course',width,True,tuple(ids[-(len(ids)%width):])]+=1
        for group in modules.values():
            if width<=len(group) and len(group)%width:
                expected['module',width,True,tuple(group[-(len(group)%width):])]+=1
        width*=2
    actual=Counter()
    by=defaultdict(list)
    assert [p['after'] for p in plans]==sorted(p['after'] for p in plans)
    assert len({a['id'] for a in plans})==len(plans)
    for a in plans:
        kind=a['kind']
        keys=a['members']
        by[kind].append(keys)
        assert keys and len(set(keys))==len(keys)
        assert a['after']==(len(ids) if kind=='enterprise' else max(index[k] for k in keys))
        assert a['gates']==sorted({source[k]['readiness'] for k in keys if source[k]['status']=='planned-gated'})
        if kind=='individual':
            assert a['id']==source[keys[0]]['individual'] and a['allocation']==source[keys[0]]['allocation']
        else:assert a['allocation']==split4(slots(a))
        assert a['delivery']=='executable T-SQL'
        assert bool(a['coverage'])==(kind=='cumulative')
        for c in a['coverage']:
            focus=c['focus'] or keys
            if len(focus)<2:assert keys==ids[a['after']-2:a['after']]
            else:assert keys==focus
            actual[c['scope'],c['width'],c['tail'],tuple(focus)]+=1
        for key in keys:
            if kind!='individual':
                bucket={'revision':'revision','cumulative':'cumulative'}.get(kind,'other_assessments')
                source[key][bucket].append(a['id'])
    assert actual==expected
    assert by['individual']==[[k] for k in ids]
    groups=list(modules.values())
    assert by['module']==groups
    assert by['cross']==[x+y for x,y in zip(groups,groups[1:])]
    assert len(by['revision'])==len(groups)-1 and len(by['enterprise'])==6
    for m,keys in enumerate(by['revision'],2):
        assert {source[k]['module'] for k in keys}=={m-j for j in (0,1,3,7,15) if m>j}
    for r in rows:
        for bucket in ('revision','cumulative','other_assessments'):
            assert set(r[bucket])==set(source[r['id']][bucket]) and r[bucket]
    assert all(len(x)>1 for x in by['enterprise'])
    assert len({k for group in by['revision'] for k in group})==len(ids)
    assert len({r['id'] for r in rows if r['support']==LEVELS['full'] and r['database']==LOC['Lab']})==0
    for obj in chain(rows,plans):
        assert not set(obj).intersection({'solution','sql','prompt','exercise','answer','hint','question','reference_query'})
        assert not re.search(r'(?i)\bselect\s+[^|\n]{1,120}\s+from\s+[\[\w]+\.',str(obj))
        assert '?' not in str(obj)
    individual=sum(sum(x['allocation'].values()) for x in rows)
    total=sum(sum(x['allocation'].values()) for x in plans)
    assert total==individual+sum(slots(a) for a in plans if a['kind']!='individual')
    assert by['revisit']==[FOUNDATIONS[8:]]
    optional=read('optional_concepts')
    assert len(optional)==9 and len(ids)+len(optional)==863
    assert not set(ids).intersection(v['id'] for v in optional)
    print('PASS',len(rows),'concepts',sum(map(len,graph.values())),'dependencies',len(plans),'sets',total,'slots',sum(actual.values()),'checkpoint obligations')
    return rows,modules,plans
if __name__=='__main__':check()
