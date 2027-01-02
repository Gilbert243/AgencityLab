"""Correct the mechanics-only baseline, test hybrid directed coupling features, local physical law."""
import warnings
warnings.filterwarnings("ignore",message=".*sklearn.utils.parallel.delayed.*")
# Regenerate exact data/RNG state, stop before training loop.
exec(open('rm022.py').read().split('results=[]; start=time.monotonic()')[0])
results=[]
for noise in [0,1e-4,1e-3]:
  obs=Pn+rng.normal(0,noise,Pn.shape)
  bm,b6,b12,raw,_,phys=features(obs)
  # mechanically derived canonical sign: no electrical channel used.
  v=obs[:,:,1]
  s=np.where(v[np.arange(len(v)),np.argmax(abs(v),axis=1)]>=0,1.,-1.)
  raw_m=(obs[:,:,:2]*s[:,None,None]).reshape(len(obs),-1)
  # Hybrid equal 12-number budget; same six orientation-aware physical features.
  hybrid=np.column_stack([b6,phys[:,:6]])
  for name,tr,te in splits:
    for col,yname in enumerate(['momentum','Joule']):
      yy=Y[:,col]
      sc=StandardScaler().fit(raw_m[tr]);mod=Ridge(alpha=1).fit(sc.transform(raw_m[tr]),yy[tr])
      p=np.maximum(mod.predict(sc.transform(raw_m[te])),0)
      results.append(dict(noise=noise,split=name,target=yname,method='raw_mech_corrected',d=raw_m.shape[1],**metrics(yy[te],p)))
      mod=ExtraTreesRegressor(n_estimators=45,min_samples_leaf=4,random_state=7,n_jobs=1).fit(hybrid[tr],yy[tr])
      p=np.maximum(mod.predict(hybrid[te]),0)
      results.append(dict(noise=noise,split=name,target=yname,method='hybrid',d=12,**metrics(yy[te],p)))
# Exact initial Taylor coefficients using known physical parameters: not a blind predictor.
R0,alpha,h,C,gam,k,g=params.T
I=init[:,2:6];T=init[:,6:10];R=R0[:,None]*(1+alpha[:,None]*T)
Tdot=(R*I**2-h[:,None]*T)/C[:,None]
Rdot=R0[:,None]*alpha[:,None]*Tdot
j=-g*np.sum(R*I,1)/m
snap=(-gam*j+g*np.sum((R**2-Rdot)*I,1))/m
Qdot=np.sum(R*I**2,1)
diag=[]
for step in [1,5,10,25,50,100]:
    t=step*dt
    p=m*F[:,step,1]
    dp=p[1::2]-p[::2]
    est=m*(snap[1::2]-snap[::2])*t**3/6
    valid=abs(dp)>1e-12
    diag.append(dict(t=t,median_relative=float(np.median(abs((dp[valid]-est[valid])/dp[valid]))),direction=float(np.mean(np.sign(dp[valid])==np.sign(est[valid])))))
json.dump(dict(results=results,taylor=diag),open('rm022_extension.json','w'),indent=2)
print(diag)
