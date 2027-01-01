from itertools import product, combinations, permutations
from fractions import Fraction as F
import json

# 3x3 bipartite graph, x nodes 0..2, p nodes 3..5.
edges = [(i,3+j) for i in range(3) for j in range(3)]
index = {e:k for k,e in enumerate(edges)}
cycles = {}
for k in (2,3):
    for xs in combinations(range(3),k):
        for xp in permutations(xs[1:]):
            order_x = (xs[0],)+xp
            for ys in permutations(range(3,6),k):
                signed={}
                for h in range(k):
                    signed[index[(order_x[h],ys[h])]]=1
                    signed[index[(order_x[(h+1)%k],ys[h])]]=-1
                key=tuple(sorted(signed))
                sign=signed[key[0]]
                cycles[key]=tuple((j,signed[j]*sign) for j in key)
assert len(cycles)==15
def exact_distance(w):
    return max((F(abs(sum(s*w[j] for j,s in cyc)),len(cyc))
                for cyc in cycles.values() if all(w[j] is not None for j,s in cyc)), default=F(0))
def potential(w,tol):
    # Difference constraints with super-source of zero-weight arcs.
    arcs=[]
    for (u,v),z in zip(edges,w):
        if z is not None:
            arcs.extend([(u,v,F(z)+tol),(v,u,-F(z)+tol)])
    dist=[F(0)]*6
    for _ in range(6):
        changed=False
        for u,v,d in arcs:
            if dist[v]>dist[u]+d:
                dist[v]=dist[u]+d; changed=True
        if not changed: break
    else:
        return None
    assert all(z is None or abs(dist[v]-dist[u]-z)<=tol
               for (u,v),z in zip(edges,w))
    return dist

hist={}
positive=0; zero=0; tested=0
for w in product((None,0,1),repeat=9):
    delta=exact_distance(w)
    assert potential(w,delta) is not None
    if delta>0:
        assert potential(w,delta-F(1,100)) is None
        positive+=1
    else:
        zero+=1
    hist[str(delta)]=hist.get(str(delta),0)+1
    tested+=1

g=[1,2,3]; p=[1,2,4]
allowed={(0,0),(0,1),(1,1),(1,2),(2,2),(2,0)}
w=tuple(g[i]*p[j] if (i,j) in allowed else None for i in range(3) for j in range(3))
delta=exact_distance(w); pot=potential(w,delta)
assert delta==F(2,3)
assert not any(len(cyc)==4 and all(w[j] is not None for j,s in cyc) for cyc in cycles.values())
# Two independent passive channels. Flux vector is causal transfer coordinate.
flux=lambda x,p: tuple(F(a)*F(z) for a,z in zip(x,p))
x=(2,2); xp=(2,3)
assert flux(x,(1,0))==flux(xp,(1,0))==(2,0)
assert flux(x,(0,1))!=(flux(xp,(0,1)))
# Positive fixed flux despite nonzero opposite partial contributions.
comp=[]
for k in range(17):
    t=F(k,4); conductance=2+t; drive=6/conductance
    dg=F(1); dp=-6/conductance**2
    internal=dg*drive; external=conductance*dp
    assert conductance*drive==6 and internal+external==0 and internal>0
    comp.append({'t':str(t),'g':str(conductance),'delta_T':str(drive),
                 'internal_W_per_s':str(internal),'external_W_per_s':str(external)})
# Agreement only on common admissible potentials is not an equivalence.
partial = [{"alpha":0,"gamma":1}, {"alpha":0,"beta":0}, {"beta":0,"gamma":2}]
def common_agree(a,z):
    common=a.keys() & z.keys()
    return bool(common) and all(a[k]==z[k] for k in common)
assert common_agree(partial[0],partial[1])
assert common_agree(partial[1],partial[2])
assert not common_agree(partial[0],partial[2])
result={"partial_response_nontransitive":partial,"weighted_graphs":tested,"cycle_count_full":len(cycles),"exact_additive":zero,
        "nonadditive":positive,"distance_histogram":hist,
        "physical_six_cycle":{"observed_fluxes_W":list(w),"distance_W":str(delta),
        "potential_labels_W":[str(y) for y in pot],
        "max_residual_W":str(max(abs(pot[v]-pot[u]-z) for (u,v),z in zip(edges,w) if z is not None))},
        "silent_channel":{"initial":list(flux(x,(1,0))),"changed":list(flux(xp,(1,0))),
                           "other_boundary_initial":list(flux(x,(0,1))),"other_boundary_changed":list(flux(xp,(0,1)))},
        "compensation":comp}
print(json.dumps(result,indent=2,default=str))
