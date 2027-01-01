import numpy as np
import recalcul as r
from math import sin,cos,pi
import json
# Standalone reduced electromechanical motor with capacitor and reciprocal k coupling.
m,L,C,R0,alpha,k,gamma,ks,Cth,G,Ta=12,.05,10,1.2,.0039,1.8,4.,2.,180,1.5,293.15
T0=15.; END=32.; dt=.005
q0,v0,Q0,i0,Tinit=0,0,40,0,Ta
r.PAR.update({'Q':(5,10,40),'i':(.05/1.2,1,40),'V':(120,.2/2700,1.5),'n':(120,.2/.0269815385,1.5)})
def force(t):
    return -4*sin(pi*(t-T0)/5)**2 if T0<t<T0+5 else 0.
def baseline(t):return .35+.2*sin(2*pi*t/8)+.1*cos(2*pi*t/3.7)
def rates(t,x,gain):
    q,v,Q,i,T,W=x; R=R0*(1+alpha*(T-Ta)); F=force(t); I=baseline(t)-gain*F; V=Q/C; heat=R*i*i+gamma*v*v
    return np.array([v,(k*i-gamma*v-ks*q+F)/m,I-i,(V-R*i-k*v)/L,(heat-G*(T-Ta))/Cth,V*I+F*v-G*(T-Ta)])
def sim(gain,dt):
    t=np.arange(round(END/dt)+1)*dt; x=np.zeros((len(t),6)); x[0]=[q0,v0,Q0,i0,Tinit,0]
    for j,s in enumerate(t[:-1]):
        y=x[j]; a=rates(s,y,gain);b=rates(s+dt/2,y+a*dt/2,gain);c=rates(s+dt/2,y+b*dt/2,gain);d=rates(s+dt,y+c*dt,gain);x[j+1]=y+dt*(a+2*b+2*c+d)/6
    q,v,Q,i,T,W=x.T
    p=(Q/C)*(np.array([baseline(s)-gain*force(s) for s in t]))
    H=.5*m*v*v+.5*ks*q*q+Q*Q/(2*C)+.5*L*i*i+Cth*(T-Ta)
    a={}
    coord={'q':q,'v':v,'Q':Q,'i':i,'U':Cth*(T-Ta),'V':np.full_like(t,.2/2700),'n':np.full_like(t,.2/.0269815385)}
    for key,u in coord.items():
        I,scale=r.integers(np.asarray([[format(y,'.16g')] for y in u]));a[key]=r.pipe(r.prep(I,scale,dt,key),round(2.5/dt))[0]
    z=np.stack((a['q']+a['v'],a['U']+a['V']+a['n'],a['Q']+a['i']),axis=1)
    return t,x,z,float(np.max(abs(H-H[0]-W))),float(p.max())
def row(t,x,z,sec):
    j=round(sec/(t[1]-t[0]));return {'t':t[j],'q':x[j,0],'v':x[j,1],'Q':x[j,2],'i':x[j,3],'T':x[j,4],'b_abs':list(map(float,abs(z[j]))),'b_re':list(map(float,z[j].real)),'b_im':list(map(float,z[j].imag))}
trials=[]
for h in [.01,.005,.0025]:
    A=sim(0,h);B=sim(.2,h);t,x,z,err,p=A;tb,xb,zb,errb,pb=B; common=t< T0-2*h
    assert np.array_equal(x[common],xb[common]); assert np.array_equal(z[common],zb[common],equal_nan=True)
    seg=(t>5)&common
    max_diff=np.max(abs(z[seg]-zb[seg]),axis=0);assert not np.any(max_diff)
    rows={str(g):[row(*data[:3],t) for t in [12,14.5,15,15.5,17,20,25,30]] for g,data in [(0,A),(.2,B)]}
    trials.append({'dt':h,'energy_balance_residual_max':max(err,errb),'source_power_max':max(p,pb),'common_nonzero_fraction':list(np.mean(abs(z[seg])>1e-5,axis=0)),'common_max_difference':list(map(float,max_diff)),'rows':rows})
    print(json.dumps(trials[-1]))
open('results.json','w').write(json.dumps(trials,indent=2))
