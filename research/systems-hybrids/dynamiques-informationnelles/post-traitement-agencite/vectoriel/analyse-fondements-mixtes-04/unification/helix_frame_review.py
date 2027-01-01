"""Independent Galilean contract test of the helix inversion.
No import of the proposing agent's estimator; derived identities are implemented here.
"""
from pathlib import Path
import argparse
import numpy as np,pandas as pd
from boost_covariance import load_pipeline,DEFAULT,apply_exact_boost,LD,E

def infer(beta,th,K,h,st):
    jj=np.real(beta*np.exp(-1j*th));d=st.TAU*np.sqrt(2*K/12)/st.AREF
    s=(E+d)*np.exp(-jj)-E;M=s*np.cos(th);O=s*np.sin(th)
    x=1-M;den=2*x-O*O
    lam=np.divide(x*x,den,out=np.full_like(x,np.nan),where=den>1e-12)
    phi=np.mod(np.arctan2(O/np.sqrt(np.maximum(lam,1e-30)),1-x/np.maximum(lam,1e-30)),2*np.pi)
    om=phi/st.W;n=round(st.W/h);tt=np.arange(n)*h
    z=np.exp(1j*om[:,None]*tt);C=np.sum(abs(z-z.mean(axis=1)[:,None])**2,axis=1);L=np.sum((tt-tt.mean())**2)
    ratio=lam*np.sin(om*h)**2*L/((1-lam)*h*h*C);frac=ratio/(1+ratio)
    ok=(den>1e-10)&(x>1e-10)&(lam>0)&(lam<1-1e-10)&(frac>0)&(frac<1)
    F=2*12*np.sqrt(2*K/12*frac)/h*np.tan(om*h/2)
    return lam,om,F,ok

def main(a):
 st=load_pipeline(a.pipeline); rows=[]
 for h in [.1,.025]:
    om=.8;vperp=2.2;vz=1.;r=vperp*h/np.sin(om*h);t=np.arange(0,10+h/2,h)
    pos=np.column_stack([r*np.cos(om*t),r*np.sin(om*t),vz*t])
    I,sc=st.integer_positions(pos);base=st.pipeline(I,sc,h)
    mask=base['history']&(t>=2*st.W+h)&(t<t[-1]-h)
    F0=12*np.linalg.norm(np.asarray(base['A'][mask],float),axis=1)
    for c in [ (0,0,j) for j in (-3,-1,0,1,2,4)]+[(j,0,0) for j in (1,2,3)]:
        J,s=apply_exact_boost(I,sc,h,c);q=st.pipeline(J,s,h)
        vel=q['X'][mask]*st.AREF/st.TAU;acc=q['A'][mask]*st.AREF/st.TAU**2;K=12*np.sum(vel*vel,axis=1)/2
        force=12*np.sqrt(np.sum(acc*acc,axis=1));beta=q['beta'][mask];th=q['Theta'][mask]
        assert np.max(abs(force-F0))<1e-9
        ll,ww,ff,ok=infer(beta,th,K,h,st)
        rel=np.abs(ff[ok]-force[ok])/force[ok];current='axial' if c[0]==0 else 'transverse'
        if current=='axial' and c[2]!=1:
            assert ok.all() and np.max(rel)<1e-8, (c,ok,rel)
        if current=='axial' and c[2]==1:
            assert not ok.any()
            # Explicitly separate model contract: for known circle, use theta and Kc directly.
            circle_om=np.mod(th,2*np.pi)/st.W
            circle_F=2*12*np.sqrt(2*K/12)/h*np.tan(circle_om*h/2)
            assert np.max(abs(circle_F-force))<1e-8
        else: circle_F=np.full(len(force),np.nan)
        rows.append({'h':h,'boost':str(c),'family':current,'n':len(force),'K_mean_J':float(K.mean()),'beta_mean_re':float(beta.mean().real),'beta_mean_im':float(beta.mean().imag),'theta_circular_mean_rad':float(np.angle(np.mean(np.exp(1j*th)))),'force_true_N':float(force.mean()),'force_invariance_max_N':float(np.max(abs(force-F0))),'helix_inverse_valid':int(ok.sum()),'helix_inverse_force_error_p95_pct':float(np.quantile(rel,.95)*100) if ok.any() else None,'circle_force_error_max_N':float(np.max(abs(circle_F-force))) if c==(0,0,1) else None})
 z=pd.DataFrame(rows);z.to_csv(a.out,index=False);print(z.to_string(index=False))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--pipeline',type=Path,default=DEFAULT);p.add_argument('--out',type=Path,default=Path(__file__).parent/'resultats/helix_frame_review.csv');main(p.parse_args())
