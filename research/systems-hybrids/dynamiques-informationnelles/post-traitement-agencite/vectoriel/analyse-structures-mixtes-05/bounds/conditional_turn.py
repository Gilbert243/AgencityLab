"""Does |b| genuinely order rotational energy when translation is absent?
Compare matched rest episodes and stop-age strata, no position or direct construction variables."""
from pathlib import Path
import argparse,json,hashlib
import numpy as np,pandas as pd
from scipy.stats import mannwhitneyu,kendalltau
p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--prior',type=Path,required=True);p.add_argument('--out',type=Path,default=Path(__file__).parent);a=p.parse_args();o=a.out
KEY=['campagne','experience','robot'];cols=KEY+['t_s','crm_history_complete','derivative_centered','orientation_defined','kinetic_translation_J','kinetic_rotation_J','b_abs_W_nat','b_re_W_nat','b_im_W_nat','Theta','turn_torque_N_m','motor_force_N','power_mechanical_W','power_electric_W','mode']
d=pd.read_parquet(a.source,columns=cols);keys=pd.DataFrame(json.loads((a.prior/'resultats'/'manifest.json').read_text())['groups'],columns=KEY);d=d.merge(keys,on=KEY,validate='many_to_one');rows=[]
for key,g in d.groupby(KEY,sort=True):
 g=g.sort_values('t_s').copy();k=g.kinetic_translation_J.to_numpy();tt=g.t_s.to_numpy();rest=k<=1e-8
 starts=rest&~np.r_[False,rest[:-1]];idx=np.maximum.accumulate(np.where(starts,np.arange(len(g)),0));age=tt-tt[idx]
 g['age']=age;g['stop_event']=idx;g['group']='|'.join(key)
 q=g.crm_history_complete&g.derivative_centered&(abs(tt/.5-np.rint(tt/.5))<1e-6)&rest
 s=g[q][['campagne','group','t_s','age','stop_event','kinetic_rotation_J','b_abs_W_nat','orientation_defined','turn_torque_N_m','motor_force_N','power_mechanical_W','power_electric_W','mode']].copy()
 rows.append(s)
x=pd.concat(rows,ignore_index=True);x['rot']=x.kinetic_rotation_J>=.01;x['zero']=x.b_abs_W_nat<=1e-10
x['abs_tau']=x.turn_torque_N_m.abs();x['abs_force']=x.motor_force_N.abs();x['abs_power']=x.power_mechanical_W.abs();x['abs_elec']=x.power_electric_W.abs()
x['age_bin']=pd.cut(x.age,[-1e-9,.5,1,1.5,2,2.5,3,4,5,7.5,10,100000],right=False)
x.to_csv(o/'rest_points.csv.gz',index=False,compression={'method':'gzip','mtime':0})
z=x[x.zero&x.rot];z.to_csv(o/'zero_b_rotating.csv',index=False)
r=[]
def auc(y1,y0):
 if len(y1)<1 or len(y0)<1:return np.nan
 return float(mannwhitneyu(y1,y0,alternative='two-sided',method='asymptotic').statistic/(len(y1)*len(y0)))
for (camp,group),g in x.groupby(['campagne','group']):
 for scheme,gs in [('unmatched',[('all',g)]),('age',[ (str(b),h) for b,h in g.groupby('age_bin',observed=True)])]:
  for label,h in gs:
   n1=int(h.rot.sum());n0=len(h)-n1
   if not n1 or not n0:continue
   for feat in ('b_abs_W_nat','age','abs_tau','abs_force','abs_power','abs_elec'):
    r.append(dict(campagne=camp,group=group,scheme=scheme,stratum=label,feature=feat,n_rot=n1,n_no_rot=n0,n_pairs=n1*n0,AUC=auc(h.loc[h.rot,feat],h.loc[~h.rot,feat])))
r=pd.DataFrame(r);r.to_csv(o/'rest_conditional_auc.csv',index=False)
# Equal-stratum weighting inside trajectory, then equal group summary.
g=r.groupby(['campagne','group','scheme','feature']).AUC.mean().reset_index()
g.to_csv(o/'rest_conditional_auc_by_group.csv',index=False)
s=g.groupby(['campagne','scheme','feature']).AUC.agg(['count','median','min','max']).reset_index();s.to_csv(o/'rest_conditional_auc_summary.csv',index=False);print(s.to_string(index=False))
stats=x.groupby(['campagne','rot','age_bin'],observed=True).agg(n=('zero','size'),zero_b=('zero','sum'),med_b=('b_abs_W_nat','median'),max_Kr=('kinetic_rotation_J','max')).reset_index()
stats.to_csv(o/'rest_age.csv',index=False)
summary=dict(rows=len(x),rotation_points=int(x.rot.sum()),zero_rotation_points=len(z),groups=x.group.nunique(),rotation_zero_Kr_max=float(z.kinetic_rotation_J.max()))
(o/'rest_manifest.json').write_text(json.dumps(summary,indent=2));print(summary)
