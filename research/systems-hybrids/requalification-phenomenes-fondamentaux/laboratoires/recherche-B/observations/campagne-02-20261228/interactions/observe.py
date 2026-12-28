"""Cross-lab B observation 02: restoration, future options, resources and causal observability.
Use qualified historical rail kernel. Python stdlib. No physical data or cost claims.
python observe.py PATH_TO_QUALIFIED_RAIL OUTPUT
"""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from functools import lru_cache
from random import Random
from collections import Counter,defaultdict
from itertools import product
from dataclasses import asdict
import json,sys,hashlib
p=Path(sys.argv[1]);D=Path(sys.argv[2]);D.mkdir(exist_ok=True,parents=True)
raw=p.read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='c8f86423bc06411119a730641a7944f497946e1b'
sp=spec_from_file_location('rail',p);R=module_from_spec(sp);sys.modules['rail']=R;sp.loader.exec_module(R)
MODEL=R.Model(kinds=('slide','clip','renew'),finite_cycles=True,cap=4)
# All contexts kept. Diagnostic mode budget includes action time, cost and fixed message bits.
protocol={'exploration_seed':28261221,'confirmation_seed':28261222,'contexts_each':24,'budgets':[[3,4],[4,6],[5,7],[6,8]],'menus':{'none':[],'position':['position'],'full':['full'],'both':['position','full']},'sensors':{'position':{'cost':1,'ticks':1,'bits':3},'full':{'cost':2,'ticks':1,'bits':16}},'reads_max':1,'passive_observation':'function after action, no tariff in this symbolic contract','prior_options_H_C':[2,3],'future':'demand revealed after handoff, same global H/C/remaining reads and bits, no refreshed budget','model':{'kinds':list(MODEL.kinds),'cap':4,'finite_cycles':True}}
(D/'PROTOCOLE.json').write_text(json.dumps(protocol,indent=2)+'\n')
def act(s,a):return R.nominal(s,a,MODEL)
def f(s):return R.function(s)
def groups(states,kind):
 g=defaultdict(set)
 for s in states:
  key=f(s) if kind=='passive' else s.slot if kind=='position' else tuple(asdict(s).values())
  g[str(key)].add(s)
 return {k:tuple(sorted(v)) for k,v in sorted(g.items())}
def transitions(B,a):
 if a in ('position','full'):return groups(B,a)
 ss=[act(s,a) for s in B]
 if any(s is None for s in ss):return None
 return groups(ss,'passive')
# Action-cost and time paid on every branch. Full readings may not distinguish original history if current state identical.
def run(B,reference,H,C,menu,objective):
 actions=tuple(a for a in R.COST if a in ('left','right','renew') or a.startswith('clip'))+tuple(menu)
 tasks=tuple(sorted(R.oracle(reference,MODEL,2,3)[1]))
 goal_f=f(reference)
 def restored(B,goal):
  if goal=='function':return all(f(s)==goal_f for s in B)
  if goal=='configuration':return all((s.slot,s.rails)==(reference.slot,reference.rails) for s in B)
  if goal=='full_state':return all(s==reference for s in B)
  raise ValueError(goal)
 visits=0;edges=0;cap=200000
 def eval_tree(a,children,cost=0,ticks=0):
  return (cost+max(x[0] for x in children.values()),ticks+max(x[1] for x in children.values()),1+sum(x[2] for x in children.values()),{'action':a,'children':{k:v[3] for k,v in children.items()}})
 @lru_cache(None)
 def solve(B,H,C,Rd,I,demand,goal):
  nonlocal visits,edges
  visits+=1
  if visits>cap:raise TimeoutError
  if demand:
   if all(f(s)==demand for s in B):return (0,0,1,{'action':'STOP'})
  elif restored(B,goal):
   if objective=='immediate':return (0,0,1,{'action':'HANDOFF'})
   # Demand selection AFTER handoff, a universal quantifier. No resource renewal.
   ch={d:solve(B,H,C,Rd,I,d,goal) for d in tasks}
   if all(x is not None for x in ch.values()):return eval_tree('HANDOFF',ch)
  if H<=0:return None
  best=None
  for a in actions:
   isobs=a in ('position','full');cost=protocol['sensors'][a]['cost'] if isobs else R.COST[a];bits=protocol['sensors'][a]['bits'] if isobs else 0
   if C<cost or (isobs and (Rd<1 or bits>I)):continue
   gg=transitions(B,a);edges+=1
   if gg is None or (isobs and len(gg)<2):continue
   children={}
   for k,G in gg.items():
    v=solve(G,H-1,C-cost,Rd-int(isobs),I-bits,demand,goal)
    if v is None:break
    children[k]=v
   if len(children)!=len(gg):continue
   cand=eval_tree(a,children,cost,1)
   if best is None or cand[:3]<best[:3]:best=cand
  return best
 rd=int(bool(menu));ib=16 if 'full' in menu else 3 if menu else 0
 goal='configuration' if objective=='joint_configuration' else 'full_state' if objective=='joint_full' else 'function'
 try:
  sol=solve(B,H,C,rd,ib,None,goal)
 except TimeoutError:return {'status':'UNKNOWN','visits':visits,'edges':edges,'tasks':tasks}
 if not sol:return {'status':'NO','visits':visits,'edges':edges,'tasks':tasks}
 trace_count=0;outcomes=[]
 def verify(B,H,C,Rd,I,d,node,path):
  nonlocal trace_count
  trace_count+=1;a=node['action']
  if a=='STOP':assert d and all(f(s)==d for s in B);return
  if a=='HANDOFF':
   assert d is None and restored(B,goal)
   if objective=='immediate':outcomes.append((B,H,C,Rd,I,path));return
   assert set(node['children'])==set(tasks)
   for q in tasks:verify(B,H,C,Rd,I,q,node['children'][q],path+['request:'+q])
   return
  isobs=a in protocol['sensors'];cost=protocol['sensors'][a]['cost'] if isobs else R.COST[a];bits=protocol['sensors'][a]['bits'] if isobs else 0
  assert H>=1 and C>=cost and Rd>=int(isobs) and I>=bits
  G=transitions(B,a);assert G is not None and set(G)==set(node['children'])
  for k,v in G.items():verify(v,H-1,C-cost,Rd-int(isobs),I-bits,d,node['children'][k],path+[a+':'+k])
 verify(B,H,C,rd,ib,None,sol[3],[])
 # Immediate cost-minimizing repair is tested against independently optimized continuation under residual resources, no more credit.
 post=None;preparation_visits=None
 if objective=='immediate':
  post=True;pv=visits
  try:
   for G,h,c,r,i,path in outcomes:
    for d in tasks:
     if solve(G,h,c,r,i,d,goal) is None:post=False
  except TimeoutError:post=None
  preparation_visits=visits-pv
 return {'status':'YES','worst_cost':sol[0],'worst_ticks':sol[1],'tree_records':sol[2],'policy':sol[3],'tasks':tasks,'visits':visits,'edges':edges,'replayed_nodes':trace_count,'immediate_then_future':post,'post_visits':preparation_visits}

def contexts(seed,n,split):
 rng=Random(seed);out=[]
 for j in range(n):
  ref=R.State(slot=rng.randrange(5),rails=15,stock=2,cycles=4)
  # The externally observed pad is shared; latent configuration, stock and cycles differ. Independent random seed, no outcome filter.
  pad=rng.choice(list(dict.fromkeys(R.PADS)));slots=[i for i in range(5) if R.PADS[i]==pad]
  BS=[]
  for k in range(2):
   BS.append(R.State(slot=rng.choice(slots),rails=rng.randrange(1,16),stock=rng.randrange(1,3),cycles=rng.randrange(1,5)))
  out.append({'split':split,'j':j,'reference':ref,'B':tuple(sorted(set(BS)))})
 return out
rows=[];stats={s:Counter() for s in ['exploration','confirmation']};witness={}
for ctx in contexts(protocol['exploration_seed'],24,'exploration')+contexts(protocol['confirmation_seed'],24,'confirmation'):
 ref=ctx['reference'];B=ctx['B'];split=ctx['split'];rstat=stats[split]
 for H,C in protocol['budgets']:
  for mn,menu in protocol['menus'].items():
   O={q:run(B,ref,H,C,menu,q) for q in ['immediate','joint_function','joint_configuration','joint_full']}
   for a,z in [('joint_full','joint_configuration'),('joint_configuration','joint_function'),('joint_function','immediate')]:
    assert not (O[a]['status']=='YES' and O[z]['status']=='NO'),(ctx,H,C,mn,a,z)
   if O['immediate'].get('immediate_then_future') is True:assert O['joint_function']['status']!='NO'
   rstat['contracts']+=1
   for q,x in O.items():
    rstat[q+'_'+x['status']]+=1;rstat['solver_visits']+=x['visits'];rstat['solver_edges']+=x['edges'];rstat['replay_nodes']+=x.get('replayed_nodes',0)
   if O['immediate']['status']=='YES' and O['joint_function']['status']=='NO':rstat['service_without_future_guarantee']+=1;witness.setdefault(split+'-service_without_future',len(rows))
   if O['joint_function']['status']=='YES' and O['joint_configuration']['status']=='NO':rstat['functional_more_options_than_config']+=1;witness.setdefault(split+'-function_not_config',len(rows))
   if O['immediate'].get('immediate_then_future') is False and O['joint_function']['status']=='YES':rstat['greedy_recovery_loses_future']+=1;witness.setdefault(split+'-greedy',len(rows))
   rows.append({'i':len(rows),'split':split,'j':ctx['j'],'reference':asdict(ref),'belief':[asdict(s) for s in B],'H':H,'C':C,'menu':mn,'outcomes':O})
# Matched diagnostic contrasts (same H,C, immediate and future goal).
idx={(x['split'],x['j'],x['H'],x['C'],x['menu']):x for x in rows}
for key,x in idx.items():
 if key[-1]!='none':continue
 for menu in ['position','full','both']:
  y=idx[key[:-1]+(menu,)]
  for target in ['immediate','joint_function','joint_configuration']:
   a,z=x['outcomes'][target]['status'],y['outcomes'][target]['status'];assert not(a=='YES' and z=='NO'),(key,menu,target)
   stats[x['split']][f'{menu}|{target}|{a}->{z}']+=1
   if a=='NO' and z=='YES':witness.setdefault(x['split']+'-'+menu+'-'+target,y['i'])
(D/'observations-interactions.json').write_text(json.dumps({'protocol':protocol,'summary':{s:dict(c) for s,c in stats.items()},'witness_ids':witness,'rows':rows},separators=(',',':'))+'\n')
print(json.dumps({'summary':{s:dict(c) for s,c in stats.items()},'witnesses':witness,'rows':len(rows)},indent=2))
