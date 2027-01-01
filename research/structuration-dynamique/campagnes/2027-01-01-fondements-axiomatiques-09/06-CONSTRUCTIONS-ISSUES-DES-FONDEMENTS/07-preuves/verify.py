"""Combinatorial witnesses only, no physical simulation or data."""
import itertools
from fractions import Fraction as F
import json

def energy_witness(n,edges):
    adj=[[] for _ in range(n)]
    for u,v,w in edges:
        adj[u].append((v,w))
        adj[v].append((u,-w))
    x=[None]*n
    for r in range(n):
        if x[r] is not None: continue
        x[r]=0
        stack=[r]
        while stack:
            u=stack.pop()
            for v,w in adj[u]:
                target=x[u]+w
                if x[v] is None:
                    x[v]=target
                    stack.append(v)
                elif x[v]!=target: return None
    return x

def entropy_witness(n,edges):
    x=[0]*n # fictitious source
    for _ in range(n-1):
        y=x[:]
        for u,v,w in edges:
            y[v]=max(y[v],x[u]+w)
        x=y
    if any(x[v]<x[u]+w for u,v,w in edges): return None
    return x

def cycles(n,edges):
    d={(u,v):w for u,v,w in edges}
    out=[]
    for k in range(2,n+1):
        for x in itertools.permutations(range(n),k):
            if x[0]!=min(x):continue
            pairs=list(zip(x,x[1:]+x[:1]))
            if all(p in d for p in pairs):
                out.append((sum(d[p] for p in pairs),k))
    return out

n=3
pairs=list(itertools.permutations(range(n),2))
N=0
energy_pass=entropy_pass=0
for labels in itertools.product((None,-1,0,1),repeat=len(pairs)):
    edges=[(u,v,w) for (u,v),w in zip(pairs,labels) if w is not None]
    ew=energy_witness(n,edges)
    # A solution in each weak component can place its root at zero,
    # then simple nonoriented paths length <=2 bound values by [-2,2].
    brute_e=any(all(x[v]-x[u]==w for u,v,w in edges) for x in itertools.product(range(-2,3),repeat=n))
    assert (ew is not None)==brute_e
    if ew is not None:
        assert all(ew[v]-ew[u]==w for u,v,w in edges)
        energy_pass+=1
    sw=entropy_witness(n,edges)
    cc=cycles(n,edges)
    assert (sw is not None)==all(weight<=0 for weight,_ in cc)
    if sw is not None:
        assert all(sw[v]-sw[u]>=w for u,v,w in edges)
        entropy_pass+=1
    # Independently enumerate possible witness values; longest simple path from
    # source has <=2 nonzero arcs and thus weights in [0,2].
    brute_s=any(all(x[v]-x[u]>=w for u,v,w in edges) for x in itertools.product(range(3),repeat=n))
    assert (sw is not None)==brute_s
    N+=1
e=[(0,1,F(60)),(1,2,F(-60)),(2,0,F(0))]
ss=[(0,1,F(1,5)),(1,2,F(-1,10)),(2,0,F(0))]
assert energy_witness(3,e)==[0,60,0]
assert entropy_witness(3,ss) is None
assert all(entropy_witness(3,[a for i,a in enumerate(ss) if i!=j]) is not None for j in range(3))
delta=max(F(0),max(w/k for w,k in cycles(3,ss)))
assert delta==F(1,30)
assert entropy_witness(3,[(u,v,w-delta) for u,v,w in ss]) is not None
split=[(0,1,F(1,5)),(1,2,F(-1,10)),(2,3,F(0))]
assert entropy_witness(4,split) is not None
# The energy witness can be refuted on the acyclic diamond by differing path sums.
diamond=[(0,1,1),(1,3,1),(0,2,2),(2,3,1)]
assert cycles(4,diamond)==[] and energy_witness(4,diamond) is None
print(json.dumps({"graphs_exhaustive":N,"energy_compatible_graphs":energy_pass,
 "entropy_compatible_graphs":entropy_pass,"triple_energy_J":[0,60,0],
 "triple_entropy_cycle_J_per_K":str(sum(w for _,_,w in ss)),
 "triple_uniform_correction":str(delta),
 "split_state_dag":"PASS","acyclic_diamond_energy_obstruction":"PASS",
 "scope":"integer and rational graph tests, no physical data"},indent=2))
