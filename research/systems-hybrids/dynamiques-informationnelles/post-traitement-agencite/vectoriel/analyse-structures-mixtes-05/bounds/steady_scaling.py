"""Ordinal scaling over physically separated near-steady kinetic states.
Use the final state q=Re(beta exp(-i Theta)), not regressions or construction auxiliaries."""
import argparse
from pathlib import Path
import numpy as np,pandas as pd
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=Path(__file__).parent);a=p.parse_args();o=a.out
d=pd.read_csv(o/'points_selected.csv.gz',dtype={'campagne':str},float_precision='round_trip')
rows=[];fails=[];group_points=[]
for spread in [.001,.01,.1]:
 # respect common support: all compared features have defined structural orientation
 z=d[(d.Kspan<=spread)&(d.K>=.6)&d.q.notna()]
 for (camp,group),g in z.groupby(['campagne','group']):
  # Repeat deterministic subsampling phase to ensure outcome is not specific to one cadence alignment.
  for phase in (0,1,2):
   n=min(250,len(g));idx=np.unique(np.minimum(len(g)-1,((np.arange(n)+(phase+.5)/3)*len(g)/n).astype(int)))
   sub=g.iloc[idx];k=sub.K.to_numpy();t=sub.t_s.to_numpy();i,j=np.triu_indices(len(k),1);ratio=np.maximum(k[i],k[j])/np.minimum(k[i],k[j])
   for gap in (1.1,1.25,1.5,2,3):
    keep=ratio>=gap
    if keep.sum()<10:continue
    ii=i[keep];jj=j[keep];den=np.log(k[ii]/k[jj])
    for feat in ('q','re','im','mod','proj04'):
     v=sub[feat].to_numpy();slope=(v[ii]-v[jj])/den
     rows.append(dict(campagne=camp,group=group,spread_limit_J=spread*6,gap=gap,phase=phase,feature=feat,points=len(sub),pairs=len(slope),negative_or_tied=int((slope<=0).sum()),positive_fraction=float((slope>0).mean()),alpha_median=float(np.median(slope)),alpha_p10=float(np.quantile(slope,.1)),alpha_p90=float(np.quantile(slope,.9))))
     if spread==.01 and gap==1.5 and feat=='q' and phase==0:
      for q in np.flatnonzero(slope<=0):
       fails.append(dict(campagne=camp,group=group,t1=t[ii[q]],t2=t[jj[q]],K1_J=k[ii[q]],K2_J=k[jj[q]],q1=v[ii[q]],q2=v[jj[q]],scaling_slope=slope[q]))
r=pd.DataFrame(rows);r.to_csv(o/'steady_scaling_by_group.csv',index=False);pd.DataFrame(fails).to_csv(o/'steady_scaling_counterexamples.csv',index=False)
z=r.groupby(['campagne','spread_limit_J','gap','feature','phase']).agg(groups=('group','nunique'),pairs=('pairs','sum'),violations=('negative_or_tied','sum'),median_positive=('positive_fraction','median'),worst_group_positive=('positive_fraction','min'),median_alpha=('alpha_median','median'),min_group_alpha=('alpha_median','min'),max_group_alpha=('alpha_median','max')).reset_index();z['pooled_positive']=1-z.violations/z.pairs
z.to_csv(o/'steady_scaling_summary.csv',index=False);print(z[(z.spread_limit_J==.06)&(z.gap==1.5)&(z.phase==0)].to_string(index=False))
