"""Small exhaustive checks of finite statements 09-A and 09-B; no physical data."""
from itertools import product, combinations
from collections import Counter
import json
from pathlib import Path
import sympy as sp

def components(n, edges):
    c=list(range(n))
    for i,j in edges:
        a,z=c[i],c[j]
        if a!=z: c=[a if q==z else q for q in c]
    return len(set(c))

def incidence(n, edges):
    rows=[]
    for i,j in edges:
        row=[0]*n
        row[i]+=1;row[j]-=1
        rows.append(row)
    return sp.Matrix(rows) if rows else sp.zeros(0,n)

# All endomaps on 3 configurations and all observable partitions represented by
# ternary maps. Every exact rank check compares to graph connectivity.
n=3; maps=list(product(range(n),repeat=n)); count=0
distribution=Counter(); reduction=Counter()
for f in maps:
    ef=list(enumerate(f)); d=components(n,ef)
    assert n-incidence(n,ef).rank()==d
    distribution[str(d)]+=1
    for p in maps:
        ep=[(i,j) for i,j in combinations(range(n),2) if p[i]==p[j]]
        v=components(n,ef+ep)
        assert n-incidence(n,ef+ep).rank()==v<=d
        reduction[str(d-v)]+=1
        count+=1
# Family union, two maps plus a single observation (fixed identity or coarse)
pairs=0
for f,g in product(maps,repeat=2):
    ef=list(enumerate(f));eg=list(enumerate(g))
    assert n-incidence(n,ef+eg).rank()==components(n,ef+eg)
    assert components(n,ef+eg)<=min(components(n,ef),components(n,eg))
    pairs+=1

# All nonempty subfamilies of 7 nonzero role incidence patterns for 3 roles.
# For each, verify certificate and build exact nonnegative ambiguity otherwise.
patterns=[p for p in product((0,1),repeat=3) if any(p)]
k=0; unique=0; ambiguous=0
for size in range(1,8):
    for pat in combinations(patterns,size):
        H=sp.Matrix(pat).T
        ones=sp.ones(1,size)
        yes=H.rank()==H.col_join(ones).rank()
        if yes:
            sol=sp.linsolve((H.T,ones.T))
            assert sol!=sp.EmptySet
            candidate=next(iter(sol))
            assert H.T*sp.Matrix(candidate)==ones.T
            unique+=1
        else:
            v=next(v for v in H.nullspace() if (ones*v)[0]!=0)
            u=sp.Matrix([max(0,x) for x in v]);w=sp.Matrix([max(0,-x) for x in v])
            assert H*u==H*w and sum(u)!=sum(w)
            ambiguous+=1
        k+=1
res={"A_map_observation_checks":count,"A_family_pair_checks":pairs,"A_dims":dict(distribution),
     "A_visible_dimension_loss":dict(reduction),"B_incidence_patterns_checked":k,
     "B_identifiable":unique,"B_ambiguous":ambiguous,
     "witness":{"noninjective_invariant_dims":components(3,list(enumerate((0,0,2)))),
                "bijective_cycle_dims":components(3,list(enumerate((1,2,0))))}}
Path(__file__).with_name("root_results.json").write_text(json.dumps(res,indent=2)+"\n")
print(json.dumps(res,indent=2))
