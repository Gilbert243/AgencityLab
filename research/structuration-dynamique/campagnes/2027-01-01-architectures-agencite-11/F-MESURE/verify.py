import math,json
from statistics import fmean
def corr(x,y):
    a=fmean(x);b0=fmean(y)
    xx=sum((v-a)**2 for v in x);yy=sum((v-b0)**2 for v in y)
    return sum((u-a)*(v-b0) for u,v in zip(x,y))/math.sqrt(xx*yy) if xx*yy else 0.
def descriptor(scale,omega,t,n=2048):
    w=2*math.pi/omega
    ts=[t-w+(i+.5)*w/n for i in range(n)]
    u=[scale*math.sin(omega*s) for s in ts]
    old=[scale*math.sin(omega*(s-w)) for s in ts]
    old_derivative=[scale*omega*math.cos(omega*(s-w)) for s in ts]
    M=corr(u,old);O=corr(u,old_derivative)
    S=math.hypot(M,O)
    X=scale*omega*math.cos(omega*t);A=-scale*omega**2*math.sin(omega*t)
    D=math.hypot(X,A*X);J=math.log((math.e+D)/(math.e+S))
    beta=J*complex(M,O)/S if S else 0j
    return dict(D=D,M=M,O=O,S=S,J=J,beta=[beta.real,beta.imag])
time=[descriptor(1,w,0) for w in (1,2)]
assert abs(time[0]['J'])<1e-12 and time[1]['J']>.2
# Same observed trajectory and declared norm of available drive support; different allowed directions.
# Unit mass, initial position and velocity 0, controls bounded by 1, horizon T=1.
# Nominal zero command. Axis-specific drive: x in [-1/2,1/2] or x=0.
x_axis=(-.5,.5); y_axis=(0.,0.)
# Non-injective algebra of the terminal step alone, D=S positive.
for S in (.25,.75,1.):
    J=math.log((math.e+S)/(math.e+S))
    assert J==0.
# Signed J reverses actual phase; test no accidental sign erasure.
M,O,D=1.,0.,0.
J=math.log(math.e/(math.e+1))
assert J<0 and math.atan2(0.,J)==math.pi
print(json.dumps({'time_scaling_raw_derivatives':time,'mechanical_nominal':{'observed_signal':'zero in both','reachable_x_T1':[x_axis,y_axis]},'signed_J_example':J,'constant_observation_S':0},indent=2))
