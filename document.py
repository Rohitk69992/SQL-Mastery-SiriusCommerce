"""Generate docs only after comparing the deployed SQL metadata to the migration."""
from tests.gates import *
from collections import defaultdict
DOCS=ROOT/'docs'
def save(name,lines):
    (DOCS/name).write_text('\n'.join(lines)+'\n',encoding='utf8')

def metadata(d):
    cols=defaultdict(dict)
    for t,col,typ,length,prec,scale,null,ident,default in d.execute("""
    SELECT SCHEMA_NAME(t.schema_id)+'.'+t.name,c.name,TYPE_NAME(c.user_type_id),c.max_length,c.precision,c.scale,c.is_nullable,c.is_identity,dc.definition
    FROM sys.tables t JOIN sys.columns c ON c.object_id=t.object_id LEFT JOIN sys.default_constraints dc ON dc.object_id=c.default_object_id
    WHERE t.is_ms_shipped=0 ORDER BY t.object_id,c.column_id"""):
        if typ=='nvarchar':
            typ+=f'({length//2})'
        elif typ=='decimal':
            typ+=f'({prec},{scale})'
        elif typ.startswith('datetime'):
            typ+=f'({scale})'
        cols[t][col]=(typ,null,ident,default)
    refs={(t,col):p for t,col,p in d.execute("""SELECT OBJECT_SCHEMA_NAME(parent_object_id)+'.'+OBJECT_NAME(parent_object_id),
    COL_NAME(parent_object_id,parent_column_id),OBJECT_SCHEMA_NAME(referenced_object_id)+'.'+OBJECT_NAME(referenced_object_id) FROM sys.foreign_key_columns""")}
    keys=defaultdict(dict)
    for t,idx,fields in d.execute("""SELECT OBJECT_SCHEMA_NAME(i.object_id)+'.'+OBJECT_NAME(i.object_id),i.name,
    STRING_AGG(COL_NAME(k.object_id,k.column_id),',') WITHIN GROUP (ORDER BY k.key_ordinal)
    FROM sys.indexes i JOIN sys.index_columns k ON i.index_id=k.index_id AND i.object_id=k.object_id JOIN sys.tables t ON i.object_id=t.object_id
    WHERE t.is_ms_shipped=0 AND k.key_ordinal>0 GROUP BY i.object_id,i.name"""):
        keys[t][idx]=fields
    checks=dict(d.execute("select OBJECT_SCHEMA_NAME(parent_object_id)+'.'+OBJECT_NAME(parent_object_id),definition from sys.check_constraints"))
    require(set(cols)==set(tables),'table drift')
    require(refs=={(t,k):r for t,(_,f,_,_) in tables.items() for k,(_,_,r) in f.items() if r},'relationship drift')
    for t,(_,fields,unique,check) in tables.items():
        require(list(cols[t])==['Id',*fields],'column drift '+t)
        for k,(typ,null,_) in fields.items():
            require(cols[t][k][:2]==(typ,null),'type drift '+t+'.'+k)
        short=t.split('.')[1]
        require(keys[t]['PK_'+short]=='Id' and keys[t].get('UQ_'+short,'')==unique and bool(check)==(t in checks),'constraint drift '+t)
    return cols,refs,checks

def generate():
    owned(master(),BASE)
    d=connect(BASE)
    cols,refs,checks=metadata(d)
    colors=['#15616d','#7f5539','#314da0','#007553','#6955a4','#9b3d46','#915806','#334155','#446327','#235789','#7c4859','#464646']
    graph=['digraph SiriusCommerce {','graph [rankdir=LR, bgcolor="#fafcff", pad="0.35", nodesep="0.28",ranksep="1.1",fontname="Arial",label="Sirius Commerce    /    FK arrows point to parents    /    dashed = nullable    /    blue = unique FK",labelloc=t,fontsize=18];','node [shape=box,style="rounded,filled",fontname="Arial",fontcolor=white,fontsize=12,margin="0.16,0.10"];','edge [color="#8e9aad",arrowsize=0.65,fontname="Arial",fontsize=9];']
    lines=['# Sirius Commerce data dictionary','','Generated from SQL Server metadata. Id is always a clustered primary key. Amounts are USD except exchange rates. Timestamps without an offset are UTC. FK actions are NO ACTION for both updates and deletes.','']
    relations=['# Relationships','','| Child column | Parent key | Parents per child | Children per parent |','|---|---|---|---|']
    unique_count=optional=recursive=0
    for (schema,desc),color in zip(schemas.items(),colors):
        lines+=['## '+schema,'',desc,'']
        for t,(description,fields,unique,_) in tables.items():
            if t.split('.')[0]!=schema:
                continue
            lines += [f'### {t}','',description+'.','']
            if unique:
                lines+=['Unique key on '+unique+'.','']
            if t in checks:
                lines+=['Check constraint','','    '+checks[t],'']
            lines+=['| Column | SQL type | Nullable | Key, reference or default |','|---|---|---|---|']
            graph.append(f'"{t}" [fillcolor="{color}",color="{color}",tooltip="{description}"];')
            for field,(kind,null,ident,default) in cols[t].items():
                purpose='PK' if field=='Id' else ''
                if ident:
                    purpose+=' IDENTITY(1,1)'
                if default:
                    purpose+=' Default '+default
                if (t,field) in refs:
                    parent=refs[t,field]
                    purpose='FK to '+parent+'.Id'
                    single=field==unique
                    unique_count+=single
                    recursive+=t==parent
                    optional+=null
                    graph.append(f'"{t}" -> "{parent}" [tooltip="{field}",style="{"dashed" if null else "solid"}",color="{"#2463c2" if single else "#8995ab"}"];')
                    relations.append(f'| {t}.{field} | {parent}.Id | {"0..1" if null else "1"} | {"0..1" if single else "0..many"} |')
                lines.append(f'| {field} | {kind} | {"Yes" if null else "No"} | {purpose} |')
            lines+=['']
    graph.append('}')
    save('dictionary.md',lines)
    save('relationships.md',relations)
    save('commerce.dot',graph)
    save('edge_manifest.md',['# Edge-case evidence','','Every automated probe below must return a row. Run the regression suite on the sealed baseline.','']+[f'## {label}\n\n    {q}\n' for label,q in edges.items()])
    summary=dict(constraints=dict(d.execute("SELECT type_desc,count(*) FROM sys.objects WHERE is_ms_shipped=0 AND type_desc LIKE '%CONSTRAINT' GROUP BY type_desc")),
        indexes=dict(d.execute("SELECT i.type_desc,count(*) FROM sys.indexes i JOIN sys.tables t ON t.object_id=i.object_id WHERE t.is_ms_shipped=0 GROUP BY i.type_desc")),
        unique_fk=unique_count,optional=optional,self_links=recursive,columns=sum(map(len,cols.values())),
        storage={r[0]:[float(r[1]),float(r[2])] for r in d.execute("SELECT type_desc,size/128.0,FILEPROPERTY(name,'SpaceUsed')/128.0 FROM sys.database_files")})
    (REPORT/'catalog.json').write_text(json.dumps(summary,indent=2))
    print(summary)

if __name__=='__main__':
    generate()
