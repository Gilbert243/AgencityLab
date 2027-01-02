"""Counterexample: all current-graded thermal moments equal, distinct future."""
import numpy as np,json
m=2.; L=1.; R0=.8; alpha=.004; h=.15; C=2.;g=.7;k=1.;gam=.2
I=np.array([1.,1.,-1.,-1.]);T=np.array([[10.,30.,20.,20.],[20.,20.,20.,20.]])
x=np.column_stack([np.zeros((2,2)),np.repeat(I[None,:],2,axis=0),T])
def fun(x):
 q,v=x[:,0],x[:,1];I=x[:,2:6];T=x[:,6:10];R=R0*(1+alpha*T)
 return np.column_stack([v,(-k*q-gam*v+g*I.sum(1))/m,(-R*I-g*v[:,None])/L,(R*I**2-h*T)/C])
mom=np.stack([T@(I**r) for r in range(11)],1)
assert np.array_equal(mom[0],mom[1])
snapdiff=g*R0**2*alpha**2/L**2*(np.sum(I*T[0]**2)-np.sum(I*T[1]**2))
dt=.0005;ans=[]
for z in range(2000):
 a=fun(x);b=fun(x+dt*a/2);c=fun(x+dt*b/2);d=fun(x+dt*c);x+=dt*(a+2*b+2*c+d)/6
 if z+1 in [20,200,1000,2000]:
  t=(z+1)*dt;ans.append(dict(t=t,p_A=float(m*x[0,1]),p_B=float(m*x[1,1]),taylor=float(snapdiff*t**3/6)))
out=dict(moments_0_to_10=mom.tolist(),momentum_third_derivative_delta=snapdiff,results=ans)
json.dump(out,open('rm023_repeated_nodes.json','w'),indent=2)
print(out)
