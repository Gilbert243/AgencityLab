"""Coefficient-free structural orbit checks and explicitly controlled resistance witness."""
from pathlib import Path
import argparse, importlib.util, json,sys, math
import numpy as np, pandas as pd
HERE=Path(__file__).resolve().parent
PC=6.
def main():
 p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--simulation',type=Path,required=True);p.add_argument('--stable',type=Path,required=True);p.add_argument('--out',type=Path,default=HERE/'resultats');a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
 d=pd.read_parquet(a.source,columns=['campagne','b_re_W_nat','b_im_W_nat','b_abs_W_nat','Theta','orientation_defined','power_electric_W','power_mechanical_W','power_joule_W'])
 # Examples of exact-looking weighted mixed balances which add no information whatsoever.
 r=(d.power_electric_W-d.power_mechanical_W-d.power_joule_W)/PC
 out=[]
 for label,w in [('beta_re',d.b_re_W_nat/PC),('beta_im',d.b_im_W_nat/PC),('abs_beta',d.b_abs_W_nat/PC),('sinTheta',np.sin(d.Theta)),('cosTheta',np.cos(d.Theta))]:
  for campaign,idx in d.groupby('campagne').groups.items():
   i=idx[d.orientation_defined.loc[idx].to_numpy()] if 'Theta' in label else idx
   v=(r*w).loc[i]
   out.append(dict(agency_weight=label,campagne=campaign,n=len(v),max_abs=float(abs(v).max()),rms=float(np.sqrt(np.mean(v*v)))))
 pd.DataFrame(out).to_csv(a.out/'identites_mixtes_heritees.csv',index=False)
 # Use existing physics method for imposed steady translation, same drag/load and constant reference.
 # No full route simulator: given current and torque, source avoids voltage/energy saturation deliberately.
 sys.path.insert(0,str(a.simulation.parent.resolve()))
 sp=importlib.util.spec_from_file_location('motor_model',a.simulation);m=importlib.util.module_from_spec(sp);sys.modules[sp.name]=m;sp.loader.exec_module(m)
 sp=importlib.util.spec_from_file_location('stable',a.stable);st=importlib.util.module_from_spec(sp);sp.loader.exec_module(st)
 M=m.M;r0=M.R;u0=M.Umax;Emax0=M.Emax;E00=M.E0
 M.Emax=1e8;M.E0=5e7;M.Umax=36.
 q=2.;drag=1.;load=1.;h=.05;duration=20.;k=M.k
 # Analytically the target motor force = load+drag*q =3 N, so i=(3)/(2k/r) constant.
 raw=[];tab=[]
 for R in [.3,.6,1.2,2.4,4.8,9.6]:
  M.R=R;robot=m.Robot(m.World(1),'Short',901,h);pos=0.;qnow=q;positions=[pos];states=[]
  for j in range(round(duration/h)):
   qnow,dx,hit=robot.physics(h,qnow,q,drag,load,1e100,False);assert not hit
   pos+=dx;positions.append(pos)
   states.append(dict(t_s=(j+1)*h,R_ohm=R,force_N=robot.last['F'],current_A=robot.last['i'],voltage_V=robot.last['U'],power_mec_W=robot.last['Pmech'],power_elec_W=robot.last['Pelec'],power_joule_W=robot.last['Pjoule'],temperature_K=robot.T,entropy_J_K=robot.entropy))
  # The positions remain those of the prescribed steady solution up to floating point. Evaluate an
  # exact decimal representation of that common solution, not rounded noisy samples (derivative near zero variance).
  # This is a distinct prediction under ideal steady assumptions, not certification of a perturbed history.
  tt=np.arange(len(positions),dtype=object)
  I=np.stack([tt,0*tt,0*tt],axis=-1) # step=q*h=.1 exact; scale=10
  p_st=st.pipeline(I,10,h);idx=p_st['history'] & (np.arange(len(I))<len(I)-1)
  assert np.max(np.abs(np.array(positions)-np.arange(len(positions))*q*h))<1e-11
  z=pd.DataFrame(states)
  tab.append(dict(R_ohm=R,position_model_error_m=float(np.max(np.abs(np.array(positions)-np.arange(len(positions))*q*h))),final_temperature_K=robot.T,final_entropy_J_K=robot.entropy,mean_Pe_W=z.power_elec_W.mean(),mean_Pm_W=z.power_mec_W.mean(),mean_Pj_W=z.power_joule_W.mean(),mean_voltage_V=z.voltage_V.mean(),mean_current_A=z.current_A.mean(),mean_b_re_W_nat=float(p_st['b'][idx].real.mean()),mean_b_im_W_nat=float(p_st['b'][idx].imag.mean()),mean_Theta_rad=float(p_st['Theta'][idx].mean()),K_J=.5*M.m*q*q))
  raw.append(z)
 M.R=r0;M.Umax=u0;M.Emax=Emax0;M.E0=E00
 tab=pd.DataFrame(tab);tab.to_csv(a.out/'contre_exemple_resistance.csv',index=False);pd.concat(raw).to_csv(a.out/'contre_exemple_resistance_brut.csv.gz',index=False,compression={'method':'gzip','mtime':0})
 print(tab.to_string(index=False))
 assert tab.mean_Pm_W.max()-tab.mean_Pm_W.min()<1e-12
 assert tab.mean_b_re_W_nat.nunique()==1
 assert tab.mean_Pj_W.max()/tab.mean_Pj_W.min()>30
 summary={'weighted_identities':len(out),'weighted_max_abs':max(x['max_abs'] for x in out),'resistance_witness_cases':len(tab),'resistance_witness_steps':sum(len(z) for z in raw),'max_position_deviation_m':float(tab.position_model_error_m.max()),'Pc_W':PC,'witness':'steady state mechanical translation prescribed, controlled force and same k; source large enough and no voltage clamp; ideal mathematical positions exactly represented for agencity (floating roundoff would cause spurious nonzero velocity variance)'}
 (a.out/'manifest_contre_exemples.json').write_text(json.dumps(summary,indent=2)+'\n');print(summary)
if __name__=='__main__':main()
