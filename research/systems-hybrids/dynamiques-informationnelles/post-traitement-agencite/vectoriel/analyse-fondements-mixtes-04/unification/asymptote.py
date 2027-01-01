"""Optional mathematical qualification of the formal Newtonian large-boost limit."""
from pathlib import Path
import argparse
import numpy as np, pandas as pd
from boost_covariance import load_pipeline,DEFAULT,apply_exact_boost,moments,LD,E
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--pipeline',type=Path,default=DEFAULT);p.add_argument('--out',type=Path,default=Path(__file__).parent/'resultats/asymptote.csv');a=p.parse_args()
 st=load_pipeline(a.pipeline);k=np.arange(-12,3,dtype=object);I=np.column_stack([k*k+k*k*k,2*k*k+k,3*k]);scale=100;dt=.5;i=12
 base=st.pipeline(I,scale,dt);m=moments(st,I,scale,dt,base);ix=i-2*m['n']+1
 rows=[]
 for n in [np.array(v,dtype=LD) for v in [(1,0,0),(0,1,0),(0,0,1),(-1,0,0)]]:
  rho=-float(n@m['Hv'][ix]/np.sqrt(m['L']*m['V'][ix]));theta0=np.arctan(rho)
  A=base['A'][i];R0=float(np.sqrt(1+(A@n)**2)/(E+np.sqrt(1+rho*rho)))
  for V in [1,10,100,1000,10000]:
   J,s=apply_exact_boost(I,scale,dt,np.asarray(V*n,dtype=int));q=st.pipeline(J,s,dt)
   R=float(np.exp(q['J'][i])/(V*st.TAU/st.AREF));theta=float(q['Theta'][i])
   rows.append(dict(direction=str(tuple(n.astype(int))),boost_m_s=V,theta_rad=theta,limit_theta_rad=theta0,theta_error_rad=abs(theta-theta0),normalized_exp_contrast=R,limit_normalized_exp_contrast=R0,relative_error=abs(R-R0)/R0))
 z=pd.DataFrame(rows);z.to_csv(a.out,index=False)
 f=z[z.boost_m_s==10000];assert f.relative_error.max()<.001 and f.theta_error_rad.max()<.001
 print(f.to_string(index=False))
