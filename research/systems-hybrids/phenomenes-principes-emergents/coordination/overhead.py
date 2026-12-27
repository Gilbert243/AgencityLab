"""Analytical-model test: explicit modulation energy fraction chi.
Run python overhead.py > overhead.json. Standard-library only; no measurement."""
import json, math, random, platform
rng=random.Random(20261227)
def evaluate(r,chi,a):
    m=sum(r)/len(r)
    r=[v/m for v in r]
    H=sum(1/v for v in r)/len(r)
    p=math.sqrt((1-chi)/H)
    q=[p/v for v in r]
    avg=lambda f:sum(f(v) for v in q)/len(q)
    F=lambda u:-u*math.expm1(-a/u)
    power=p*sum(q)/len(q)
    return avg(F)-F(1), avg(lambda v:v), H, power
checks=0; examples=[]
for i in range(250):
    r=[math.exp(rng.uniform(-2,2)) for _ in range(rng.randint(2,25))]
    m=sum(r)/len(r)
    H=m*sum(1/v for v in r)/len(r)
    boundary=1-1/H
    for frac in [0,.5,.99,1,1.01]:
        chi=min(.9999,frac*boundary)
        if chi>=boundary:
            for a in [.01,.1,1,10,100]:
                delta,qmean,H1,power=evaluate(r,chi,a)
                assert delta<=1e-12
                assert abs(power+chi-1)<1e-12
                checks+=1
        else:
            assert evaluate(r,chi,1e-3)[0]<0
            hi=10.
            while evaluate(r,chi,hi)[0]<0 and hi<100000:hi*=2
            assert evaluate(r,chi,hi)[0]>0
            checks+=2
for eps in [.1,.25,.5,.75,.9]:
    r=[1+eps*math.cos(2*math.pi*j/4096) for j in range(4096)]
    threshold=1-math.sqrt(1-eps*eps)
    for frac in [0,.5,.99,1,1.01]:
        chi=frac*threshold
        row=dict(epsilon=eps,chi_critical=threshold,chi=chi)
        for a in [.1,1,2,5,10,50]:
            gain,qmean,H,power=evaluate(r,chi,a)
            row.update(mean_flow=qmean,total_power=power+chi)
            row[str(a)]=gain
        examples.append(row)
print(json.dumps(dict(python=platform.python_version(),seed=20261227,checks=checks,examples=examples),indent=2))
