"""Exact finite robust planner for the preregistered A interaction contract.
No imported historical solver. Belief DP minimizes explicit policy-tree records.
"""
import collections,functools,itertools,json,math
from fractions import Fraction as F
from pathlib import Path
Q=json.load(open('PROTOCOLE.json'))
STOP={'a':'STOP','children':{}}
def ceil_log(n): return (n-1).bit_length()
def make(ctx,org,sense):
 K=ctx['K'];delta=F(ctx['delta']);tolA=F(ctx['tolA']);B=F(ctx['B']);tolB=F(ctx['tolB']);s0=tuple(ctx['start'])
 ws=[(o['perm'],o['f']) for o in ctx['worlds']]
 # At box corners x-δ,y+δ (and the converse), A extremes are exact.
 # Similarly B; nominal denominator is constant at those opposite corners.
 def bounds(x,y,f,k):
  v=x if k==0 else y;den=x+y+f
  return (F(v)-delta)/den,(F(v)+delta)/den
 def good(x,y,w,k):
  p,f=ws[w];nomA=F(s0[0],sum(s0)+f);a,c=bounds(x,y,f,k)
  t,z=(nomA,tolA) if k==0 else (B,tolB)
  return t-z<=a and c<=t+z
 safe={(w,x,y):good(x,y,w,0) for w in range(len(ws)) for x in range(1,K+1) for y in range(1,K+1)}
 goal={state:s and good(state[1],state[2],state[0],1) for state,s in safe.items()}
 # Actions: name, nominal axis set, time, cost, writes, reads, bits, observation mode.
 # Coupled move permits same-time ramp of the two coordinates. The two writes
 # and two effort units are still committed. No serial intermediate state.
 bitsxy=ceil_log(K*K)
 acts=[]
 for name,axis in [('U',(0,)),('V',(1,))]+([('UV',(0,1))] if org['couple'] else []):
  n=len(axis)
  acts.append((name,axis,1,n,n,0,0,'blind'))
  if sense['feedback'] is not None:
   acts.append((name+'+feedback',axis,1,n+sense['feedback'],n,1,bitsxy,'state'))
 if sense['diagnose']: acts.append(('diagnose',(),1,1,0,1,2,'plant'))
 if sense['snapshot']: acts.append(('snapshot',(),1,1,0,1,bitsxy,'state'))
 byname={a[0]:a for a in acts}
 def move(state,a):
  w,x,y=state;p,f=ws[w];v=[x,y]
  for axis in a[1]:v[(axis+p)%2]+=1
  target=(w,*v)
  if not safe.get(target,False):return None
  ob='-' if a[7]=='blind' else f'{p}/{f}' if a[7]=='plant' else f'{v[0]}/{v[1]}'
  return target,ob
 return dict(start=tuple((w,*s0) for w in range(len(ws))),safe=safe,goal=goal,acts=acts,byname=byname,move=move,K=K,bitsxy=bitsxy,ws=ws)
def solve(model,resource,org,initial=None,unlimited=False):
 initial=model['start'] if initial is None else initial
 H,C,W,R,I,L,P,S=(resource[k] for k in ('H','C','W','R','I','L','P','S'))
 rem=(H-org['setup_time'],C-org['setup_cost'],W,R,I)
 checks=states=0
 if min(rem)<0:return dict(status='NO',reason='setup',checks=0,states=0,min_tree=None,policy=None)
 if not all(model['safe'][w] for w in initial):return dict(status='NO',reason='initial_robustness',checks=0,states=0,min_tree=None,policy=None)
 class Budget(Exception):pass
 @functools.lru_cache(None)
 def dp(belief,budgets):
  nonlocal states,checks
  if states>=S and not unlimited:raise Budget()
  states+=1
  if all(model['goal'][w] for w in belief):return 1,STOP
  if budgets[0]==0:return None,None
  best=None; tree=None
  for a in model['acts']:
   new=tuple(i-j for i,j in zip(budgets,a[2:7]))
   if min(new)<0:continue
   if checks>=P and not unlimited:raise Budget()
   checks+=1
   result=[model['move'](w,a) for w in belief]
   if any(v is None for v in result):continue
   groups=collections.defaultdict(list)
   for w,ob in result:groups[ob].append(w)
   n=1;child={}
   for ob,vals in sorted(groups.items()):
    count,t=dp(tuple(vals),new)
    if count is None:break
    n+=count;child[ob]=t
    if best is not None and n>=best:break
   else:
    if best is None or n<best:best=n;tree={'a':a[0],'children':child}
  return best,tree
 try: count,tree=dp(initial,rem)
 except Budget:return dict(status='UNKNOWN',reason='compile_cap',checks=checks,states=states,min_tree=None,policy=None)
 if count is None:return dict(status='NO',reason='no_safe_causal_policy',checks=checks,states=states,min_tree=None,policy=None)
 if count>L:return dict(status='NO',reason='controller_records',checks=checks,states=states,min_tree=count,policy=None)
 return dict(status='YES',reason='success',checks=checks,states=states,min_tree=count,policy=tree)
def replay(model,resource,org,answer):
 if answer['status']!='YES':return None
 p=answer['policy'];m=[0]*5;leaves=0
 def ncount(t):return 1+sum(ncount(x) for x in t['children'].values())
 assert ncount(p)==answer['min_tree']<=resource['L']
 for w in model['start']:
  use=[org['setup_time'],org['setup_cost'],0,0,0]
  t=p
  while t['a']!='STOP':
   a=model['byname'][t['a']]
   for i,v in enumerate(a[2:7]):use[i]+=v
   assert all(v<=resource[k] for v,k in zip(use,('H','C','W','R','I')))
   result=model['move'](w,a);assert result
   w,ob=result;t=t['children'][ob]
  assert model['goal'][w];m=[max(a,b) for a,b in zip(m,use)];leaves+=1
 # Fixed memory representation identical across architectures, regardless of enabled actions.
 # Action opcode 4 bits, fixed observation slots max(K*K,4), pointer width log2(L+1).
 # Table reserved L rows; pointer + last-observation register + 4-bit opcode.
 ptr=ceil_log(resource['L']+1);slots=max(model['K']**2,4)
 record_bits=4+slots*ptr
 return dict(maxima=m,scenarios=leaves,records=answer['min_tree'],
   allocated_table_bits=resource['L']*record_bits,
   occupied_table_bits=answer['min_tree']*record_bits,
   runtime_register_bits=ptr+max(model['bitsxy'],2)+4)
def run():
 counters=collections.defaultdict(collections.Counter)
 with open('raw.jsonl','w') as file:
  id=0
  for c,r,o,s in itertools.product(Q['contexts'],Q['resources'],Q['orgs'],Q['sensors']):
   model=make(c,o,s);a=solve(model,r,o)
   # Clairvoyant per-world feasibility is an upper bound; each world receives the
   # same operational resources but hidden world choice is free, compile uncapped.
   off=[solve(model,r,o,(w,),unlimited=True)['status'] for w in model['start']]
   row=dict(id=id,ctx=c['id'],resource=r['id'],org=o['id'],sensor=s['id'],answer=a,offline=off,replay=replay(model,r,o,a))
   if a['status']=='YES':assert all(x=='YES' for x in off)
   file.write(json.dumps(row,separators=(',',':'))+'\n');id+=1
   m=counters[c['cohort']];m['rows']+=1;m[a['status']]+=1;m['reason:'+a['reason']]+=1;m['checks']+=a['checks'];m['states']+=a['states']
 print(json.dumps(counters,sort_keys=True))
if __name__=='__main__':run()
