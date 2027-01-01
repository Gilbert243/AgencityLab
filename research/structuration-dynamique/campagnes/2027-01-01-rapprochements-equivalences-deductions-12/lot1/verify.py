from fractions import Fraction as F
from itertools import product
from collections import defaultdict
import json

def var(values,weights):
    mu=sum(x*w for x,w in zip(values,weights))
    return sum(w*(x-mu)**2 for x,w in zip(values,weights))

def cov(u,v,w):
    a=sum(t*p for t,p in zip(u,w)); c=sum(t*p for t,p in zip(v,w))
    return sum(p*(x-a)*(y-c) for x,y,p in zip(u,v,w))

def loss_profile(r,s,w):
    return var([a-c for a,c in zip(r,s)],w)

def apply(x,e,p=F(1,4)):
    i,j=e;y=list(x);d=p*(x[i]-x[j]);y[i]-=d;y[j]+=d;return tuple(y)

# Exhaust all joint binary laws with denominator 12.
n=12; cells=list(product(range(2),repeat=2)); counts=0; extrema=defaultdict(list)
for a in range(n+1):
    for c in range(n-a+1):
        for d in range(n-a-c+1):
            e=n-a-c-d
            w=list(map(lambda z:F(z,n),(a,c,d,e)))
            X,Y=zip(*cells)
            p=sum(x*t for x,t in zip(X,w));q=sum(y*t for y,t in zip(Y,w))
            r=loss_profile(X,Y,w)
            assert r==var(X,w)+var(Y,w)-2*cov(X,Y,w)
            vmin=abs(p-q)-(p-q)**2;vmax=min(p+q,2-p-q)-(p-q)**2
            assert vmin<=r<=vmax
            extrema[(p,q)].append(r);counts+=1
for (p,q),v in extrema.items():
    assert min(v)==abs(p-q)-(p-q)**2 and max(v)==min(p+q,2-p-q)-(p-q)**2
# Thermal witness from 10: two equal T1, opposite latent distributions.
z=tuple(map(F,(400,300,300)))
states=[apply(apply(z,(0,1)),(1,2)),apply(apply(z,(1,2)),(0,1))]
r=[apply(x,(0,1))[0] for x in states]
s=[apply(x,(0,2))[0] for x in states];w=[F(1,2)]*2
thermal={"AB":[str(x) for x in r],"AC":[str(x) for x in s],
         "var_AB":str(var(r,w)),"var_AC":str(var(s,w)),
         "covariance":str(cov(r,s,w)),"contrast_variance":str(loss_profile(r,s,w))}
assert loss_profile(r,s,w)==var(r,w)+var(s,w)-2*cov(r,s,w)
# Same marginals if coupling is not attested; reversal of one vector pairs them differently.
assert loss_profile(r,list(reversed(s)),w)==0
thermal["alternative_comonotonic_pairing_variance"]=str(loss_profile(r,list(reversed(s)),w))
# Shannon information of revealing either of two independent fair bits is 1 bit,
# while losses for estimating first bit differ.
u=[a for a,c in cells];v=[c for a,c in cells];weights=[F(1,4)]*4
assert var(u,weights)==F(1,4)
res={"exact_joint_laws":counts,"marginal_pairs":len(extrema),
     "thermal":thermal,
     "same_information_different_risk":{"mutual_information_bits_each":1,"predict_first_bit_after_reveal_first":"0","after_reveal_second":"1/4"}}
print(json.dumps(res,indent=2))
