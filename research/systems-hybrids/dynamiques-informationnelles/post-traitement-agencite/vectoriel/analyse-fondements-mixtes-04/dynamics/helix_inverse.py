"""Uniform helix inverse from β, Θ and total centered kinetic energy, at fixed theory parameters.
Target quantities have physical definitions; all trajectories are synthetic. Noise test holds K exact,
then separate variation with noisy central derivative. Compare classical phase from lagged positions.
"""
import argparse,importlib.util,json
from pathlib import Path
import numpy as np,pandas as pd
p=argparse.ArgumentParser();p.add_argument('--stable',type=Path,required=True);p.add_argument('--out',type=Path,default=Path(__file__).parent);a=p.parse_args()
sp=importlib.util.spec_from_file_location('stable',a.stable);st=importlib.util.module_from_spec(sp);sp.loader.exec_module(st)
m=12.;W=st.W
def infer(beta,theta,K,h):
    # Given exact inputs satisfying helix model, q = fraction of centered POSITION block variance.
    j=np.real(beta*np.exp(-1j*theta)); D=st.TAU*np.sqrt(2*K/m)/st.AREF
    s=(np.e+D)*np.exp(-j)-np.e
    x=1-s*np.cos(theta);y=s*np.sin(theta)
    den=2*x-y*y
    # Domain and conditioning, use no clipping to disguise incompatibility.
    ok=(x>1e-10)&(den>1e-10)
    lam=np.divide(x*x,den,out=np.full_like(x,np.nan),where=ok)
    ok&=(lam>0)&(lam<1.)
    cs=1-np.divide(x,lam,out=np.full_like(x,np.nan),where=ok)
    sn=np.divide(y,np.sqrt(lam),out=np.full_like(x,np.nan),where=ok)
    # Physical non-alias frequency stipulated in (0,2π/W), not inferred generally.
    phi=np.mod(np.angle(cs+1j*sn),2*np.pi);w=phi/W
    n=round(W/h); tt=np.arange(n)*h
    exp=np.exp(1j*w[:,None]*tt)
    C=np.sum(abs(exp-exp.mean(axis=1)[:,None])**2,axis=1);L=np.sum((tt-tt.mean())**2)
    # v_perp^2/v_parallel^2
    ratio=lam/(1-lam)*L*np.sin(w*h)**2/(h*h*C)
    frac=ratio/(1+ratio)
    vperp=np.sqrt(2*K/m*frac)
    F=2*m*vperp/h*np.tan(w*h/2)
    return lam,w,frac,F,ok
def evaluate(h,w,vperp,vz,noise):
    R=vperp*h/np.sin(w*h); t=np.arange(0,10+h/2,h)
    pos=np.stack([R*np.cos(w*t),R*np.sin(w*t),vz*t],axis=-1)
    if noise:pos=pos+np.random.default_rng(71).normal(0,noise,pos.shape)
    I,sc=st.integer_positions(pos);q=st.pipeline(I,sc,h)
    mask=q['history']&(t>=2*W+h)&(t<t[-1]-h)&(q['S']>0)
    beta=np.asarray(q['beta'][mask],complex);theta=np.asarray(q['Theta'][mask],float);K=.5*m*(vperp*vperp+vz*vz)
    v=np.asarray(q['X'][mask],float)*st.AREF/st.TAU;KK=.5*m*np.sum(v*v,axis=1)
    true_fraction=vperp*vperp/(vperp*vperp+vz*vz);Ftrue=2*m*vperp/h*np.tan(w*h/2)
    n=round(W/h);tt=np.arange(n)*h;u=np.exp(1j*w*tt);C=np.sum(abs(u-u.mean())**2);L=np.sum((tt-tt.mean())**2)
    true_lam=R*R*C/(R*R*C+vz*vz*L)
    l,wfit,fr,F,valid=infer(beta,theta,np.full(len(beta),K),h)
    l2,w2,fr2,F2,valid2=infer(beta,theta,KK,h)
    eligible=valid&np.isfinite(fr)&np.isfinite(F)
    # Classical comparator: directly fit rotated perpendicular centered blocks if axis known,
    # plus same measured K fraction. This is not a new information source; it uses full history.
    # Compare geometric lag phase of perpendicular positions over 2 blocks as a complex inner product.
    z=pos[:,0]+1j*pos[:,1]
    win=np.lib.stride_tricks.sliding_window_view(z,n); cent=win-win.mean(axis=-1)[:,None]
    classic=np.full(len(t),np.nan);classic[2*n-1:]=np.mod(np.angle(np.sum(cent[n:]*np.conj(cent[:-n]),axis=1)),2*np.pi)/W
    # Independent full-record estimator of pitch/force from first differences. Not used in infer.
    ww=classic[mask]
    def p95(err):return float(np.quantile(err[np.isfinite(err)],.95)) if np.isfinite(err).any() else None
    def mean(z):return float(np.nanmean(z)) if np.isfinite(z).any() else None
    out=dict(h=h,w=w,vperp=vperp,vz=vz,noise=noise,n=len(beta),true_lam=float(true_lam),true_K_fraction=float(true_fraction),
             true_F=float(Ftrue),valid=int(eligible.sum()),valid_K_noisy=int((valid2&np.isfinite(fr2)).sum()),
             p95_lambda_error=p95(abs(l-true_lam)),p95_w_error=p95(abs(wfit-w)),p95_frac_error=p95(abs(fr-true_fraction)),
             p95_F_relative=p95(abs(F-Ftrue)/Ftrue),p95_F_relative_K_noisy=p95(abs(F2-Ftrue)/Ftrue),p95_w_classic_error=p95(abs(ww-w)),
             mean_w=mean(wfit),mean_phase=float(np.angle(np.mean(np.exp(1j*theta)))))
    raw=pd.DataFrame(dict(h=h,w_true=w,vperp=vperp,vz=vz,noise=noise,t=t[mask],K_total=K,K_from_noisy_pos=KK,
                  beta_re=beta.real,beta_im=beta.imag,Theta=theta,variance_frac_inferred=l,omega_inferred=wfit,
                  K_perp_frac=fr,F_inferred=F,valid=eligible,F_inferred_K_noisy=F2,omega_classic=ww))
    return out,raw
rows=[];raw=[]
for h in (.1,.025):
    for w in (.15,.8,1.2566370614359172,2.4,2*np.pi/W):
        for vz in (.2,1.,2.2):
            x,y=evaluate(h,w,2.2,vz,0.);rows.append(x);raw.append(y)
    for w in (.15,.8,2.4):
        for sig in (1e-8,1e-6,1e-4,1e-3):
            x,y=evaluate(h,w,2.2,1.,sig);rows.append(x);raw.append(y)
tab=pd.DataFrame(rows)
regular=tab[(tab.noise==0)&(tab.w<2*np.pi/W)]
assert (regular.valid==regular.n).all(),regular
assert regular.p95_frac_error.max()<1e-8,regular
assert regular.p95_w_error.max()<1e-8
assert regular.p95_F_relative.max()<1e-8
degenerate=tab[(tab.noise==0)&(tab.w>=2*np.pi/W)]
assert (degenerate.valid==0).all(),degenerate
tab.to_csv(a.out/'helix_summary.csv',index=False)
pd.concat(raw,ignore_index=True).to_csv(a.out/'helix_raw.csv.gz',index=False,compression={'method':'gzip','mtime':0})
print(tab.to_string(index=False))
print(json.dumps(dict(rows=len(tab),points=sum(tab.n),regular=len(regular),degenerate=len(degenerate),max_p95_frac=float(regular.p95_frac_error.max()),max_p95_omega=float(regular.p95_w_error.max()),max_p95_F_relative=float(regular.p95_F_relative.max())),indent=2))
