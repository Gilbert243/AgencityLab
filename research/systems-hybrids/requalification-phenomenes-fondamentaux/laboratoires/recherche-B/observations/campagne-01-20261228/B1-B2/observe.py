"""Campaign B1/B2. Reuse qualified rail.py, no modification; deterministic synthetic population.
python observe.py PATH_TO_QUALIFIED_RAIL.py OUTPUT_DIRECTORY
"""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from itertools import product
from fractions import Fraction as F
from collections import Counter
from random import Random
import sys,json,hashlib
p=Path(sys.argv[1]);D=Path(sys.argv[2]);D.mkdir(exist_ok=True,parents=True)
raw=p.read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='c8f86423bc06411119a730641a7944f497946e1b'
spec=spec_from_file_location('rail',p);R=module_from_spec(spec);sys.modules['rail']=R;spec.loader.exec_module(R)
from dataclasses import replace,asdict
# Initial population independent of result. Distinct seeds and support distributions, explicit size.
config={'seed_exploration':28261201,'seed_confirmation':28261202,'sizes':[100,60],'horizons':[1,2,4],'budgets':[1,3,6],'prefix_length':3,'cap_cycles':4,'jam_probs':['0','1/5','1/2','1'],'B2_strata':'first 25 exploration and first 15 confirmation, not filtered by outcomes'}
(D/'PROTOCOLE.json').write_text(json.dumps(config,indent=2)+'\n')
rows=[];controls=[];b2=[];summary={s:Counter() for s in ['exploration','confirmation']}
for split,N,seed in [('exploration',100,config['seed_exploration']),('confirmation',60,config['seed_confirmation'])]:
 rng=Random(seed);ct=summary[split]
 for j in range(N):
  # Different masks, stocks, cycles and external policy. Initial lock is free; transitions generate holds/seals.
  s=R.State(rng.randrange(5),rng.randrange(16),rng.randrange(4),rng.randrange(5),0,0)
  kinds=['slide','clip','renew','hold','seal'];deny=tuple(a for a in ['left','right','renew'] if rng.randrange(5)==0)
  m=R.Model(kinds=tuple(kinds),finite_cycles=True,cap=4,policy_deny=deny)
  prefix=[];t=s;spent=0
  for z in range(config['prefix_length']):
   choices=R.transitions(t,m)
   if not choices:break
   a,u,w=choices[rng.randrange(len(choices))];assert w==1;spent+=R.COST[a];prefix.append((a,u,spent));t=u
  # Compare every prefix against before, and previous state for simultaneous-function interpretation.
  for H,C in product(config['horizons'],config['budgets']):
   bs,bf,_=R.oracle(s,m,H,C);prior=s
   for k,(a,t,pc) in enumerate(prefix,1):
    ts,tf,_=R.oracle(t,m,H,C);ps,pf,_=R.oracle(prior,m,H,C);lost=sorted(set(bf)-set(tf));opened=sorted(set(tf)-set(bf));step_lost=sorted(set(pf)-set(tf));step_open=sorted(set(tf)-set(pf))
    global_f=None
    if k<=H and pc<=C:
     gs,gf,_=R.oracle(t,m,H-k,C-pc);assert set(gf)<=set(bf);assert all(pc+gf[i]>=bf[i] for i in gf);global_f=gf;ct['global_prefix_controls']+=1
    same=R.function(prior)==R.function(t);ct['prefix_contracts']+=1;ct['loss']+=bool(lost);ct['opening_fresh']+=bool(opened);ct['same_present_loses_options']+=same and bool(step_lost);ct['same_present_opens_options']+=same and bool(step_open);ct['same_present_same_set_cost_change']+=same and set(pf)==set(tf) and pf!=tf
    if j%25==0:
     assert (ts,tf)==R.enumerate_paths(t,m,H,C)[:2];ct['independent_path_checks']+=1
    rows.append({'split':split,'j':j,'model':{**asdict(m),'jam':str(m.jam)},'initial':asdict(s),'step':k,'a':a,'state':asdict(t),'previous':asdict(prior),'prefix_cost':pc,'H':H,'C':C,'before':bf,'previous_options':pf,'after':tf,'global':global_f,'lost':lost,'opened':opened,'current':[R.function(prior),R.function(t)]});prior=t
   # A single access to every function need not support arbitrary future requests in succession.
   if set(bf)==set(R.PADS):
    g=[R.causal(s,m,tuple(sorted(bf)),r,H,C) for r in [1,2,3]];assert g[0];assert all(not g[i+1] or g[i] for i in range(2));ct['all_functions_single']+=1;ct['all_functions_not_guaranteed_3_rounds']+=not g[-1];controls.append({'split':split,'j':j,'model':{**asdict(m),'jam':'0'},'s':asdict(s),'H':H,'C':C,'causal':g})
  # B2 matched resource intervention: replace only stock, cycles and policy; jam model separately.
  if j >= (25 if split=='exploration' else 15):continue
  for H,C in [(2,3),(4,6),(6,8)]:
   base=[]
   for label,t,mm in [('actual',s,m),('extra_stock',replace(s,stock=s.stock+1),m),('extra_cycle',replace(s,cycles=min(m.cap,s.cycles+1)),m),('policy_release',s,replace(m,policy_deny=())),('extra_both',replace(s,stock=s.stock+1,cycles=min(m.cap,s.cycles+1)),m)]:
    _,fun,_=R.oracle(t,mm,H,C);base.append((label,fun));
   ff=dict(base);assert set(ff['actual'])<=set(ff['extra_stock']);assert set(ff['actual'])<=set(ff['extra_cycle']);assert set(ff['actual'])<=set(ff['policy_release']);assert set(ff['extra_stock'])|set(ff['extra_cycle'])<=set(ff['extra_both']);
   ct['resource_matched_contracts']+=1;ct['stock_opens']+=bool(set(ff['extra_stock'])-set(ff['actual']));ct['cycles_open']+=bool(set(ff['extra_cycle'])-set(ff['actual']));ct['policy_opens']+=bool(set(ff['policy_release'])-set(ff['actual']));ct['synergy_stock_cycles']+=bool(set(ff['extra_both'])-(set(ff['extra_stock'])|set(ff['extra_cycle'])))
   prob={}
   for q in map(F,config['jam_probs']):
    mm=replace(m,jam=q);prob[str(q)]={task:str(R.max_probability(s,mm,task,H,C)) for task in sorted(set(R.PADS))}
   for task in sorted(set(R.PADS)):
    vals=[F(prob[q][task]) for q in config['jam_probs']];assert vals==sorted(vals,reverse=True);ct['probability_monotone_controls']+=1;ct['existential_but_not_certain_q1_5']+=0<vals[1]<1
   b2.append({'split':split,'j':j,'state':asdict(s),'model':{**asdict(m),'jam':'0'},'H':H,'C':C,'matched':ff,'probabilities':prob})
res={'config':config,'summary':{s:dict(x) for s,x in summary.items()},'B1':rows,'causal_controls':controls,'B2':b2};(D/'observations-B1-B2.json').write_text(json.dumps(res,separators=(',',':'))+'\n');print(json.dumps(res['summary'],indent=2))
