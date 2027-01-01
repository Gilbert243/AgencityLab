"""Finite exact checks of abstract relational gluing; no physical experiment."""
from itertools import product, combinations
from collections import Counter, defaultdict
import json

X=tuple(product((0,1),repeat=3))
edges=((0,1),(0,2),(1,2))
def powerset(xs):
    return [frozenset(x for i,x in enumerate(xs) if mask & (1<<i))
            for mask in range(1<<len(xs))]
def proj(R,e):
    return frozenset(tuple(x[i] for i in e) for x in R)
def marginals(R):
    return tuple(proj(R,e) for e in edges)
def close(R):
    m=marginals(R)
    return frozenset(x for x in X if all(tuple(x[i] for i in e) in p for e,p in zip(edges,m)))
allrels=powerset(X)
classes=defaultdict(list)
for R in allrels:
    C=close(R)
    assert R <= C and marginals(C)==marginals(R) and close(C)==C
    classes[marginals(R)].append(R)
inclusions=0
for R in allrels:
    for S in allrels:
        if R<=S:
            inclusions+=1
            assert close(R)<=close(S)
full=tuple(frozenset(product((0,1),repeat=2)) for _ in edges)
even=frozenset(x for x in X if sum(x)%2==0)
odd=frozenset(x for x in X if sum(x)%2==1)
budget=frozenset(x for x in X if sum(x)<=2)
assert marginals(even)==marginals(odd)==marginals(budget)==full
assert close(even)==close(odd)==close(budget)==frozenset(X)
# Tree (0,1),(1,2), compatibility only needs agreeing projection on middle.
pairs=tuple(product((0,1),repeat=2))
rels=powerset(pairs)
tree_compatible=0
for A,B in product(rels,repeat=2):
    if {x[1] for x in A}=={x[0] for x in B}:
        tree_compatible+=1
        joint=frozenset(x for x in X if (x[0],x[1]) in A and (x[1],x[2]) in B)
        assert proj(joint,(0,1))==A and proj(joint,(1,2))==B
# Triangle: locally full one-variable supports at each endpoint.
surjective=[R for R in rels if {a for a,b in R}=={0,1} and {b for a,b in R}=={0,1}]
tri_empty=0
for A,B,C in product(surjective,repeat=3):
    joint=[x for x in X if (x[0],x[1]) in A and (x[0],x[2]) in B and (x[1],x[2]) in C]
    if not joint: tri_empty+=1
eq=frozenset(((0,0),(1,1)))
neq=frozenset(((0,1),(1,0)))
assert not [x for x in X if (x[0],x[1]) in eq and (x[1],x[2]) in eq and (x[0],x[2]) in neq]
print(json.dumps({
    "domain":"3 binary abstract variables, no physical units",
    "ternary_relations":len(allrels),"equivalence_classes_pair_projections":len(classes),
    "fixed_points_binary_closure":sum(R==close(R) for R in allrels),
    "non_binary_reconstructible":sum(R!=close(R) for R in allrels),
    "full_binary_projections_preimages":len(classes[full]),
    "largest_equivalence_class":max(map(len,classes.values())),
    "inclusions_verified":inclusions,
    "parity_even_size":len(even),"parity_odd_size":len(odd),"budget_size":len(budget),
    "binary_closure_each_size":len(close(even)),
    "tree_locally_consistent_pairs":tree_compatible,
    "surjective_binary_relations":len(surjective),
    "triangle_cases":len(surjective)**3,"triangle_globally_empty":tri_empty
},indent=2,sort_keys=True))
