"""Free conservative oscillator : a witness against proportional positive lower cost.
The natural frequency is chosen once; no parameters of agencity changed.
"""
import argparse, importlib.util, json
from pathlib import Path
import numpy as np
from scipy.integrate import trapezoid
import pandas as pd
P=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--stable',required=True,type=Path);a=ap.parse_args()
s=importlib.util.spec_from_file_location('stable',a.stable);st=importlib.util.module_from_spec(s);s.loader.exec_module(st)
rows=[]
for T in (5.,10.,20.):
 for dt in (.1,.05,.025):
  m=2.; A=.6; w=2*np.pi/T; k=m*w*w
  t=np.arange(round(4*T/dt)+3)*dt;x=A*np.sin(w*t); v=A*w*np.cos(w*t); accel=-w*w*x
  pos=np.c_[x,np.zeros_like(x),np.zeros_like(x)]
  I,scale=st.integer_positions(np.round(pos,12));p=st.pipeline(I,scale,dt)
  b=np.asarray(p['b'],complex); E=.5*m*v*v+.5*k*x*x
  # Motor disconnected (i=0), viscous damping absent, adiabatic ideal spring and mass.
  # All work occurs between mechanical energy stores.
  valid=slice(round(3*T/dt),round(4*T/dt)+1);assert p['history'][valid].all()
  mod=trapezoid(abs(b[valid]),t[valid])
  assert max(abs(m*accel+k*x))<1e-14
  assert np.ptp(E)<1e-14 and mod>0.1
  rows.append(dict(period_s=T,dt_s=dt,spring_N_m=k,energy_J=float(E.mean()),max_energy_spread_J=float(np.ptp(E)),integrated_b_mod_J_nat=mod,mean_b_mod_W_nat=mod/T,max_b_mod_W_nat=float(abs(b[valid]).max()),thermal_entropy_J_K=0.0,thermal_power_W=0.0))
pd.DataFrame(rows).to_csv(P/'resultats/oscillateurs_conservatifs.csv',index=False)
print(pd.DataFrame(rows).to_string(index=False))
