"""Derive readable schedules and totals from checked artifacts."""
from check_curriculum import check
from curriculum import OUT,ROOT,SCOPE,LEVELS,LOC,write
from collections import Counter,defaultdict

rows,modules,plans=check()
lookup={x['id']:x for x in rows}
counts=Counter(x['kind'] for x in plans)
status=Counter(x['support'] for x in rows)
alloc=Counter(sum(x['allocation'].values()) for x in rows)
total=sum(sum(a['allocation'].values()) for a in plans)
individual=sum(n*v for n,v in alloc.items())
deps=sum(len(x['prerequisites']) for x in rows)
full=status[LEVELS['full']]
freq=Counter(x['readiness'] for x in rows)
at=defaultdict(list)
for p in plans:at[p['after']].append(p)
def amount(p):return sum(p['allocation'].values())
def details(name):return [p for p in plans if p['kind']==name]
summary=['# SQL Mastery · curriculum architecture','',
f'{len(rows):,} independently identified topics in {len(modules)} modules have {deps:,} direct prerequisite links. The schedule has **{len(plans):,} unique sets and {total:,} planned questions**. No questions have been written. Every total includes deferred work.','',
'## Allocation ledger','','| Set class | Unique sets | Planned questions |','|---|---:|---:|',f'| Individual | {len(rows)} | {individual:,} |']
mixed=details('cumulative')
widths=sorted({c['width'] for a in mixed for c in a['coverage']})
ledger=[]
for w in widths:
    n=sum(min(c['width'] for c in a['coverage'])==w for a in mixed)
    obligations=Counter(('complete' if not c['tail'] else c['scope']) for a in mixed for c in a['coverage'] if c['width']==w)
    summary.append(f'| Cumulative · {w} | {n} | {n*40:,} |')
    ledger.append(f"| {w} | {obligations['complete']} | {obligations['course']} | {obligations['module']} | {sum(obligations.values())} |")
for kind in ('module','cross','revision','enterprise'):
    n=counts[kind]
    summary.append(f'| {kind.title()} | {n} | {40*n:,} |')
summary += [f'| **Total** | **{len(plans):,}** | **{total:,}** |','',
f'The {len(mixed)} unique cumulative sets account for {len(mixed)*40:,} slots. The other mixed sets add {40*(len(plans)-len(mixed)-len(rows)):,}. Each band receives {total//4:,} slots across the whole plan. The arithmetic counts an integrated question once even when it touches multiple topics.',
'','| Per concept | Concepts | Slots |','|---:|---:|---:|']+[f'| {k} | {alloc[k]} | {alloc[k]*k:,} |' for k in sorted(alloc)]
summary += ['','## Checkpoint reconciliation','','| Width | Full course blocks | Course remainder | Module remainders | Obligations |','|---:|---:|---:|---:|---:|',*ledger,'',
f"The {sum(len(a['coverage']) for a in mixed)} obligations share {len(mixed)} sets. The allocation ledger charges each set once to its smallest width. A 512-wide remainder can therefore be funded under a smaller width. Full blocks follow the uninterrupted sequence at every power of two through {max(widths)}. At each module exit, also close the final local remainder at each width no larger than that module. The module assessment covers the entire short module at larger widths. A one-topic remainder retains the immediately preceding topic as context. Exact membership matches share a set ID and all coverage tags. The focus field identifies the actual remainder. Full blocks have empty focus. Future generation must meet these tags collectively.",
'','## Data readiness','','| Classification | Concepts | Share |','|---|---:|---:|']
for state,label in LEVELS.items():
    n=status[label]
    summary.append(f'| {label} | {n} | {n/len(rows):.2%} |')
summary += ['',f"Strict coverage is {full}/{len(rows)} or **{full/len(rows):.2%}**. This measures direct support on the existing baseline and ordinary writable copy, excluding dedicated labs, partial evidence, fixture needs and incompatible features. The mapping touches all 62 tables and all 56 Phase 1 edge references. A topic can be fully supported without its entire prerequisite path being ready. {sum(not p['gates'] for p in plans)} sets have no direct gate. This is not an executable-question count.",
'','## Required environments and fixtures','','The [coverage matrix](database_coverage_matrix.csv) resolves every ID to objects, fields, links, boundaries and a future scenario. Logical links describe business associations or deliberate independent populations. Physical arrows are catalog foreign keys. Edge IDs identify relevant witness families in the [index](edge_index.md). Empty lists mean the separately specified boundary is needed. The readiness code identifies the principal gating requirement.','','| Code | Topics | Target | Evidence or required controls |','|---|---:|---|---|']
for k,(level,place,reason) in SCOPE.items():
    if freq[k]:summary.append(f'| {k} | {freq[k]} | {LOC[place]} | {reason} |')
for state in ('unavailable','partial','fixture'):
    summary+=['','### '+LEVELS[state],'']
    for k,(level,_,_) in SCOPE.items():
        if state==level and freq[k]:
            summary+=['- **'+k+'** · '+', '.join(r['name']+' ('+r['id']+')' for r in rows if r['readiness']==k)]
summary+=['','## Source and version policy','',
'The target is the measured SQL Server 2025 Express build at compatibility 170. Version tags indicate a relevant feature family, not a promise that every option works at that historical minimum. Check the target build and flags before release. The [Microsoft edition matrix](https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2025?view=sql-server-ver17) governs edition exclusions. The [17.x release overview](https://learn.microsoft.com/en-us/sql/sql-server/what-s-new-in-sql-server-2025?view=sql-server-ver17) and [regex reference](https://learn.microsoft.com/en-us/sql/relational-databases/regular-expressions/overview?view=sql-server-ver17) inform feature-specific gates. The [function index](https://learn.microsoft.com/en-us/sql/t-sql/functions/functions?view=sql-server-ver17), [aggregate list](https://learn.microsoft.com/en-us/sql/t-sql/functions/aggregate-functions-transact-sql?view=sql-server-ver17), [system functions](https://learn.microsoft.com/en-us/sql/t-sql/functions/system-functions-transact-sql?view=sql-server-ver17), [metadata functions](https://learn.microsoft.com/en-us/sql/t-sql/functions/metadata-functions-transact-sql?view=sql-server-ver17), [JSON functions](https://learn.microsoft.com/en-us/sql/t-sql/functions/json-functions-transact-sql?view=sql-server-ver17) and [date/time reference](https://learn.microsoft.com/en-us/sql/t-sql/functions/date-and-time-data-types-and-functions-transact-sql?view=sql-server-ver17) span several products and releases. Local negative probes override broad catalog listings. Full-text support is absent from this installation despite edition eligibility. Preview and component-dependent work stays gated.',
'','## Reproduction','','Run the following offline from the project root after changing the curated topic, mapping or readiness files under scripts. The first command compiles the data. The second runs the structural checks before producing the summary, sequence and final report.','','    .\\.venv\\Scripts\\python scripts/curriculum.py','    .\\.venv\\Scripts\\python scripts/describe_curriculum.py','',
'JSON is authoritative. The inventory CSV mirrors it, with JSON in nested cells and a protective apostrophe before formula-like prefixes such as @@. The dependency object maps each stable topic key to its direct prerequisites. A mixed-set hash identifies its ordered members, and reserved final IDs identify the six business portfolios. Keep frozen IDs when editing labels. An amended membership creates a new mixed-set version.']
write(OUT/'curriculum_summary.md','\n'.join(summary))
seq=['# Learning sequence','','Use positions for order, IDs for persistence. Read prerequisites transitively. A gated concept can be studied as a design topic but cannot release live practice until its environment is verified. Earlier dependent knowledge may be supplied by a separately approved lab. No later concept is a hidden requirement.','','| Module | Positions | Concepts | Directly supported | Individual slots | Total slots in wave |','|---|---|---:|---:|---:|---:|']
body=[]
for i,(title,keys) in enumerate(modules.items(),1):
    group=[lookup[k] for k in keys]
    due=[a for r in group for a in at[r['position']] if a['kind']!='enterprise']
    lo,hi=group[0]['position'],group[-1]['position']
    seq.append(f"| {i:02} · {title} | {lo}–{hi} | {len(keys)} | {sum(r['status']=='planned' for r in group)} | {sum(amount(r) for r in group):,} | {sum(amount(a) for a in due):,} |")
    body+=['',f'## {i:02} · {title}','']
    prev=''
    for x in group:
        if x['subcategory']!=prev:
            prev=x['subcategory']
            body+=['','### '+prev,'','| Order | ID | Topic | Objective | Slots | Gate |','|---:|---|---|---|---:|---|']
        body.append(f"| {x['position']} | {x['id']} | {x['name']} | {x['objective']} | {amount(x)} | {x['readiness']} |")
    body+=['','Exit sets · '+', '.join(a['id'] for a in due if a['kind'] in ('module','cross','revision'))]
seq+=['','After each position, take the individual set and then all due cumulative sets in increasing scope. The manifest is sorted by release position. End-of-module integration comes before adjacent-module transfer and spaced recall. The last wave adds six enterprise portfolios outside the table.','',
'Revision reuses the previous module with new anchors from the current module. At lags 3, 7 and 15 modules it adds representative earlier anchors. The final revision also covers the graduating module. Rotate business contexts and require synthesis, not replay.','', '## Enterprise wave','']+[f"- {a['id']} · {a['purpose']}" for a in details('enterprise')]
write(OUT/'learning_sequence.md','\n'.join(seq+body))
report=['# Phase 2 final report','',f'**{len(rows)} concepts · {len(modules)} modules · {deps:,} direct dependencies · {len(plans):,} distinct sets · {total:,} planned questions.**','',
f'{individual:,} individual slots and {total-individual:,} mixed slots. {counts["cumulative"]} cumulative, {counts["module"]} module, {counts["cross"]} cross-module, {counts["revision"]} revision and {counts["enterprise"]} enterprise sets. See the [allocation ledger](../curriculum/curriculum_summary.md) for exact group widths, exclusions, fixture inventory and source links.',
'',f"Strict existing-data coverage is {full/len(rows):.2%} ({full} concepts). Of the remainder, {status[LEVELS['partial']]} have partial support, {status[LEVELS['fixture']]} need controlled fixtures, {status[LEVELS['lab']]} require isolated labs and {status[LEVELS['unavailable']]} are unavailable on this installation. The [coverage matrix](../curriculum/database_coverage_matrix.csv) gives the specific limits and controls. No lab was provisioned or modified.",
'','The original 80 tests and offline curriculum checks passed. See [verification evidence](phase2_validation.md). Support classifications are planning decisions tied to measured capabilities. They do not certify ungenerated problems. The source of the historical 03 replacement remains unknown.',
'',f'Estimate {len(modules)+1} generation waves, one per [module](../curriculum/learning_sequence.md) including due mixed and revision work, then an enterprise wave. With one reviewed set per batch, this is {len(plans):,} batches. Reserve gated IDs for later completion. Actual duration depends on review throughput and provisioning.',
'','The inventory covers the specified T-SQL and engineering domains. It is scoped to meaningful learning objectives, excluding undocumented internals, cloud-only platform administration and a separate ID for every parameter spelling or alias. Future server releases require a capability review. No questions, reference answers, grading service or interface were produced.']
write(ROOT/'reports/phase2_final_report.md','\n'.join(report))
