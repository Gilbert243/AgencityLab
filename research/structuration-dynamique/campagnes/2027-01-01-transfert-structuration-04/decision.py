"""Retrospective stress test: forecast selection under thermal and EM ceilings."""
import csv,json
from pathlib import Path
import numpy as np
OUT=Path(__file__).parent
raw=list(csv.DictReader((OUT/'trials.csv').open()))
data={(r['family'],float(r['dist']),float(r['A']),float(r['B'])):np.array([float(r[k]) for k in ('q8_over_0.1m','peak_T_minus_Ta_over_0.25K','EM8_over_0.1J')]) for r in raw}
families=sorted({k[0] for k in data})
def baseline(n,d):
 z=data[n,d,0,0]; f=data[n,d,1,0]-z; g=data[n,d,0,1]-z
 return z,f,g,2*f-4*(data[n,d,.5,0]-z),2*g-4*(data[n,d,0,.5]-z)
def mixed(n,d):
 z,f,g,_,_=baseline(n,d);return data[n,d,1,1]-z-f-g
def basis(n,d):
 return np.column_stack(baseline(n,d)[1:3])
summary={}
rows=[]
for n in families:
 others=[k for k in families if k!=n]
 coeff=np.linalg.lstsq(np.vstack([basis(k,1.) for k in others]),np.concatenate([mixed(k,1.) for k in others]),rcond=None)[0]
 for d in [.6,1.,1.4]:
  z,f,g,h1,h2=baseline(n,d)
  points=[(a,b) for a in [.25,.5,.75,1.] for b in [.25,.5,.75,1.] if (a,b)!=(1,1)]
  truth=np.stack([data[n,d,a,b] for a,b in points])
  a,b=np.array(points).T
  linear=z+a[:,None]*f+b[:,None]*g
  quad=linear+(a*a-a)[:,None]*h1+(b*b-b)[:,None]*h2
  prod=(a*b)[:,None]
  models={'linear_single':linear,'quadratic_single':quad,'transfer_other_families':quad+prod*(basis(n,d)@coeff),'one_local_mixed_probe':quad+prod*mixed(n,d),'mixed_probe_nominal_environment':quad+prod*mixed(n,1.)}
  for tmax in np.quantile(truth[:,1],[.25,.5,.75]):
   for emax in np.quantile(truth[:,2],[.25,.5,.75]):
    feasible=(truth[:,1]<=tmax)&(truth[:,2]<=emax)
    if not np.any(feasible):continue
    opt=max(truth[feasible,0])
    for label,p in models.items():
     ok=(p[:,1]<=tmax)&(p[:,2]<=emax)
     if not np.any(ok):status='no_selection';regret=None
     else:
      j=int(np.argmax(np.where(ok,p[:,0],-np.inf)))
      if not feasible[j]:status='constraint_violation';regret=None
      else:status='feasible';regret=float(opt-truth[j,0])
     s=summary.setdefault(label,{'feasible':0,'constraint_violation':0,'no_selection':0,'q_regret_m_sum':0.})
     s[status]+=1
     if regret is not None:s['q_regret_m_sum']+=regret*.1
     rows.append([n,d,float(tmax*.25),float(emax*.1),label,status,None if regret is None else regret*.1])
for v in summary.values():
 v['mean_regret_m_among_feasible']=v.pop('q_regret_m_sum')/max(1,v['feasible'])
 v['total']=sum(v[k] for k in ['feasible','constraint_violation','no_selection'])
(OUT/'decision.json').write_text(json.dumps(summary,indent=2))
with (OUT/'decision.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['family','dist','T_ceiling_K','EM_ceiling_J','model','status','regret_m']);w.writerows(rows)
print(json.dumps(summary,indent=2))
