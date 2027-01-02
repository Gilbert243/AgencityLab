"""Exact aggregate closure and weak thermal feedback reduced predictor."""
import numpy as np,json,platform,time,hashlib
import scipy
rng=np.random.default_rng(20270102);dt=.005;steps=200;m=2.;L=1.
# Shared within each apparatus; variable across samples. For large n scale g by sqrt(4/n)
# to keep collective electromechanical feedback comparable; report per-n error.
N=400;out=[];pair_out=[];exact_out=[];noise_results=[];rawhash=hashlib.sha256();rngnoise=np.random.default_rng(2996)
def rk(x,f,dt,steps,track=False):
 x=x.copy();hist=[]
 for z in range(steps):
  t=z*dt;a=f(t,x);b=f(t+dt/2,x+dt*a/2);c=f(t+dt/2,x+dt*b/2);d=f(t+dt,x+dt*c)
  x+=dt*(a+2*b+2*c+d)/6
  if track:hist.append(x.copy())
 return (x,np.stack(hist,1)) if track else x
def median(x):return float(np.median(x))
def normerr(a,b):
 return float(np.sqrt(np.mean((a-b)**2))/max(np.sqrt(np.mean(b*b)),1e-30))
for n in (4,16,64):
 R0=rng.uniform(.6,1.,N);h=rng.uniform(.1,.3,N);C=rng.uniform(1.5,3.,N);g=rng.uniform(.4,1.,N)*np.sqrt(4/n);k=rng.uniform(.5,1.5,N);gam=rng.uniform(.1,.4,N)
 I=rng.uniform(-1,1,(N,n));I-=I.mean(1,keepdims=True)
 T=rng.uniform(8,34,(N,n))
 # construct matched pair with fixed currents, total heat, C1, and C2 (same jerk and Joule power).
 # project difference onto orthogonal complement of span{1,I,I²} independently for sample.
 A=np.stack([np.ones_like(I),I,I**2],axis=2)
 Q,_=np.linalg.qr(A);d=rng.normal(size=T.shape);d-=np.einsum('nij,nj->ni',Q,np.einsum('nij,ni->nj',Q,d))
 d*=rng.uniform(1,5,(N,1))/np.max(abs(d),1,keepdims=True)
 T2=T+d
 assert np.max(abs(np.einsum('nij,ni->nj',A,d)))<1e-10
 def full(T0,alpha,q0=None,v0=None):
  if q0 is None:q0=np.zeros(N)
  if v0 is None:v0=np.zeros(N)
  x0=np.column_stack([q0,v0,I,T0,np.zeros((N,1))])
  def f(t,x):
   q,v=x[:,0],x[:,1];i=x[:,2:2+n];th=x[:,2+n:2+2*n];R=R0[:,None]*(1+alpha*th);J=R*i*i
   return np.column_stack([v,(-k*q-gam*v+g*i.sum(1))/m,(-R*i-g[:,None]*v[:,None])/L,(J-h[:,None]*th)/C[:,None],J.sum(1)])
  return rk(x0,f,dt,steps)
 # exact aggregate test at general q,v for alpha=0
 q0=rng.uniform(-.1,.1,N);v0=rng.uniform(-.2,.2,N)
 x0=np.column_stack([q0,v0,I.sum(1),(I**2).sum(1),T.sum(1),np.zeros(N)])
 def exact(t,x):
  q,v,J,S,Th,QJ=x.T;return np.column_stack([v,(-k*q-gam*v+g*J)/m,(-R0*J-n*g*v)/L,-2*(R0*S+g*v*J)/L,(R0*S-h*Th)/C,R0*S])
 yfull=full(T,0,q0,v0);yred=rk(x0,exact,dt,steps)
 yagg=np.column_stack([yfull[:,:2],yfull[:,2:2+n].sum(1),(yfull[:,2:2+n]**2).sum(1),yfull[:,2+n:2+2*n].sum(1),yfull[:,-1]])
 exact_out.append(dict(n=n,state_dim=2+2*n,closure_dim=5,max_error=[float(v) for v in np.max(abs(yagg-yred),0)]))
 # five moments from initial state at q=v=0, J=0. S2,S3,S4,C1,C2.
 def moments(T0):
  return np.column_stack([(I**r).sum(1) for r in [2,3,4]]+[(I**r*T0).sum(1) for r in [1,2]])
 lam=R0/L;mu=h/C
 def weak(T0):
  S2,S3,S4,C1,C2=moments(T0).T
  def f(t,x):
   q1,v1,J1,W,Q1=x.T
   el=np.exp(-lam*t);em=np.exp(-mu*t)
   dd=mu-2*lam
   F=np.divide(el*el-em,dd,out=t*em.copy(),where=abs(dd)>1e-12)
   C1t=el*(em*C1+(R0/C)*F*S3)
   C2t=el*el*(em*C2+(R0/C)*F*S4)
   return np.column_stack([v1,(-k*q1-gam*v1+g*J1)/m,-lam*J1-n*g*v1/L-lam*C1t,-2*lam*W-lam*C2t,R0*(2*W+C2t)])
  x=rk(np.zeros((N,5)),f,dt,steps)
  Q0=R0*S2*(1-np.exp(-2*lam))/(2*lam)
  return x[:,1]*m,Q0,x[:,-1]
 p1,Q0,Q1=weak(T);p12,Q02,Q12=weak(T2)
 assert np.max(abs(p1-p12))<1e-10 and np.max(abs(Q1-Q12))<1e-10
 # Second-order contrasts: four additional mixed moment differences, common lower moments.
 D1=np.sum(I*(T2**2-T**2),1); D2=np.sum(I**2*(T2**2-T**2),1)
 D3=np.sum(I**3*d,1); D4=np.sum(I**4*d,1)
 def contrast(t,x):
  a,b,dc,q,v,J,S,QJ=x.T
  el=np.exp(-lam*t);em=np.exp(-mu*t);den=mu-2*lam
  F=np.divide(el*el-em,den,out=t*em.copy(),where=abs(den)>1e-12)
  B=R0/C*F
  P=a*em*D1+(a*B+b*em+el*dc)*D3
  H=2*el*a*em*D2+(2*el*(a*B+b*em)+el*el*dc)*D4
  return np.column_stack([-lam*a-lam*el*em,-lam*b-lam*el*B,
    -mu*dc+R0/C*(2*el*a+el*el*em),v,(-k*q-gam*v+g*J)/m,
    -lam*J-n*g*v/L-lam*P,-2*lam*S-2*lam*H,R0*(S+H)])
 as2=rk(np.zeros((N,8)),contrast,dt,steps)
 dp2=m*as2[:,4];dQ2=as2[:,7]
 for alpha in [0.0001,0.0002,0.0005,0.001,0.002,0.004,0.008]:
  ya=full(T,alpha);yb=full(T2,alpha)
  p=m*ya[:,1];QJ=ya[:,-1];pr=alpha*p1;qr=Q0+alpha*Q1
  # constant resistance at average initial temperature, no movement from sum I=0.
  eff=R0*(1+alpha*T.mean(1));qeff=eff*(I*I).sum(1)*(1-np.exp(-2*eff/L))/(2*eff/L)
  # unsigned momentum (capacity not direction) primary; unitless normalized error across samples
  out.append(dict(n=n,alpha=alpha,p_nrmse=normerr(abs(pr),abs(p)),Q_nrmse=normerr(qr,QJ),
    p_abs_rmse=float(np.sqrt(np.mean((pr-p)**2))),Q_abs_rmse=float(np.sqrt(np.mean((qr-QJ)**2))),
    Q_zero_nrmse=normerr(Q0,QJ),Q_effective_nrmse=normerr(qeff,QJ)))
  dp=m*(yb[:,1]-ya[:,1]);dQ=yb[:,-1]-ya[:,-1]
  pair_out.append(dict(n=n,alpha=alpha,pair_p_rms=float(np.sqrt(np.mean(dp**2))),pair_Q_rms=float(np.sqrt(np.mean(dQ**2))),
    contrast_p_nrmse=normerr(alpha**2*dp2,dp),contrast_Q_nrmse=normerr(alpha**2*dQ2,dQ),contrast_p_order=float(np.mean(np.sign(dp2)==np.sign(dp))),contrast_Q_order=float(np.mean(np.sign(dQ2)==np.sign(dQ))),pair_abs_p_rms=float(np.sqrt(np.mean((abs(m*yb[:,1])-abs(p))**2))),p_med_diff=median(abs(dp)),Q_med_diff=median(abs(dQ))))
  if alpha==.004:
   # Instrument perturbation at initialization, with the shared-current and
   # equal low-moment constraints known from the experimental protocol.
   orig=(D1,D2,D3,D4)
   for si,st in [(0.,.01),(.0001,.01),(.001,.1),(.01,1.)]:
    pp=[];qq=[]
    for _ in range(5):
     ih=I+rngnoise.normal(0,si/np.sqrt(2),I.shape);ih-=ih.mean(1,keepdims=True)
     ta=T+rngnoise.normal(0,st,T.shape);tb=T2+rngnoise.normal(0,st,T2.shape)
     aa=np.stack([np.ones_like(ih),ih,ih**2],2);qo,_=np.linalg.qr(aa)
     dd=tb-ta;dd-=np.einsum('nij,nj->ni',qo,np.einsum('nij,ni->nj',qo,dd))
     av=(ta+tb)/2;ta=av-dd/2;tb=av+dd/2
     D1=np.sum(ih*(tb**2-ta**2),1);D2=np.sum(ih**2*(tb**2-ta**2),1)
     D3=np.sum(ih**3*dd,1);D4=np.sum(ih**4*dd,1)
     xs=rk(np.zeros((N,8)),contrast,dt,steps)
     pp.append(alpha**2*m*xs[:,4]);qq.append(alpha**2*xs[:,7])
    pp=np.concatenate(pp);qq=np.concatenate(qq);pt=np.tile(dp,5);qt=np.tile(dQ,5)
    noise_results.append(dict(n=n,sigma_I=si,sigma_T=st,p_nrmse=normerr(pp,pt),Q_nrmse=normerr(qq,qt),
      p_order=float(np.mean(np.sign(pp)==np.sign(pt))),Q_order=float(np.mean(np.sign(qq)==np.sign(qt)))))
   D1,D2,D3,D4=orig
  rawhash.update(ya.tobytes()+yb.tobytes())
print('exact',exact_out,flush=True)
for n in (4,16,64):
 r=[x for x in out if x['n']==n];p=[x for x in pair_out if x['n']==n]
 print(n,[(x['alpha'],round(x['p_nrmse'],5),round(x['Q_nrmse'],7)) for x in r],flush=True)
 print('pair slope low',np.polyfit(np.log([x['alpha'] for x in p[:4]]),np.log([x['pair_p_rms'] for x in p[:4]]),1)[0],np.polyfit(np.log([x['alpha'] for x in p[:4]]),np.log([x['pair_Q_rms'] for x in p[:4]]),1)[0],flush=True)
json.dump(dict(seed=20270102,N=N,dt=dt,horizon=dt*steps,versions=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__),exact=exact_out,weak=out,pairs=pair_out,noise=noise_results,raw_hash=rawhash.hexdigest()),open('rm024_reduction.json','w'),indent=2)
