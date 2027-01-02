import numpy as np, json, csv
from pathlib import Path
from scipy.linalg import expm
from scipy.stats import spearmanr
rng=np.random.default_rng(20270102)
m=1.;L=.01;tau=1.;vc=L/tau;Pc=m*vc*vc/(2*tau);e=np.e
scales=np.array([.25,.5,1.,2.,4.]); windows=[.25,.5,1.]; hs=[.01,.001,.0001]
def mat(k,r,k0=1):
 n=len(k); A=np.zeros((2+n,2+n));A[0,1]=1;A[1,0]=-k0/m;A[1,2:]=-1/m;A[2:,1]=k;A[2:,2:]=-np.diag(1/r)
 return A
def trajectory(A,z):
 s=np.r_[0.,0.,z];lam,V=np.linalg.eig(A);coef=np.linalg.solve(V,s)
 def states(t):
  t=np.asarray(t);Y=np.real_if_close((np.exp(t[:,None]*lam)*coef)@V.T).real
  Y[t==0]=s
  Y1=Y@A.T;Y2=Y1@A.T
  return Y,Y1,Y2
 return states
def calc(states,t,w,N):
 ts=t+np.arange(-2*N+1,1)*w/N;Y,Y1,Y2=states(ts)
 u=np.column_stack((Y[:,0]/L,Y[:,1]/vc));X=np.column_stack((Y[:,1]/vc,tau*Y1[:,1]/vc));A=np.column_stack((tau*Y1[:,1]/vc,tau*tau*Y2[:,1]/vc))
 def corr(x,y):
  x=x-x.mean(0);y=y-y.mean(0);return np.sum(x*y)/(np.linalg.norm(x)*np.linalg.norm(y))
 M=corr(u[-N:],u[:N]);O=corr(u[-N:],X[:N]);C=M+1j*O;S=abs(C)
 D=np.sqrt(X[-1]@X[-1]+(X[-1]@A[-1])**2)
 return C/S*np.log1p((D-S)/(e+S)) if S else 0j
def H(j):
 z=tau*tau*abs(j)/vc
 return z*np.sqrt(1+z*z)
def j2(h):
 return (vc/tau**2)**2*2*h*h/(1+np.sqrt(1+4*h*h))
def true(k,r,z):
 A=mat(k,r);s=np.r_[0.,0.,z];j=(A@A@s)[1];return dict(j=j,E=np.sum(z*z/k)/2,loss=np.sum(z*z/(k*r)),future=(expm(A)@s)[0])
def estimate(k,r,z,w,h,N=512):
 A=mat(k,r);st=trajectory(A,z);bs=np.array([calc(st,t,w,N) for t in [-2*h,-h,0,h,2*h]])
 left=(3*bs[2]-4*bs[1]+bs[0])/(2*h)
 right=(-3*bs[2]+4*bs[3]-bs[4])/(2*h)
 jump=right-left; Hhat=e*tau*abs(jump)/2
 return bs,left,right,Hhat
# fixed material and 24 random variations; all paired amplitudes, common references and windows.
materials=[(np.array([6.,3.]),np.array([.35,1.8]))]+[(rng.uniform(2,10,2),np.array([rng.uniform(.45,1.),rng.uniform(1.2,2.5)])) for _ in range(24)]
rows=[];left_pairs=[]; examples=[]
for mid,(k,r) in enumerate(materials):
 factor=m*m*(1/k[0]+1/k[1])/(2*(1/r[0]-1/r[1])**2)
 lossfactor=m*m*np.sum(1/(k*r))/(1/r[0]-1/r[1])**2
 for w in windows:
  for h in hs:
   arr=[]
   for scale in scales:
    z=np.array([1.,-1.])*1e-4*scale;tr=true(k,r,z);bs,left,right,Hhat=estimate(k,r,z,w,h)
    J2=j2(Hhat);Ehat=factor*J2;Lhat=lossfactor*J2
    row=dict(material=mid,window=w,h=h,scale=scale,k1=k[0],k2=k[1],r1=r[0],r2=r[1],beta_re=bs[2].real,beta_im=bs[2].imag,left_re=left.real,left_im=left.imag,right_re=right.real,right_im=right.imag,j=tr['j'],H=H(tr['j']),Hhat=Hhat,E=tr['E'],Ehat=Ehat,loss=tr['loss'],losshat=Lhat,future=tr['future'],energy_relative_error=abs(Ehat/tr['E']-1),samples_re=bs.real.tolist(),samples_im=bs.imag.tolist())
    arr.append(row);rows.append(row)
   # causal comparison against smallest calibrated nonzero reference; unknown S' cancels
   a=arr[0];b0=complex(a['beta_re'],a['beta_im']);d0=complex(a['left_re'],a['left_im'])
   for q in arr[1:]:
    d=complex(q['left_re'],q['left_im'])-d0
    Hdiff=e*tau*(np.conj(b0)*d).real/abs(b0)
    H2=a['H']+Hdiff
    Ehat=factor*j2(H2)
    left_pairs.append(dict(material=mid,window=w,h=h,scale=q['scale'],Hdiff=Hdiff,Hdiff_true=q['H']-a['H'],E=q['E'],Ehat=Ehat,relative_error=abs(Ehat/q['E']-1),order_correct=bool(Hdiff>0),beta_difference=abs(complex(q['beta_re'],q['beta_im'])-b0)))
# N>=3: same acceleration and jerk but different hidden energy
k=np.array([3.,5.,7.]);r=np.array([.5,1.,2.]);A=mat(k,r)
z0=1e-4*np.array([1.,-1.,0.]);null=np.cross(np.ones(3),1/r);null/=np.linalg.norm(null)
multi=[]
for scale in [-4,-2,0,2,4]:
 z=z0+scale*1e-4*null;tr=true(k,r,z);bs,left,right,Hhat=estimate(k,r,z,.5,.0001)
 multi.append(dict(scale=scale,z=z.tolist(),**tr,H=H(tr['j']),Hhat=Hhat,beta=[bs[2].real,bs[2].imag],sum_z=float(z.sum())))
# reflection counterexample independent of hidden energy
k,r=materials[0];z=np.array([1.,-1.])*1e-4
a=estimate(k,r,z,.5,.001);b=estimate(k,r,-z,.5,.001)
# feature perturbation, NOT a sensor noise model; test numerical conditioning of derivative estimates
noise={}
selected=[x for x in rows if x['h']==.001 and x['window']==.5]
for sigma in [1e-8,1e-7,1e-6,1e-5]:
 errs=[]
 for x in selected:
  bs=np.array(x['samples_re'])+1j*np.array(x['samples_im'])
  n=bs+rng.normal(0,sigma,(100,5))+1j*rng.normal(0,sigma,(100,5))
  jump=(-6*n[:,2]+4*(n[:,1]+n[:,3])-(n[:,0]+n[:,4]))/(2*x['h'])
  hhat=e*tau*abs(jump)/2
  err=abs(j2(hhat)/x['j']**2-1);errs.extend(err.tolist())
 noise[str(sigma)]={'median':float(np.median(errs)),'p90':float(np.quantile(errs,.9))}
def stat(x):
 return dict(median=float(np.median(x)),max=float(np.max(x)),p90=float(np.quantile(x,.9)))
summary={}
for h in hs:
 a=[x for x in rows if x['h']==h];b=[x for x in left_pairs if x['h']==h]
 summary[str(h)]={'energy_error_cusp':stat([x['energy_relative_error'] for x in a]),'energy_error_causal':stat([x['relative_error'] for x in b]),'orders_correct':sum(x['order_correct'] for x in b),'orders_total':len(b),'max_b0_difference':max(x['beta_difference'] for x in b)}
examples=[x for x in rows if x['material']==0 and x['window']==.5 and x['h']==.0001]
# convergence across 2 resolutions for selected material, values exact analytic derivatives.
conv=[]
for w in windows:
 for scale in [.25,4.]:
  k,r=materials[0];z=np.array([1.,-1.])*1e-4*scale
  a=estimate(k,r,z,w,.0001,512);b=estimate(k,r,z,w,.0001,1024)
  conv.append(dict(w=w,scale=scale,beta_error=abs(a[0][2]-b[0][2]),H_error=abs(a[3]-b[3])))
out=dict(constants=dict(m=m,L=L,tau=tau,vc=vc,Pc=Pc),n=len(rows),comparisons=len(left_pairs),summary=summary,examples=examples,multi=multi,reflection=dict(beta_diff=float(np.max(abs(estimate(*materials[0],np.array([1.,-1.])*1e-4,.5,.001)[0]-estimate(*materials[0],np.array([-1.,1.])*1e-4,.5,.001)[0]))),q_future=true(*materials[0],np.array([1.,-1.])*1e-4)['future']),noise=noise,convergence=conv)
base=Path(__file__).parent
(base/'rm019_summary.json').write_text(json.dumps(out,indent=2))
for fn,rr in [('rm019_points.csv',rows),('rm019_pairs.csv',left_pairs)]:
 with (base/fn).open('w') as f:
  keys=[k for k in rr[0] if not k.startswith('samples_')];wr=csv.DictWriter(f,fieldnames=keys,extrasaction='ignore');wr.writeheader();wr.writerows(rr)
print(json.dumps(out,indent=2))
