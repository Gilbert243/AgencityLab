"""Exact repair frontiers, paired contrasts and stronger option-preservation controls."""
import json,collections,itertools,gzip,hashlib
from pathlib import Path
from repair import *
cases={c['id']:c for c in R+HOLD}
rows={}
for line in open('raw.jsonl'):
 x=json.loads(line);key=tuple(x[k] for k in ('case','m','dt','timing','price'));assert key not in rows;rows[key]=x
stats=collections.defaultdict(collections.Counter)
histstats=collections.defaultdict(collections.Counter)
frontiers=[];examples={};contrasts=collections.defaultdict(collections.Counter);mechanisms=[]
def mark(k,ids):examples.setdefault(k,ids)
def qkey(cid,m,dt,timing,price):return cid,m,dt,timing,price
def best(cid,timing,price,dt):
 for m in range(4):
  a=rows[qkey(cid,m,dt,timing,price)]
  if a['status']=='YES':return m,a['id']
 return None,None
for c in cases.values():
 cid=c['id'];co=c['cohort'];h=c.get('historical') or historical(c);a=histstats[co];a['contracts']+=1
 for x in ('offline','pointwise','causal'):
  if h[x]:a[x]+=1
 if h['offline'] and not h['causal']:a['offline_only']+=1
 if h['pointwise'] and not h['causal']:a['pointwise_only']+=1
 b={}
 for price,dt in itertools.product((0,1),(0,1)):
  for timing in ('pre','post','adaptive'):
   m,id=best(cid,timing,price,dt);tag=f'{timing}|price{price}|dt{dt}';b[tag]=m
   stats[co][tag+'|'+('none' if m is None else str(m))]+=1
  pre,post,adaptive=[b[f'{timing}|price{price}|dt{dt}'] for timing in ('pre','post','adaptive')]
  if pre is not None:assert adaptive is not None and adaptive<=pre
  if post is not None:assert adaptive is not None and adaptive<=post
  if pre is None and post is not None:contrasts[co][f'post_only|price{price}|dt{dt}']+=1;mark(f'{co}|post_only|price{price}|dt{dt}',[cid,post])
  if post is None and pre is not None:contrasts[co][f'pre_only|price{price}|dt{dt}']+=1;mark(f'{co}|pre_only|price{price}|dt{dt}',[cid,pre])
  if pre is not None and post is not None and post<pre:contrasts[co][f'post_cheaper|price{price}|dt{dt}']+=1;mark(f'{co}|post_cheaper|price{price}|dt{dt}',[cid,pre,post])
  if pre is not None and post is not None and pre<post:contrasts[co][f'pre_cheaper|price{price}|dt{dt}']+=1;mark(f'{co}|pre_cheaper|price{price}|dt{dt}',[cid,pre,post])
  if adaptive is not None and (pre is None or adaptive<pre) and (post is None or adaptive<post):contrasts[co][f'adaptive_strict|price{price}|dt{dt}']+=1;mark(f'{co}|adaptive_strict|price{price}|dt{dt}',[cid,adaptive])
 for timing in ('pre','post','adaptive'):
  for price in (0,1):
   m0,m1=[b[f'{timing}|price{price}|dt{dt}'] for dt in (0,1)]
   if m0 is None and m1 is not None: contrasts[co][f'time_unlock|{timing}|price{price}']+=1
   if m0 is not None:assert m1 is not None and m1<=m0
  for dt in (0,1):
   q0,q1=[b[f'{timing}|price{price}|dt{dt}'] for price in (0,1)]
   if q1 is not None:assert q0 is not None and q0<=q1
   if q0 is not None and (q1 is None or q1>q0):contrasts[co][f'feedback_price_changes|{timing}|dt{dt}']+=1
 # Additional means (no extra sensing or feedback charge) are explicit changes
 # of contract, compared against same initial observation and demand family.
 changed={}
 variations={'known_early':{'known':True},'allow_wait':{'wait':True},'allow_switch':{'reversible':True},'key2':{'keys':2},'one_more_actuation_effort':{'C':c['C']+1},'one_more_time':{'H':c['H']+1}}
 for name,over in variations.items():
  z=solve({**c,**over},0,0,'adaptive',0)
  changed[name]=z['status']
  if not h['causal'] and z['status']=='YES':contrasts[co]['means_'+name+'_repairs']+=1;mark(co+'|means_'+name,[cid,name])
 # Stronger preservation requirement, exact search at same generous cap.
 # If failed, no conclusion beyond this particular two-stage contract.
 preserve={}
 for price in (0,1):
  z=solve(c,3,1,'adaptive',price,preserve=True)
  normal=rows[qkey(cid,3,1,'adaptive',price)]
  if z['status']=='YES':
   cert=replay(c,3,1,'adaptive',price,z['policy']);assert all(not p['lost'] for p in cert['paths']);assert normal['status']=='YES';z['replay']=cert
  if normal['status']=='YES' and z['status']=='NO':contrasts[co][f'guarantee_but_no_full_preservation_price{price}']+=1;mark(co+'|preservation_impossible|'+str(price),[cid,normal['id']])
  preserve[str(price)]=z
 # Choose minimum added horizon, then minimum observation cap: deterministic
 # reporting order, not global economic optimization. Use price1 to avoid
 # reporting free feedback as material benefit.
 chosen=None
 for dt in (0,1):
  m=b[f'adaptive|price1|dt{dt}']
  if m is not None:chosen=rows[qkey(cid,m,dt,'adaptive',1)];break
 if chosen:
  paths=chosen['replay']['paths'];v=stats[co];v['minimum_paid_contracts']+=1;v['minimum_paid_world_demands']+=len(paths)
  v['minimum_paid_recourse_required']+=chosen['replay']['restore'].get('required_recourse',0)
  v['minimum_paid_paths_with_lost_options']+=sum(bool(x['lost']) for x in paths)
  v['minimum_paid_lost_option_total']+=sum(len(x['lost']) for x in paths)
  v['minimum_paid_paths_second_both_accessible']+=sum(3 in x['residual_second'] for x in paths)
  v['minimum_paid_paths_second_all_three']+=sum(len(x['residual_second'])==3 for x in paths)
  if any(x['lost'] for x in paths):mark(co+'|lost_after_options',[cid,chosen['id']])
 # Explicit cap test (same contract as qualified solution, no inference from an interrupted search).
 z=solve(c,3,1,'adaptive',1,limit=0)
 if z['status']=='UNKNOWN':stats[co]['zero_compile_cap_UNKNOWN']+=1
 else:stats[co]['zero_compile_cap_'+z['status']]+=1
 mechanisms.append(dict(case=cid,cohort=co,history=h,means=changed,full_preservation=preserve,zero_cap=z,status_min_paid=chosen['id'] if chosen else None))
 frontiers.append(dict(case=cid,cohort=co,history=h,minimum_extra_cost=b))
# Compare individual full grid rows for monotonicity, record all invalids (none expected).
for k,x in rows.items():
 cid,m,dt,timing,price=k
 if m<3:
  y=rows[qkey(cid,m+1,dt,timing,price)]
  assert not(x['status']=='YES' and y['status']=='NO')
 if dt==0:assert not(x['status']=='YES' and rows[qkey(cid,m,1,timing,price)]['status']=='NO')
 if price==1:assert not(x['status']=='YES' and rows[qkey(cid,m,dt,timing,0)]['status']=='NO')
 if timing!='adaptive':assert not(x['status']=='YES' and rows[qkey(cid,m,dt,'adaptive',price)]['status']=='NO')
obj=dict(history=histstats,frontier_counts=stats,paired_contrasts=contrasts,examples=examples,frontiers=frontiers)
Path('summary.json').write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
Path('mechanisms.json').write_text(json.dumps(mechanisms,separators=(',',':'))+'\n')
for name in ('raw.jsonl','mechanisms.json'):
 with open(name,'rb') as f,open(name+'.gz','wb') as o:
  with gzip.GzipFile(fileobj=o,filename='',mode='wb',mtime=0) as g:g.write(f.read())
print(json.dumps(dict(history=histstats,frontier_counts=stats,contrasts=contrasts,examples=examples),sort_keys=True))
