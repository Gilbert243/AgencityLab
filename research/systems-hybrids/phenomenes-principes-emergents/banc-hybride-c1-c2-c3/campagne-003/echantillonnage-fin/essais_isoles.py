"""Reachable pair witnesses for C1 and sampled closed-loop response for C2.
Same model/commands, common stationary prehistory and independently imposed loads.
"""
import sys, math, json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import campagne_physique as phy
M=phy.Material()
CASES={'m':(1.,(0.,303.15,6.,-7.,0.,0.)),
       'th':(120.,(0.,303.15,6.,0.,-12.,0.)),
       'em':(5.,(0.,303.15,6.,0.,0.,.18))}
def sim(args):
    p,k,dt=args; horizon,env=CASES[k]; n=round(horizon/dt); sc=round(.1/dt)
    y=np.zeros(20);y[3:5]=303.15,6.; sample=[]
    for j in range(n):
        if j%sc==0:
            cmd=phy.controller(y,env,p,M);sample.append((j*dt,y[3]))
        # The perturbation is constant after an exactly stationary common history.
        a=phy.rhs(y,env,cmd,M); b=phy.rhs(y+dt*a/2,env,cmd,M);c=phy.rhs(y+dt*b/2,env,cmd,M);d=phy.rhs(y+dt*c,env,cmd,M)
        y+=dt*(a+2*b+2*c+d)/6
    sample.append((horizon,y[3]))
    gain=0 if p=='open' else (11 if p=='balanced_gain' else 10)
    A=math.exp(-1.5*.1/180); factor=A-gain/1.5*(1-A)
    eq=-12/(1.5+gain)
    err=max(abs(T-(303.15+eq*(1-factor**round(t/.1)))) for t,T in sample) if k=='th' else None
    return dict(program=p,component=k,dt_s=dt,horizon_s=horizon,p_kg_m_s=12*y[1],U_J=180*(y[3]-293.15),Q_C=10*y[4],i_A=y[2],b_before_W=0.,thermal_sample_tau_s=-.1/math.log(factor) if k=='th' else None,static_temperature_gain=1.5/(1.5+gain) if k=='th' else None,thermal_analytic_max_error_K=err)
if __name__=='__main__':
    tasks=[(p,k,dt) for p in phy.PROGRAMS for k in CASES for dt in (.01,.005)]
    with ProcessPoolExecutor(max_workers=6) as pool: rows=list(pool.map(sim,tasks))
    data=pd.DataFrame(rows)
    refs=data[data.program=='open'].set_index(['component','dt_s'])
    for j,row in data.iterrows():
        trad={'m':('p_kg_m_s',12),'th':('U_J',180*303.15),'em':('Q_C',10)}
        col,den=trad[row.component];delta=row[col]-refs.loc[(row.component,row.dt_s),col]
        data.loc[j,'delta_vs_open']=delta
        data.loc[j,'reachable_pair_rhs_W']=delta**2/(2*den*row.horizon_s)
    assert data[data.component=='th'].thermal_analytic_max_error_K.max()<1e-8
    data['C2_rhs_rate_W']=180*abs(1/data.thermal_sample_tau_s-1/120)
    data['C2_rhs_gain_W']=1.5*abs(1-data.static_temperature_gain)
    data.to_csv('resultats/essais_isoles.csv',index=False)
