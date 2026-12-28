"""B1 observation-vs-future options. No physical observations. Python stdlib.
Usage: python experiment.py qualified/rail.py previous/observations-B1-B2.json
"""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from functools import cache
from dataclasses import asdict
from collections import Counter,defaultdict
from random import Random
import json,hashlib,sys
p=Path(sys.argv[1]);raw=p.read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='c8f86423bc06411119a730641a7944f497946e1b'
s=spec_from_file_location('rail',p);R=module_from_spec(s);sys.modules['rail']=R;s.loader.exec_module(R)
old=json.loads(Path(sys.argv[2]).read_text())
PADS=R.PADS
def dt(s):return tuple(asdict(s).values())
def mt(m):return m.kinds,m.finite_cycles,m.cap,m.policy_deny
def md(d):return R.Model(tuple(d['kinds']),d['finite_cycles'],d['cap'],tuple(d['policy_deny']))
def model(k):return R.Model(*k)
@cache
def future(st,m,H,C):
 return tuple(sorted(R.oracle(R.State(*st),model(m),H,C)[1].items()))
def fs(st,m,H,C):return frozenset(n for n,_ in future(st,m,H,C))
def output(st):return PADS[st[0]]
def sensor(st,k):
 if k=='slot':return st[0]
 if k=='lock':return st[4:]
 if k=='rail':return st[1]
 if k=='resources':return st[2:4]
 if k=='local_links':
  j=st[0];return (bool(st[1]&(1<<(j-1))) if j else False,bool(st[1]&(1<<j)) if j<4 else False)
 raise ValueError(k)
PROBES={'left':1,'right':1,'wait':1,'slot':1,'lock':1,'rail':2,'resources':2,'local_links':1}
# Hypothetical diagnostic probes: every probe spends one time step, its listed cost.
# Refused motion generates explicit refusal ACK, unchanged physical state but paid effort.
# Sensor values are assumed perfect and non-invasive except their time/resource charge.
def probe(st,m,a):
 if a not in ('left','right','wait'):return st,('sense',a,sensor(st,a))
 t=R.nominal(R.State(*st),a,model(m))
 if t is None:return st,('refused',output(st))
 u=dt(t);return u,('accepted',output(u))
def diagnostic(worlds,m,H,C,method,D,B,safe):
 # worlds consist of (state now, label of original pre-probe loss, original options)
 # The label never changes after probes. Only feasible guarantee, not likelihood.
 choices=tuple(a for a in PROBES if (method=='all' or (method=='moves')==(a in ('left','right','wait'))))
 stats=Counter()
 @cache
 def rec(w,d,b):
  stats['beliefs']+=1
  if len({x[1] for x in w})==1:
   # Stop only when no extra loss under original diagnostic H/C, accounting elapsed global budget.
   if not safe or all(set(x[2])<=fs(x[0],m,H-(D-d),C-(B-b)) for x in w):return ('stop',)
  if not d:return None
  for a in choices:
   cost=PROBES[a]
   if cost>b:continue
   stats['action_checks']+=1
   groups=defaultdict(set)
   for st,label,opts in w:
    t,o=probe(st,m,a);groups[o].add((t,label,opts))
   sub=[]
   for k,v in sorted(groups.items()):
    tree=rec(tuple(sorted(v)),d-1,b-cost)
    if tree is None:break
    sub.append((k,tree))
   else:return (a,tuple(sub))
  return None
 pol=rec(tuple(sorted(worlds)),D,B)
 return pol,stats
def replay(policy,worlds,m,H,C):
 rows=[]
 for init,label,opts in worlds:
  st=init;t=0;c=0;node=policy
  while node[0]!='stop':
   a,children=node;st,o=probe(st,m,a);t+=1;c+=PROBES[a];node=dict(children)[o]
  remaining=fs(st,m,H-t,C-c)
  rows.append({'initial':init,'final':st,'label':label,'steps':t,'cost':c,'lost_additional':sorted(set(opts)-remaining),'fresh_lost_additional':sorted(set(opts)-fs(st,m,H,C)), 'current_function_restorable_individual':output(init) in remaining})
 return rows
def mk_worlds(base,m,steps=2):
 # hidden episode at most two successful actions; may be zero. Dedup terminal states.
 seen={base};layer={base}
 for _ in range(steps):
  layer={dt(t) for st in layer for a,t,_ in R.transitions(R.State(*st),model(m))}
  seen|=layer
 return seen
def obs(st,k):
 keys={'pad':(), 'pad_slot':('slot',),'pad_local':('local_links',),'pad_geometry':('slot','rail'),'pad_mechanics':('slot','rail','lock'),'pad_resource':('resources',),'all':('slot','rail','lock','resources')}[k]
 return (output(st),*(sensor(st,a) for a in keys))
# Check historical same-present loss calculations; re-use prior corpus only for reproduction.
historical=Counter()
for x in old['B1']:
 base=dt(R.State(**x['previous']));st=dt(R.State(**x['state']));m=mt(md(x['model']));H=x['H'];C=x['C']
 f=dict(future(base,m,H,C));g=dict(future(st,m,H,C))
 assert f==x['previous_options'] and g==x['after']
 historical['prefixes']+=1
 if output(base)==output(st):
  historical['same_output']+=1;historical['same_output_loss']+=bool(f.keys()-g.keys())
# New base states independently seeded and drawn before evaluation; no filtering on outcomes.
cases=[];summary={};rawrows=[]
for split,seed,N in [('exploration',282612211,48),('confirmation',282612212,48)]:
 rng=Random(seed);ct=summary[split]=Counter()
 for j in range(N):
  # distinct confirmation generator: all field choices explicitly varied; include sparse/dense.
  rails=rng.randrange(16) if split=='exploration' else rng.choice([0,1,3,5,7,10,12,14,15])
  base=(rng.randrange(5),rails,rng.randrange(4),rng.randrange(5),0,0)
  m=(('slide','clip','renew','hold','seal'),True,4,tuple(a for a in ('left','right','renew') if rng.randrange(5)==0))
  hidden=mk_worlds(base,m)
  cases.append({'split':split,'id':j,'base':base,'model':m,'hidden':sorted(hidden)})
  for H,C in ((1,1),(2,3),(4,6)):
   baseline=fs(base,m,H,C)
   # only hide transformations preserving observed initial output; no externally visible change.
   stlist=sorted(t for t in hidden if output(t)==output(base))
   ws=[(t,tuple(sorted(baseline-fs(t,m,H,C))),tuple(sorted(fs(t,m,H,C)))) for t in stlist]
   ct['contract_cases']+=1;ct['worlds']+=len(ws);ct['worlds_with_loss']+=sum(bool(x[1]) for x in ws)
   row={'split':split,'id':j,'H':H,'C':C,'baseline':sorted(baseline),'worlds':ws,'passive':{},'diagnostics':[]}
   for k in ('pad','pad_slot','pad_local','pad_geometry','pad_mechanics','pad_resource','all'):
    groups=defaultdict(list)
    for w in ws:groups[obs(w[0],k)].append(w)
    labels=[len({w[1] for w in g}) for g in groups.values()]
    ambiguity=sum(len(g) for g,z in zip(groups.values(),labels) if z>1)
    row['passive'][k]={'classes':len(groups),'ambiguous_classes':sum(z>1 for z in labels),'ambiguous_worlds':ambiguity,'max_labels':max(labels)}
    ct[k+'_classes']+=len(groups);ct[k+'_ambiguous_classes']+=sum(z>1 for z in labels);ct[k+'_ambiguous_worlds']+=ambiguity
   if len({w[1] for w in ws})<=1:
    rawrows.append(row);continue
   ct['ambiguous_contexts']+=1
   # Same diagnostic budget for sensors, motions, both. Spending counts against original H,C.
   for D,B in [(1,1),(1,2),(2,2),(2,3)]:
    if D>H or B>C:continue
    for method in ('moves','sensors','all'):
     for safe in (False,True):
      pol,stats=diagnostic(ws,m,H,C,method,D,B,safe)
      key=f'{D}:{B}:{method}:{safe}'
      ct[key+':queries']+=1;ct[key+':solved']+=bool(pol);ct[key+':beliefs']+=stats['beliefs'];ct[key+':action_checks']+=stats['action_checks']
      rec={'contract':key,'policy':pol,'stats':dict(stats)}
      if pol:
       replays=replay(pol,ws,m,H,C);rec['replay']=replays
       ct[key+':additional_loss_worlds']+=sum(bool(q['lost_additional']) for q in replays)
       ct[key+':fresh_additional_loss_worlds']+=sum(bool(q['fresh_lost_additional']) for q in replays)
       ct[key+':all_current_functions_restorable_individually']+=all(q['current_function_restorable_individual'] for q in replays)
       if safe:assert not any(q['lost_additional'] for q in replays)
      row['diagnostics'].append(rec)
   # known state restoration upper bound: can reinstate baseline option set at some
   # terminal reachable within a *new*, explicitly priced 2-step/3-cost repair contract.
   restor=[]
   for st,label,opts in ws:
    if not label:continue
    reach=R.oracle(R.State(*st),model(m),2,3)[0]
    cand=[(price,dt(t)) for t,price in reach.items() if baseline<=fs(dt(t),m,H,C)]
    restor.append({'state':st,'cost':min(cand)[0] if cand else None,'witness':min(cand)[1] if cand else None})
    ct['loss_worlds_repair_checked']+=1;ct['loss_worlds_repair_possible']+=bool(cand)
   row['restoration']=restor;rawrows.append(row)
res={'historical':historical,'protocol':{'seeds':[282612211,282612212],'sizes':[48,48],'hidden_max_steps':2,'H_C':[[1,1],[2,3],[4,6]],'sensor_costs':PROBES,'loss_label':'set of baseline options absent from pre-probe post-hidden state at same fresh contract','diagnosis_safety':'preserve post-hidden options at original remaining contract after spending actual branch diagnostic time/cost'},'summary':summary,'cases':cases,'rows':rawrows}
Path('raw.json').write_text(json.dumps(res,separators=(',',':'))+'\n'); print(json.dumps({'historical':historical,'summary':summary},indent=2))
