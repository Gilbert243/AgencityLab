"""Exact priced extra observation at pre- or post-commitment, historical actuation model."""
import json,collections,itertools
from pathlib import Path
from common import *
P=json.load(open('PROTOCOLE.json'));R=json.load(open('retrospective.json'))['cases']
HOLD=P['holdout']
# Spend vector: committed keys, actuator effort, clock, extra sensing price
# (including optional feedback), extra diagnostic count, transmitted bits,
# feedback count, total synthetic cost, total reads.
def limits(c,m,dt):
 bc=old_cost(c['kind'],c['width']);br=int(c['kind']!='none');ib=old_bits(c['kind'])
 cap=(c['keys'],c['C'],c['H']+br+dt,m,1,ib+5,1,c['C']+bc+m,br+2)
 base=(0,0,br,0,0,ib,0,bc,br)
 return cap,base
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def within(use,cap):return all(x<=y for x,y in zip(use,cap))
def sensor_delta(s):
 price,dt,bits=MEASURE[s];r=int(s!='none')
 return (0,0,dt,price,r,bits,0,price,r)
def initial_delta(a,feedback,price):
 n=pop(a);f=int(feedback)
 return (n,n,n,price*f,0,2*f,f,n+price*f,f)
def rec_delta(r):return (r[2],r[3],r[4],0,0,0,0,r[3],0)
def sensor_list(timing,stage,prior=False):
 if prior or timing not in (stage,'adaptive'):return ('none',)
 return ('none','perm','health','global')
def solve(c,m,dt,timing,fprice,limit=100000,preserve=False):
 cap,base=limits(c,m,dt);checks=0
 class Exhausted(Exception):pass
 def tick():
  nonlocal checks
  if checks>=limit:raise Exhausted()
  checks+=1
 def finish(sc,a,use):
  # Optional stronger contract: preserve every pointwise future demand until recourse.
  if preserve and any(set(options_before(w,c,cap,base))-set(options_one(w,a,use,c,cap)) for w,d in sc):return None
  for rr in transitions(a,c):
   after=plus(use,rec_delta(rr))
   if not within(after,cap):continue
   tick()
   if all(output(rr[1],w)&d==d for w,d in sc):return rr[0]
  return None
 def choose_post(sc,a,use,pre_used):
  for sensor in sensor_list(timing,'post',pre_used):
   nextuse=plus(use,sensor_delta(sensor))
   if not within(nextuse,cap):continue
   tick();out={}
   for obs,g in group(sc,lambda w,d:extra_obs(w,sensor)):
    r=finish(g,a,nextuse)
    if r is None:break
    out[obs]=r
   else:return {'post':sensor,'children':out}
  return None
 def choose_initial(sc,use,pre_used):
  # Initial mask costs native writes, time, effort. Feedback is optional.
  for a in initials(c,H=cap[2]-use[2],C=c['C']):
   for fb in (False,True):
    nextuse=plus(use,initial_delta(a,fb,fprice))
    if not within(nextuse,cap):continue
    tick();out={}
    for label,g in group(sc,lambda w,d:f'{output(a,w) if fb else "-"} demand={d}'):
     node=choose_post(g,a,nextuse,pre_used)
     if node is None:break
     out[label]=node
    else:return {'a':a,'feedback':fb,'children':out}
  return None
 try:
  tree={}
  for label,sc in pre_cells(c):
   for sensor in sensor_list(timing,'pre'):
    nextuse=plus(base,sensor_delta(sensor))
    if not within(nextuse,cap):continue
    tick();out={}
    for obs,g in group(sc,lambda w,d:extra_obs(w,sensor)):
     plan=choose_initial(g,nextuse,sensor!='none')
     if plan is None:break
     out[obs]=plan
    else:
     tree[label]={'pre':sensor,'children':out};break
   else:return {'status':'NO','checks':checks,'policy':None}
 except Exhausted:return {'status':'UNKNOWN','checks':checks,'policy':None}
 return {'status':'YES','checks':checks,'policy':tree}
def options_one(w,a,use,c,cap):
 return [d for d in D if any(within(plus(use,rec_delta(r)),cap) and output(r[1],w)&d==d for r in transitions(a,c))]
def options_before(w,c,cap,base):
 # Clairvoyant two-stage options, same total budget, no unnecessary extra readings.
 result=set()
 for a in initials(c,H=cap[2]-base[2],C=c['C']):
  use=plus(base,initial_delta(a,False,0))
  if within(use,cap):result.update(options_one(w,a,use,c,cap))
 return sorted(result)
def replay(c,m,dt,timing,fprice,tree):
 cap,base=limits(c,m,dt);mx=[0]*len(cap);paths=[];restoration=collections.Counter()
 for label,sc in pre_cells(c):
  initial=tree[label];pre=initial['pre']
  assert pre in sensor_list(timing,'pre')
  for w,d in sc:
   use=plus(base,sensor_delta(pre));act=initial['children'][extra_obs(w,pre)];a=act['a'];fb=act['feedback']
   use=plus(use,initial_delta(a,fb,fprice))
   assert a in initials(c,H=cap[2]-base[2]-sensor_delta(pre)[2],C=c['C']) and within(use,cap)
   postlabel=f'{output(a,w) if fb else "-"} demand={d}'
   post=act['children'][postlabel];sensor=post['post']
   assert sensor in sensor_list(timing,'post',pre!='none')
   use=plus(use,sensor_delta(sensor));assert within(use,cap)
   before=options_before(w,c,cap,base);after=options_one(w,a,use,c,cap)
   assert set(after)<=set(before)
   rname=post['children'][extra_obs(w,sensor)];r=next(z for z in transitions(a,c) if z[0]==rname)
   finaluse=plus(use,rec_delta(r));assert within(finaluse,cap)
   assert output(r[1],w)&d==d
   residual=options_one(w,r[1],finaluse,c,cap) # optional second target, one further action, explicitly new diagnostic contract
   missing=output(a,w)&d!=d
   if missing:restoration['required_recourse']+=1
   restoration[rname]+=1
   mx=[max(x,y) for x,y in zip(mx,finaluse)]
   paths.append(dict(w=w,d=d,pre=pre,a=a,fb=fb,post=sensor,recourse=rname,use=finaluse,before=before,after=after,lost=sorted(set(before)-set(after)),current=output(r[1],w),residual_second=residual))
 return dict(max_use=mx,paths=paths,restore=restoration)
def run():
 stats=collections.defaultdict(collections.Counter)
 with open('raw.jsonl','w') as f:
  index=0
  for c in R+HOLD:
   hist=c.get('historical') or historical(c)
   baseline=solve(c,0,0,'adaptive',0)
   assert (baseline['status']=='YES')==hist['causal'],(c['id'],baseline,hist)
   for m,dt,timing,price in itertools.product(P['m'],P['dt'],P['timing'],P['feedback_price']):
    answer=solve(c,m,dt,timing,price,P['work_limit'])
    cert=replay(c,m,dt,timing,price,answer['policy']) if answer['status']=='YES' else None
    row=dict(id=index,case=c['id'],cohort=c['cohort'],m=m,dt=dt,timing=timing,price=price,status=answer['status'],checks=answer['checks'],policy=answer['policy'],replay=cert)
    f.write(json.dumps(row,separators=(',',':'))+'\n');index+=1
    stat=stats[c['cohort']];stat['rows']+=1;stat[answer['status']]+=1;stat['checks']+=answer['checks']
    if cert:
     stat['cert_scenarios']+=len(cert['paths'])
     stat['required_recourse_scenarios']+=cert['restore']['required_recourse']
 print(json.dumps(stats,sort_keys=True))
if __name__=='__main__':run()
