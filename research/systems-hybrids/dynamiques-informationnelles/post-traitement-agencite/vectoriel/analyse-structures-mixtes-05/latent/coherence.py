"""Post-selection test of radial complex coherence versus rolling loss share (not prior-registered)."""
import argparse
from pathlib import Path
import numpy as np,pandas as pd
from scipy.stats import spearmanr
from sklearn.model_selection import GroupKFold
from sklearn.linear_model import Ridge
from latent import weights,fit_residual,BASE
def run(f,out):
 f.campagne=f.campagne.astype(str).str.zfill(3)
 f['C_b']=np.hypot(f.shape_re,f.shape_im);f['C_Theta']=np.hypot(f.mean_cosTheta,f.mean_sinTheta)
 rows=[]
 for w in (10,30,60):
  z=f[f.valid&(f.window_s==w)].reset_index(drop=True)
  splits=[(c+'_to_other',z[z.campagne==c],z[z.campagne!=c]) for c in ('001','002')]
  splits +=[(f'groupfold_{j}',z.iloc[tr],z.iloc[te]) for j,(tr,te) in enumerate(GroupKFold(4).split(z,groups=z.group))]
  for n,a,v in splits:
   wt=weights(a);wv=weights(v)
   X,Y,_,_=fit_residual(a[BASE].to_numpy(),v[BASE].to_numpy(),a[['C_b','C_Theta']].to_numpy(),v[['C_b','C_Theta']].to_numpy(),wt)
   R,S,_,_=fit_residual(a[BASE].to_numpy(),v[BASE].to_numpy(),a[['rolling_share']].to_numpy(),v[['rolling_share']].to_numpy(),wt)
   base=np.average(S[:,0]**2,weights=wv)**.5
   for key,ids in [('C_b',[0]),('C_Theta',[1]),('both',[0,1])]:
    mdl=Ridge(alpha=.1).fit(X[:,ids],R,sample_weight=wt); pred=mdl.predict(Y[:,ids])[:,0]
    rmse=np.average((S[:,0]-pred)**2,weights=wv)**.5
    rows.append(dict(scenario=n,w=w,representation=key,train_n=len(a),test_n=len(v),rmse_classic=base,rmse_mixed=rmse,relative_change=rmse/base-1,spearman_residual_test=float(spearmanr(Y[:,ids[0]],S[:,0]).statistic) if len(ids)==1 else None,coef=';'.join(map(str,mdl.coef_[0]))))
 q=pd.DataFrame(rows);q.to_csv(out/'coherence_rolling.csv',index=False);print(q[q.scenario.str.contains('_to_')].to_string(index=False))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--windows',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();run(pd.read_csv(a.windows,dtype={'campagne':str}),a.out)
