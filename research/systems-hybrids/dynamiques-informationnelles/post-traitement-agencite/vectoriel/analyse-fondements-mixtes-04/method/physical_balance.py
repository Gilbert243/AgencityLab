"""Stress test of a *nonzero* mechanical b without any reversal discrepancy.

The same circular solution supports either no drive/dissipation or an externally driven,
isothermally dissipative oscillator; no attempt to calculate total multi-substrate b.
"""
from pathlib import Path
import argparse
import numpy as np,pandas as pd
from test_reversal import load_stable,DEFAULT
def run(st,out):
    rows=[]
    for E in [18.,24.]:
      for dt in [.05,.025,.0125]:
        period=4.;om=2*np.pi/period;m=12.
        t=np.arange(round(24/dt)+1)*dt;i=np.flatnonzero((t>=10)&(t<14-1e-10));q=np.sqrt(E/(m*om**2))*np.column_stack((np.cos(om*t),np.sin(om*t),0*t))
        v=np.sqrt(E/m)*np.column_stack((-np.sin(om*t),np.cos(om*t),0*t))
        K=m*np.sum(v*v,axis=1)/2;U=m*om**2*np.sum(q*q,axis=1)/2
        I,sc=st.integer_positions(np.char.mod('%.14f',q));f=st.pipeline(I,sc,dt);r=st.pipeline(I[::-1],sc,dt)
        bf=f['b'][i];br=r['b'][len(t)-1-i];delta=float(np.sqrt(np.mean((abs(bf)-abs(br))**2)))
        for gamma in [0.,1.,5.]:
            # m qddot = -m om^2 q - gamma v + F_drive; F_drive = gamma v.
            drive=gamma*v;drag=-gamma*v;assert np.array_equal(drive+drag,0*drag)
            power=np.sum(drive*v,axis=1);heat=-np.sum(drag*v,axis=1)
            work=float(power[i].sum()*dt);Q=float(heat[i].sum()*dt);T0=293.15
            assert abs(work-Q)<1e-12
            assert abs(work-gamma*E/m*period)<1e-12
            rows.append(dict(E_J=E,dt_s=dt,gamma_kg_s=gamma,period_s=period,K_mean_J=float(K[i].mean()),U_mean_J=float(U[i].mean()),energy_error_J=float(abs(K+U-E).max()),drive_work_J=work,heat_J=Q,entropy_J_K=Q/T0,b_mean_W_nat=float(abs(bf).mean()),A_module_rms_W_nat=delta,max_force_balance_N=float(np.max(abs(drive+drag)))))
    z=pd.DataFrame(rows);z.to_csv(out/'dissipative_circular_balance.csv',index=False);print(z[(z.dt_s==.0125)&(z.E_J==24)].to_string(index=False))
    assert (z.b_mean_W_nat>.1).all() and (z.A_module_rms_W_nat<1e-11).all()
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--stable',type=Path,default=DEFAULT);p.add_argument('--out',type=Path,default=Path(__file__).parent/'resultats');a=p.parse_args();run(load_stable(a.stable),a.out)
