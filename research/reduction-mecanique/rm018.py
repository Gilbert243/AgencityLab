import numpy as np,json
from scipy.integrate import solve_ivp
from scipy.stats import spearmanr
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score
E=np.e
def beta(q,v,a,j,L,tau,dt,w):
 v0=L/tau
 u=np.concatenate((q/L,v/v0),axis=1)
 X=np.concatenate((v/v0,tau*a/v0),axis=1)
 A=np.concatenate((tau*a/v0,tau*tau*j/v0),axis=1)
 k=round(w/dt);U=u[-k:]; V=u[-2*k:-k]; W=X[-2*k:-k]
 def corr(x,y):
  x=x-x.mean(axis=0); y=y-y.mean(axis=0)
  den=np.linalg.norm(x)*np.linalg.norm(y)
  return np.sum(x*y)/den if den else 0
 M=corr(U,V); O=corr(U,W); S=np.hypot(M,O);D=np.sqrt(X[-1]@X[-1]+(X[-1]@A[-1])**2)
 b=(complex(M,O)/S)*np.log1p((D-S)/(E+S)) if S else 0j
 return b,D,M,O
def harmonic(n,q0,v0,t0=0.,N=4096,center=0):
 w=2*np.pi;dt=w/N;t=t0+np.arange(-2*N+1,1)*dt
 q=center+(q0-center)*np.cos(n*t)+v0/n*np.sin(n*t);v=-(q0-center)*n*np.sin(n*t)+v0*np.cos(n*t);a=-n*n*(q-center);j=-n*n*v
 return beta(*(x[:,None] for x in (q,v,a,j)),1.,1.,dt,w)
m=2.;Pc=1.; q0=.5; H=.5
rest=[]
for n in range(1,13):
 b,D,M,O=harmonic(n,q0,0)
 K=E*np.expm1(b.real/Pc+np.log1p(1/E)); k=m*K/q0
 qpred=q0*np.cos(np.sqrt(k/m)*H); true=q0*np.cos(n*H)
 rest.append(dict(n=n,b=[b.real,b.imag],k=k,k_true=m*n*n,q_pred=qpred,q_true=true,D=D,M=M,O=O))
cross=[]
for n in range(1,13):
 b,D,M,O=harmonic(n,0,.5);h=1e-4
 b1=harmonic(n,0,.5,h)[0];bm=harmonic(n,0,.5,-h)[0]
 curvature=(b1.real+bm.real-2*b.real)/h**2
 theory=(.5**2*(n**4-n*n)+n**4*(n*n-1)**2*.5**4)/(.5*(E+.5))
 cross.append(dict(n=n,b=[b.real,b.imag],bdot=(b1.real-bm.real)/(2*h),b_ddot=curvature,theory=theory,q_future=.5/n*np.sin(n*H)))
# Same initial position and velocity, opposite accelerations and futures, reflection about q0
r1=harmonic(2,0,0,center=.5)[0];r2=harmonic(2,0,0,center=-.5)[0]
# fixed identical state, varying central mass; physically prescribed scale common to all
c=299792458.; L=1.5e11; vinit=42000.; T=L/vinit; tau=L/c; mgrav=1000.;pc=mgrav*c*c/tau
def orbit(mu,ratios=(.25,.5,1.,2.),N=512):
 def ode(t,y):
  r=y[:2];v=y[2:];return np.r_[v,-mu*r/np.linalg.norm(r)**3]
 sol=solve_ivp(ode,[0,-2*max(ratios)], [1.,0.,0.,1.],rtol=1e-11,atol=1e-13,dense_output=True)
 assert sol.success
 fut=solve_ivp(ode,[0,2.],[1.,0.,0.,1.],rtol=1e-11,atol=1e-13)
 result=[]
 for ratio in ratios:
  dt=ratio/N;t=np.arange(-2*N+1,1)*dt
  y=sol.sol(t).T;r=y[:,:2];v=y[:,2:];R=np.linalg.norm(r,axis=1)[:,None];a=-mu*r/R**3;j=-mu*(v/R**3-3*r*np.sum(r*v,axis=1)[:,None]/R**5)
  b,D,M,O=beta(r*L,v*vinit,a*vinit/T,j*vinit/T**2,L,tau,dt*T,ratio*T)
  # compare finite b variation over last 1% of common window, without future data
  tprev=-.01*ratio; tp=t+tprev
  yy=sol.sol(tp).T;rr=yy[:,:2];vv=yy[:,2:];RR=np.linalg.norm(rr,axis=1)[:,None];aa=-mu*rr/RR**3;jj=-mu*(vv/RR**3-3*rr*np.sum(rr*vv,axis=1)[:,None]/RR**5)
  if tp[0]<sol.t[-1]:
   # extend solution for this causal comparison
   ss=solve_ivp(ode,[0,-2.02*max(ratios)],[1.,0.,0.,1.],rtol=1e-11,atol=1e-13,dense_output=True)
   yy=ss.sol(tp).T;rr=yy[:,:2];vv=yy[:,2:];RR=np.linalg.norm(rr,axis=1)[:,None];aa=-mu*rr/RR**3;jj=-mu*(vv/RR**3-3*rr*np.sum(rr*vv,axis=1)[:,None]/RR**5)
  bp=beta(rr*L,vv*vinit,aa*vinit/T,jj*vinit/T**2,L,tau,dt*T,ratio*T)[0];db=b-bp
  result.append([mu,ratio,b.real,b.imag,abs(b),db.real,db.imag,abs(db),D,M,O,np.linalg.norm(fut.y[:2,-1]),int(mu<.5)])
 return result
mus=np.linspace(.2,1.4,241); rows=np.array([r for mu in mus for r in orbit(mu)])
# alternate mass parameter samples, no future used in features. threshold .5 excluded from evaluation.
scores={}
for w in (.25,.5,1.,2.):
 z=rows[rows[:,1]==w]; good=abs(z[:,0]-.5)>1e-10; tr=(np.arange(len(z))%2==0)&good;te=(~tr)&good
 def fit(cols):
  mod=make_pipeline(StandardScaler(),LogisticRegression(C=100,max_iter=5000));mod.fit(z[tr][:,cols],z[tr,-1]);return mod
 score={}
 for name,cols in [('b_abs',[4]),('b_complex',[2,3]),('delta_b',[5,6]),('b_plus_delta',[2,3,5,6])]:
  mod=fit(cols);score[name]=float(accuracy_score(z[te,-1],mod.predict(z[te][:,cols])))
  if name=='b_complex':
   score['transfer']={str(ww):float(accuracy_score(z[te,-1],mod.predict(rows[rows[:,1]==ww][te][:,cols]))) for ww in (.25,.5,1.,2.)}
 score['rho_abs_mu']=float(spearmanr(z[:,0],z[:,4]).statistic)
 score['classical_acceleration']=1.
 score['closest_to_threshold']=[dict(mu=float(r[0]),b=r[2:4].tolist(),db=r[5:7].tolist()) for r in z[np.argsort(abs(z[:,0]-.5))[:3]]]
 scores[str(w)]=score
out={'rest':rest,'cross':cross,'reflection':{'b1':[r1.real,r1.imag],'b2':[r2.real,r2.imag],'future_q1':.5*(1-np.cos(1)),'future_q2':-.5*(1-np.cos(1))},'gravity':scores,'gravity_examples':rows[np.isin(np.round(rows[:,0],6),[.4,.6,1.])].tolist(),'rows':rows.tolist()}
json.dump(out,open('/tmp/rm018_results.json','w'),indent=2)
print('rest',rest[:3], 'max error',max(abs(r['k']/r['k_true']-1) for r in rest));print('cross',cross[:3]);print('reflection',out['reflection']);print('gravity',json.dumps(scores,indent=2));print('examples',out['gravity_examples'])
