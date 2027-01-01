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
 for kind in ['unconditional','physics_conditioned']:
  A=train[AG].to_numpy();B=test[AG].to_numpy();P=train[PH].to_numpy();Q=test[PH].to_numpy()
  if kind=='physics_conditioned':
   Ar,Br,u,v=fit_residual(train[BASE].to_numpy(),test[BASE].to_numpy(),A,B,wt)
   Pr,Qr,_,_=fit_residual(train[BASE].to_numpy(),test[BASE].to_numpy(),P,Q,wt)
  else:Ar,Br=transform(A,B,wt);Pr,Qr=transform(P,Q,wt)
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
  M=Ridge(alpha=.1).fit(Ar,Pr,sample_weight=wt)
  pred=M.predict(Br);base=np.sqrt(np.sum(wv[:,None]*Qr**2,axis=0)/wv.sum());mix=np.sqrt(np.sum(wv[:,None]*(Qr-pred)**2,axis=0)/wv.sum())
  r=dict(scenario=scenario,w=w,kind=kind,train_n=len(train),test_n=len(test),train_groups=train.group.nunique(),test_groups=test.group.nunique(),train_corr=x,test_corr=y,null_q95=np.nanquantile(null,.95),null_median=np.nanmedian(null),permutation_fraction=(1+sum(np.array(null)>=y))/100,median_within_group_corr=np.nanmedian(gl) if gl else np.nan,within_group_n=len(gl),positive_within_group_fraction=np.nanmean(np.array(gl)>0) if gl else np.nan,mean_relative_residual_rmse_change=float(np.mean((mix-base)/np.maximum(base,1e-10))))
  r.update({'a_'+c:float(k) for c,k in zip(AG,a)});r.update({'p_'+c:float(k) for c,k in zip(PH,p)})
  r.update({'relative_rmse_'+c:float(k) for c,k in zip(PH,(mix-base)/np.maximum(base,1e-10))})
  rows.append(r)
def main(a):
 o=a.out;o.mkdir(exist_ok=True,parents=True);f=prepare(a.source,a.prior,o);rows=[];perms=[];rng=np.random.default_rng(20270101)
 counts=f.groupby(['window_s','campagne']).agg(all_rows=('valid','size'),eligible=('valid','sum'),all_groups=('group','nunique')).reset_index();counts.to_csv(o/'counts.csv',index=False)
 for w in (10,30,60):
  z=f[(f.window_s==w)&f.valid].reset_index(drop=True)
  # Two genuine cross-campaign tests.
  for c in ('001','002'):
   evaluate(z[z.campagne==c],z[z.campagne!=c],c+'_to_other',w,o,rows,perms,rng)
  # Algorithm families held out in both campaigns, train on all other groups.
  for robot in sorted(z.robot.unique()):
   evaluate(z[z.robot!=robot],z[z.robot==robot],'held_robot_'+robot,w,o,rows,perms,rng)
  # Four disjoint unseen trajectory holdouts; folds fixed independently of outcomes.
  for j,(tr,te) in enumerate(GroupKFold(4).split(z,groups=z.group)):
   evaluate(z.iloc[tr],z.iloc[te],'groupfold_'+str(j),w,o,rows,perms,rng)
 r=pd.DataFrame(rows);r.to_csv(o/'conditional_cca.csv',index=False);pd.DataFrame(perms).to_csv(o/'permutation_null.csv',index=False)
 # Audit strict physical identities and domain constraints; these are not mixed discoveries.
 d=pd.read_parquet(a.source,columns=['power_electric_W','power_joule_W','power_mechanical_W','voltage_motor_V','current_motor_A'])
 err=(d.power_electric_W-d.power_joule_W-d.power_mechanical_W).abs();err2=(d.power_electric_W-d.voltage_motor_V*d.current_motor_A).abs()
 jq=f[f.valid]; jq[PH+AG+['defined_fraction']].agg(['min','max','median']).to_csv(o/'ratio_bounds.csv'); mx=np.sqrt(jq.shape_re**2+jq.shape_im**2).max()
 meta=dict(source_sha256=hashlib.sha256(a.source.read_bytes()).hexdigest(),windows=len(f),eligible=int(f.valid.sum()),groups=f.group.nunique(),fit_count=len(r),permutation_count=len(perms),max_classical_electric_balance_error=float(err.max()),median_non_identity_voltage_current_error=float(err2.median()),max_two_motor_electric_error=float((d.power_electric_W-2*d.voltage_motor_V*d.current_motor_A).abs().max()),max_normalized_complex_shape_radius=float(mx),criteria="Conditional mixed structure robust only if corr test >0.5 & exceeds empirical 95% shifted null & median within group corr>0.3 & multioutput relative residual RMSE mean reduction >=5%, in both campaign transfers at 10/30/60 s; descriptive no significance claim",positive_count=int(((r.kind=='physics_conditioned')&(r.test_corr>.5)&(r.test_corr>r.null_q95)&(r.median_within_group_corr>.3)&(r.mean_relative_residual_rmse_change<-.05)).sum()))
 (o/'manifest.json').write_text(json.dumps(meta,indent=2));print(meta);print(r[r.scenario.str.contains('_to_')][['scenario','w','kind','train_corr','test_corr','null_q95','median_within_group_corr','mean_relative_residual_rmse_change']].to_string(index=False))
 fig,axs=plt.subplots(1,2,figsize=(11,4));ca=r[r.scenario.str.contains('_to_')].copy()
 for kind,g in ca.groupby('kind'):
  axs[0].scatter(g.train_corr,g.test_corr,label=kind)
 axs[0].plot([-1,1],[-1,1],'k--',alpha=.4);axs[0].legend();axs[0].set(xlabel='Corrélation canonique entraînement',ylabel='Corrélation transfert')
 z=r[r.kind=='physics_conditioned'];sc=axs[1].scatter(z.test_corr,z.mean_relative_residual_rmse_change,c=z.w,cmap='viridis',alpha=.7);fig.colorbar(sc,ax=axs[1],label='Fenêtre (s)');axs[1].axhline(0,color='k');axs[1].axvline(.5,color='gray',ls='--');axs[1].set(xlabel='Corrélation conditionnelle test',ylabel='Variation relative RMSE (4 sorties)')
 fig.tight_layout();fig.savefig(o/'diagnostic.png',dpi=150);plt.close(fig)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--prior',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();main(a)
