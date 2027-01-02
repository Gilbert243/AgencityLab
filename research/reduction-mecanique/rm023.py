"""RM-023: exact collisions of marginal signatures; oriented interface moments."""
import numpy as np,json,itertools,platform,time,hashlib
from scipy.signal import savgol_coeffs
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score
import scipy,sklearn
rng=np.random.default_rng(20270104)
N=100;n=4;m=2.;L=1.;dt=.01;nb=120;nf=100;w=35
perm=np.array(list(itertools.permutations(range(4))))
baseI=np.array([-3,-1,1,3])/3.
families=[('nominal',(.65,.95),(.003,.0045),(.1,.2)),('slow_electric',(.3,.55),(.003,.0045),(.1,.2)),('strong_thermal',(.65,.95),(.005,.009),(.1,.2)),('fast_cooling',(.65,.95),(.003,.0045),(.35,.55))]
parlist=[];initlist=[];history=[];future=[];group=[];reg=[]
for f,(name,rr,ar,hr) in enumerate(families):
    def p(lo,hi):return rng.uniform(lo,hi,N)
    R0=p(*rr);alpha=p(*ar);h=p(*hr);C=p(1.5,3);gam=p(.1,.4);k=p(.5,1.5);g=p(.4,1.)
    scale=p(.4,1.2); offset=p(6,18); spacing=p(3,8)
    I=scale[:,None]*baseI; T=offset[:,None]+spacing[:,None]*np.arange(4)
    T=T[:,perm].reshape(N*24,4); I=np.repeat(I,24,axis=0)
    par=np.repeat(np.column_stack([R0,alpha,h,C,gam,k,g]),24,axis=0)
    R0,alpha,h,C,gam,k,g=par.T
    y0=np.column_stack((np.zeros((N*24,2)),I,T,np.zeros((N*24,2))))
    # Feasible controlled prehistory: external voltage, heating/cooling and mechanical
    # force can realize these smooth prescribed states, controls switched off at t=0.
    # identical q,v and I paths; theta paths are fixed permutations of one vector path.
    t=np.arange(-nb,1)*dt
    amp=np.repeat(p(.008,.025),24); freq=np.repeat(p(.7,1.4),24); phase=np.repeat(p(-.5,.5),24)
    q=amp[:,None]*t[None,:]**3
    v=3*amp[:,None]*t[None,:]**2
    Ipath=I[:,None,:]*(1+.18*np.sin(freq[:,None]*t[None,:]))[:,:,None]
    Tpath=T[:,None,:]*(1+.12*np.sin((freq[:,None]+.4)*t[None,:]))[:,:,None]+(.8*np.sin(t[None,:]+phase[:,None])-.8*np.sin(phase[:,None]))[:,:,None]
    P=np.concatenate((q[:,:,None],v[:,:,None],Ipath,Tpath),2); assert np.max(abs(P[:,-1]-y0[:,:10]))<1e-12
    def fun(y):
        q,v=y[:,0],y[:,1];i=y[:,2:6];T=y[:,6:10];R=R0[:,None]*(1+alpha[:,None]*T);J=R*i*i
        return np.column_stack((v,(-k*q-gam*v+g*i.sum(1))/m,(-R*i-g[:,None]*v[:,None])/L,(J-h[:,None]*T)/C[:,None],J.sum(1),h*T.sum(1)+gam*v*v))
    y=y0.copy(); fs=[y.copy()]
    for _ in range(nf):
        a=fun(y);b=fun(y+dt*a/2);c=fun(y+dt*b/2);d=fun(y+dt*c);y+=dt*(a+2*b+2*c+d)/6;fs.append(y.copy())
    F=np.stack(fs,1)
    E=lambda y:m*y[:,:,1]**2/2+k[:,None]*y[:,:,0]**2/2+L*np.sum(y[:,:,2:6]**2,2)/2+C[:,None]*y[:,:,6:10].sum(2)
    assert np.max(abs(E(F)+F[:,:,11]-E(F)[:,:1]))<1e-7
    parlist.append(par);initlist.append(y0);history.append(P);future.append(F);group.append(np.repeat(np.arange(N)+f*N,24));reg.append(np.full(N*24,f))
P=np.concatenate(history);F=np.concatenate(future);init=np.concatenate(initlist);par=np.concatenate(parlist)
group=np.concatenate(group);reg=np.concatenate(reg);ns=len(P);ng=ns//24
Y=np.column_stack((m*F[:,-1,1],F[:,-1,10]))
# The same initial jerk class is indicated by the integer dot product with permutation.
jc=(perm@np.array([0,1,2,3])) if False else perm@np.array([-3,-1,1,3])
hc=perm@np.array([9,1,1,9])
def centered(y):
    z=y.reshape(ng,24,-1)
    return (z-z.mean(1,keepdims=True)).reshape(y.shape)
# exact lower bound for any predictor of all marginal histories: within configuration uniform permutation.
bounds=[]
for col,name in enumerate(['momentum_signed','Joule']):
    y=Y[:,col]; c=centered(y[:,None]).ravel()
    # same jerk stricter groups; irreducible error conditional on group and jerk
    a=y.reshape(ng,24); ss=0; count=0; matched=0; different=0; pairdif=[]
    for k in np.unique(jc):
        ix=np.flatnonzero(jc==k)
        if len(ix)<2:continue
        z=a[:,ix];ss+=np.sum((z-z.mean(1,keepdims=True))**2);count+=z.size
        for j,l in itertools.combinations(ix,2):
            dif=a[:,j]-a[:,l];matched+=len(dif);different+=np.count_nonzero(abs(dif)>1e-8);pairdif.extend(abs(dif))
    bounds.append(dict(target=name,all_rmse=float(np.sqrt(np.mean(c*c))),same_jerk_rmse=float(np.sqrt(ss/count)),matched_pairs=matched,different=int(different),median_pair_delta=float(np.median(pairdif))))
# marginal b with same normalization convention RM022. Numerical rounding canonicalizes invariant.
def crm(x,y):
    x=x-x.mean(1,keepdims=True);y=y-y.mean(1,keepdims=True);den=np.sqrt(np.sum(x*x,(1,2))*np.sum(y*y,(1,2)))
    return np.divide(np.sum(x*y,(1,2)),den,out=np.zeros(len(x)),where=den>0)
coeff=[savgol_coeffs(11,4,deriv=d,delta=dt,pos=10,use='dot') for d in [1,2]]
def bfeat(u,mechanical=False):
    win=np.lib.stride_tricks.sliding_window_view(u,11,axis=1);X=win@coeff[0];A=win@coeff[1];u=u[:,10:]
    if mechanical:X[:,:,0]=u[:,:,1];A[:,:,0]=X[:,:,1]
    bs=[]
    for lag in [0,5]:
        end=u.shape[1]-lag;c=u[:,end-w:end];pre=u[:,end-2*w:end-w];M=crm(c,pre);O=crm(c,X[:,end-2*w:end-w]);S=np.hypot(M,O);x=X[:,end-1];a=A[:,end-1];D=np.sqrt(np.sum(x*x,1)+np.sum(x*a,1)**2)
        bs.append(np.divide(M+1j*O,S,out=np.zeros(len(u),complex),where=S>0)*np.log((np.e+D)/(np.e+S)))
    return np.column_stack((bs[0].real,bs[0].imag,(bs[1]-bs[0]).real,(bs[1]-bs[0]).imag))
# candidate cross features: relative alignment and directed temporal area. Classical moment stats separate.
def feat(obs):
    # 3*4 real = 12 marginal b scalars. No component labels in the marginal signature.
    B=np.column_stack([bfeat(obs[:,:,:2],True),bfeat(obs[:,:,2:6]),bfeat(obs[:,:,6:10])])
    I=obs[:,:,2:6];T=obs[:,:,6:10];iv=I[:,-1];tv=T[:,-1]
    # graded interface moments c_r(t): pairing known, no model parameter needed.
    c=np.stack([np.sum(I**r*T,2) for r in [1,2,3]],2)
    C0=c[:,-1];delta=C0-c[:,-6]
    # A normalized angle and a directed lag antisymmetry for each polynomial degree.
    # Both depend on channel correspondence; not proposed as a new physical law.
    angles=[];areas=[]
    for r in [1,2,3]:
        U=I**r
        denom=np.sqrt(np.sum(U*U,2)*np.sum(T*T,2))
        a=np.divide(np.sum(U*T,2),denom,out=np.zeros_like(denom),where=denom>0)
        # signed area of vector interface path, sum component-wise, in normalized units.
        uu=U[:,-w:];tt=T[:,-w:];du=np.diff(uu,axis=1);dth=np.diff(tt,axis=1)
        area=.5*np.sum((uu[:,1:]+uu[:,:-1])*dth-(tt[:,1:]+tt[:,:-1])*du,(1,2))
        angles.append(a[:,-1]);areas.append(area)
    geometry=np.column_stack([*angles,*areas])
    # equal budget 6 classical instantaneous physical features, including c0 and current scale
    stat=np.column_stack([np.sum(iv*iv,1),np.mean(tv,1),np.std(tv,1),C0])
    # 12 physical feature set: add lag moments and scalar summaries.
    phys12=np.column_stack([stat,delta,np.mean(c,1)])
    oriented=np.column_stack([C0,delta])
    hybrid=np.column_stack([B[:,[0,1,4,5,8,9]],geometry])
    raw=obs.reshape(ns,-1)
    return B,geometry,oriented,stat,phys12,hybrid,raw
rngsplit=np.random.default_rng(31);inside=rngsplit.random(ng)<.7
splits=[('within',inside[group],~inside[group])]+[(x[0],reg!=i,reg==i) for i,x in enumerate(families)]
results=[];invariance=[];start=time.monotonic()
ref=np.array([1.,1.,1.,1.,1.,1.,30.,30.,30.,30.])
# independent physical sensor errors across histories. For noiseless input use exact orbit
# representative as canonical marginal; noise control also permutes thermal noise with channel.
for noise in [0,1e-4,1e-3]:
    if noise==0: obs=P/ref
    else:
        base=rng.normal(0,noise,(ng,nb+1,10))
        eps=np.repeat(base,24,axis=0)
        for j,p in enumerate(perm):eps[j::24,:,6:10]=base[:,:,6:10][:,:,p]
        obs=P/ref+eps
    B,geom,ori,stat,phys12,hybrid,raw=feat(obs)
    v=B.reshape(ng,24,12); invariance.append(float(np.max(abs(v-v[:,:1]))))
    # exact marginal orbit equality; avoid floating point leakage in learning.
    B=np.repeat(v[:,0],24,axis=0)
    hybrid[:,:6]=B[:,[0,1,4,5,8,9]]
    for name,tr,te in splits:
        # groups are intact; same predictions for B in an orbit by construction.
        for col,yname in enumerate(['momentum_signed','Joule']):
            y=Y[:,col]; yt=y[te]
            yc=yt.reshape(-1,24);yc=(yc-yc.mean(1,keepdims=True)).ravel()
            def rec(method,d,p):
                pc=p.reshape(-1,24);pc=(pc-pc.mean(1,keepdims=True)).ravel()
                within=1-np.sum((yc-pc)**2)/np.sum(yc**2)
                # strict same-jerk pair ordering; ties are counted half.
                za=yt.reshape(-1,24);pa=p.reshape(-1,24); hits=[];ties=0
                for k in np.unique(jc):
                    for i,j in itertools.combinations(np.flatnonzero(jc==k),2):
                        dy=za[:,i]-za[:,j];dp=pa[:,i]-pa[:,j];keep=abs(dy)>1e-8
                        hits.extend(np.where(abs(dp[keep])<1e-12,.5,(np.sign(dy[keep])==np.sign(dp[keep])).astype(float)))
                results.append(dict(noise=noise,split=name,target=yname,method=method,d=d,r2=float(r2_score(yt,p)),within_orbit_r2=float(within),matched_order=float(np.mean(hits)),rmse=float(np.sqrt(np.mean((yt-p)**2)))))
            # Equal 6 and 12 real dimensions; all regressors see same histories.
            for method,X in [('marginal6',B[:,[0,1,4,5,8,9]]),('marginal12',B),('geometry6',geom),('oriented6',ori),('physical6',stat),('physical12',phys12),('hybrid12',hybrid)]:
                model=ExtraTreesRegressor(n_estimators=24,min_samples_leaf=3,random_state=19,n_jobs=1).fit(X[tr],y[tr]);rec(method,X.shape[1],model.predict(X[te]))
            # raw PCA is additional comparator; train-only fitting, 12 scalar budget.
            sc=StandardScaler().fit(raw[tr]);X=sc.transform(raw[tr]);Z=sc.transform(raw[te])
            pca=PCA(n_components=12,svd_solver='randomized',random_state=31).fit(X)
            mod=ExtraTreesRegressor(n_estimators=24,min_samples_leaf=3,random_state=19,n_jobs=1).fit(pca.transform(X),y[tr]);rec('PCA12',12,mod.predict(pca.transform(Z)))
    print('noise',noise,'elapsed',time.monotonic()-start,flush=True)
# Vandermonde inversion at fixed known I and exact moments; error under noisy moment readout
I=init[:,2:6];T=init[:,6:10];V=np.stack([I**r for r in range(4)],1);mom=np.einsum('nij,nj->ni',V,T)
recovered=np.linalg.solve(V,mom[:,:,None])[:,:,0]
cond=np.linalg.cond(V)
# exact initial heat & jerk constraints and special double collision
R0,alpha,h,C,gam,k,g=par.T;R=R0[:,None]*(1+alpha[:,None]*T);j=-g*np.sum(R*I,1)/(m*L);heat=np.sum(R*I**2,1)
a,b=np.flatnonzero((jc==0)&(hc==30))
idx=np.arange(ng)*24
dps=Y[idx+a,0]-Y[idx+b,0]
special=dict(permutations=[perm[a].tolist(),perm[b].tolist()],max_jerk_delta=float(np.max(abs(j[idx+a]-j[idx+b]))),max_heat_delta=float(np.max(abs(heat[idx+a]-heat[idx+b]))),median_signed_dp=float(np.median(abs(dps))),max_Q_delta=float(np.max(abs(Y[idx+a,1]-Y[idx+b,1]))),example=dict(I=I[a].tolist(),theta_a=T[a].tolist(),theta_b=T[b].tolist(),p_a=float(Y[a,0]),p_b=float(Y[b,0]),Q_a=float(Y[a,1]),Q_b=float(Y[b,1])))
# ill-conditioning test with close current nodes; same absolute moment error scale.
conditioning=[]
for eps in [1,.1,.01,.001,.0001]:
    nodes=np.array([-1,-1+eps,1-eps,1.]);V0=np.stack([nodes**r for r in range(4)]);theta=np.array([10.,20.,30.,40.]);mu=V0@theta
    e=rng.normal(0,1e-3,(2000,4));est=np.linalg.solve(V0,(mu+e).T).T if eps!=1 else None # eps=1 means duplicate zero nodes
    conditioning.append(dict(eps=eps,condition=None if eps==1 else float(np.linalg.cond(V0)),**({"singular":True} if eps==1 else {}),median_T_error=None if est is None else float(np.median(np.linalg.norm(est-theta,axis=1)))))
out=dict(n=ns,groups=ng,seed=20270104,versions=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,sklearn=sklearn.__version__),bounds=bounds,invariance=invariance,special=special,reconstruction_max_abs=float(np.max(abs(recovered-T))),condition_median=float(np.median(cond)),conditioning=conditioning,results=results,raw_hash=hashlib.sha256(P.tobytes()+F.tobytes()+Y.tobytes()).hexdigest())
json.dump(out,open('rm023_results.json','w'),indent=2)
print('bounds',bounds,'special',special,'invariance',invariance,flush=True)
