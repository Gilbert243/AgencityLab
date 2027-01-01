"""Ordered-pair audit, holding structure, reference, impulse, cadence, and stiffness fixed."""
import argparse,itertools
from pathlib import Path
import pandas as pd, json
p=argparse.ArgumentParser();p.add_argument('--out',required=True,type=Path);a=p.parse_args()
d=pd.read_csv(a.out/'scenarios.csv'); gk=['dt','m','reference_amp','reference_omega','impulse_N_s','k_over_m']
rows=[]
for key,g in d.groupby(gk):
 for x,y in itertools.combinations(g.sort_values('c_over_m').to_dict('records'),2):
  de=y['relative_feedback_extraction_J']-x['relative_feedback_extraction_J'];db=y['integral_b_deviation']-x['integral_b_deviation']
  rows.append({**dict(zip(gk,key)),'c1':x['c_over_m'],'c2':y['c_over_m'],'d_energy_J':de,'d_b_J_nat':db,'opposite':de*db<0,'b_decreased':db<-1e-8})
f=pd.DataFrame(rows);f.to_csv(a.out/'ordre_conditionnel.csv',index=False)
s=f.groupby(['dt','k_over_m']).agg(n=('d_b_J_nat','size'),neg=('b_decreased','sum'),incE=('d_energy_J',lambda x:(x>1e-8).sum()),opposite=('opposite','sum'),min_dB=('d_b_J_nat','min'),max_dB=('d_b_J_nat','max')).reset_index()
s.to_csv(a.out/'ordre_conditionnel_synthese.csv',index=False);print(s.to_string(index=False))
print(json.dumps({'pairs':len(f),'decreased':int(f.b_decreased.sum()),'opposite':int(f.opposite.sum())},indent=2))
