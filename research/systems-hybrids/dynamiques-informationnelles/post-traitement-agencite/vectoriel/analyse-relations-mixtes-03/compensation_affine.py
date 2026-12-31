"""Stress of affine mixed conservation/compensation on the previously qualified equal-history experiment.
No new simulation and no claim about all nonlinear mixed invariants.
"""
from pathlib import Path
import argparse,json,hashlib,itertools
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
DEFAULT=HERE.parent/'analyse-compositions-physiques-02'/'resultats'

def run(src,out):
 out.mkdir(parents=True,exist_ok=True);x=pd.read_csv(src/'experience_direction.csv');raw=pd.read_parquet(src/'trajectoires_synthetiques.parquet');rows=[];detrows=[]
 for s,g in x.groupby('setting'):
  g=g.set_index('orientation');p=g.loc['parallel'];ordered=g.loc[['alternate','blocks','orthogonal','three_axes']]
  # All scalar histories have exactly the same temporal sequence, not just a summary.
  h=raw[raw.setting==s];truth=None
  for orient,v in h.groupby('orientation'):
   z=v.sort_values('t_s')[['t_s','K','Pnet','Pact','Pdrag','heat','entropy']].reset_index(drop=True)
   if truth is None:truth=z
   else:assert truth.equals(z)
  cols=['B_re','B_im','B_abs'];A=(ordered[cols].to_numpy()-p[cols].to_numpy(dtype=float))/(float(p.Pc_W)*float(p.T_observation_s))
  sig=np.linalg.svd(A,compute_uv=False);relative=sig[-1]/sig[0] if sig[0]>0 else 0
  # If coefficients c have Euclidean norm 1, ||A c||_2 >= sigma_min(A).
  # At least one of the four comparisons differs by >= sigma_min/2 in normalized units.
  for ix in itertools.combinations(range(4),3):
   detrows.append(dict(setting=s,rows=';'.join(ordered.index[list(ix)]),determinant=float(np.linalg.det(A[list(ix)]))))
  rows.append(dict(setting=s,dt_s=float(p.dt_s),period_s=float(p.period_s),mass_kg=float(p.mass_kg),gamma_kg_s=float(p.gamma_kg_s),sigma_max=sig[0],sigma_mid=sig[1],sigma_min=sig[2],relative_smallest=relative,rank_1e_10=int(np.sum(sig>1e-10)),lower_any_unit_linear_difference=sig[2]/2,lower_any_unit_linear_difference_J_nat=sig[2]/2*float(p.Pc_W)*float(p.T_observation_s)))
 r=pd.DataFrame(rows);r.to_csv(out/'rang_compensation.csv',index=False);pd.DataFrame(detrows).to_csv(out/'determinants_compensation.csv',index=False)
 # The stored raw reference is exact sampled data; integration may have finite error. A numerical rank tolerance is openly stated.
 meta={'source_experience_sha256':hashlib.sha256((src/'experience_direction.csv').read_bytes()).hexdigest(),'source_raw_sha256':hashlib.sha256((src/'trajectoires_synthetiques.parquet').read_bytes()).hexdigest(),'settings':len(r),'rank3_count':int((r.rank_1e_10==3).sum()),'rank_tolerance':1e-10,'min_sigma3_full_rank':float(r.loc[r.rank_1e_10==3,'sigma_min'].min()),'limits':'fixed coefficients on integrated Re b, Im b and modulus, arbitrary function of declared identical scalar histories; numerical rank, not universal nonlinear exclusion'};(out/'manifest_compensation.json').write_text(json.dumps(meta,indent=2));print(json.dumps(meta,indent=2));print(r.to_string(index=False))
 fig,ax=plt.subplots(figsize=(10,5));ax.semilogy(r.setting,r.sigma_max,'o-',label='s₁');ax.semilogy(r.setting,r.sigma_mid,'s-',label='s₂');ax.semilogy(r.setting,np.maximum(r.sigma_min,1e-16),'^-',label='s₃');ax.axhline(1e-10,ls='--',color='gray',label='tolérance numérique');ax.set(xlabel='Configuration de l’expérience précédente',ylabel='Valeurs singulières (normalisées)',title='Peut-on conserver une combinaison affine mixte ?');ax.legend();ax.grid(alpha=.2);fig.tight_layout();fig.savefig(out/'02_compensation.png',dpi=150);plt.close(fig)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--source',type=Path,default=DEFAULT);p.add_argument('--out',type=Path,default=HERE/'resultats');a=p.parse_args();run(a.source,a.out)
