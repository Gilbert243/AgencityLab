from fractions import Fraction as F
from itertools import product
import math,json
# Universal contexts in discrete time, exact.
profiles=list(product(range(3),repeat=4));n=0
for a in profiles:
    for q in profiles:
        indist=all((all(x+y<=2 for x,y in zip(a,c)))==(all(x+y<=2 for x,y in zip(q,c))) for c in profiles)
        assert indist==(a==q)
        n+=1
# Exact analytical channel formula; numerical verification independent piece composition.
A=2.;T=1.;K=1.;D=.7;lam=.2;R=math.exp(-K);d=K/A;H=T-d
h=[H/3]*3
delta=.06
q=[h[0]+delta,h[1]-(1+R)*delta,h[2]+R*delta]
assert min(q)>0
def chan(gap):
    out=(1.,0.,0.)
    for a,dt in [(0,gap[0]),(A,d/2),(0,gap[1]),(A,d/2),(0,gap[2])]:
        r=math.exp(-a*dt);z=D/a*(1-r*r) if a else 2*D*dt
        out=(r*out[0],r*out[1]+(1-r)*lam,r*r*out[2]+z)
    return out
u,v=chan(h),chan(q)
assert max(abs(x-y) for x,y in zip(u,v))<1e-14
# Deterministic heat family, exact rational normalized rate budgets.
lam=F(1);C=F(1);tau=F(1)
def matvec(L,x):return [sum(L[i][j]*x[j] for j in range(3)) for i in range(3)]
samples=[]
for i in range(101):
    k=F(i,200);s=C*lam-2*k
    L=[[s+k,-s,-k],[-s,2*s,-s],[-k,-s,s+k]]
    mu=3*s/C
    x=[1,0,-1];y=[1,-2,1]
    assert matvec(L,x)==[C*lam*i for i in x]
    assert matvec(L,y)==[C*mu*i for i in y]
    budget=(2*s+k)*tau/C
    assert 2*budget==(lam+mu)*tau
    samples.append(budget)
assert min(samples)==F(1,2) and max(samples)==2
mu=F(1);s=C*mu/3;k=C*(lam-mu/3)/2
localx=lam/2;localy=2*mu/3;persistent=(lam+mu)/2*2
assert localx+localy==F(7,6) and persistent==2
print(json.dumps({'profile_pair_checks':n,'gap_first':h,'gap_second':q,'shared_endpoint_first':u,'shared_endpoint_second':v,'max_endpoint_error':max(abs(x-y) for x,y in zip(u,v)),'heat_families':len(samples),'budget_min_exact':str(min(samples)),'budget_max_exact':str(max(samples)),'local_min_sum':str(localx+localy),'persistent_min':str(persistent)},indent=2))
