"""Cost of acquiring and holding a confirmed constant-motion agencity target."""
from pathlib import Path
import importlib.util, argparse, math, json, hashlib
from decimal import Decimal
import numpy as np
import pandas as pd
from scipy.integrate import quad
HERE=Path(__file__).resolve().parent
def load(p):
 s=importlib.util.spec_from_file_location('stable',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def t_acc(v,m,F,g):
 return m*v/F if g==0 else -m/g*math.log1p(-g*v/F) if g*v<F else math.inf
def solve(v,m,F,g,L):
 t=t_acc(v,m,F,g)
 if not math.isfinite(t):return t,*([math.inf]*4)
 speed=lambda s:F*s/m if g==0 else -F/g*math.expm1(-g*s/m)
 x=quad(speed,0,t,epsabs=1e-10)[0];d=quad(lambda s:g*speed(s)**2,0,t,epsabs=1e-10)[0]
 work=F*x;K=.5*m*v*v
 assert abs(work-K-d)<1e-7*max(1,work)
 return t,x+v*L,work+g*v*v*L,K,d+g*v*v*L
def run(st,out):
 out.mkdir(exist_ok=True,parents=True)
 e=math.e;pc=float(st.PC);w=float(st.W)
 rows=[]; qchecks=[]
 for vstr in ['0','0.001','0.01','0.1','0.5','0.9','1','1.1','2','4']:
  v=float(vstr);expected=0 if v==0 else pc*math.log((e+v)/(e+1))
  for dtstr in ['0.1','0.05','0.025','0.0125']:
   dt=float(dtstr); n=round(w/dt);q=np.array([str(Decimal(vstr)*Decimal(dtstr)*j) for j in range(2*n+4)]).reshape(-1,1)
   I,sc=st.integer_positions(q);p=st.pipeline(I,sc,dt);b=complex(p['b'][-2]);err=abs(b-expected);assert err<1e-14
   qchecks.append(dict(v=v,dt=dt,b_re=b.real,b_im=b.imag,Theta=float(p['Theta'][-2]),expected=expected,error=err))
  for m in [1.,12.,24.]:
   for F in [.5,4.,12.]:
    for gamma in [0.,.25,1.,2.]:
     for L in [5.05,10.05,20.05]:
      T,X,W,K,D=solve(v,m,F,gamma,L)
      rows.append(dict(v=v,m_kg=m,F_N=F,gamma_N_s_m=gamma,hold_s=L,b_re_W_nat=expected,b_abs_W_nat=abs(expected),reachable=math.isfinite(T),Ta_s=T,duration_s=T+L,distance_m=X,work_J=W,kinetic_J=K,dissipation_J=D,hold_W=gamma*v*v))
 pd.DataFrame(qchecks).to_csv(out/'pipeline_checks.csv',index=False)
 d=pd.DataFrame(rows);d.to_csv(out/'cost_grid.csv',index=False)
 # Compare independent analytic trajectories obeying force cap: linear ramp over available time (not optimized).
 ctr=[]
 for v in [.1,.5,1.,2.]:
  for m in [1.,12.,24.]:
   for F in [4.,12.]:
    for g in [0.,.25,1.]:
     t,dist,work,K,diss=solve(v,m,F,g,5.05)
     if not math.isfinite(t):continue
     for slack in [1.,2.,5.]:
      T=max(t,1e-9)*slack
      frem=m*v/T+g*v
      if frem>F*(1+1e-12):continue
      Wlinear=K+g*v*v*T/3+g*v*v*5.05
      assert Wlinear+1e-10>=work
      ctr.append(dict(v=v,m=m,F=F,gamma=g,T=T,linear_peak_force=frem,linear_work=Wlinear,optimal_work=work,work_gap=Wlinear-work))
 pd.DataFrame(ctr).to_csv(out/'comparison.csv',index=False)
 s=dict(pipeline_cases=len(qchecks),max_b_error=max(x['error'] for x in qchecks),cases=len(d),reachable=int(d.reachable.sum()),inaccessible=int((~d.reachable).sum()),comparisons=len(ctr),min_work_gap=min(x['work_gap'] for x in ctr),lower_endpoint_W_nat=pc*math.log(e/(e+1)),source='fixed stable implementation; analytical benign particle')
 (out/'manifest.json').write_text(json.dumps(s,indent=2));print(json.dumps(s,indent=2))
 import matplotlib;matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 vs=np.linspace(.0001,3.999,400);bs=pc*np.log((e+vs)/(e+1))
 fig,ax=plt.subplots(1,2,figsize=(10,4))
 for g in [0,.25,1.]:
  vv=np.array([solve(v,12,4,g,5.05)[2] for v in vs]);ax[0].plot(bs,vv,label=f'γ={g}')
 ax[0].set(xlabel='b réel (W·nat)',ylabel='Travail minimal (J)',title='Préparer + 5.05 s de plateau');ax[0].legend()
 ax[1].plot(abs(bs[vs<1]),6*vs[vs<1]**2,label='b négatif');ax[1].plot(abs(bs[vs>=1]),6*vs[vs>=1]**2,label='b positif');ax[1].set(xlabel='|b| (W·nat)',ylabel='Énergie cinétique (J)',title='Deux branches distinctes, même module');ax[1].legend();fig.tight_layout();fig.savefig(out/'cost.png',dpi=150);plt.close(fig)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--stable',required=True,type=Path);p.add_argument('--out',default=HERE/'resultats',type=Path);a=p.parse_args();run(load(a.stable),a.out)
