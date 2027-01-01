"""Witness: same sampled kinetic state, zero resultant power, same β/Θ/b, but straight or circular.
Also repeats on the null-flux kinetic manifold. Strictly synthetic, no data altered.
"""
import argparse,importlib.util,json
from pathlib import Path
import numpy as np,pandas as pd
p=argparse.ArgumentParser();p.add_argument('--stable',type=Path,required=True);p.add_argument('--out',type=Path,default=Path(__file__).parent);a=p.parse_args()
sp=importlib.util.spec_from_file_location('stable',a.stable); st=importlib.util.module_from_spec(sp);sp.loader.exec_module(st)
rows=[]; raw=[]
m=12.
for h in (.1,.05,.025):
    t=np.arange(0,10+h/2,h)
    for v in (.5,1.,2.2):
        for k in (0,1,3,8,15):
            w=2*np.pi*k/st.W
            if w*h>=np.pi:continue
            if k==0: pos=np.stack([v*t,np.zeros_like(t),np.zeros_like(t)],axis=-1);F=0.
            else:
                R=v*h/np.sin(w*h);pos=np.stack([R*np.cos(w*t),R*np.sin(w*t),np.zeros_like(t)],axis=-1)
                F=2*m*v/h*np.tan(w*h/2)
            if k==0:
                # Generate a truly constant sampled speed, not the slightly oscillatory float product.
                from decimal import Decimal
                step=Decimal(str(v))*Decimal(str(h)); s=10**max(0,-step.as_tuple().exponent)
                I=np.stack([np.arange(len(t),dtype=object)*int(step*s),np.zeros(len(t),dtype=object),np.zeros(len(t),dtype=object)],axis=-1)
            else: I,s=st.integer_positions(pos)
            q=st.pipeline(I,s,h);mask=q['history']&(t>=2*st.W+h)&(t<t[-1]-h)&(q['S']>0)
            beta=np.asarray(q['beta'][mask],complex);th=np.asarray(q['Theta'][mask],float); X=np.asarray(q['X'][mask],float); A=np.asarray(q['A'][mask],float)
            P=m*np.sum(X*A,axis=1);F_obs=m*np.linalg.norm(A,axis=1);Kc=.5*m*np.sum(X**2,axis=1)
            expected=np.log((np.e+v)/(np.e+1.))
            err_beta=float(np.max(abs(beta-expected)))
            assert err_beta<1e-10,(h,v,k,err_beta)
            assert np.max(abs(np.exp(1j*th)-1))<1e-10,(h,v,k)
            rows.append(dict(h=h,v=v,k=k,Kc_target=.5*m*v*v,Kc_mean=Kc.mean(),F_expected=F,F_mean=F_obs.mean(),max_abs_P=float(abs(P).max()),
                             beta_mean_re=beta.mean().real,beta_mean_im=beta.mean().imag,max_abs_beta=float(abs(beta).max()),beta_analytic_err=err_beta,
                             theta_circle_mean=float(np.angle(np.mean(np.exp(1j*th)))),n=len(Kc)))
            raw.append(pd.DataFrame(dict(h=h,v=v,k=k,t=t[mask],Kc=Kc,F=F_obs,P=P,beta_re=beta.real,beta_im=beta.imag,theta=th,b_re=st.PC*beta.real,b_im=st.PC*beta.imag)))
tab=pd.DataFrame(rows);data=pd.concat(raw,ignore_index=True)
tab.to_csv(a.out/'straight_circle_summary.csv',index=False);data.to_csv(a.out/'straight_circle_raw.csv.gz',index=False,compression={'method':'gzip','mtime':0})
print(tab.to_string(index=False));print(json.dumps(dict(rows=len(tab),points=len(data),max_beta_err=float(tab.beta_analytic_err.max()),max_force_N=float(tab.F_mean.max()),
null_beta_max=float(tab[tab.v==1].max_abs_beta.max()),null_force_max=float(tab[tab.v==1].F_mean.max())),indent=2))
