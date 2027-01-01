import math,random,json
r=random.Random(20270101)
max_identity_error=0
max_bound_excess=0
for _ in range(1000):
    n=r.randint(2,6); j=r.uniform(.1,4); L=r.uniform(.1,3)
    # mixtures of symmetric two-direction samples, normalized to equal apparent totals
    ratios=[];weights=[]
    for i in range(n):
        e=r.uniform(0,L); h=math.exp(e); w=r.uniform(.1,1)
        ratios.extend((h,1/h));weights.extend((w/(h+1),w*h/(h+1)))
    den=sum(weights); y=[j*u/den for u in weights];x=[v*u for v,u in zip(y,ratios)]
    A=sum(x);C=sum(y)
    resolved=sum((u-v)*math.log(u/v) for u,v in zip(x,y))
    agg=(A-C)*math.log(A/C)
    p=[u/A for u in x];q=[v/C for v in y]
    delta=A*sum(u*math.log(u/v) for u,v in zip(p,q))+C*sum(v*math.log(v/u) for u,v in zip(p,q))
    err=abs(resolved-agg-delta);max_identity_error=max(max_identity_error,err)
    max_bound_excess=max(max_bound_excess,delta-2*j*L*math.tanh(L/2))
    assert err<1e-10 and delta>=-1e-10 and delta<=2*j*L*math.tanh(L/2)+1e-10
checks=[]
for L in (.1,1,2,3,10):
    h=math.exp(L);j=1;q=[1/(h+1),h/(h+1)];p=[h*q[0],q[1]/h]
    resolved=sum((u-v)*math.log(u/v) for u,v in zip(p,q))
    bound=2*L*math.tanh(L/2)
    assert abs(resolved-bound)<1e-12
    checks.append({'L':L,'value':resolved,'bound':bound})
print(json.dumps({'mixture_checks':1000,'maximum_identity_error':max_identity_error,'maximum_bound_excess':max_bound_excess,'exact_boundary_witnesses':checks},indent=2))
