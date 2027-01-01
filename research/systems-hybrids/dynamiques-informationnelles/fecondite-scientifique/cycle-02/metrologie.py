"""Analytic stress test of one-point calibration, no new definition of b.
Identical step amplitude, reference time 1 s, same characteristic Pc=5 W.
Mechanical Kelvin-Voigt, electrical RC, thermal Newton exchange share reduced ODE.
All formula values exact in continuous theory for fully post-step adjacent windows.
"""
import numpy as np
from scipy.optimize import brentq
import pandas as pd
from pathlib import Path
P=Path(__file__).resolve().parent
def q(rate,t):return -np.expm1(-rate*t)
def D(rate,t):
    v=rate*np.exp(-rate*t);a=-rate*v
    return np.hypot(v,a*v)
def flux(rate,t,pc=5):
    # On adjacent post-step windows, q_new is positively affine in q_old;
    # q_new is negatively affine in X_old. Thus CRM M=1, O=-1, S=sqrt(2).
    s=np.sqrt(2)
    return pc*np.log((np.e+D(rate,t))/(np.e+s))*(1-1j)/s
slow=.5
fast=brentq(lambda r:D(r,1)-D(slow,1),1.1,5,xtol=1e-14)
assert abs(flux(slow,1)-flux(fast,1))<1e-12
rows=[]
for name,rate in [('lent',slow),('rapide',fast)]:
 for t in (.5,1,2,3):
    v=rate*np.exp(-rate*t);x=q(rate,t);b=flux(rate,t)
    rows.append(dict(systeme=name,rate_s_inv=rate,damping_N_s_m=1/rate,resistance_ohm=1/rate,
                     thermal_conductance_W_K=rate,t_s=t,position_m=x,voltage_V=x,delta_T_K=x,
                     input_work_mech_J=x,storage_mech_J=.5*x*x,input_work_elec_J=x,storage_elec_J=.5*x*x,
                     heat_input_J=x,instant_input_power_W=v,b_re_W_nat=b.real,b_im_W_nat=b.imag,
                     reached_target_0_6=x>=.6))
pd.DataFrame(rows).to_csv(P/'resultats.csv',index=False)
print(pd.DataFrame(rows).to_string(index=False))
