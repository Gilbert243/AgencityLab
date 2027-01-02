"""RM-022: electrothermal-mechanical prediction, paired hidden thermal distribution."""
import numpy as np, json, time, platform, hashlib
from scipy.signal import savgol_coeffs
from sklearn.decomposition import PCA
from sklearn.cross_decomposition import PLSRegression
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score
from sklearn.linear_model import Ridge
import scipy, sklearn
rng=np.random.default_rng(20270103)
N=400; n=4; m=2.; dt=.01; nb=120; nf=100; w=35
# R=R0(1+alpha theta), theta=T-Tambient. SI except normalized observation.
families=[('nominal',(.65,.95),(.003,.0045),(.10,.20)),
          ('slow_electric',(.30,.55),(.003,.0045),(.10,.20)),
          ('strong_thermal',(.65,.95),(.005,.009),(.10,.20)),
          ('fast_cooling',(.65,.95),(.003,.0045),(.35,.55))]
params=[]; past=[]; fut=[]; target=[]; init=[]; balances=[]; jerkdiff=[]
for name,rr,ar,hr in families:
    # same parameters in pair; L_e=1 H and equal coils in each system.
    def par(lo,hi):return np.repeat(rng.uniform(lo,hi,N),2)
    R0=par(*rr); alpha=par(*ar); h=par(*hr); C=par(1.5,3.); gam=par(.1,.4); k=par(.5,1.5); g=par(.4,1.0)
    # four equal inductors; all initial currents shared by pair, sum zero.
    i=rng.uniform(-1,1,(N,n)); i-=i.mean(1,keepdims=True); i=np.repeat(i,2,axis=0)
    # theta pairs share total thermal energy and i·theta (therefore initial jerk).
    theta=rng.uniform(8,34,(N,n)); d=rng.normal(size=(N,n)); d-=d.mean(1,keepdims=True)
    ii=i[::2]; d-=np.sum(d*ii,1,keepdims=True)/np.sum(ii*ii,1,keepdims=True)*ii
    d*=rng.uniform(2,6,(N,1))/np.maximum(np.max(abs(d),1,keepdims=True),1e-12)
    tt=np.empty((2*N,n));tt[::2]=theta+d;tt[1::2]=theta-d
    y0=np.column_stack((np.zeros((2*N,2)),i,tt,np.zeros((2*N,2)))) # integrated Joule & cooling
    init.append(y0.copy()); params.append(np.column_stack((R0,alpha,h,C,gam,k,g)))
    def fun(y):
        q,v=y[:,0],y[:,1]; i=y[:,2:6]; th=y[:,6:10]; R=R0[:,None]*(1+alpha[:,None]*th)
        joule=R*i*i
        # mechanical damping heat leaves system; coil Joule heat retained, cooling exported.
        return np.column_stack((v,(-k*q-gam*v+g*i.sum(1))/m,-R*i-g[:,None]*v[:,None],
            (joule-h[:,None]*th)/C[:,None],joule.sum(1),h*th.sum(1)+gam*v*v))
    def run(step,steps):
        y=y0.copy(); out=[y.copy()]
        for _ in range(steps):
            a=fun(y); b=fun(y+step*a/2); c=fun(y+step*b/2); d=fun(y+step*c)
            y=y+step*(a+2*b+2*c+d)/6;out.append(y.copy())
        return np.stack(out,1)
    P=run(-dt,nb)[:,::-1];F=run(dt,nf)
    assert np.isfinite(P).all() and np.isfinite(F).all()
    assert (R0[:,None,None]*(1+alpha[:,None,None]*P[:,:,6:10])).min()>0
    assert np.max(abs(fun(y0)[:,1]))<1e-12
    j=g*fun(y0)[:,2:6].sum(1)/m
    jerkdiff.append(float(np.max(abs(j[::2]-j[1::2]))))
    assert jerkdiff[-1]<1e-12
    assert np.max(abs(tt[::2].sum(1)-tt[1::2].sum(1)))<1e-10
    def E(y):return m*y[:,:,1]**2/2+k[:,None]*y[:,:,0]**2/2+np.sum(y[:,:,2:6]**2,2)/2+C[:,None]*np.sum(y[:,:,6:10],2)
    e=E(F)+F[:,:,11]
    balances.append(float(np.max(abs(e-e[:,:1]))))
    past.append(P[:,:,:10]);fut.append(F[:,:,:10]);target.append(np.column_stack((m*abs(F[:,-1,1]),F[:,-1,10])))
P=np.concatenate(past); F=np.concatenate(fut); Y=np.concatenate(target); init=np.concatenate(init); params=np.concatenate(params)
group=np.repeat(np.arange(4),2*N); pair=np.arange(len(P))//2
# physical fixed normalization; temperature deviations relative to ambient.
ref=np.array([1.,1.,1.,1.,1.,1.,30.,30.,30.,30.])
Pn=P/ref
def crm(x,y):
    x=x-x.mean(1,keepdims=True);y=y-y.mean(1,keepdims=True)
    den=np.sqrt(np.sum(x*x,(1,2))*np.sum(y*y,(1,2)))
    return np.divide(np.sum(x*y,(1,2)),den,out=np.zeros(len(x)),where=den>0)
coeff=[savgol_coeffs(11,4,deriv=d,delta=dt,pos=10,use='dot') for d in [1,2]]
def bfeat(u,mechanical=False):
    # vector X=du/dt*, A=d²u/dt*², special consistent q'=v for mechanical.
    win=np.lib.stride_tricks.sliding_window_view(u,11,axis=1)
    X=win@coeff[0]; A=win@coeff[1]; u=u[:,10:]
    if mechanical:
        X[:,:,0]=u[:,:,1];A[:,:,0]=X[:,:,1]
    bs=[]
    for t in [0,5,10,15,20,25]:
        end=u.shape[1]-t
        c=u[:,end-w:end];pre=u[:,end-2*w:end-w]
        M=crm(c,pre);O=crm(c,X[:,end-2*w:end-w]);S=np.hypot(M,O)
        x=X[:,end-1];a=A[:,end-1];D=np.sqrt(np.sum(x*x,1)+np.sum(x*a,1)**2)
        bs.append(np.divide(M+1j*O,S,out=np.zeros(len(u),complex),where=S>0)*np.log((np.e+D)/(np.e+S)))
    Z=np.column_stack([x for b in bs for x in (b.real,b.imag)])
    for k in range(10,0,-2):Z[:,k:k+2]-=Z[:,:2]
    return Z
def features(obs):
    bm=bfeat(obs[:,:,:2],True);be=bfeat(obs[:,:,2:6]);bt=bfeat(obs[:,:,6:10])
    # 6 real components: one complex per substrate; 12: each plus its delta.
    b6=np.column_stack([bm[:,:2],be[:,:2],bt[:,:2]])
    b12=np.column_stack([bm[:,:4],be[:,:4],bt[:,:4]])
    # Orient mechanical and electrical signals by a causal nonzero current at t=0.
    ii=obs[:,-1,2:6];sgn=np.where(ii[np.arange(len(ii)),np.argmax(abs(ii),axis=1)]>=0,1.,-1.)
    orient=obs.copy();orient[:,:,:6]*=sgn[:,None,None]
    raw=orient.reshape(len(obs),-1); raw_m=orient[:,:,:2].reshape(len(obs),-1)
    # Classical compact features: moments and signed coupling moments (normalized units).
    I=orient[:,-1,2:6]; T=orient[:,-1,6:10]
    Jhist=np.sum(orient[:,:,2:6]*orient[:,:,6:10],axis=2)
    hist=orient[:,:,1]; hI=np.sum(orient[:,:,2:6]**2,axis=2)
    phys=np.column_stack([np.sum(I*I,1),np.mean(T,1),np.sum(I*T,1),
        np.sum(I*T*T,1),np.sum(I*I*T,1),np.mean(hist,1),
        np.std(T,1),np.mean(hI,1),np.mean(Jhist,1),np.std(hist,1),
        np.sum(I*I*T*T,1),np.sum(I*T**3,1)])
    return bm,b6,b12,raw,raw_m,phys
# reflection: q,v,i inverted, theta unchanged. B_i invariant.
bm,b6,b12,_,_,_=features(Pn)
reflected=Pn.copy();reflected[:,:,:6]*=-1
_,_,bref,_,_,_=features(reflected)
reflection_check=float(np.max(abs(bref-b12)))
pair_stats=[]
for i,(name,*_) in enumerate(families):
    ids=np.flatnonzero(group==i)
    delta=np.abs(Y[ids[1::2]]-Y[ids[::2]])
    db=np.linalg.norm(b6[ids[1::2]]-b6[ids[::2]],axis=1)
    dbm=np.linalg.norm(bm[ids[1::2],:2]-bm[ids[::2],:2],axis=1)
    pair_stats.append(dict(family=name,median_dp=float(np.median(delta[:,0])),median_dQ=float(np.median(delta[:,1])),
        median_db=float(np.median(db)),median_dbm=float(np.median(dbm)),
        both=int(np.sum((delta[:,0]>1e-7)&(db>1e-9)))))
# Train with grouped random split and leave-one-family-out. Fixed algorithms.
sr=np.random.default_rng(1024); inside=sr.random(len(P)//2)<.7
splits=[('within',inside[pair],~inside[pair])]+[(name,group!=i,group==i) for i,(name,*_) in enumerate(families)]
def metrics(y,p):
    d=y[1::2]-y[::2];dp=p[1::2]-p[::2]; mask=abs(d)>1e-7
    return dict(r2=float(r2_score(y,p)),rmse=float(np.sqrt(np.mean((y-p)**2))),
                pair_order=float(np.mean(np.sign(d[mask])==np.sign(dp[mask]))),pairs=int(mask.sum()))
results=[]; start=time.monotonic()
for noise in [0,1e-4,1e-3]:
    # independent Gaussian noise before feature extraction in normalized units
    bm,b6,b12,raw,raw_m,phys=features(Pn+rng.normal(0,noise,Pn.shape))
    for name,tr,te in splits:
      for col,yname in enumerate(['momentum','Joule']):
        yy=Y[:,col]
        def record(method,d,p):results.append(dict(noise=noise,split=name,target=yname,method=method,d=d,**metrics(yy[te],np.maximum(p,0))))
        # Full observation baseline (both all sensor and mechanics only).
        for method,rr in [('raw_all',raw),('raw_mech_leaks_current_orientation',raw_m)]:
            sc=StandardScaler().fit(rr[tr]); x=sc.transform(rr[tr]);z=sc.transform(rr[te])
            model=Ridge(alpha=1).fit(x,yy[tr]);record(method,rr.shape[1],model.predict(z))
        sc=StandardScaler().fit(raw[tr]); x=sc.transform(raw[tr]);z=sc.transform(raw[te])
        for d,B in [(6,b6),(12,b12)]:
            pca=PCA(n_components=d,random_state=2,svd_solver='randomized').fit(x)
            pls=PLSRegression(n_components=d,scale=False).fit(x,yy[tr])
            record('PLS_linear',d,pls.predict(z).ravel())
            for meth,xx,zz in [('b_multi',B[tr],B[te]),('b_mech',bm[tr,:d],bm[te,:d]),('physical',phys[tr,:d],phys[te,:d]),
                              ('PCA',pca.transform(x),pca.transform(z)),('PLS',pls.transform(x),pls.transform(z))]:
                mod=ExtraTreesRegressor(n_estimators=45,min_samples_leaf=4,random_state=7,n_jobs=2).fit(xx,yy[tr])
                record(meth,d,mod.predict(zz))
    print('noise',noise,'elapsed',time.monotonic()-start,flush=True)
out=dict(seed=20270103,versions=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,sklearn=sklearn.__version__),n=len(P),Npairs=len(P)//2,dt=dt,w=w*dt,history=nb*dt,horizon=nf*dt,pair_stats=pair_stats,jerk_diff=jerkdiff,energy_balance_error=balances,
         reflection_max_b=reflection_check,raw_sha256=hashlib.sha256(P.tobytes()+F.tobytes()+Y.tobytes()).hexdigest(),results=results)
json.dump(out,open('rm022_results.json','w'),indent=2)
np.savez_compressed('rm022_raw.npz',past=P,future=F,target=Y,params=params,init=init,group=group,pair=pair)
print(pair_stats, 'reflection',out['reflection_max_b'],'balance',balances,flush=True)
