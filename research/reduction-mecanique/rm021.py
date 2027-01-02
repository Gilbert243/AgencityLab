"""RM-021: causal compression and leave-family-out transfer, normalized passive systems."""
import numpy as np, json, time, platform
from scipy.signal import savgol_coeffs
from sklearn.decomposition import PCA
from sklearn.cross_decomposition import PLSRegression
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score
from threadpoolctl import threadpool_limits
import scipy, sklearn
rng=np.random.default_rng(20270102)
N=500; dt=.01; nback=120; nf=50; w=40
# q in m, v in m/s, m=2 kg, L=1 m, tau=1 s, Pc=1 W.
# z internal forces, k branch stiffness, lam relaxation rate.
# dimensionless scale in integration is identical to these SI units.
families=[('Maxwell2',2,0),('reciprocal3',3,0),('relaxation4',4,0),('nonlinear3',3,1)]
def make(n,non):
    k=np.repeat(rng.uniform(.2,1.3,(N,n)),2,axis=0)
    lam=np.repeat(rng.uniform(.3,2.0,(N,n)),2,axis=0)
    kl=np.repeat(rng.uniform(.2,1.5,N),2)
    gam=np.repeat(rng.uniform(.05,.4,N),2)
    eta=np.repeat(rng.uniform(.3,1.2,N),2)*non
    z=rng.normal(0,.12,(2*N,n)); z-=z.mean(1,keepdims=True)
    # In every pair with n>=3, jerk also identical, via projection on centered relaxation vector.
    if n>=3:
        lc=lam-lam.mean(1,keepdims=True)
        z[1::2]+=((np.sum(lc[::2]*z[::2],1)-np.sum(lc[1::2]*z[1::2],1))/np.sum(lc[1::2]**2,1))[:,None]*lc[1::2]
    y0=np.column_stack((np.zeros((2*N,2)),z))
    def fun(y):
        q,v=y[:,0],y[:,1]; zz=y[:,2:]
        return np.column_stack((v,(-kl*q-gam*v-eta*(q**3+v*np.abs(v))-zz.sum(1))/2,k*v[:,None]-lam*zz))
    def run(h,steps):
        y=y0.copy(); a=[y.copy()]
        for _ in range(steps):
            a1=fun(y); a2=fun(y+h*a1/2); a3=fun(y+h*a2/2); a4=fun(y+h*a3)
            y=y+h*(a1+2*a2+2*a3+a4)/6; a.append(y.copy())
        return np.stack(a,1)
    past=run(-dt,nback)[:,::-1,:]; fut=run(dt,nf)
    assert np.max(abs(fun(y0)[:,1]))<1e-12
    E=lambda y: y[:,:,1]**2+kl[:,None]*y[:,:,0]**2/2+eta[:,None]*y[:,:,0]**4/4+np.sum(y[:,:,2:]**2/(2*k[:,None,:]),axis=2)
    en=E(fut); assert np.max(np.diff(en,axis=1))<1e-10
    j=np.sum(lam*z,1)/2
    if n>=3: assert np.max(abs(j[::2]-j[1::2]))<1e-12
    return past[:,:,:2],fut[:,:,:2],j, en[:,0]
P,F,J,E=map(np.concatenate,zip(*(make(n,non) for _,n,non in families)))
assert np.isfinite(P).all()
g=np.repeat(np.arange(4),2*N); pair=np.arange(len(P))//2
target=2*np.abs(F[:,-1,1]) # magnitude of momentum kg m/s at H=.5s
energy=F[:,-1,1]**2 # kinetic m v²/2
# No future used in features; one fixed physical reference/w across all families.
def crm(x,y):
    x=x-x.mean(1,keepdims=True); y=y-y.mean(1,keepdims=True)
    den=np.sqrt(np.sum(x*x,axis=(1,2))*np.sum(y*y,axis=(1,2)))
    return np.divide(np.sum(x*y,axis=(1,2)),den,out=np.zeros(len(x)),where=den>0)
def features(obs):
    # 11 sample causal polynomial differentiator on measured velocity.
    coeff=[savgol_coeffs(11,4,deriv=d,delta=dt,pos=10,use='dot') for d in [1,2,3,4]]
    v=obs[:,:,1]; win=np.lib.stride_tricks.sliding_window_view(v,11,axis=1)
    deriv=[win@c for c in coeff]; a,j,snap,crackle=deriv
    u=obs[:,10:]; X=np.stack([u[:,:,1],a],-1); A=np.stack([a,j],-1)
    bs=[]
    for t in [-1,-6,-11,-16]:
        end=u.shape[1]+t+1
        c=u[:,end-w:end]; prev=u[:,end-2*w:end-w]
        M=crm(c,prev); O=crm(c,X[:,end-2*w:end-w]); S=np.hypot(M,O)
        xx=X[:,end-1]; aa=A[:,end-1]
        D=np.sqrt(np.sum(xx**2,1)+np.sum(xx*aa,1)**2)
        b=np.divide(M+1j*O,S,out=np.zeros(len(u),complex),where=S>0)*np.log((np.e+D)/(np.e+S))
        bs.append(b)
    # momentum magnitude is reflection invariant: orient all raw and derivative features
    # using the earliest velocity sign (deterministic, causal), and retain signed raw for comparison.
    sign=np.where(v[:,0]>=0,1,-1)
    raw=(obs*sign[:,None,None]).reshape(len(obs),-1)
    base=np.column_stack([d[:,-1]*sign for d in deriv]+[np.sqrt(np.mean(v*v,1)),np.sqrt(np.mean(a*a,1)),np.max(np.abs(v),1),np.max(np.abs(a),1)])
    b=np.column_stack([x for p in bs for x in (p.real,p.imag)])
    # real & imag b0 and increments are an invertible linear transform of these values
    for i in range(6,0,-2): b[:,i:i+2]-=b[:,:2]
    return raw,base,b
def evaluate(pred,y,ids):
    # all test ids occur in intact adjacent pairs
    d=y[1::2]-y[::2]; dp=pred[1::2]-pred[::2]
    keep=np.abs(d)>1e-6
    return dict(n=len(y),r2=float(r2_score(y,pred)),rmse=float(np.sqrt(np.mean((pred-y)**2))),pair_order=float(np.mean((np.sign(d[keep])==np.sign(dp[keep])))),pairs=int(keep.sum()))
res=[]; begin=time.monotonic()
# Same group split on all noise levels; train families only vs grouped within-family split.
splitrng=np.random.default_rng(734)
inpair=splitrng.random(len(P)//2)<.70
splits=[('within',inpair[pair],~inpair[pair])]+[(name,g!=i,g==i) for i,(name,*_) in enumerate(families)]
for noise in (0,1e-5,1e-3):
    obs=P+rng.normal(0,noise,P.shape)
    raw,base,b=features(obs)
    for name,tr,te in splits:
        y=target[tr]; yy=target[te]
        def record(m,p,d):
            p=np.maximum(0,p)
            res.append(dict(noise=noise,split=name,d=d,method=m,**evaluate(p,yy,np.flatnonzero(te)),
                kinetic_rmse=float(np.sqrt(np.mean((p*p/4-energy[te])**2)))))
        # raw ridge, chosen fixed regularization (not selected on test)
        sc=StandardScaler().fit(raw[tr]); rtr=sc.transform(raw[tr]); rte=sc.transform(raw[te])
        model=Ridge(alpha=1).fit(rtr,y); record('raw_ridge',model.predict(rte),raw.shape[1])
        for d in (2,4,8):
            pca=PCA(n_components=d,svd_solver='randomized',random_state=42).fit(rtr)
            pls=PLSRegression(n_components=d,scale=False).fit(rtr,y)
            pp=pls.transform(rtr); pq=pls.transform(rte)
            for method,x,z in [('b',b[tr,:d],b[te,:d]),('classical',base[tr,:d],base[te,:d]),('PCA',pca.transform(rtr),pca.transform(rte)),('PLS',pp,pq)]:
                model=ExtraTreesRegressor(n_estimators=80,min_samples_leaf=4,max_features=1.,random_state=3,n_jobs=2).fit(x,y)
                record(method,model.predict(z),d)
            record('PLS_linear',pls.predict(rte).ravel(),d)
    print('noise',noise,'elapsed',time.monotonic()-begin,flush=True)
# Exact reflection test on noiseless sampled trajectories, compare b and true future.
_,_,b1=features(P); _,_,b2=features(-P)
pdelta=np.abs(target[1::2]-target[::2]); bd=np.linalg.norm(b1[1::2,:2]-b1[::2,:2],axis=1)
pairs=[dict(family=name,n=N,median_dp=float(np.median(pdelta[g[::2]==i])),median_db=float(np.median(bd[g[::2]==i])),nontrivial=int(np.sum((pdelta>1e-6)&(bd>1e-10)&(g[::2]==i)))) for i,(name,*_) in enumerate(families)]
out=dict(seed=20270102,versions=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,sklearn=sklearn.__version__),N=len(P),raw_dim=raw.shape[1],dt=dt,w=w*dt,history=nback*dt,horizon=nf*dt,reflection_max_db=float(np.max(abs(b1-b2))),pairs=pairs,results=res)
with open('rm021_results.json','w') as f: json.dump(out,f,indent=2)
print(pairs, 'reflection',out['reflection_max_db'])
