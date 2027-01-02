import numpy as np,json
from pathlib import Path
rng=np.random.default_rng(20270103)
k=np.array([6.,3.])
def coeff(k,T):
 return (1/k[0]+1/k[1])/(2*(1/T[0]-1/T[1])**2)
out={}
for ratio in [1.01,1.05,1.2,1.5,2.,5.142857142857]:
 T=np.array([.35,.35*ratio]);truth=coeff(k,T)
 a={}
 for s in [.01,.05,.1]:
  kk=k*(1+rng.uniform(-s,s,(10000,2))); tt=T*(1+rng.uniform(-s,s,(10000,2)))
  err=np.abs((1/kk[:,0]+1/kk[:,1])/(2*(1/tt[:,0]-1/tt[:,1])**2)/truth-1)
  a[str(s)]=dict(median=float(np.median(err)),p90=float(np.quantile(err,.9)),fraction10=float(np.mean(err<=.1)),interval_overlap=bool(T[0]*(1+s)>=T[1]*(1-s)))
 out[str(ratio)]=a
Path(__file__).with_name('rm020_calibration.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
