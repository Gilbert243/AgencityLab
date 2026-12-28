"""Independent state-space search of all selected witness quartets.
No import of rail, study, or protocol generator. Separate paired analyses of saved raw."""
import json,gzip
from collections import Counter,defaultdict
from itertools import product
from pathlib import Path
from heapq import heappush,heappop
S=json.load(open('summary.json')); Q=json.load(open('PROTOCOLE.json'))
def search(ctx,k,cy,H,C,g):
    start=(ctx['p'],ctx['rails'],k,cy,0,0)
    # Cost-ordered search over time-expanded states; no closed form.
    queue=[(0,0,start)]
    seen=set()
    while queue:
        cost,h,z=heappop(queue)
        if (h,z) in seen:continue
        seen.add((h,z))
        p,r,k,cy,l,t=z
        if 'ABACD'[p]==g:return cost,len(seen)
        if h>=H:continue
        edges=[]
        if l==0:
            for step,a in ((-1,'left'),(1,'right')):
                q=p+step
                if 0<=q<5 and cy and r&(1<<min(p,q)):edges.append((a,1,(q,r,k,cy-1,0,0)))
            if k:
                for i in (p-1,p):
                    if 0<=i<4:edges.append((f'clip{i}',2,(p,r^(1<<i),k-1,cy,0,0)))
                if cy<ctx['cap']:edges.append(('renew',2,(p,r,k-1,ctx['cap'],0,0)))
            edges.extend([('seal',1,(p,r,k,cy,2,0)),('hold',1,(p,r,k,cy,1,2))])
        elif l==1:
            edges.append(('wait',1,(p,r,k,cy,int(t>1),t-1)))
        for a,price,u in edges:
            if a not in ctx['deny'] and cost+price<=C: heappush(queue,(cost+price,h+1,u))
    return None,len(seen)
checks=nodes=0
for w in [*S['witnesses'].values(),*S['original_controls']]:
    k,cy=w['stock'],w['cycles']
    for (a,b),z in zip(((k,cy),(k+1,cy),(k,cy+1),(k+1,cy+1)),w['options']):
        v,n=search(w['contract'] if 'contract' in w else w['context'],a,b,w['H'],w['C'],w['target'])
        assert v==(None if z is None else z[0]);checks+=1;nodes+=n
# Explicit factor controls on stock substitution witness: separate H and C,
# then deny renew or clip on the otherwise identical state.
factor_cases=[]
for h,c,deny,expected in [(2,5,[],None),(3,4,[],None),(3,5,[],5),(3,5,['renew'],None),(3,5,['clip0'],None)]:
    ctx=dict(p=0,rails=0,cap=4,deny=deny)
    v,n=search(ctx,2,0,h,c,'B')
    assert v==expected
    factor_cases.append(dict(H=h,C=c,deny=deny,result=v,expanded=n))
# Regroup saved results by budget, target, resource pair.
data=defaultdict(dict)
for line in gzip.open('raw.jsonl.gz','rt'):
    r=json.loads(line);data[r['context'],r['H'],r['C']][r['stock'],r['cycles']]=r['options']
stats=defaultdict(Counter);changes=Counter();paths=defaultdict(set)
for (i,h,c),m in data.items():
    ctx=Q['contexts'][i];key=(ctx['split'],h,c)
    for (k,cy),opt in m.items():
        if (k+1,cy+1) not in m:continue
        for target in Q['targets']:
            v=tuple(int(target in m[a,b]) for a,b in ((k,cy),(k+1,cy),(k,cy+1),(k+1,cy+1)))
            tag=''.join(map(str,v));stats[key][tag]+=1
            if tag in ('0001','0111'):paths[(ctx['split'],tag)].add(i)
            # Compare next larger joint budget on the same context and quartet.
            j=Q['budgets'].index([h,c])
            if j+1<len(Q['budgets']):
                nh,nc=Q['budgets'][j+1];m2=data[i,nh,nc]
                v2=''.join(str(int(target in m2[a,b])) for a,b in ((k,cy),(k+1,cy),(k,cy+1),(k+1,cy+1)))
                if v2!=tag:changes[tag+'->'+v2]+=1
res=dict(independent_witness_checks=checks,independent_nodes=nodes,factor_cases=factor_cases,
         budget_quartets={f'{split}:{h}:{c}':dict(v) for (split,h,c),v in stats.items()},
         transitions=dict(changes),
         distinct_contexts={f'{s}:{t}':len(v) for (s,t),v in paths.items()})
Path('audit.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
