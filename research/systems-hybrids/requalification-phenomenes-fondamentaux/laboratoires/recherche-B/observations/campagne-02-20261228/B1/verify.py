"""Independent tuple-state oracle; does not import the qualified rail engine.
Usage: python verify_b1_b2.py ../B1-B2/observations-B1-B2.json
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from hashlib import sha256
from heapq import heappop, heappush
from pathlib import Path
import json, sys

PAD = "ABACD"
KEYS = ("slot", "rails", "stock", "cycles", "lock", "timer")

def state(d):
    return tuple(d[k] for k in KEYS)

def mechanics(d):
    return frozenset(d["kinds"]), d["finite_cycles"], d["cap"], frozenset(d["policy_deny"])

def actions(s, m):
    p, rails, stock, cycles, lock, timer = s
    kinds, finite, cap, denied = m
    if lock == 2:
        return ()
    if lock == 1:
        if "hold" in kinds and "wait" not in denied:
            return (("wait", 1, (p, rails, stock, cycles, 1 if timer == 2 else 0, timer-1)),)
        return ()
    out=[]
    if "slide" in kinds and (not finite or cycles):
        for action, q in (("left", p-1), ("right", p+1)):
            if action not in denied and 0 <= q <= 4 and (rails // (2**min(p,q))) % 2:
                out.append((action, 1, (q,rails,stock,cycles-int(finite),0,0)))
    if stock:
        if "clip" in kinds:
            for edge in (p-1,p):
                if 0 <= edge < 4 and f"clip{edge}" not in denied:
                    out.append((f"clip{edge}",2,(p,rails ^ 2**edge,stock-1,cycles,0,0)))
        if "renew" in kinds and cycles < cap and "renew" not in denied:
            out.append(("renew",2,(p,rails,stock-1,cap,0,0)))
    if "seal" in kinds and "seal" not in denied:
        out.append(("seal",1,(p,rails,stock,cycles,2,0)))
    if "hold" in kinds and "hold" not in denied:
        out.append(("hold",1,(p,rails,stock,cycles,1,2)))
    return tuple(out)

# Independent reachable-state oracle: breadth over explicit (state,elapsed,cost).
@cache
def future2(s,m,H,C):
 seen={(s,0,0)};q=[(s,0,0)];fo=set()
 for t,h,c in q:
  fo.add(PAD[t[0]])
  if h==H:continue
  for a,cost,u in actions(t,m):
   k=(u,h+1,c+cost)
   if c+cost<=C and k not in seen:seen.add(k);q.append(k)
 return frozenset(fo),frozenset(t for t,h,c in seen)
PRICE={'left':1,'right':1,'wait':1,'slot':1,'lock':1,'rail':2,'resources':2,'local_links':1}
MOVE={'left','right','wait'}
def reading(t,a):
 p,r,s,c,l,m=t
 if a=='slot':return p
 if a=='lock':return (l,m)
 if a=='rail':return r
 if a=='resources':return (s,c)
 if a=='local_links':return (p>0 and (r//2**(p-1))%2!=0,p<4 and (r//2**p)%2!=0)
 raise AssertionError(a)
def step(t,m,a):
 if a not in MOVE:return t,('sense',a,reading(t,a))
 for n,c,u in actions(t,m):
  if n==a:return u,('accepted',PAD[u[0]])
 return t,('refused',PAD[t[0]])
data=json.load(open('raw.json'));stats=Counter()
cases={(x['split'],x['id']):x for x in data['cases']}
for r in data['rows']:
 z=cases[r['split'],r['id']];base=tuple(z['base']);m=z['model'];m=(frozenset(m[0]),m[1],m[2],frozenset(m[3]));H,C=r['H'],r['C']
 actual=tuple(sorted(tuple(t) for t in z['hidden']))
 seen={base};layer=seen
 for i in range(2):
  layer={t for u in layer for _,_,t in actions(u,m)};seen|=layer
 assert tuple(sorted(seen))==actual
 baseline=future2(base,m,H,C)[0];assert baseline==set(r['baseline'])
 ws=[]
 for t,label,opt in r['worlds']:
  t=tuple(t);expected=future2(t,m,H,C)[0]
  assert set(opt)==expected and set(label)==baseline-expected
  ws.append((t,tuple(label),tuple(opt)));stats['worlds']+=1
 assert {w[0] for w in ws}=={t for t in seen if PAD[t[0]]==PAD[base[0]]}
 for d in r['diagnostics']:
  D,B,method,safe=d['contract'].split(':');D,B=int(D),int(B);safe=safe=='True'
  choices=MOVE if method=='moves' else set(PRICE)-MOVE if method=='sensors' else set(PRICE)
  # Enumerate candidate root probes, using explicit index worlds and immutable tuples.
  # For each observation class enumerate all next probes; no memo/cache/no primary imports.
  def feasible(worlds,remain_step,remain_cost):
   if len({w[1] for w in worlds})==1:
    if not safe or all(set(w[2])<=future2(w[0],m,H-D+remain_step,C-B+remain_cost)[0] for w in worlds):return True
   if remain_step==0:return False
   for a in choices:
    if PRICE[a]>remain_cost:continue
    partitions=defaultdict(list)
    for t,l,o in worlds:
     u,obs=step(t,m,a);partitions[obs].append((u,l,o))
    if all(feasible(q,remain_step-1,remain_cost-PRICE[a]) for q in partitions.values()):return True
   return False
  assert feasible(ws,D,B)==bool(d['policy']), (r['split'],r['id'],H,C,d['contract'])
  stats['diagnostic_queries']+=1
  if not d['policy']:continue
  assert len(d['replay'])==len(ws)
  # Replay certificates, partition outcome trace must imply UNIQUE pre-probe label.
  groups=defaultdict(set)
  for (t,label,opt),row in zip(ws,d['replay']):
   node=d['policy'];ticks=cost=0;trace=[]
   while node[0]!='stop':
    a,children=node;assert a in choices;t,obs=step(t,m,a)
    node=next(n for k,n in children if tuple(k)==obs or (len(k)==3 and isinstance(k[2],list) and tuple(k[:2])+(tuple(k[2]),)==obs))
    trace.append(obs);ticks+=1;cost+=PRICE[a]
   assert ticks<=D and cost<=B
   assert list(t)==row['final'] and ticks==row['steps'] and cost==row['cost'] and list(label)==row['label']
   ex=set(opt)-future2(t,m,H-ticks,C-cost)[0]
   assert ex==set(row['lost_additional'])
   if safe:assert not ex
   groups[tuple(trace)].add(label);stats['replays']+=1
  assert all(len(x)==1 for x in groups.values())
 for row in r.get('restoration',[]):
  t=tuple(row['state']);states=future2(t,m,2,3)[1]
  possible=any(baseline<=future2(u,m,H,C)[0] for u in states)
  assert possible==(row['cost'] is not None)
  stats['repair_checks']+=1
 stats['contexts']+=1
print(json.dumps(stats,indent=2))
