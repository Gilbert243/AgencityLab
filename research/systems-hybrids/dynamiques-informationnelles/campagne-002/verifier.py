"""Contrôles post-exécution, sans modifier les observations."""
import json,pathlib,numpy as np,pandas as pd,hashlib
from moteur import NAMES
def main():
 p=pathlib.Path('resultats');cfg=json.loads((p/'configuration.json').read_text());tests=[]
 def test(name,passed,detail):tests.append(dict(test=name,passed=bool(passed),detail=detail))
 for seed in cfg['seeds']:
  folder=p/f'graine_{seed}';witness=None
  tr=np.load(folder/'trafic.npz');test(f'{seed}: trafic aligné',len(tr['t_s'])==7201 and tr['position_m'].shape==(7201,70,2),list(tr['position_m'].shape))
  for name in NAMES:
   df=pd.read_csv(folder/f'{name}.csv');num=df.select_dtypes(include='number');tag=f'{seed}/{name}'
   test(tag+' lignes, colonnes et temps',df.shape==(7201,64) and np.allclose(df.t_s,np.arange(7201)*.5,atol=1e-7,rtol=0),list(df.shape))
   test(tag+' valeurs finies',np.isfinite(num.to_numpy()).all(),int(num.isna().sum().sum()))
   test(tag+' source et bilan',df.battery_J.between(0,600000).all() and df.energy_balance_residual_J.abs().max()<.01,float(df.energy_balance_residual_J.abs().max()))
   test(tag+' cumul distance et contacts',df.distance_m.is_monotonic_increasing and df.contacts.is_monotonic_increasing,int(df.contacts.iloc[-1]))
   test(tag+' bilan contact',np.max(np.abs(df.obstacle_work_J-df.contact_delta_kinetic_J-df.contact_dissipation_J))<1e-7,float(np.max(np.abs(df.obstacle_work_J-df.contact_delta_kinetic_J-df.contact_dissipation_J))))
   if name=='Short':witness=(folder/f'{name}.csv').read_bytes()
   if name=='Long':test(tag+' témoin octet par octet',witness==(folder/f'{name}.csv').read_bytes(),'égalité')
 (p/'verification.json').write_text(json.dumps(tests,indent=2,ensure_ascii=False))
 print(sum(t['passed'] for t in tests),'/',len(tests))
 if not all(t['passed'] for t in tests):raise SystemExit(1)
if __name__=='__main__':main()
