"""Independent narrow checks; no import of original engine or verification scripts."""
from pathlib import Path
from itertools import product
from collections import Counter
from functools import lru_cache
import gzip,json,hashlib
D=Path(__file__).resolve().parent.parent
P='ABACD'
def rail_moves(s,cap,deny=()):
 p,m,k,e=s
 for sign,name in [(-1,'left'),(1,'right')]:
  q=p+sign
  if name not in deny and 0<=q<5 and e and m&(1<<min(p,q)):yield (q,m,k,e-1),1
 for j in range(4):
  if k and p in (j,j+1) and f'clip{j}' not in deny:yield (p,m^(1<<j),k-1,e),2
 if k and e<cap and 'renew' not in deny:yield (p,m,k-1,cap),2
def expand(s,H,C,neighbors):
 front={(s,0)}; allstates={(s,0,0)}
 for t in range(1,H+1):
  front={(v,c+w) for x,c in front for v,w in neighbors(x) if c+w<=C}
  allstates.update((v,t,c) for v,c in front)
 return allstates
def read_lines(path):
 with gzip.open(path,'rt') as f: return [json.loads(s) for s in f]
# One context per denial combination and three distinct caps as well as endpoints/duplicate A.
pr=json.loads((D/'B2/PROTOCOLE.json').read_text());cxt=pr['contexts']; sel=set()
for i,r in enumerate(cxt):
 if i in (0,10,32,64,79) or r['split']=='confirmation' and tuple(r['deny']) not in {tuple(cxt[j]['deny']) for j in sel if j>=80}:sel.add(i)
for cap in (1,2,3,5):
 sel.add(next(i for i,x in enumerate(cxt) if i>=80 and x['cap']==cap))
count=0; covered=set()
for r in read_lines(D/'B2/raw.jsonl.gz'):
 if r['context'] not in sel or r['H'] not in (2,3,8) or r['stock'] not in (0,1,4):continue
 j=cxt[r['context']];s=(j['p'],j['rails'],r['stock'],r['cycles'])
 best={}
 for v,h,c in expand(s,r['H'],r['C'],lambda s:rail_moves(s,j['cap'],j['deny'])):
  f=P[v[0]];best[f]=min(best.get(f,100),c)
 assert best=={f:x[0] for f,x in r['options'].items()},(r,j,best)
 covered.add((j['cap'],tuple(j['deny'])));count+=1
# B3 alternate independent route expansion at the two exact handoff contracts.
ends=((0,1),(1,3),(0,2),(2,3),(1,2))
keys=('p','e','free','stock','lock','allowed','repl')
def state(x):return tuple(x[k] for k in keys)
def graph_move(s):
 p,e,f,k,l,a,r=s
 for j,(u,v) in enumerate(ends):
  b=1<<j
  if e&b and not l&b:yield (p,e^b,f+1,k,l,a,r),1
  if not e&b and f and a&b and p&(1<<u) and p&(1<<v):yield (p,e|b,f-1,k,l,a,r),1
 for j in (1,2):
  b=1<<j
  if not p&b and k&b:yield (p|b,e,f,k^b,l,a,r|b),2
def graph_fun(s):
 p,e,*_=s
 reach={0};old=set()
 while reach!=old:
  old=set(reach)
  for j,(u,v) in enumerate(ends):
   if e&(1<<j) and ({u,v}&reach):reach.update((u,v))
 return {g for g,n in enumerate((3,1,2)) if n in reach and p&(1<<n)}
def want3(s,d):return all(j in graph_fun(s) for j in d)
def mincost(s,H,C,d):
 return min((c for v,h,c in expand(s,H,C,graph_move) if want3(v,d)),default=None)
b3=[]
for r in read_lines(D/'B3/raw.jsonl.gz'):
 if r['id'] not in ('development:352','holdout:125'):continue
 demand=(0,1) if r['id']=='development:352' else (1,)
 init=state(r['initial']);after=state(r['after']);states=expand(after,r['H'],r['C'],graph_move)
 roles=[(s,h,c) for s,h,c in states if s[:2]==init[:2] and 0 in graph_fun(s)]
 # The witness does not assume only the minimum-cost exact repair.
 all_options={}
 for mode in ('total','renew'):
  costs=[]
  for s,h,c in roles:
   H,C=(r['Htot']-h,r['Ctot']-c) if mode=='total' else (r['Hrenew'],r['Crenew'])
   z=mincost(s,H,C,demand)
   if z is not None:costs.append((c+z,h))
  all_options[mode]=min(costs,default=None)
 table=[]
 for cand in r['candidates']:
  s=state(cand['s']);h= cand['h'];c=cand['c']
  assert (s,h,c) in states
  fut=mincost(s,r['Htot']-h,r['Ctot']-c,demand)
  renew=mincost(s,r['Hrenew'],r['Crenew'],demand)
  table.append({'state':s,'handoff_h':h,'handoff_c':c,'total':None if fut is None else c+fut,'renew':renew,'total_if_renew':None if renew is None else c+renew})
 b3.append({'id':r['id'],'exact_roles_all_paths':all_options,'candidate_profiles':table})
assert b3[0]['exact_roles_all_paths']['total'] is None and b3[0]['candidate_profiles'][1]['total']==3
assert b3[1]['exact_roles_all_paths']['total'][0]==7 and b3[1]['exact_roles_all_paths']['renew'] is None and b3[1]['candidate_profiles'][1]['total']==7 and b3[1]['candidate_profiles'][1]['renew']==1
# Interaction controls: branch on passive function observation after each action;
# demand universally quantified only after restoring target service.
rawpath=D/'interactions/observations-interactions.json'
raw=rawpath.read_bytes()
vr=json.loads((D/'interactions/verification.json').read_text())
assert hashlib.sha256(raw).hexdigest()==vr['source_sha256']
ir=json.loads(raw)
def fromrow(v):return (v['slot'],v['rails'],v['stock'],v['cycles'])
actions=('left','right','clip0','clip1','clip2','clip3','renew')
def labeled(s,a):
 p,m,k,e=s
 if a in ('left','right'):
  q=p+(1 if a=='right' else -1)
  return ((q,m,k,e-1),1) if 0<=q<5 and e and m&(1<<min(q,p)) else None
 if a=='renew':return ((p,m,k-1,4),2) if k and e<4 else None
 j=int(a[-1]);return ((p,m^(1<<j),k-1,e),2) if k and p in (j,j+1) else None
def causal(B,h,c,goal,tasks):
 @lru_cache(None)
 def rec(B,h,c,target,handoff):
  if all(P[s[0]]==target for s in B):
   if not handoff:return True
   if all(rec(B,h,c,d,False) for d in tasks):return True
  if h<=0:return False
  for a in actions:
   vals=[labeled(s,a) for s in B]
   if any(v is None for v in vals):continue
   price=vals[0][1]
   if price>c:continue
   parts={}
   for v,_ in vals:parts.setdefault(P[v[0]],set()).add(v)
   if all(rec(tuple(sorted(g)),h-1,c-price,target,handoff) for g in parts.values()):return True
  return False
 return rec(tuple(sorted(set(B))),h,c,goal,True)
iq=[]
for idx in (4,100):
 r=ir['rows'][idx];B=tuple(map(fromrow,r['belief']));ref=fromrow(r['reference']);goal=P[ref[0]]
 tasks=sorted({P[s[0]] for s,h,c in expand(ref,2,3,lambda s:rail_moves(s,4))})
 h,c=r['H'],r['C'];none=causal(B,h,c,goal,tasks);forced=all(causal((s,),h-1,c-2,goal,tasks) for s in B)
 iq.append({'i':idx,'tasks':tasks,'without':none,'forced_full_at_start':forced})
assert [(r['without'],r['forced_full_at_start']) for r in iq]==[(False,True),(True,False)]
out={'B2_rows':count,'B2_contexts':sorted(sel),'B2_cap_denial_combinations':sorted(covered),'B3':b3,'interactions':iq,'source_digest_verified':True}
(D/'audit/decisive_results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
