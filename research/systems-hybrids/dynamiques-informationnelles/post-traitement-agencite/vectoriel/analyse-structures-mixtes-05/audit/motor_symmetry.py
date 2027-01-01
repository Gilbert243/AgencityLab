"""Counterexample to mixed voltage/current relations under genuine simulator parameter change.
Changes are confined to imported in-memory model constants; repository unchanged."""
from pathlib import Path
import argparse,importlib.util,sys,hashlib,json
import numpy as np,pandas as pd
HERE=Path(__file__).resolve().parent
def main():
 p=argparse.ArgumentParser();p.add_argument('--simulation',type=Path,required=True);p.add_argument('--stable',type=Path,required=True);p.add_argument('--out',type=Path,default=HERE/'resultats');a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
 sys.path.insert(0,str(a.simulation.parent.resolve()))
 sp=importlib.util.spec_from_file_location('actual_campaign',a.simulation);c=importlib.util.module_from_spec(sp);sp.loader.exec_module(c)
 sp=importlib.util.spec_from_file_location('stable',a.stable);st=importlib.util.module_from_spec(sp);sp.loader.exec_module(st)
 r0,k0,u0=c.M.R,c.M.k,c.M.Umax
 groups=[];raw=[];baseline={}
 ratio_fields={'voltage_motor_V':1,'current_motor_A':-1,'back_emf_V':1,'resistance_ohm':2}
 for seed in [901,1901]:
  for name in ['Short','Explorer','JERPAT-9']:
   for lam in [1.,.25,.5,2.,4.]:
    c.M.R=r0*lam*lam;c.M.k=k0*lam;c.M.Umax=u0*lam
    city=c.City();traffic=c.Traffic(city,seed,.05,90,count=25)
    _,rows=c.simulate(city,traffic,name,seed,.05,90,sample=.5)
    df=pd.DataFrame(rows)
    I,scale=st.integer_positions(df[['x_m','y_m','z_m']].to_numpy());res=st.pipeline(I,scale,.5)
    df['b_re_W_nat']=res['b'].real.astype(float);df['b_im_W_nat']=res['b'].imag.astype(float);df['b_abs_W_nat']=abs(res['b']).astype(float);df['Theta']=res['Theta'].astype(float)
    if lam==1:baseline[seed,name]=df.copy()
    ref=baseline[seed,name]
    errs={}
    for k in df:
     x=df[k];y=ref[k]
     target=y*lam**ratio_fields[k] if k in ratio_fields else y
     if pd.api.types.is_numeric_dtype(x):errs[k]=float(np.nanmax(abs(x-target))) 
     else:errs[k]=int((x!=target).sum())
    report=dict(seed=seed,robot=name,lambda_factor=lam,n=len(df),max_invariant_error=max(errs[k] for k in errs if k not in ratio_fields),max_covariant_error=max(errs[k] for k in ratio_fields),max_agencity_error=max(errs[k] for k in ['b_re_W_nat','b_im_W_nat','b_abs_W_nat','Theta']),whole_record_identical_after_known_rescaling=bool(max(errs.values())==0))
    groups.append(report)
    raw.append(df[['t_s','voltage_motor_V','current_motor_A','resistance_ohm','back_emf_V','motor_force_N','turn_torque_N_m','power_mechanical_W','power_electric_W','power_joule_W','temperature_K','battery_J','entropy_production_J_K','kinetic_translation_J','b_re_W_nat','b_im_W_nat','b_abs_W_nat','Theta']].assign(seed=seed,robot=name,lambda_factor=lam))
    print(report,flush=True)
 c.M.R=r0;c.M.k=k0;c.M.Umax=u0
 tab=pd.DataFrame(groups);tab.to_csv(a.out/'simulateur_symetrie.csv',index=False)
 allrows=pd.concat(raw,ignore_index=True);allrows.to_csv(a.out/'simulateur_symetrie_brut.csv.gz',index=False,compression={'method':'gzip','mtime':0})
 summary=dict(simulator_sha256=hashlib.sha256(a.simulation.read_bytes()).hexdigest(),motor_sha256=hashlib.sha256((a.simulation.parent/'moteur.py').read_bytes()).hexdigest(),stable_sha256=hashlib.sha256(a.stable.read_bytes()).hexdigest(),scenarios=len(tab),rows=len(allrows),max_invariant_error=float(tab.max_invariant_error.max()),max_covariant_error=float(tab.max_covariant_error.max()),max_agencity_error=float(tab.max_agencity_error.max()),exact_scenarios=int(tab.whole_record_identical_after_known_rescaling.sum()),parameters=dict(R_ohm=r0,k_Nm_per_A=k0,Umax_V=u0),scope='Actual archived closed-loop simulator executed with parameters scaled jointly; no hardware experiments; changing source voltage limit is part of the transformation.')
 assert tab.max_invariant_error.max()<1e-10 and tab.max_covariant_error.max()<1e-10 and tab.max_agencity_error.max()<1e-10,summary
 (a.out/'manifest_symetrie.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
