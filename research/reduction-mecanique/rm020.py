import numpy as np, json,csv
from pathlib import Path
from scipy.linalg import expm
from scipy.signal import savgol_filter
from collections import defaultdict
rng=np.random.default_rng(20270102)
m=1.;L=.01;tau=1.;vc=.01;Pc=5e-5
p=Path(__file__).parent
# Materials and amplitudes independent between calibration and evaluation.
materials=[(np.array([6.,3.]),np.array([.35,1.8]))]+[(rng.uniform(2,10,2),np.array([rng.uniform(.45,1),rng.uniform(1.2,2.5)])) for _ in range(15)]
scales=[.25,.5,1.,2.,4.]
sigmas=[0.,1e-7,1e-6,1e-5,1e-4]
dt=.002; t=np.arange(-560,61)*dt; i0=560; w=.5; N=round(w/dt)
hs=[1,5,10]; smooth=[11,31,61]; reps=24
def mat(k,r):
 A=np.zeros((4,4));A[0,1]=1;A[1,0]=-1;A[1,2:]=-1;A[2:,1]=k;A[2:,2:]=-np.diag(1/r)
 return A
def jc(H):return(vc/tau**2)**2*2*H*H/(1+np.sqrt(1+4*H*H))
def beta(q,v,a,j,center,force_zero=False):
 # Each observable is normalized, derivatives in dimensionless time (tau=1).
 u=np.stack((q,v),-1);X=np.stack((v,a),-1);A=np.stack((a,j),-1)
 def cor(x,y):
  x=x-x.mean(1,keepdims=True);y=y-y.mean(1,keepdims=True)
  return np.sum(x*y,axis=(1,2))/np.sqrt(np.sum(x*x,axis=(1,2))*np.sum(y*y,axis=(1,2)))
 M=cor(u[:,center-N+1:center+1],u[:,center-2*N+1:center-N+1]);O=cor(u[:,center-N+1:center+1],X[:,center-2*N+1:center-N+1])
 C=M+1j*O;S=abs(C);xx=X[:,center];aa=A[:,center]
 D=np.sqrt(np.sum(xx*xx,axis=1)+np.sum(xx*aa,axis=1)**2)
 if force_zero and center==i0:D=np.zeros_like(D)
 return C/S*np.log1p((D-S)/(np.e+S))
def filt(q,v,n):
 return (savgol_filter(q,n,4,axis=1),savgol_filter(v,n,4,axis=1),savgol_filter(v,n,4,deriv=1,delta=dt,axis=1),savgol_filter(v,n,4,deriv=2,delta=dt,axis=1))
def err(est,truth):return abs(est/truth-1)
rows=[]; controls=[]; causal=[]
for mid,(k,r) in enumerate(materials):
 A=mat(k,r); Efac=(1/k[0]+1/k[1])/(2*(1/r[0]-1/r[1])**2)
 # raw history maps amplitude z1 (N) to normalized q,v. Also allow unknown full state.
 trans=np.stack([expm(A*tt) for tt in t])
 R=trans[:,:2,:]/L
 tpl=R@np.array([0.,0.,1.,-1.]);fut=expm(A)[0]@np.array([0.,0.,1.,-1.])
 tplpast=tpl[:i0+1]; norm=np.sum(tpl*tpl); normpast=np.sum(tplpast*tplpast)
 full=R.reshape(-1,4);fullpinv=np.linalg.pinv(full)
 # noiseless rounding control: add initial residual velocity or acceleration in normalized units.
 for scale in scales:
  amp=scale*1e-4;state=np.array([0.,0.,amp,-amp]);j=(A@A@state)[1];energy=Efac*j*j
  exact=(R@state)
  for sigma in sigmas:
   yy=exact[None,:,:]+sigma*rng.normal(size=(reps,len(t),2))
   q=yy[:,:,0];v=yy[:,:,1]
   ahat=np.einsum('rtd,td->r',yy,tpl)/norm
   ahatpast=np.einsum('rtd,td->r',yy[:,:i0+1],tplpast)/normpast
   # Known noise variance, unbiased quadratic energy (clipping produces bias; explicit).
   ecoef=(1/k[0]+1/k[1])/2
   est_mle=ecoef*np.maximum(ahat*ahat-sigma*sigma/norm,0)
   est_past=ecoef*np.maximum(ahatpast*ahatpast-sigma*sigma/normpast,0)
   for rep,x in enumerate(err(est_mle,energy)):rows.append([mid,scale,sigma,rep,'MLE',0,0,float(x)])
   for rep,x in enumerate(err(est_past,energy)):rows.append([mid,scale,sigma,rep,'MLE_past',0,0,float(x)])
   for n in smooth:
    Q,V,AA,J=filt(q,v,n)
    for rep,x in enumerate(err(Efac*(L*J[:,i0])**2,energy)):rows.append([mid,scale,sigma,rep,'jerk',n,0,float(x)])
    for h in hs:
     for forced in [False,True]:
      vals=[beta(Q,V,AA,J,i0+k*h,forced) for k in [-2,-1,0,1,2]]
      jump=(-6*vals[2]+4*(vals[1]+vals[3])-vals[0]-vals[4])/(2*h*dt)
      H=np.e*abs(jump)/2
      for rep,x in enumerate(err(Efac*jc(H),energy)):rows.append([mid,scale,sigma,rep,'b_zero' if forced else 'b',n,h,float(x)])
   # strictly causal comparison using same material's reference at scale .25, independent sensor noise.
   if scale>.25:
    refamp=.25e-4;ref=tplpast*refamp
    rr=ref[None,:,:]+sigma*rng.normal(size=(reps,len(ref),2))
    refj=abs((A@A@np.array([0.,0.,refamp,-refamp]))[1]);H1=(refj/L)*np.sqrt(1+(refj/L)**2)
    for n in smooth:
     Q,V,AA,J=filt(q[:,:i0+1],v[:,:i0+1],n)
     qR,vR,aR,jR=filt(rr[:,:,0],rr[:,:,1],n)
     for h in hs:
      b0,bm,bmm=[beta(Q,V,AA,J,i0-k*h,True) for k in [0,1,2]]
      r0,rm,rmm=[beta(qR,vR,aR,jR,i0-k*h,True) for k in [0,1,2]]
      dl=(3*b0-4*bm+bmm-3*r0+4*rm-rmm)/(2*h*dt)
      H2=H1+np.e*np.real(np.conj(r0)*dl)/abs(r0)
      Ehat=Efac*jc(np.maximum(H2,0))
      for rep,x in enumerate(err(Ehat,energy)):rows.append([mid,scale,sigma,rep,'b_causal_ref',n,h,float(x)])
 # Structural near-rest challenge noiseless exact q,v,a,j, no smoothing, same z states but force residual.
 for offset in [0,1e-7,1e-6,1e-5,1e-4]:
  x0=np.array([0.,offset,1e-4,-1e-4]);YY=trans@x0;Y1=YY@A.T;Y2=Y1@A.T
  Q=YY[:,0][None,:]/L;V=YY[:,1][None,:]/L;AA=Y1[:,1][None,:]/L;J=Y2[:,1][None,:]/L
  truth=(1e-4)**2*(1/k[0]+1/k[1])/2
  for h in hs:
   vals=[beta(Q,V,AA,J,i0+k*h,False)[0] for k in [-2,-1,0,1,2]]
   H=np.e*abs((-6*vals[2]+4*(vals[1]+vals[3])-vals[0]-vals[4])/(2*h*dt))/2
   # unrestricted baseline from same samples (and model)
   raw=fullpinv@(np.stack((Q[0],V[0]),-1).reshape(-1))
   controls.append(dict(material=mid,offset_mps=offset,h=h*dt,b_error=float(err(Efac*jc(H),truth)),raw_error=float(err(np.sum(raw[2:]**2/k)/2,truth))))
# select hyperparameters on 5 materials, evaluate 11 held-out; separate per sigma and method.
def stats(x):
 return dict(median=float(np.median(x)),p90=float(np.quantile(x,.9)),fraction_10pct=float(np.mean(np.asarray(x)<=.1)),n=len(x))
groups=defaultdict(list);tests=defaultdict(list)
for mid,scale,sigma,rep,method,n,h,x in rows:
 (groups if mid<5 else tests)[(sigma,method,n,h)].append(x)
summary={}
for sigma in sigmas:
 a={}
 for method in ['MLE','MLE_past','jerk','b','b_zero','b_causal_ref']:
  opts=[key for key in groups if key[:2]==(sigma,method)]
  best=min(opts,key=lambda key:np.median(groups[key]))
  a[method]=dict(n_smooth=best[2],h=best[3]*dt,calibration=stats(groups[best]),test=stats(tests[best]))
 summary[str(sigma)]=a
rounding={}
for offset in [0,1e-7,1e-6,1e-5,1e-4]:
 rounding[str(offset)]={str(h*dt):stats([x['b_error'] for x in controls if x['offset_mps']==offset and x['h']==h*dt]) for h in hs}
 rounding[str(offset)]['raw']=stats([x['raw_error'] for x in controls if x['offset_mps']==offset])
out=dict(seed=20270102,dt=dt,window=w,materials=len(materials),calibration_materials=5,test_materials=11,scales=scales,repetitions=reps,noise_normalized=sigmas,summary=summary,near_rest=rounding,n_rows=len(rows))
(p/'rm020_summary.json').write_text(json.dumps(out,indent=2))
with (p/'rm020_trials.csv').open('w') as f:
 wr=csv.writer(f);wr.writerow(['material','scale','sigma','rep','method','smoothing_samples','h_samples','relative_error']);wr.writerows(rows)
print(json.dumps(out,indent=2))
