"""Independent exact B4 oracle, no JavaScript solver imports.
Explicit socket sets, transition tuples and backtracking policy assignments.
"""
from collections import defaultdict, Counter
from itertools import product
import json, hashlib
from pathlib import Path
P=json.load(open('PROTOCOLE.json'))
contexts={c['id']:c for c in P['contexts']}
S=[frozenset(),frozenset([0]),frozenset([1]),frozenset([0,1])]
D={1:frozenset([0]),2:frozenset([1]),3:frozenset([0,1])}
def mask(s): return sum(2**i for i in s)
def sinks(w,a):
    p,h=w
    return frozenset((i+p)%2 for i in a if h & (1<<((i+p)%2)))
def candidates(x):
    K,H,C=x['resource']['keys'],x['resource']['H'],x['resource']['C']
    return [a for a in S if (a or x['wait']) and len(a)<=min(K,H,C)]
def moves(x,a):
    k=len(a);K,H,C=x['resource']['keys'],x['resource']['H'],x['resource']['C']
    seq=[('stop',a,k,k,k)]
    if x['reversible'] and k==1: seq.append(('switch',S[3]-a,k,k+1,k+1))
    for i in (0,1):
        if i not in a: seq.append((f'add{i}',a|{i},k+1,k+1,k+1))
    return [v for v in seq if v[2]<=K and v[3]<=C and v[4]<=H]
def observe(w,kind,width):
    p,h=w
    if kind=='none': return 'base'
    if kind=='health': return f'health{h}'
    if kind=='global': return f'{p}/{h}'
    assert kind=='continuity'
    physical_quarters=(1,3)[p]
    return f'q{physical_quarters//width}'
def cost(kind,width): return {'none':0,'health':2,'global':3,'continuity':1 if width>2 else 2}[kind]
def succeeds(w,d,v): return D[d]<=sinks(w,v[1])
def initial_label(x,w,d):
    return observe(w,x['kind'],x['width'])+(f' demand={d}' if x['known'] else '')
def post_label(w,d,a): return f'{mask(sinks(w,a))} demand={d}'

def solve(x):
    ctx=contexts[x['ctx']]
    worlds=[(w['perm'],w['health']) for w in ctx['worlds']]
    scenarios=list(product(worlds,ctx['demands']))
    initials=candidates(x)
    transitions={a:moves(x,a) for a in initials}
    offline=all(any(succeeds(w,d,v) for a in initials for v in transitions[a]) for w,d in scenarios)
    if cost(x['kind'],x['width'])>x['O']:
        return 'OBSERVATION_INADMISSIBLE',offline,None,None,None,None
    groups=defaultdict(list)
    for w,d in scenarios: groups[initial_label(x,w,d)].append((w,d))
    pointwise=True; guaranteed=True
    for cell,sc in groups.items():
        found=False; weak=False
        for a in initials:
            ts=transitions[a]
            # Complete assignments by depth-first visit of scenarios. Variables
            # are recourse labels; preserve old assignment when label repeats.
            # This is explicit assignment search, not intersection per cell.
            policy={}
            def dfs(i):
                if i==len(sc): return True
                w,d=sc[i]; label=post_label(w,d,a)
                if label in policy:
                    return succeeds(w,d,policy[label]) and dfs(i+1)
                for v in ts:
                    if succeeds(w,d,v):
                        policy[label]=v
                        if dfs(i+1): return True
                        del policy[label]
                return False
            ok=dfs(0)
            found |= ok
            weak |= all(any(succeeds(w,d,v) for v in ts) for w,d in sc)
        guaranteed &= found; pointwise &= weak
    p_groups=defaultdict(list)
    for w in worlds: p_groups[observe(w,x['kind'],x['width'])].append(w)
    predictions=[]
    for a in initials:
        cells={}
        for o,ws in p_groups.items():
            for d in (1,2,3):
                flags=[any(succeeds(w,d,v) for v in transitions[a]) for w in ws]
                claim='YES' if all(flags) else 'NO' if not any(flags) else 'UNKNOWN'
                cells[o,d]=(claim,flags[0])
        predictions.append((mask(a),cells))
    cert=x['cert']; replay=None
    if cert is not None:
        maxes=[0,0,0]; bad=0
        for w,d in scenarios:
            try:
                q=cert[initial_label(x,w,d)]
                a=S[q['initial']]
                if a not in initials: raise ValueError('initial inadmissible')
                r=q['recourse'][post_label(w,d,a)]
                v=next(v for v in transitions[a] if v[0]==r)
                if not succeeds(w,d,v): raise ValueError('failed')
                maxes=[max(old,new) for old,new in zip(maxes,v[2:])]
            except (KeyError,StopIteration,ValueError): bad+=1
        replay={'maxEffort':maxes[1],'maxKeys':maxes[0],'maxSteps':maxes[2],'fail':bad}
    return 'GUARANTEED' if guaranteed else 'NO_GUARANTEE',offline,pointwise,predictions,replay,len(scenarios)

def key(x): return (x['ctx'],tuple(x['resource'][i] for i in ('keys','H','C')),x['known'],x['reversible'],x['wait'],x['kind'],x['width'],x['O'])
stats=defaultdict(Counter); bycontext=defaultdict(Counter); rows={}; fail=[]; examples={}
first={}
def mark(key,row):
    if key not in examples: examples[key]=row['id']
for line in open('raw.jsonl'):
    x=json.loads(line); c=contexts[x['ctx']]; co=c['cohort']; m=stats[co]; cx=bycontext[x['ctx']]
    status,offline,pointwise,preds,replay,scenarios=solve(x)
    m['rows']+=1;cx['rows']+=1
    m[status]+=1;cx[status]+=1
    if status!=x['status'] or offline!=x['off']: fail.append([x['id'],'policy'])
    if cost(x['kind'],x['width'])!=x['cost']: fail.append([x['id'],'cost'])
    if status!='OBSERVATION_INADMISSIBLE':
        m['admissible']+=1
        m['pointwise']+=pointwise
        m['offline_uniform']+=offline
        if status=='NO_GUARANTEE' and offline: m['offline_only']+=1; cx['offline_only']+=1;mark(co+'-offline_only',x)
        if status=='NO_GUARANTEE' and pointwise: m['pointwise_only']+=1;mark(co+'-pointwise_only',x)
        if status=='NO_GUARANTEE' and not offline: m['offline_impossible']+=1
        if status=='GUARANTEED':
            m['replayed_certificates']+=1
            m['replayed_scenarios']+=scenarios
            if replay!=x['certReplay'] or replay is None or replay['fail']: fail.append([x['id'],'certificate'])
        if x['checks']>0:
            m['work_limit_controls']+=1
            if x['unknown']!='UNKNOWN': fail.append([x['id'],'work_limit'])
        actual={q['a']:q for q in x['predictions']}
        if set(actual)!=set(a for a,_ in preds): fail.append([x['id'],'prediction actions'])
        for a,cells in preds:
            expected={(t[0],t[1]):(t[2],t[3]) for t in actual[a]['cells']}
            if cells!=expected: fail.append([x['id'],'predictions',a])
            expected_counts=Counter(v[0] for v in cells.values())
            count=len(cells); claims=count-expected_counts['UNKNOWN']
            if actual[a]['claims']!=claims or actual[a]['abstentions']!=expected_counts['UNKNOWN'] or actual[a]['naiveFalse']!=expected_counts['UNKNOWN'] or actual[a]['falseCertificates']!=0:
                fail.append([x['id'],'prediction counts',a])
            m['claim_cells']+=claims
            m['abstention_cells']+=expected_counts['UNKNOWN']
            m['yes_cells']+=expected_counts['YES'];m['no_cells']+=expected_counts['NO']
            m['naive_nonuniform_cells']+=actual[a]['naiveFalse']
    rows[key(x)]=(status,x['id'])
    if x['id']!=len(rows)-1: fail.append([x['id'],'duplicate/order'])
# Fully matched contrasts. Only compare both admissible; count unavailable separately.
def compare(name,k0,k1):
    s0,i0=rows[k0]; s1,i1=rows[k1]
    co=contexts[k0[0]]['cohort']; m=contrasts[co][name]
    m['pairs']+=1
    if s0=='OBSERVATION_INADMISSIBLE' or s1=='OBSERVATION_INADMISSIBLE':
        m['one_or_both_unavailable']+=1
        if s0=='OBSERVATION_INADMISSIBLE' and s1=='GUARANTEED': m['old_unavailable_new_guaranteed']+=1
        return
    m['comparable']+=1
    if s0=='NO_GUARANTEE' and s1=='GUARANTEED':
        m['improves']+=1; examples.setdefault(co+'-'+name+'-improves',[i0,i1])
    elif s0=='GUARANTEED' and s1=='NO_GUARANTEE':
        m['degrades']+=1; examples.setdefault(co+'-'+name+'-degrades',[i0,i1])
    else: m['same']+=1
contrasts=defaultdict(lambda:defaultdict(Counter))
for k in rows:
    for i,name in [(2,'known_vs_late'),(3,'reversible'),(4,'wait')]:
        if not k[i]:
            q=list(k);q[i]=True;compare(name,k,tuple(q))
    if k[5:7]==('none',4):
        for kind,width,name in [('continuity',2,'fine_vs_none'),('health',2,'health_vs_none'),('global',2,'global_vs_none')]:
            q=list(k);q[5:7]=[kind,width];compare(name,k,tuple(q))
    if k[5:7]==('continuity',2):
        q=list(k);q[6]=3;compare('width3_vs_width2',k,tuple(q))
    if k[5:7]==('continuity',4):
        q=list(k);q[6]=3;compare('width3_vs_coarse4',k,tuple(q))
    if k[7]<3:
        q=list(k);q[7]+=1;compare('observation_budget_plus_one',k,tuple(q))
    for old,new,name in [((1,1,1),(1,2,2),'effort_horizon_1_to_2'),((1,2,2),(2,2,2),'second_key'),((2,2,1),(2,2,2),'effort_1_to_2'),((2,2,2),(2,3,3),'effort_horizon_2_to_3')]:
        if k[1]==old:
            q=list(k);q[1]=new;compare(name,k,tuple(q))
for co,vs in contrasts.items():
    for name,m in vs.items():
        if name!='width3_vs_width2' and m['degrades']: fail.append([co,'monotonicity',name,m['degrades']])
        if name=='width3_vs_width2' and (m['degrades'] or m['improves']): fail.append([co,'identical_partition',name])
res={'statistics':stats,'context_statistics':bycontext,'contrasts':contrasts,'examples':examples,'rows':len(rows),'independent_failures':fail}
Path('summary.json').write_text(json.dumps(res,indent=2,sort_keys=True)+'\n')
print(json.dumps({'rows':len(rows),'failures':len(fail),'stats':stats}))
assert not fail,fail[:10]
