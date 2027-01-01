"""Theta structural direction on matched pairs, not arg b."""
from pathlib import Path
import numpy as np,pandas as pd
import argparse
KEY=['campagne','experience','robot']
def run(root):
 rows=[]
 for name in ['resultats','stress_1s']:
  f=pd.concat([pd.read_parquet(p) for p in sorted((root/name).glob('matched_derived_*.parquet'))],ignore_index=True)
  delta=np.arctan2(np.sin(f.theta_first-f.theta_second),np.cos(f.theta_first-f.theta_second))
  f['angular_abs_rad']=abs(delta)
  for key,g in f.groupby(KEY+['horizon_s','source','tolerance','kind']):
   z=g.angular_abs_rad.dropna()
   if len(z)<3:continue
   rows.append(dict(zip(KEY+['horizon_s','source','tolerance','kind'],key),stride_s=5 if name=='resultats' else 1,pairs=len(g),theta_pairs=len(z),theta_coverage=len(z)/len(g),theta_median_abs_rad=z.median()))
 d=pd.DataFrame(rows);d.to_csv(root/'resultats'/'theta_matched_per_trajectory.csv',index=False)
 summary=d.groupby(['campagne','stride_s','horizon_s','source','tolerance','kind']).agg(trajectories=('robot','size'),pairs=('pairs','sum'),theta_pairs=('theta_pairs','sum'),median_theta_abs_rad=('theta_median_abs_rad','median')).reset_index()
 summary.to_csv(root/'resultats'/'theta_matched_summary.csv',index=False)
 print(summary[(summary.kind=='opposite')&(summary.tolerance==.35)&(summary.horizon_s==2.5)].to_string(index=False))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).parent);a=p.parse_args();run(a.root)
