from itertools import product
def prefixes(w):
    p=[0]
    for x in w:p.append(p[-1]+x)
    return p
def sig(w):
    p=prefixes(w);return p[-1],min(p),max(p)
def cap(x,y):
    return max(a+c for a,c in zip(prefixes(x),prefixes(y)))
u=(1,-1,0,0);v=(0,0,1,-1);z=u
assert sig(u)==sig(v)==sig(z)==(0,0,1)
assert cap(u,z)==2 and cap(v,z)==1
# For every distinct pair of nonnegative prefix histories, a partner pulse
# at a differing coordinate distinguishes their shared-capacity requirement.
histories=[p for p in product(range(3),repeat=4) if p[-1]==0]
checked=0
for x,y in product(histories,repeat=2):
    if x==y:continue
    t=next(i for i,(a,b) in enumerate(zip(x,y)) if a!=b)
    p=[3 if i==t else 0 for i in range(4)]
    assert max(a+c for a,c in zip(x,p))==x[t]+3
    assert max(a+c for a,c in zip(y,p))==y[t]+3
    assert x[t]+3!=y[t]+3
    checked+=1
print({"counterexample_capacities":[cap(u,z),cap(v,z)],"ordered_distinguishing_pairs":checked})
