"""Independent Python oracle from the documented B3 contract, not translated DP source.
No JS dependencies. Validate every row, perturbation, per-target cost, complete
state target, simultaneous restoration, keep-service distinction, and bounded
visit enumeration samples.
"""
import gzip
import hashlib
import heapq
import json
from pathlib import Path
from collections import defaultdict,Counter
from functools import lru_cache
HERE=Path(__file__).resolve().parent
ED=((0,1),(1,3),(0,2),(2,3),(1,2))
FIELDS=('p','e','lock','free','stock','allowed','repl')
NAMES=('service','portA','portB','redundant','role_configuration','serial_configuration','full_state')
def tup(row): return tuple(row[k] for k in FIELDS)
def fault(s,d):
    p,e,lock,free,stock,allowed,repl=s
    removed_roles=sum(1<<r for r in d.get('remove',[]))
    p1=p&~removed_roles
    allowed1=d.get('allowed',allowed)
    e1=0
    for i,(a,z) in enumerate(ED):
        if e>>i&1 and allowed1>>i&1 and i not in d.get('sever',[]) and p1>>a&1 and p1>>z&1:
            e1|=1<<i
    return (p1,e1,d.get('lock',lock)&e1,free+d.get('extra',0)+(e^e1).bit_count()*bool(d.get('salvage',False)),d.get('stock',stock),allowed1,repl&p1)
@lru_cache(maxsize=None)
def edges(s):
    p,e,lock,free,stock,allowed,repl=s
    out=[]
    for i,(a,z) in enumerate(ED):
        m=1<<i
        if e&m:
            if lock&m==0:
                out.append((1,(p,e-m,lock,free+1,stock,allowed,repl)))
        elif free and allowed&m and p>>a&1 and p>>z&1:
            out.append((1,(p,e+m,lock,free-1,stock,allowed,repl)))
    for r in (1,2):
        m=1<<r
        if p&m==0 and stock&m:
            out.append((2,(p+m,e,lock,free,stock-m,allowed,repl|m)))
    return tuple(out)

@lru_cache(maxsize=None)
def connectivity(p,e):
    def reach(mask):
        found={0};todo=[0]
        while todo:
            u=todo.pop()
            for i,(a,z) in enumerate(ED):
                if mask>>i&1:
                    dest=z if a==u else a if z==u else None
                    if dest is not None and dest not in found:
                        found.add(dest);todo.append(dest)
        return found
    reach0=reach(e)
    result=set()
    if 3 in reach0: result.add('service')
    if 1 in reach0: result.add('portA')
    if 2 in reach0: result.add('portB')
    # For unit undirected graph, existence of two edge-disjoint S–T paths
    # equivalent to S–T connected after removing any one installed edge.
    if 3 in reach0 and all(3 in reach(e^(1<<i)) for i in range(5) if e>>i&1):
        result.add('redundant')
    return frozenset(result)

def labs(s,initial):
    f=set(connectivity(s[0],s[1]))
    if s[:2]==initial[:2]:
        f.add('role_configuration')
        if s[-1]==initial[-1]: f.add('serial_configuration')
    if s==initial: f.add('full_state')
    return f

def eligible(s,keep):return not keep or 'service' in connectivity(s[0],s[1])

def bounded_oracle(start,H,C,keep=False):
    if not eligible(start,keep):return {}
    # Queue of step,cost,state, prune only when same state and same step
    # already explored more cheaply; carry complete state-to-minimum relation.
    seen={(0,start):0}; stack=[(0,0,start)]; best={start:0}
    while stack:
        h,c,s=stack.pop()
        if seen[(h,s)]!=c or h==H:continue
        for increment,new in edges(s):
            nc=c+increment
            if nc>C or not eligible(new,keep):continue
            k=(h+1,new)
            if nc<seen.get(k,float('inf')):
                seen[k]=nc;stack.append((h+1,nc,new))
                if nc<best.get(new,float('inf')):best[new]=nc
    return best

def dijkstra(start,keep=False):
    if not eligible(start,keep):return {}
    checked={start:0};queue=[(0,start)]
    while queue:
        c,s=heapq.heappop(queue)
        if c!=checked[s]:continue
        for increment,t in edges(s):
            nc=c+increment
            if eligible(t,keep) and nc<checked.get(t,float('inf')):
                checked[t]=nc;heapq.heappush(queue,(nc,t))
    return checked

def dfs(start,H,C,keep=False):
    best={};visits=0
    if not eligible(start,keep):return best,visits
    stack=[(0,0,start)]
    while stack:
        h,c,s=stack.pop();visits+=1
        best[s]=min(best.get(s,float('inf')),c)
        if h>=H:continue
        for inc,n in edges(s):
            if c+inc<=C and eligible(n,keep):stack.append((h+1,c+inc,n))
    return best,visits

def costs(mapping,initial):
    vals={n:None for n in NAMES}
    for state,c in mapping.items():
        for label in labs(state,initial):
            vals[label]=c if vals[label] is None else min(vals[label],c)
    return vals
def compare(actual,expected):
    return all((actual[k]['cost'] if actual[k] else None)==expected[k] for k in NAMES)
def jointly(mapping,functions):
    return min((c for s,c in mapping.items() if functions<=connectivity(s[0],s[1])),default=None)

out=Counter();errors=[]
raw=HERE/'observations-B3.jsonl.gz'
with gzip.open(raw,'rt') as f:
    for line in f:
        r=json.loads(line);i=r['id'];ini=tup(r['initial']);after=tup(r['after']);H=r['horizon'];C=r['budget']
        out['rows']+=1
        if fault(ini,r['disturbance'])!=after:errors.append((i,'fault'))
        f0=connectivity(ini[0],ini[1]);f1=connectivity(after[0],after[1])
        if f0!=set(r['beforeF']) or f1!=set(r['afterF']):errors.append((i,'functions'))
        rb=bounded_oracle(ini,H,C);ra=bounded_oracle(after,H,C);ru=dijkstra(after)
        out['bounded_oracle_pairs']+=2;out['unbounded_oracle_pairs']+=1
        if not compare(r['before'],costs(rb,ini)) or len(rb)!=r['before_states']:errors.append((i,'before'))
        if not compare(r['bounded'],costs(ra,ini)) or len(ra)!=r['after_states']:errors.append((i,'after'))
        if not compare(r['unbounded'],costs(ru,ini)):errors.append((i,'unbounded'))
        if jointly(rb,f0)!=r['initial_joint']['cost'] or jointly(ra,f0)!=r['after_joint']['cost']:errors.append((i,'joint'))
        out['joint_checks']+=2
        if r['computation']['dfs'] is not None:
            exhaustive,visits=dfs(after,H,C)
            if exhaustive!=ra or visits!=r['computation']['dfs']['visits']:errors.append((i,'DFS'))
            out['independent_dfs_pairs']+=1
        if r['continuous'] is not None:
            rc=bounded_oracle(after,H,C,keep=True);rcu=dijkstra(after,keep=True)
            out['continuous_oracle_pairs']+=1
            if not compare(r['continuous']['bounded'],costs(rc,ini)) or not compare(r['continuous']['unbounded'],costs(rcu,ini)):errors.append((i,'continuous'))
            if len(rc)!=r['continuous']['states'] or jointly(rc,f0)!=r['continuous']['joint']['cost']:errors.append((i,'continuous joint'))
            if r['computation']['dfs'] is not None:
                exhaustive,_=dfs(after,H,C,keep=True)
                out['independent_continuous_dfs_pairs']+=1
                if exhaustive!=rc:errors.append((i,'continuous DFS'))
result={'checks':dict(out),'errors':errors,'raw_gzip_sha256':hashlib.sha256(raw.read_bytes()).hexdigest()}
(HERE/'verification-independante.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
assert not errors
