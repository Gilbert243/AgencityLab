"""Finite equal-weight port measures: exact integer orbit separation."""
import itertools,json
from collections import defaultdict
nodes=list(itertools.combinations_with_replacement(range(-2,3),4))
exponents=[(r,d-r) for d in range(1,5) for r in range(d+1)]
count=[0,0,0,0];examples={};total=0
for I in nodes:
 for T in nodes:
  seen=[defaultdict(set) for _ in range(4)]
  for t in set(itertools.permutations(T)):
   orbit=tuple(sorted(zip(I,t)))
   vals=[sum(i**r*j**s for i,j in orbit) for r,s in exponents]
   for degree,lim in enumerate([2,5,9,14]): seen[degree][tuple(vals[:lim])].add(orbit)
  total+=1
  for d,s in enumerate(seen):
   coll=[v for v in s.values() if len(v)>1]
   if coll:
    count[d]+=1
    if str(d+1) not in examples:examples[str(d+1)]=[list(x) for x in sorted(coll[0])[:2]]
assert count[3]==0
out=dict(total_marginal_multisets=total,ambiguous_by_max_degree=count,examples=examples,exponents=exponents)
json.dump(out,open('rm023_mixed_moments.json','w'),indent=2)
print(out)
# Translate/rescale exact degree-3 collision into physical units, zero net current.
import numpy as np
I=np.array([-2,-1,0,1],float);I=(I-I.mean())*.5
T=np.array([[-1,1,-2,0],[0,-2,1,-1]],float)+20.
v=np.array([[sum(I**r*T[a]**s) for r,s in exponents] for a in [0,1]])
assert np.array_equal(v[0,:9],v[1,:9]);assert not np.array_equal(v[0],v[1])
m=2.;L=1.;R0=.8;alpha=.004;h=.15;C=2.;g=.7;k=1.;gam=.2
x=np.column_stack([np.zeros((2,2)),np.repeat(I[None,:],2,axis=0),T])
def fun(x):
 q,u=x[:,0],x[:,1];i=x[:,2:6];theta=x[:,6:10];R=R0*(1+alpha*theta)
 return np.column_stack([u,(-k*q-gam*u+g*i.sum(1))/m,(-R*i-g*u[:,None])/L,(R*i*i-h*theta)/C])
snapdiff=g*R0**2*alpha**2/L**2*(np.sum(I*(T[0]**2-T[1]**2))-(L/C)*np.sum(I**3*(T[0]-T[1])))
dt=.0005;ans=[]
for z in range(2000):
 a=fun(x);b=fun(x+dt*a/2);c=fun(x+dt*b/2);d=fun(x+dt*c);x+=dt*(a+2*b+2*c+d)/6
 if z+1 in [20,200,1000,2000]:
  t=(z+1)*dt;ans.append(dict(t=t,pA=float(m*x[0,1]),pB=float(m*x[1,1]),dp=float(m*(x[0,1]-x[1,1])),taylor=float(snapdiff*t**3/6)))
out['physical_degree3_collision']=dict(I=I.tolist(),theta=T.tolist(),moments=v.tolist(),snap_m_delta=float(snapdiff),results=ans)
json.dump(out,open('rm023_mixed_moments.json','w'),indent=2)
print(out['physical_degree3_collision'])
