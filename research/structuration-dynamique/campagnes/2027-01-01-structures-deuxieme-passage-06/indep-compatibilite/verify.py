"""Exact finite witnesses, mathematical examples only; Python stdlib."""
from fractions import Fraction as F
from itertools import permutations, product, combinations
from collections import Counter
import json


def compose(f, g):
    return tuple(f[g[i]] for i in range(len(g)))


def inverse(f):
    return tuple(f.index(i) for i in range(len(f)))


def proj(r, indices):
    return {tuple(x[i] for i in indices) for x in r}


def closure(r, k, universe):
    projections = [(ix, proj(r, ix)) for ix in combinations(range(3), k)]
    return {x for x in universe if all(tuple(x[i] for i in ix) in q for ix, q in projections)}


universe = set(product(range(2), repeat=3))
even = {x for x in universe if sum(x) % 2 == 0}
odd = universe - even
assert closure(even, 2, universe) == universe
assert closure(odd, 2, universe) == universe
assert closure(even, 3, universe) == even
assert all(proj(even, ix) == proj(odd, ix) for ix in combinations(range(3), 2))
assert not even.intersection(odd)

# Sharp finite convex compatibility obstruction: d+1 halfspaces with
# every proper subfamily feasible and the full family infeasible.
for d in range(1, 7):
    inequalities = [lambda x, i=i: x[i] >= 0 for i in range(d)] + [lambda x: sum(x) <= -1]
    witnesses = [tuple(-1 if j == i else 0 for j in range(d)) for i in range(d)] + [(0,) * d]
    for i, w in enumerate(witnesses):
        assert not inequalities[i](w)
        assert all(p(w) for j, p in enumerate(inequalities) if i != j)

# Three pairwise-bijective interfaces; exact enumeration of assignments.
maps = tuple(permutations(range(3)))
fixed_hist = Counter()
checks = 0
gauge_checks = 0
for u, v, w in product(maps, repeat=3):
    holistic = compose(w, compose(v, u))
    assignments = {(x, y, z) for x, y, z in product(range(3), repeat=3)
                   if y == u[x] and z == v[y] and x == w[z]}
    fixed = {(x, u[x], v[u[x]]) for x in range(3) if holistic[x] == x}
    assert assignments == fixed
    fixed_hist[len(fixed)] += 1
    checks += 1
    for p, q, r in product(maps, repeat=3):
        uu = compose(q, compose(u, inverse(p)))
        vv = compose(r, compose(v, inverse(q)))
        ww = compose(p, compose(w, inverse(r)))
        assert compose(ww, compose(vv, uu)) == compose(p, compose(holistic, inverse(p)))
        gauge_checks += 1

# Same supports at two edges, closure constraint appears with the third.
# Scalar prestrain model: exact weighted residual minimizer.
ks = (F(1), F(2), F(4))
ds = (F(1), F(0), F(1))
D = sum(ds)
Z = sum(1/k for k in ks)
rs = tuple(-D / (k*Z) for k in ks)
assert sum(rs) == -D
x = (F(0), ds[0] + rs[0], ds[0] + rs[0] + ds[1] + rs[1])
assert tuple(x[(j+1)%3] - x[j] - ds[j] for j in range(3)) == rs
energy = sum(k*r*r/2 for k,r in zip(ks,rs))
assert energy == D*D/(2*Z)
perturbations = 0
for a, c in product(range(-3,4),repeat=2):
    delta = (F(a,4), F(c,4), -F(a+c,4))
    new = tuple(r+d for r,d in zip(rs,delta))
    assert sum(new) == -D
    enew = sum(k*r*r/2 for k,r in zip(ks,new))
    assert enew-energy == sum(k*d*d/2 for k,d in zip(ks,delta))
    perturbations += 1

print(json.dumps({
    "parity": {"even": len(even), "odd": len(odd), "pairwise_closure": len(universe)},
    "convex_minimal_obstruction": {"dimensions": [1,2,3,4,5,6], "proper_subfamily_witnesses": sum(d+1 for d in range(1,7))},
    "three_interface_cycles": {"exact_triples": checks, "compatible_assignment_histogram": dict(sorted(fixed_hist.items())),
                               "coordinate_relabelings": gauge_checks},
    "prestrain": {"k": list(map(str,ks)), "d":list(map(str,ds)), "residuals":list(map(str,rs)),
                  "energy": str(energy), "zero_sum_perturbations_checked": perturbations}
},indent=2))
