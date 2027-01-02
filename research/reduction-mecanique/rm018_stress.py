import json,numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import balanced_accuracy_score
from pathlib import Path
import sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/tmp/rm018_results.json')
o=json.loads(p.read_text()); rows=np.array(o['rows']); rng=np.random.default_rng(20270102)
out={}
for w in [.25,.5,1,2]:
 z=rows[rows[:,1]==w]; y=z[:,-1];valid=abs(z[:,0]-.5)>1e-10;tr=(np.arange(len(z))%2==0)&valid;te=(~tr)&valid
 stats={}
 for name,cols in [('b_abs',[4]),('b_complex',[2,3]),('delta_b',[5,6]),('b_plus_delta',[2,3,5,6])]:
  x=z[:,cols]; mod=make_pipeline(StandardScaler(),LogisticRegression(C=100,max_iter=5000)).fit(x[tr],y[tr])
  noise={}
  for level in [1e-5,1e-4,1e-3,1e-2]:
   vals=[balanced_accuracy_score(y[te],mod.predict(x[te]+rng.normal(0,level,x[te].shape))) for _ in range(100)]
   noise[str(level)]=float(np.mean(vals))
  near=valid&(abs(z[:,0]-.5)<=.05000001);far=valid&~near
  mod2=make_pipeline(StandardScaler(),LogisticRegression(C=100,max_iter=5000)).fit(x[far],y[far])
  stats[name]={'balanced_accuracy':float(balanced_accuracy_score(y[te],mod.predict(x[te]))),'near_threshold_holdout':float(balanced_accuracy_score(y[near],mod2.predict(x[near]))),'feature_noise':noise}
 out[str(w)]=stats
o['stress']=out
p.write_text(json.dumps(o,indent=2))
print(json.dumps(out,indent=2))
np.savetxt(p.with_name('rm018_gravity.csv'),rows,delimiter=',',header='mu_ratio,window_ratio,beta_re,beta_im,beta_abs,delta_beta_re,delta_beta_im,delta_beta_abs,D,M,O,future_r_over_L,escape',comments='',fmt='%.17g')
del o['rows']
p.with_name('rm018_summary.json').write_text(json.dumps(o,indent=2))
