"""Independent tuple-state reachability and causal verification of B-interactions. Does not import rail.py or observe.py.
python verify.py OUTPUT_DIRECTORY
"""
from pathlib import Path
from functools import lru_cache
from collections import defaultdict,Counter
import json,sys
D=Path(sys.argv[1]);x=json.loads((D/'observations-interactions.json').read_text());PAD='ABACD';ACTIONS=('left','right','renew','clip0','clip1','clip2','clip3')
def tup(x):return tuple(x[k] for k in ('slot','rails','stock','cycles','lock','timer'))
def f(s):return PAD[s[0]]
def step(s,a):
 p,m,k,c,l,t=s
 if l:return None
 if a in ('left','right'):
  d=p+(1 if a=='right' else -1)
  if 0<=d<5 and c>0 and (m>>min(p,d))&1:return d,m,k,c-1,l,t
 elif a=='renew':
  if k and c<4:return p,m,k-1,4,l,t
 else:
  i=int(a[-1]);
  if k and p in (i,i+1):return p,m^(1<<i),k-1,c,l,t
 return None
def price(a):return 1 if a in ('left','right','position') else 2
def partitions(B,a):
 d=defaultdict(set)
 for s in B:
  if a=='position':v=s;k=s[0]
  elif a=='full':v=s;k=s
  else:
   v=step(s,a)
   if v is None:return None
   k=f(v)
  d[str(k)].add(v)
 return tuple(tuple(sorted(v)) for k,v in sorted(d.items()))
# Independently compute prior options via state+cost expansion, not rail.oracle.
def prior(ref):
 s={(ref,0)};u=set(s)
 for h in range(2):
  s={(v,c+price(a)) for st,c in s for a in ACTIONS if c+price(a)<=3 and (v:=step(st,a)) is not None};u|=s
 return tuple(sorted({f(st) for st,c in u}))
def oracle(ref,B,H,C,sensors,goal,future,force=None):
 tasks=prior(ref);visited=0
 def satisfied(B):
  if goal=='function':return all(f(s)==f(ref) for s in B)
  if goal=='config':return all(s[:2]==ref[:2] for s in B)
  return all(s==ref for s in B)
 @lru_cache(None)
 def search(B,h,c,reads,d):
  nonlocal visited
  visited+=1
  if d and all(f(s)==d for s in B):return True
  if not d and satisfied(B):
   if not future:return True
   if all(search(B,h,c,reads,v) for v in tasks):return True
  if h==0:return False
  for a in ACTIONS+tuple(sensors):
   if c<price(a) or a in sensors and not reads:continue
   P=partitions(B,a)
   if P and all(search(g,h-1,c-price(a),reads-int(a in sensors),d) for g in P):return True
  return False
 if force:
  P=partitions(B,force);result=H>=1 and C>=price(force) and all(search(g,H-1,C-price(force),0,'') for g in P)
 else:result=search(B,H,C,int(bool(sensors)),'')
 return result,visited
checks=0;visits=0;counts=Counter();witness={};details=[]
menus=x['protocol']['menus'];labels={'immediate':('function',False),'joint_function':('function',True),'joint_configuration':('config',True),'joint_full':('full',True)}
for r in x['rows']:
 ref=tup(r['reference']);B=tuple(tup(s) for s in r['belief']);H=r['H'];C=r['C'];menu=menus[r['menu']]
 for q,(g,fu) in labels.items():
  val,n=oracle(ref,B,H,C,menu,g,fu);visits+=n;checks+=1;assert r['outcomes'][q]['status']==('YES' if val else 'NO')
 # Mandate obligatory full test at t=0: model with fixed setup cost, vs no inspection or optional.
 if r['menu']=='none':
  forced,n=oracle(ref,B,H,C,['full'],'function',True,force='full');visits+=n;checks+=1
  orig=r['outcomes']['joint_function']['status']=='YES'
  counts['forced_diagnosis_contracts']+=1;counts['forced_diagnosis_enables']+=forced and not orig;counts['forced_diagnosis_destroys']+=orig and not forced
  if orig and not forced:witness.setdefault('forced_diagnosis_loses',r['i'])
  if forced and not orig:witness.setdefault('forced_diagnosis_enables',r['i'])
# Separate diagnostic family: restoration of configuration feasible before horizon expiry but service restoration can preserve follow-on options.
# Ref A at slot0 via rail0 (mask1), after perturbation B at slot1 with extra rail1 (mask3).
# Fully observed; no extra hidden state; this is a counterfactual design control, not a frequency estimate.
ref=(0,1,2,4,0,0);B=((1,3,2,4,0,0),)
for H,C in [(1,1),(2,3),(3,4),(4,6)]:
 result={}
 for g in ['function','config','full']:
  for future in [False,True]:
   q,n=oracle(ref,B,H,C,[],g,future);checks+=1;visits+=n;result[g+('_future' if future else '_now')]=q
 details.append({'H':H,'C':C,'prior_options':prior(ref),'reference':ref,'belief':B,'results':result})
# Exact positive full restoration and negative: temporary move with no cycle accounting impossible here (finite cycles), identity control true.
for h,c in [(0,0),(2,3)]:
 q,n=oracle(ref,(ref,),h,c,[],'full',False);assert q;checks+=1;visits+=n
# Same-price repair endpoints, future option loss due tie-breaking. Reference A at 2, disturbed B at 1, rails intact.
ref2=(2,15,2,4,0,0);S=(1,15,2,4,0,0);left=step(S,'left');right=step(S,'right');assert f(left)==f(right)==f(ref2)=='A'
repair_options={}
for a,t in [('left',left),('right',right)]:
 options=[]
 # enumerate demand-specific reachable states under residual H2,C2.
 states={(t,0)};allstates=set(states)
 for _ in range(2):
  states={(v,c+price(z)) for q,c in states for z in ACTIONS if c+price(z)<=2 and (v:=step(q,z)) is not None};allstates|=states
 options=sorted({f(q) for q,c in allstates})
 repair_options[a]={'state':t,'cost':1,'ticks':1,'future_options':options,'preserves_all':set(prior(ref2))<=set(options)}
assert repair_options['right']['preserves_all'] and not repair_options['left']['preserves_all'];checks+=1
out={'checks':checks,'visits':visits,'forced_diagnosis':dict(counts),'forced_witness':witness,'diagnostic_nonrandom':details,'same_price_repairs':{'reference':ref2,'disturbed':S,'H':3,'C':3,'prior_options':prior(ref2),'results':repair_options},'source_sha256':__import__('hashlib').sha256((D/'observations-interactions.json').read_bytes()).hexdigest()};(D/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
