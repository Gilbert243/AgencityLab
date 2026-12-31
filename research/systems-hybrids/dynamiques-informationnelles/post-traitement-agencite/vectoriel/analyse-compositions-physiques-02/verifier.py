"""Independent result consistency checks using archived predictions, not model refits."""
from pathlib import Path
import argparse,json,hashlib
import numpy as np,pandas as pd
HERE=Path(__file__).resolve().parent
KEY=['campagne','experience','robot'];WKEY=KEY+['window_s','start_s']
def run(parquet,windows,out):
 d=pd.read_parquet(parquet);d.campagne=d.campagne.astype(str).str.zfill(3)
 g=pd.read_csv(out/'trajectoires_dedup.csv',dtype={'campagne':str});cols=['t_s','x_m','y_m','z_m','kinetic_translation_J','kinetic_rotation_J','kinetic_wheels_J','potential_J','battery_J','internal_delta_J','gross_draw_J','regenerated_J','motor_work_J','joule_loss_J','entropy_production_J_K','mass_kg','b_re_W_nat','b_im_W_nat','b_abs_W_nat']
 D={k:x.sort_values('t_s')[cols].reset_index(drop=True) for k,x in d.groupby(KEY)};n=0
 for _,h in g.groupby('signature'):
  ref=h[h.retain].iloc[0];a=D[tuple(ref[c] for c in KEY)]
  for _,r in h[~h.retain].iterrows():assert a.equals(D[tuple(r[c] for c in KEY)]);n+=1
 assert n==17
 dedup={'verified_duplicates':n,'columns_checked':cols,'method':'exact DataFrame equality including matching NaNs (not hash alone)','count_groups':int(g.signature.nunique())};(out/'verification_dedup.json').write_text(json.dumps(dedup,indent=2))
 w=pd.read_csv(windows,dtype={'campagne':str});w.campagne=w.campagne.str.zfill(3);w.start_s=w.start_s.round(9);w['active']=w.prelevement_brut_J>1.;w=w[WKEY+['active']]
 exp=pd.read_csv(out/'reconstruction.csv');actual=[];pred_n=0
 for p in sorted((out/'predictions').glob('reconstruction_*.parquet')):
  y=pd.read_parquet(p);pred_n+=len(y);y=y.merge(w,on=WKEY,validate='many_to_one');y['trajectory']=y.campagne+'|'+y.experience+'|'+y.robot
  y['complex_mae']=np.hypot(y.true_re-y.pred_re,y.true_im-y.pred_im);y['module_mae']=abs(y.true_abs-y.pred_abs)
  y['triangle_violation']=np.hypot(y.pred_re,y.pred_im)>y.pred_abs+6e-10
  for (T,l,m,c),a in y.groupby(['window_s','task','model','candidate']):
   for sub,b in [('all',a),('active',a[a.active]),('stable_active',a[a.active&a.stable_bound_10pct])]:
    if len(b)<5:continue
    o=b.groupby('trajectory')[['complex_mae','module_mae']].mean().mean();actual.append(dict(window=T,task=l,model=m,candidate=c,subset=sub,n=len(b),trajectories=b.trajectory.nunique(),complex_mae=o.complex_mae,module_mae=o.module_mae,triangle_violation=b.triangle_violation.mean()))
 a=pd.DataFrame(actual);ks=['window','task','model','candidate','subset'];q=exp.merge(a,on=ks,validate='one_to_one',suffixes=('_exp','_raw'));assert len(q)==len(exp)==len(a)
 err={k:float(np.max(abs(q[k+'_exp']-q[k+'_raw']))) for k in ['n','trajectories','complex_mae','module_mae','triangle_violation']};assert max(err.values())<1e-10,err
 y=pd.read_parquet(out/'predictions'/'prospective.parquet');y['trajectory']=y.campagne+'|'+y.experience+'|'+y.robot;y['complex_mae']=np.hypot(y.true_re-y.pred_re,y.true_im-y.pred_im);y['module_mae']=abs(y.true_abs-y.pred_abs)
 a=y.groupby(['window_s','task','candidate','trajectory'])[['complex_mae','module_mae']].mean().groupby(['window_s','task','candidate']).mean().reset_index().rename(columns={'window_s':'window'});ep=pd.read_csv(out/'prospective.csv');q=ep.merge(a,on=['window','task','candidate'],validate='one_to_one',suffixes=('_exp','_raw'));assert len(q)==len(ep)==len(a)
 ep_err={k:float(np.max(abs(q[k+'_exp']-q[k+'_raw']))) for k in ['complex_mae','module_mae']};assert max(ep_err.values())<1e-10
 # Report tables separate baseline protocols and preserve worst cases.
 rows=[]
 for name,h in [('10s_main',exp[(exp.window==10)&~exp.task.str.startswith('cross_')]),('10s_unseen',exp[(exp.window==10)&exp.task.str.startswith('cross_')]),('30_60s',exp[exp.window>10])]:
  for subset in ['all','stable_active']:
   for candidate,v in h[(h.model=='nonlinear')&(h.subset==subset)].groupby('candidate'):
    row=dict(scope=name,subset=subset,candidate=candidate,n=len(v))
    for k in ['gain_complex_pct','gain_module_pct']:
     row[k+'_median']=v[k].median();row[k+'_min']=v[k].min();row[k+'_max']=v[k].max();row[k+'_positive']=int((v[k]>0).sum())
    rows.append(row)
 pd.DataFrame(rows).to_csv(out/'synthese_stress.csv',index=False)
 keys=['window','task'];baseline=ep[ep.candidate=='K_phys'][keys+['complex_mae','module_mae']].rename(columns={'complex_mae':'K_complex','module_mae':'K_module'});vv=ep.merge(baseline,on=keys,validate='many_to_one');vv['gain_complex_vs_K']=100*(1-vv.complex_mae/vv.K_complex);vv['gain_module_vs_K']=100*(1-vv.module_mae/vv.K_module);vv.to_csv(out/'prospective_vs_K.csv',index=False)
 # Independent integration and pointwise equality audit of all raw discriminating experiment traces.
 raw=pd.read_parquet(out/'trajectoires_synthetiques.parquet');traj=pd.read_csv(out/'experience_direction.csv');audit=[]
 for setting,h in raw.groupby('setting'):
  reference=None
  for name,v in h.groupby('orientation'):
   v=v.sort_values('t_s');scalar=v[['t_s','K','Pnet','Pact','Pdrag','heat','entropy']].reset_index(drop=True)
   if reference is None:reference=scalar
   else:assert reference.equals(scalar)
   z=v[v.included];t=z.t_s.to_numpy();r=traj[(traj.setting==setting)&(traj.orientation==name)].iloc[0]
   audit.extend([abs(float(np.trapezoid(z[k],t))-r[c]) for k,c in [('b_re','B_re'),('b_im','B_im'),('b_abs','B_abs')]])
 assert len(raw)==45215 and max(audit)<1e-10
 vals={'duplicate_trajectories_exact':n,'synthetic_raw_rows':len(raw),'synthetic_trajectory_integral_error_max':max(audit),'reconstruction_prediction_rows':pred_n,'reconstruction_metric_rows_checked':len(exp),'reconstruction_errors_max':err,'prospective_prediction_rows':len(y),'prospective_metric_rows_checked':len(ep),'prospective_errors_max':ep_err,'source_parquet_sha256':hashlib.sha256(Path(parquet).read_bytes()).hexdigest(),'source_windows_sha256':hashlib.sha256(Path(windows).read_bytes()).hexdigest()};(out/'verification_resultats.json').write_text(json.dumps(vals,indent=2));print(json.dumps(vals,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--parquet',type=Path,required=True);p.add_argument('--windows',type=Path,required=True);p.add_argument('--out',type=Path,default=HERE/'resultats');a=p.parse_args();run(a.parquet,a.windows,a.out)
