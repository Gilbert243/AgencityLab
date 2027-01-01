"""Finite exact witnesses for three structural constructions; no physical simulation."""
from itertools import product, combinations
from fractions import Fraction as Q
from math import prod

X=tuple(product((0,1),repeat=3))
pairs=tuple(combinations(range(3),2))
def projections(relation):
    return tuple(frozenset(tuple(row[i] for i in pair) for row in relation) for pair in pairs)
def close(relation):
    views=projections(relation)
    return frozenset(row for row in X if all(tuple(row[i] for i in pair) in view for pair,view in zip(pairs,views)))
relations=[frozenset(row for j,row in enumerate(X) if mask>>j&1) for mask in range(2**len(X))]
for rel in relations:
    assert rel<=close(rel)
    assert close(close(rel))==close(rel)
    assert projections(close(rel))==projections(rel)
evens=frozenset(row for row in X if sum(row)%2==0)
odds=frozenset(X)-evens
assert not evens&odds and projections(evens)==projections(odds) and len(close(evens))==8
# All nonempty rectangles contained in the parity relation.
subsets=((0,),(1,),(0,1))
rectangles=[frozenset(product(*slices)) for slices in product(subsets,repeat=3)]
allowed=[rect for rect in rectangles if rect<=evens]
assert len(allowed)==4 and max(map(len,allowed))==1 and frozenset().union(*allowed)==evens
# Pair consistency (full single projections) but no triple global section.
constraints=[{(0,0),(1,1)},{(0,1),(1,0)},{(0,0),(1,1)}]
assert all({p[0] for p in view}=={p[1] for p in view}=={0,1} for view in constraints)
assert not [row for row in X if all(tuple(row[i] for i in pair) in view for pair,view in zip(pairs,constraints))]
print("A: 256 relations checked; even/odd same pair projections, 4/4 disjoint; join size 8; 4 singleton rectangles; inconsistent pair cover no global assignment.")

# Junction L: sum f_i=0, equal conjugate effort. Port scalings preserve
# individual products, but L fixed iff all scale factors agree.
scale_values=(Q(1,2),Q(1),Q(2))
basis=[((1,-1,0),(0,0,0)),((1,0,-1),(0,0,0)),((0,0,0),(1,1,1))]
def transform(v,scales):
    flow,effort=v
    return (tuple(Q(fi)*a for fi,a in zip(flow,scales)),tuple(Q(ei)/a for ei,a in zip(effort,scales)))
def belongs(v):
    flow,effort=v
    return sum(flow)==0 and len(set(effort))==1
fixed=[]
for scales in product(scale_values,repeat=3):
    preserved=all(belongs(transform(v,scales)) for v in basis)
    assert preserved==(len(set(scales))==1)
    if preserved: fixed.append(scales)
    for flow,effort in basis:
        u,v=transform((flow,effort),scales)
        assert all(Q(fi)*Q(ei)==ui*vi for fi,ei,ui,vi in zip(flow,effort,u,v))
        # additional nonzero individual powers, not just the basis's zero products
    u,v=transform(((1,2,-3),(2,2,2)),scales)
    assert tuple(fi*ei for fi,ei in zip((1,2,-3),(2,2,2)))==tuple(ui*vi for ui,vi in zip(u,v))
assert len(fixed)==3
print("B: 27 rational tuples, exactly 3 diagonal stabilizers; power per port preserved even for nonzero individual power.")

# Exact projection onto C1∩C2 for A1=(1,0,0), A2=(1,s,t)
# when s,t not both zero. P_C projects to line (0,-t,s).
def projector(s,t):
    if s==t==0:return tuple(tuple(Q(1) if i==j and i in (1,2) else Q(0) for j in range(3)) for i in range(3))
    line=(Q(0),-Q(t),Q(s))
    norm=sum(x*x for x in line)
    return tuple(tuple(u*v/norm for v in line) for u in line)
def mm(P,R):
    return tuple(tuple(sum(P[i][k]*R[k][j] for k in range(3)) for j in range(3)) for i in range(3))
def trace(P):return sum(P[i][i] for i in range(3))
for s,t in product(range(-3,4),repeat=2):
    P=projector(s,t)
    assert mm(P,P)==P
    assert P==tuple(zip(*P))
    assert trace(P)==(2 if s==t==0 else 1)
    assert all(P[0][j]==0 for j in range(3))
    assert all(s*P[1][j]+t*P[2][j]==0 for j in range(3))
for k in range(1,101):
    eps=Q(1,k)
    assert projector(eps,0)==projector(1,0)
    assert projector(0,eps)==projector(0,1)
assert projector(1,0)!=projector(0,1)!=projector(0,0)
assert projector(1,0)!=projector(0,0)
print("C: 49 exact rank/projector cases; 100 rational scales per approach; distinct constant path projectors (ranks 1/1), origin rank 2.")
