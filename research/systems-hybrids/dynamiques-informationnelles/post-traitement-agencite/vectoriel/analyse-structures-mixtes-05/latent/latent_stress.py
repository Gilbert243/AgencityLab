"""Multiblock constrained discovery: physical allocation ratios, agencitic shape and conditional CCA.
No position/velocity/CRM intermediates. All fits grouped and campaign held out.
"""
import argparse,hashlib,json
from pathlib import Path
import numpy as np,pandas as pd
from sklearn.preprocessing import StandardScaler,PolynomialFeatures
from sklearn.linear_model import Ridge
from sklearn.model_selection import GroupKFold
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
KEY=['campagne','experience','robot']
AG=['shape_re','shape_im','mean_cosTheta','mean_sinTheta']
PH=['motor_share','regen_share','rolling_share','thermal_share']
BASE=['log_K','log_Kr','log_turnover','temperature']
EPS=1e-9
def prepare(source,prior,out):
 d=pd.read_parquet(source)
 keep={tuple(k) for k in json.loads(Path(prior).read_text())['groups']}
 d.campagne=d.campagne.astype(str).str.zfill(3); rows=[]
 for k,g in d.groupby(KEY,sort=True):
  if k not in keep:continue
  g=g.sort_values('t_s').reset_index(drop=True);t=g.t_s.to_numpy();h=np.median(np.diff(t));good=(g.crm_history_complete & g.derivative_centered).to_numpy()
  for w in (10,30,60):
   for a in np.arange(10,t[-1]-w+1e-7,w):
    i=int(round(a/h));j=int(round((a+w)/h))
    if j>=len(g) or not good[i:j+1].all():continue
    s=g.iloc[i:j+1];tt=t[i:j+1];dur=tt[-1]-tt[0]
    def avg(c):return np.trapezoid(s[c].to_numpy(),tt)/dur
    def diff(c):return g[c].iloc[j]-g[c].iloc[i]
    # Positive work/loss turnover normalization; shares are not efficiency.
    Wm=diff('motor_work_J'); WJ=diff('joule_loss_J'); WL=diff('drag_loss_J'); Q=diff('heat_to_environment_J'); G=diff('gross_draw_J'); R=diff('regenerated_J')
    den=[WJ+abs(Wm),G+R,WL+WJ,Q+WJ]
    br,bi,ba=[avg(x) for x in ('b_re_W_nat','b_im_W_nat','b_abs_W_nat')]
    mask=s.orientation_defined.to_numpy(bool)
    valid= all(x>EPS for x in den) and ba>EPS and mask.any() and min(WJ,WL,Q,G,R)>=-EPS
    angles=s.Theta.to_numpy()[mask]
    row=dict(campagne=k[0],group='|'.join(k),experience=k[1],robot=k[2],window_s=w,start_s=a,end_s=a+w,valid=valid,defined_fraction=mask.mean(),mean_b_abs=ba)
    K=avg('kinetic_translation_J');Kr=avg('kinetic_rotation_J');turn=(WJ+abs(Wm))/dur
    row.update(K_J=K,Kr_J=Kr,Wm_J=Wm,WJ_J=WJ,WL_J=WL,Q_J=Q,G_J=G,R_J=R,temperature=avg('temperature_K'),log_K=np.log1p(K/6),log_Kr=np.log1p(Kr/6),log_turnover=np.log1p(turn/6))
    for n,val,div in zip(PH,[Wm,R,WL,Q],den):row[n]=val/div if div>EPS else np.nan
    row.update(shape_re=br/ba if ba>EPS else np.nan,shape_im=bi/ba if ba>EPS else np.nan,mean_cosTheta=float(np.cos(angles).mean()) if len(angles) else np.nan,mean_sinTheta=float(np.sin(angles).mean()) if len(angles) else np.nan)
    rows.append(row)
 f=pd.DataFrame(rows);f.to_csv(out/'windows.csv',index=False)
 return f
def weights(f):
 n=f.groupby('group').group.transform('size').to_numpy();return 1/n
def wm(X,w):return np.sum(X*w[:,None],axis=0)/w.sum()
def transform(X,Y,w):
 m=wm(X,w);s=np.sqrt(wm((X-m)**2,w));s=np.maximum(s,1e-10);return (X-m)/s,(Y-m)/s
def fit_residual(A,B,C,D,w,base=False):
 # Remove flexible quadratic paths through declared physical state. Fit train only.
 A,B=transform(A,B,w);C,D=transform(C,D,w)
 p=PolynomialFeatures(2,include_bias=False);u=p.fit_transform(A);v=p.transform(B);u,v=transform(u,v,w)
 r=Ridge(alpha=.1,fit_intercept=True).fit(u,C,sample_weight=w)
 return C-r.predict(u),D-r.predict(v),u,v
def cov(X,Y,w):
 return ((X-wm(X,w))*w[:,None]).T@(Y-wm(Y,w))/w.sum()
def invroot(c):
 l,u=np.linalg.eigh(c+.05*np.eye(len(c)));return (u*(1/np.sqrt(l)))@u.T
def corr(x,y,w):
 a=x-np.average(x,weights=w);b=y-np.average(y,weights=w)
 return float(np.sum(w*a*b)/np.sqrt(np.sum(w*a*a)*np.sum(w*b*b))) if (a*a).sum()*(b*b).sum()>0 else np.nan
def shifts(F,rng):
 # cyclic shift each group independently; preserves full multivariate agencitic payload and serial dependence modulo seam.
 idx=np.arange(len(F))
 for group,g in F.groupby('group',sort=False):
  ix=g.index.to_numpy();n=len(ix)
  if n>1:idx[ix]=np.roll(ix,int(rng.integers(1,n)))
 return idx
def evaluate(train,test,scenario,w,folder,rows,perms,rng):
 train=train.reset_index(drop=True);test=test.reset_index(drop=True)
 if len(train)<50 or len(test)<20 or test.group.nunique()<3:return
 wt=weights(train);wv=weights(test)
 for kind in ['physics_conditioned','lifted_conditioned']:
  A=train[AG].to_numpy();B=test[AG].to_numpy();P=train[PH].to_numpy();Q=test[PH].to_numpy()
  if kind in ['physics_conditioned','lifted_conditioned']:
   Ar,Br,u,v=fit_residual(train[BASE].to_numpy(),test[BASE].to_numpy(),A,B,wt)
   Pr,Qr,_,_=fit_residual(train[BASE].to_numpy(),test[BASE].to_numpy(),P,Q,wt)
  else:Ar,Br=transform(A,B,wt);Pr,Qr=transform(P,Q,wt)
  # Keep raw residuals for comparison, then lift both blocks with quadratic terms.
  target_train,target_test=Pr.copy(),Qr.copy()
  names_ag,names_ph=AG,PH
  if kind=='lifted_conditioned':
   fa=PolynomialFeatures(2,include_bias=False);fp=PolynomialFeatures(2,include_bias=False)
   Ar,Br=transform(fa.fit_transform(Ar),fa.transform(Br),wt);Pr,Qr=transform(fp.fit_transform(Pr),fp.transform(Qr),wt)
   names_ag,names_ph=fa.get_feature_names_out(AG),fp.get_feature_names_out(PH)
  W1=invroot(cov(Ar,Ar,wt));W2=invroot(cov(Pr,Pr,wt));U,S,V=np.linalg.svd(W1@cov(Ar,Pr,wt)@W2);a=W1@U[:,0];p=W2@V.T[:,0]
  A1=Ar@a;P1=Pr@p;B1=Br@a;Q1=Qr@p
  x=corr(A1,P1,wt);y=corr(B1,Q1,wv)
  # Test-only null, preserving trajectory occupation, marginals and serial order.
  null=[]
  for i in range(99):
   ix=shifts(test,rng);z=corr(B1[ix],Q1,wv);null.append(z);perms.append(dict(scenario=scenario,w=w,kind=kind,index=i,null_corr=z))
  gl=[]
  for _,g in test.groupby('group'):
   if len(g)<5:continue
   ix=g.index;gl.append(corr(B1[ix],Q1[ix],np.ones(len(ix))))
  # Held-out prediction from all four agencitic residual features to all physical residual coordinates jointly;
  # classical-only baseline predicts zero conditional residual. Group-weighted, same test.
  M=Ridge(alpha=.1).fit(Ar,target_train,sample_weight=wt); Qr=target_test
  pred=M.predict(Br);base=np.sqrt(np.sum(wv[:,None]*Qr**2,axis=0)/wv.sum());mix=np.sqrt(np.sum(wv[:,None]*(Qr-pred)**2,axis=0)/wv.sum())
  r=dict(scenario=scenario,w=w,kind=kind,train_n=len(train),test_n=len(test),train_groups=train.group.nunique(),test_groups=test.group.nunique(),train_corr=x,test_corr=y,null_q95=np.nanquantile(null,.95),null_median=np.nanmedian(null),permutation_fraction=(1+sum(np.array(null)>=y))/100,median_within_group_corr=np.nanmedian(gl) if gl else np.nan,within_group_n=len(gl),positive_within_group_fraction=np.nanmean(np.array(gl)>0) if gl else np.nan,mean_relative_residual_rmse_change=float(np.mean((mix-base)/np.maximum(base,1e-10))))
  r.update({'a_'+c:float(k) for c,k in zip(names_ag,a)});r.update({'p_'+c:float(k) for c,k in zip(names_ph,p)})
  r.update({'relative_rmse_'+c:float(k) for c,k in zip(PH,(mix-base)/np.maximum(base,1e-10))})
  rows.append(r)
def main(a):
 o=a.out;o.mkdir(exist_ok=True,parents=True);f=pd.read_csv(a.windows,dtype={'campagne':str});f.campagne=f.campagne.str.zfill(3);rows=[];perms=[];rng=np.random.default_rng(20270102)
 counts=[]
 for threshold in (0,.01,.05):
  for w in (10,30,60):
   # Sensitivity only: all denominators > threshold * Pc*window, and amplitude > threshold*Pc; these are not fitted or physical thresholds.
   cut=threshold*6*w
   denom=np.column_stack([f.WJ_J+f.Wm_J.abs(),f.G_J+f.R_J,f.WJ_J+f.WL_J,f.Q_J+f.WJ_J]).min(axis=1)
   z=f[(f.window_s==w)&f.valid&(denom>cut)&(f.mean_b_abs>threshold*6)].reset_index(drop=True)
   for c in ('001','002'):
    counts.append(dict(threshold=threshold,w=w,campagne=c,rows=len(z[z.campagne==c]),groups=z[z.campagne==c].group.nunique(),min_group_n=int(z[z.campagne==c].group.value_counts().min())))
    evaluate(z[z.campagne==c],z[z.campagne!=c],f'{threshold:g}|{c}_to_other',w,o,rows,perms,rng)
 r=pd.DataFrame(rows);r.to_csv(o/'stress.csv',index=False);pd.DataFrame(perms).to_csv(o/'stress_null.csv',index=False);pd.DataFrame(counts).to_csv(o/'stress_support.csv',index=False)
 print(r[['scenario','w','kind','train_corr','test_corr','null_q95','median_within_group_corr','within_group_n','mean_relative_residual_rmse_change']].to_string(index=False))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--windows',type=Path,required=True);p.add_argument('--out',type=Path,required=True);main(p.parse_args())
