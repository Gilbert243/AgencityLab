"""Freeze a new holdout independently, before observing its answers."""
from pathlib import Path
from itertools import product
import json,random
rng=random.Random(2026123094)
def W(*states):return [dict(perm=p,health=h,id=f'{p}/{h}') for p,h in states]
support=[[(0,3),(1,3)],[(0,1),(1,1)],[(0,2),(1,2)],[(0,3),(1,1)],[(0,1),(1,3)],[(0,3),(1,2)],[(0,0),(1,3)],[(0,1),(1,2)],[(0,3)],[(1,3)],[(0,3),(1,3),(0,1)],[(p,h) for p in (0,1) for h in (0,1,2,3)]]
# Eight contracts per support: predetermined demand, resource, observation, timing combinations.
controls=[
([1],True,1,1,1,False,False,'none',4),
([1,2],False,1,1,1,False,True,'none',4),
([1,2],False,1,2,2,True,False,'none',4),
([1,2],False,2,2,2,False,False,'none',4),
([1],True,1,1,1,False,True,'health',2),
([2],False,1,2,2,False,True,'continuity',2),
([3],False,2,2,2,True,True,'none',4),
([1,2,3],False,2,3,2,True,True,'global',2),
]
rows=[]
def add(ws,d,known,k,H,C,rev,wait,kind,width,co):
 rows.append(dict(id=f'h{len(rows)}',cohort=co,worlds=W(*ws),demands=d,known=known,keys=k,H=H,C=C,reversible=rev,wait=wait,kind=kind,width=width))
for ws,ctl in product(support,controls):add(ws,*ctl,'structural_holdout')
for _ in range(64):
 mask=rng.randrange(1,256);ds=rng.randrange(1,8)
 ws=[(i%2,i//2) for i in range(8) if mask&(1<<i)]
 d=[i for i in (1,2,3) if ds&(1<<(i-1))]
 kind,width=rng.choice([('none',4),('continuity',2),('continuity',4),('health',2),('global',2)])
 add(ws,d,bool(rng.randrange(2)),rng.randrange(1,3),rng.randrange(1,4),rng.randrange(1,4),bool(rng.randrange(2)),bool(rng.randrange(2)),kind,width,'random_holdout')
Q=dict(holdout=rows,seed=2026123094,source='B4 campaign01 raw.jsonl.gz (all 590 weak-pointwise/no-causal diagnostic cases, dedup by semantic base contract excluding unused O budget)',m=[0,1,2,3],dt=[0,1],timing=['pre','post','adaptive'],feedback_price=[0,1],extra_measure={'none':[0,0,0],'perm':[1,1,1],'health':[2,1,2],'global':[3,1,3]},work_limit=100000,independent='first 12 structured holdout, first 8 random holdout, first 8 deduplicated archival cases; all timing/pre/post/adaptive, m0/1/3, dt0/1, feedback prices 0/1; cap 100000 trace-combinations; measure UNKNOWN separately; targeted witnesses afterwards marked separately',limits='base observation fixed and charged in total cost/time (non-none one pre tick); extra observation at most one optional reading before or after commitment, feedback optional price 0 or1 with no extra latency; costs synthetic, no physical measurement. Demand revealed after initial before post sensor unless known. Historical after output observation treated as perfect. Native keys and actuator effort caps retained, extra budget separate.',planned='minimal extra observation budget and added horizon frontier; after-commitment and after-first-result residual option masks; no forced positive outcomes; explicit per-cell oracle lower bound on sufficient extra recourse categories.')
Path('PROTOCOLE.json').write_text(json.dumps(Q,indent=2)+'\n')
