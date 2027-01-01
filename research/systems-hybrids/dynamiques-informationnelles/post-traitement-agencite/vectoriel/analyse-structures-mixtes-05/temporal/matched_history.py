"""Matched current classical state, contrast opposite prior/future kinetic changes.
Observational, not causal; no model fit or privileged target. Future is a diagnostic control.
"""
from pathlib import Path
import argparse,json,hashlib
import numpy as np,pandas as pd
from scipy.spatial.distance import cdist
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
KEY=['campagne','experience','robot']
K='kinetic_translation_J'
BCOLS=['b_re_W_nat','b_im_W_nat','b_abs_W_nat']
STATE=[K,'kinetic_rotation_J','motor_force_N','turn_torque_N_m','power_electric_W','power_mechanical_W','power_joule_W','power_drag_W','heat_flux_W','temperature_K','voltage_motor_V','current_motor_A']
def pairs(pos,neg,x,t,tol,same=False):
    if len(pos)==0 or len(neg)==0:return []
    dist=cdist(x[pos],x[neg],metric='chebyshev')
    tt=np.abs(t[pos,None]-t[None,neg]);ok=(dist<=tol)&(tt>=15)
    if same:ok &= pos[:,None]<neg[None,:]
    ii,jj=np.where(ok)
    order=np.argsort(dist[ii,jj],kind='stable')
    used=set();out=[]
    for k in order:
      p,n=int(pos[ii[k]]),int(neg[jj[k]])
      if p in used or n in used: continue
      used.update([p,n]);out.append((p,n,float(dist[ii[k],jj[k]])))
    return out
def run(source,manifest,out,stride_s=5):
    out.mkdir(parents=True,exist_ok=True)
    d=pd.read_parquet(source,columns=KEY+['t_s','crm_history_complete','derivative_centered','orientation_defined','Theta']+STATE+BCOLS)
    d.campagne=d.campagne.astype(str).str.zfill(3)
    keep=pd.DataFrame(json.loads(manifest.read_text())['groups'],columns=KEY)
    d=d.merge(keep,on=KEY,validate='many_to_one')
    raw=[];thresholds=[];rng=np.random.default_rng(20270102)
    for key,g0 in d.groupby(KEY,sort=True):
     g0=g0.sort_values('t_s');t0=g0.t_s.to_numpy();idx0=np.rint(2*t0).astype(int)
     g=g0.loc[np.abs(t0-.5*idx0)<1e-6].reset_index(drop=True)
     t=np.round(2*g.t_s.to_numpy())/2; assert np.allclose(np.diff(t),.5)
     X=g[STATE].to_numpy();scale=np.quantile(X,.95,axis=0)-np.quantile(X,.05,axis=0)
     # Constant or near-constant quantities are NOT discarded; use max range if quantile range vanishes.
     span=X.max(axis=0)-X.min(axis=0);scale=np.where(scale>1e-10,scale,np.where(span>1e-10,span,1.))
     X=(X-np.median(X,axis=0))/scale
     k=g[K].to_numpy();A=g[BCOLS].to_numpy();A_scale=float(np.quantile(A[:,2],.75));A_scale=A_scale if A_scale>1e-9 else 1.
     change=max(.1,.1*(np.quantile(k,.75)-np.quantile(k,.25)))
     # Decisions every 5s across all trajectories. Retain t with complete central support.
     mask=g.crm_history_complete.to_numpy()&g.derivative_centered.to_numpy()&(np.arange(len(t))%int(stride_s/.5)==0)
     thresholds.append(dict(zip(KEY,key),change_threshold_J=change,b_scale_W_nat=A_scale,**{'scale_'+c:float(s) for c,s in zip(STATE,scale)}))
     for h in (2.5,5.):
      hsteps=int(h/.5);past=np.full(len(t),np.nan);future=past.copy()
      past[hsteps:]=k[hsteps:]-k[:-hsteps];future[:-hsteps]=k[hsteps:]-k[:-hsteps]
      good=mask&np.isfinite(past)&np.isfinite(future)
      for source_name,z in [('past',past),('future',future)]:
       pos=np.flatnonzero(good&(z>=change));neg=np.flatnonzero(good&(z<=-change))
       for tol in (.15,.35):
        for mode,ps,ns in [('opposite',pos,neg),('same_positive',pos,pos),('same_negative',neg,neg)]:
         for i,j,dist in pairs(ps,ns,X,t,tol,same=mode!='opposite'):
          bdelta=A[i]-A[j]
          row=dict(zip(KEY,key),horizon_s=h,source=source_name,tolerance=tol,kind=mode,t_first=t[i],t_second=t[j],physical_distance_max_normalized=dist,delta_re_W_nat=bdelta[0],delta_im_W_nat=bdelta[1],delta_module_W_nat=bdelta[2],distance_complex_W_nat=np.hypot(*bdelta[:2]),distance_complex_normalized=np.hypot(*bdelta[:2])/A_scale,past_first_J=past[i],past_second_J=past[j],future_first_J=future[i],future_second_J=future[j],b_first_re=A[i,0],b_second_re=A[j,0],b_first_im=A[i,1],b_second_im=A[j,1],b_first_abs=A[i,2],b_second_abs=A[j,2],theta_first=g.Theta.iloc[i] if g.orientation_defined.iloc[i] else np.nan,theta_second=g.Theta.iloc[j] if g.orientation_defined.iloc[j] else np.nan)
          for c in STATE:row[c+'_first']=g[c].iloc[i];row[c+'_second']=g[c].iloc[j]
          raw.append(row)
    f=pd.DataFrame(raw);f.to_csv(out/'matched_history_pairs.csv.gz',index=False,compression={'method':'gzip','mtime':0});pd.DataFrame(thresholds).to_csv(out/'matched_history_scales.csv',index=False)
    per=[]
    for key,g in f.groupby(KEY+['horizon_s','source','tolerance']):
      opp=g[g.kind=='opposite'];same=g[g.kind!='opposite']
      if len(opp)<3:continue
      row=dict(zip(KEY+['horizon_s','source','tolerance'],key),opposite_pairs=len(opp),same_pairs=len(same),opposite_distance_median=opp.physical_distance_max_normalized.median(),same_distance_median=same.physical_distance_max_normalized.median(),opposite_b_distance_normalized_median=opp.distance_complex_normalized.median(),same_b_distance_normalized_median=same.distance_complex_normalized.median(),opposite_b_distance_W_nat_median=opp.distance_complex_W_nat.median(),opposite_delta_re_median=opp.delta_re_W_nat.median(),opposite_delta_im_median=opp.delta_im_W_nat.median(),opposite_delta_module_median=opp.delta_module_W_nat.median())
      # Fairer same-branch comparator: stratify by physical matching distance, count
      # within each distance band; equal weight per opposite pair with ≥1 same-band pair.
      a=[];s=[]
      for j,q in opp.groupby(pd.cut(opp.physical_distance_max_normalized,[0,.05,.10,.15,.20,.25,.30,.35+1e-12],include_lowest=True),observed=True):
        z=same[(same.physical_distance_max_normalized>j.left)&(same.physical_distance_max_normalized<=j.right)]
        if len(z)>0: a.extend(q.distance_complex_normalized.tolist());s.extend([z.distance_complex_normalized.median()]*len(q))
      row['opposite_pairs_matched_same_distance_bands']=len(a);row['opposite_minus_same_distance_matched_median']=float(np.median(np.array(a)-np.array(s))) if a else np.nan
      per.append(row)
    p=pd.DataFrame(per); p.to_csv(out/'matched_history_per_trajectory.csv',index=False)
    summ=[]
    for key,g in p.groupby(['campagne','horizon_s','source','tolerance']):
      a=dict(zip(['campagne','horizon_s','source','tolerance'],key),trajectories=len(g),opposite_pairs=g.opposite_pairs.sum(),same_pairs=g.same_pairs.sum())
      for x in [c for c in g.columns if c.endswith('_median')]:
        z=g[x].dropna();a[x+'_median_of_trajectories']=z.median();a[x+'_positive']=int((z>0).sum());a[x+'_n']=len(z)
      summ.append(a)
    sm=pd.DataFrame(summ);sm.to_csv(out/'matched_history_summary.csv',index=False)
    result={'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'trajectories':int(d.groupby(KEY).ngroups),'stride_s':stride_s,'pairs_total':len(f),'opposite_pairs':int((f.kind=='opposite').sum()),'eligible_trajectory_strata':len(p),'note':'Matched current classical measured state. Relative matching tolerance descriptive; not equality or causal proof. Future comparator not forecast. No independent or serial p-values.'}
    (out/'manifest_matched.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
    print(sm[['campagne','horizon_s','source','tolerance','trajectories','opposite_pairs','opposite_b_distance_W_nat_median_median_of_trajectories','opposite_delta_re_median_median_of_trajectories','opposite_delta_im_median_median_of_trajectories','opposite_delta_module_median_median_of_trajectories','opposite_minus_same_distance_matched_median_median_of_trajectories']].to_string(index=False))
    fig,ax=plt.subplots(figsize=(9,5))
    for key,g in p[(p.tolerance==.35)&(p.horizon_s==2.5)].groupby(['campagne','source']):
      i=['001','002'].index(key[0]);x=i+(-.15 if key[1]=='past' else .15)
      ax.scatter(np.full(len(g),x),g.opposite_minus_same_distance_matched_median,label=f'{key[0]} {key[1]}',s=20,alpha=.6)
    ax.axhline(0,ls='--',color='grey');ax.set_xticks([0,1],['001','002']);ax.set_ylabel('Distance complex b: opposite minus same branch (normalized)');ax.legend();fig.tight_layout();fig.savefig(out/'matching.png',dpi=150)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--source',required=True,type=Path);p.add_argument('--manifest',required=True,type=Path);p.add_argument('--out',default=Path(__file__).parent/'resultats',type=Path);p.add_argument('--stride',default=5.,type=float);a=p.parse_args();run(a.source,a.manifest,a.out,a.stride)
