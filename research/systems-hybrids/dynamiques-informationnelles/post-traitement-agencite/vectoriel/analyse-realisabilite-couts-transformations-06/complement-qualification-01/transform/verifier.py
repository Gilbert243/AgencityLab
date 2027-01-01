"""Prescribed benign parabolic motion; no modifications to historical agencity calculation."""
from pathlib import Path
import argparse, importlib.util, json, csv, math, hashlib
import numpy as np
p=argparse.ArgumentParser();p.add_argument('--stable',type=Path,required=True);p.add_argument('--out',type=Path,default=Path(__file__).parent/'resultats');a=p.parse_args()
a.out.mkdir(parents=True,exist_ok=True)
spec=importlib.util.spec_from_file_location('stable',a.stable);s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)
rows=[];max_err=0
for dt in (.1,.05,.025,.0125):
    T=5.0; t=np.arange(-round(T/dt)-2,3,dtype=np.int64)*dt;i=-3
    assert t[i]==0
    for r in (0.02,.05,.1,.2,.5,1,2):
        shape=np.column_stack([t,r*t*t]);I,sc=s.integer_positions(shape);v=s.pipeline(I,sc,dt)
        S=float(v['S'][i]);theta=float(v['Theta'][i]);D=float(v['D'][i])
        assert abs(D-1)<1e-12
        for J in (-.4,-.1,0.,.1,.4):
            # lambda required by the finite-time contrast at t=0. No fitting.
            lam=(math.e+S)*math.exp(J)-math.e
            if lam<=0:
                rows.append(dict(dt=dt,r=r,J_target=J,reachable=False,S=S,lambda_m_s=lam,theta_pred=theta))
                continue
            X,scale=s.integer_positions(shape*lam);res=s.pipeline(X,scale,dt)
            b=complex(res['b'][i]); th=float(res['Theta'][i])
            err=abs(b-6*J*complex(math.cos(theta),math.sin(theta)));max_err=max(max_err,err);assert err<1e-9
            for m in (3.,12.,48.):
                F=2*m*lam*r; K_initial=.5*m*lam**2*(1+4*r*r*T*T); K_final=.5*m*lam**2
                W=K_final-K_initial
                rows.append(dict(dt=dt,r=r,J_target=J,reachable=True,S=S,lambda_m_s=lam,theta_pred=theta,theta_actual=th,b_re=b.real,b_im=b.imag,b_abs=abs(b),b_error=err,m_kg=m,F_N=F,K_initial_J=K_initial,K_final_J=K_final,work_net_J=W,work_extracted_J=-W,peak_abs_power_W=4*m*lam**2*r*r*T,budget_F100_K200_ok=F<=100 and K_initial<=200))
cols=sorted(set().union(*(row.keys() for row in rows)))
with (a.out/'transformation.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
summary={'rows':len(rows),'reachable_rows':sum(r['reachable'] for r in rows),'unreachable_rows':sum(not r['reachable'] for r in rows),'max_b_error':max_err,'stable_sha256':hashlib.sha256(a.stable.read_bytes()).hexdigest()}
(a.out/'manifest.json').write_text(json.dumps(summary,indent=2)+'\n')
print(summary)
