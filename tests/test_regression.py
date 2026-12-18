"""Non-mutating regression suite for the installed baseline."""
import xml.etree.ElementTree as ET
import pytest
from document import *

@pytest.fixture(scope='module')
def db():
    m=master()
    owned(m,BASE)
    assert scalar(m,'select is_read_only from sys.databases where name=?',BASE)
    d=connect(BASE)
    yield d
    d.close()
    m.close()

@pytest.mark.parametrize('label',edges)
def test_edge(db,label):
    assert scalar(db,'SELECT CASE WHEN EXISTS('+edges[label]+') THEN 1 ELSE 0 END')
    assert edges[label] in (DOCS/'edge_manifest.md').read_text(encoding='utf8')

@pytest.mark.parametrize('label',rules)
def test_financial_and_operational_integrity(db,label):
    assert db.execute(rules[label]).fetchone() is None

def test_catalog(db):
    cols,refs,_=metadata(db)
    assert (ROOT/'database/001.sql').read_text().strip()=='\nGO\n'.join(ddl()).strip()
    svg=ET.parse(DOCS/'commerce.svg')
    labels=lambda name:[g.find('{*}title').text for g in svg.findall(".//{*}g[@class='"+name+"']")]
    assert sorted(labels('node'))==sorted(tables)
    assert sorted(labels('edge'))==sorted(t+'->'+p for (t,k),p in refs.items())
    dictionary=(DOCS/'dictionary.md').read_text(encoding='utf8')
    for table,fields in cols.items():
        block=dictionary.split('### '+table+'\n')[1].split('### ')[0]
        for col,(kind,*_) in fields.items():
            assert f'| {col} | {kind} |' in block
    assert scalar(db,'select count(*) from sys.foreign_keys where is_disabled=1 or is_not_trusted=1')==0
    assert scalar(db,'select count(*) from sys.check_constraints where is_disabled=1 or is_not_trusted=1')==0

def test_profiles_and_seed_evidence(db):
    first,second,alternate=[json.loads((REPORT/f'small-{seed}-{name}.json').read_text()) for seed,name in [(SEED,SMALL),(SEED,CHECK),((SEED+1)%1000000,CHECK)]]
    assert first['sha256']==second['sha256']!=alternate['sha256']
    data=json.loads((REPORT/f'standard-{SEED}-{BASE}.json').read_text())
    for t,count in data['rows'].items():
        assert count==scalar(db,'select count_big(*) from '+t)
    assert profiles['standard'][1]<=sum(data['rows'].values())<=profiles['standard'][2]
    assert scalar(db,"select count(*) from sys.indexes where type_desc='NONCLUSTERED COLUMNSTORE' and is_disabled=0")==1

def test_large_boundaries(db):
    large=counts('large')
    assert large==[v*3 for v in counts('standard')]
    c,p,o,h,s,e,r=large
    assert e>=max(c,p,o,h,s,r)
    # Exact lower bound using only scalable entities. Minimum two lines per order.
    assert c*3+p*5+o*3+o*108//100+o*116//100+o*83//100*2+2*e+r>10000000
    assert (p+p//5)*24+200000<5000000
    assert max(10000000+o,10*o+5,e+o,3*o)<2**31
    # Execute the large-profile row-number and hash path without persisting a dataset.
    result=db.execute("""WITH n AS (SELECT value i FROM GENERATE_SERIES(1,?))
    SELECT COUNT_BIG(*),MAX(10*i+5),MAX(1+(CONVERT(int,SUBSTRING(HASHBYTES('SHA2_256',CONCAT(?,':',i)),1,4))&2147483647)%?)
    FROM n""",e,SEED,c).fetchone()
    assert result[0]==e and result[1]==10*e+5 and 0<result[2]<=c

def test_safety(db):
    with pytest.raises(ValueError,match='already exists'):
        migrate(BASE)
    with pytest.raises(ValueError,match='Protected target'):
        discard(master(),BASE)
    assert scalar(db,"SELECT COUNT(*) FROM sys.database_principals WHERE name IN ('Analyst','Practitioner','Experimenter') AND type='R'")==3
    assert scalar(db,"SELECT COUNT(*) FROM sys.database_principals WHERE name LIKE 'Test%' AND authentication_type=0 AND type='S'")==3
    assert scalar(db,"SELECT COUNT(*) FROM sys.databases WHERE name IN (?,?) and is_read_only=0 and state=0",PRACTICE,LAB)==2
    dbcc(db,'DBCC CHECKCONSTRAINTS WITH ALL_CONSTRAINTS, NO_INFOMSGS')
