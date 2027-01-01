"""Force and kinetic partition collisions of uniform helices at exactly fixed total centered Kc."""
import argparse,importlib.util
from pathlib import Path
import numpy as np,pandas as pd
p=argparse.ArgumentParser();p.add_argument('--stable',type=Path,required=True);p.add_argument('--out',type=Path,default=Path(__file__).parent);a=p.parse_args()
sp=importlib.util.spec_from_file_location('st',a.stable);st=importlib.util.module_from_spec(sp);sp.loader.exec_module(st)
m=12.;h=.025; Vtotal=2.2;t=np.arange(0,10+h/2,h);rows=[]
for k in (1,4,10,15):
 for frac in (.01,.1,.25,.5,.75,.9,.99,1.):
  w=2*np.pi*k/st.W;vperp=Vtotal*np.sqrt(frac);vz=Vtotal*np.sqrt(1-frac);R=h*vperp/np.sin(w*h)
  pos=np.stack([R*np.cos(w*t),R*np.sin(w*t),vz*t],axis=-1);I,sc=st.integer_positions(pos);q=st.pipeline(I,sc,h)
  valid=q['history']&(t>=2*st.W+h)&(t<t[-1]-h)&(q['S']>0)
  X=np.asarray(q['X'][valid],float);A=np.asarray(q['A'][valid],float);Kc=.5*m*np.sum(X*X,axis=1);F=m*np.linalg.norm(A,axis=1)
  beta=np.asarray(q['beta'][valid],complex);th=np.asarray(q['Theta'][valid],float)
  target=np.log((np.e+Vtotal)/(np.e+1))
  assert np.max(np.abs(beta-target))<1e-10
  assert np.max(abs(np.exp(1j*th)-1))<1e-10
  rows.append(dict(k=k,frac=frac,Kc_mean=Kc.mean(),F_mean=F.mean(),max_beta_err=np.max(abs(beta-target)),max_theta_err=np.max(abs(np.exp(1j*th)-1)),beta_re=beta.mean().real,beta_im=beta.mean().imag,max_power=np.max(abs(m*np.sum(X*A,axis=1))),n=len(F)))
df=pd.DataFrame(rows);df.to_csv(a.out/'helix_degenerate.csv',index=False);print(df.to_string(index=False))
