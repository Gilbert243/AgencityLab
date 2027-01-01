"""Finite group witnesses of gluing/visibility; not a physical experiment."""
import itertools,json
import sympy as s
G=list(itertools.permutations(range(3)))
identity=tuple(range(3))
def mul(g,h):return tuple(g[h[i]] for i in range(3))
def inv(g):return tuple(g.index(i) for i in range(3))
def group(gs):
    H={identity}; frontier=[identity]
    while frontier:
        h=frontier.pop()
        for g in gs:
            w=mul(g,h)
            if w not in H: H.add(w);frontier.append(w)
    return H
K={g for g in G if g[0]==0}
def coset(g,H):return frozenset(mul(g,h) for h in H)
def conj(g,H):return {mul(mul(g,h),inv(g)) for h in H}
hist={}
checks=0
for h1,h2 in itertools.product(G,repeat=2):
    H=group((h1,h2))
    visible={coset(x,K) for x in G if coset(mul(h1,x),K)==coset(x,K) and coset(mul(h2,x),K)==coset(x,K)}
    pred={coset(x,K) for x in G if H<=conj(x,K)}
    assert visible==pred
    real=[x for x in G if mul(h1,x)==x and mul(h2,x)==x]
    assert bool(real)==(H=={identity})
    assert all(coset(x,K) in visible for x in real)
    key=str((len(H),len(visible),len(real)))
    hist[key]=hist.get(key,0)+1
    checks+=1
h12=(1,0,2);h23=(0,2,1)
assert mul(h12,h23)!=mul(h23,h12)
assert group((h12,h23))==set(G)
assert all(any(g[i]==i for i in range(3)) for g in (h12,h23))
assert not any(h12[i]==i and h23[i]==i for i in range(3))
# Only observation label fixed at 0: nontrivial holonomy h23 hidden
assert h23!=identity and coset(h23,K)==coset(identity,K)
# Identity transport, disjoint guards with same coset
P0={identity};P1={h23}
assert {coset(x,K) for x in P0}=={coset(x,K) for x in P1} and not P0&P1
# all label subsets and invisibility intersection count
bases={}
for r in range(4):
    for pts in itertools.combinations(range(3),r):
        stabilizer={g for g in G if all(g[i]==i for i in pts)}
        bases[str(pts)]=len(stabilizer)
assert min(len(eval(k)) for k,v in bases.items() if v==1)==2
K2={g for g in G if g[1]==1}
assert K&K2=={identity}
joint={(coset(x,K),coset(x,K2)) for x in G}
assert len(joint)==6 and len({coset(x,K) for x in G})*len({coset(x,K2) for x in G})==9
Rx=s.Matrix([[1,0,0],[0,0,-1],[0,1,0]])
Rz=s.Matrix([[0,-1,0],[1,0,0],[0,0,1]])
assert Rx.det()==Rz.det()==1 and Rx.T*Rx==s.eye(3) and Rz.T*Rz==s.eye(3)
assert Rx*Rz!=Rz*Rx
assert (Rx-s.eye(3)).rank()==(Rz-s.eye(3)).rank()==2
assert (Rx-s.eye(3)).col_join(Rz-s.eye(3)).rank()==3
print(json.dumps({"ordered_holonomy_pairs":checks,"section_histogram_(group_order,observed,full)":hist,
"minimal_base_size":2,"pointwise_stabilizers":bases,"compatible_diagonal_observations":len(joint),
"independent_observation_product_size":9,"trivial_holonomy_guard_obstruction":"PASS",
"noncommuting_SO3_common_fixed_vector":"none nonzero",
"scope":"exact group and symbolic matrix checks, no experiment"},indent=2))
