"""Boundary diagnostic: classical instantaneous rest and finite CRM history.
Not a new relation independent of the definition; only measured columns plus final b.
"""
from pathlib import Path
import argparse,json,hashlib
import numpy as np,pandas as pd
KEY=['campagne','experience','robot']
REST=['kinetic_translation_J','kinetic_rotation_J','kinetic_wheels_J','motor_force_N','turn_torque_N_m','power_electric_W','power_mechanical_W','power_joule_W','power_drag_W']
def run(source,manifest,out):
 out.mkdir(parents=True,exist_ok=True)
 d=pd.read_parquet(source,columns=KEY+['t_s','crm_history_complete','derivative_centered','temperature_K','heat_flux_W','b_abs_W_nat','b_re_W_nat','b_im_W_nat']+REST)
 d.campagne=d.campagne.astype(str).str.zfill(3);keep=pd.DataFrame(json.loads(manifest.read_text())['groups'],columns=KEY);d=d.merge(keep,on=KEY,validate='many_to_one')
 rows=[];runs=[]
 for key,g in d.groupby(KEY,sort=True):
  g=g.sort_values('t_s').reset_index(drop=True)
  t=g.t_s.to_numpy();dt=float(np.median(np.diff(t)));rest=(np.abs(g[REST].to_numpy())<=1e-12).all(axis=1)
  starts=np.flatnonzero(rest[1:]&~rest[:-1])+1
  for i,a in enumerate(starts):
   non=np.flatnonzero(~rest[a:]);v=a+non[0] if len(non) else len(rest)
   if v<=a:continue
   s=g.iloc[a:v]
   good=s.crm_history_complete&s.derivative_centered
   s=s[good];elapsed=s.t_s-t[a]
   if not len(s):continue
   for r,e in zip(s.itertuples(index=False),elapsed):
    if e>10:continue
    rows.append(dict(zip(KEY,key),run=i,t_s=r.t_s,elapsed_since_first_rest_s=e,elapsed_rounded_s=round(e,5),dt_s=dt,b_abs_W_nat=r.b_abs_W_nat,b_re_W_nat=r.b_re_W_nat,b_im_W_nat=r.b_im_W_nat,temperature_K=r.temperature_K,heat_flux_W=r.heat_flux_W))
   nz=elapsed[s.b_abs_W_nat>1e-9]
   runs.append(dict(zip(KEY,key),run=i,t_start=t[a],duration_s=t[v-1]-t[a],rows=len(s),b_max_W_nat=s.b_abs_W_nat.max(),last_nonzero_elapsed_s=nz.max() if len(nz) else -1,nonzero_count=len(nz),nonzero_after_w=int(((elapsed>=2.5+dt-1e-7)&(s.b_abs_W_nat>1e-9)).sum())))
 f=pd.DataFrame(rows);r=pd.DataFrame(runs);f.to_csv(out/'rest_transition_samples.csv.gz',index=False,compression={'method':'gzip','mtime':0});r.to_csv(out/'rest_transition_runs.csv',index=False)
 q=[]
 for c,g in r.groupby('campagne'):
  for name,h in [('all',g),('longer_than_w',g[g.duration_s>=2.5])]:
   q.append(dict(campagne=c,subset=name,runs=len(h),trajectories=h[KEY].drop_duplicates().shape[0],nonzero_runs=int((h.nonzero_count>0).sum()),max_b=h.b_max_W_nat.max(),max_last_nonzero_s=h.last_nonzero_elapsed_s.max(),nonzero_after_w=h.nonzero_after_w.sum()))
 pd.DataFrame(q).to_csv(out/'rest_transition_summary.csv',index=False)
 print(pd.DataFrame(q).to_string(index=False))
 result={'rows_short_window':len(f),'runs':len(r),'trajectories':int(r[KEY].drop_duplicates().shape[0]),'threshold_rest':1e-12,'threshold_b_nonzero':1e-9,'nonzero_after_w':int(r.nonzero_after_w.sum()),'max_last_nonzero_elapsed_s':float(r.last_nonzero_elapsed_s.max()),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest()};(out/'manifest_rest.json').write_text(json.dumps(result,indent=2))
 print(json.dumps(result,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--source',required=True,type=Path);p.add_argument('--manifest',required=True,type=Path);p.add_argument('--out',default=Path(__file__).parent/'resultats',type=Path);a=p.parse_args();run(a.source,a.manifest,a.out)
