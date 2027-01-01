from fractions import Fraction as F
from itertools import product
import json, math

def apply(x, edge, p):
    i,j=edge; y=list(x); d=p*(x[i]-x[j]); y[i]-=d; y[j]+=d
    return tuple(y)

edges=((0,1),(1,2),(0,2)); p=F(1,4)
x=tuple(map(F,(400,300,300)))
AB,BC=edges[:2]
ab_bc=apply(apply(x,AB,p),BC,p)
bc_ab=apply(apply(x,BC,p),AB,p)
assert ab_bc==(F(375),F(1275,4),F(1225,4))
assert bc_ab==(F(375),F(325),F(300))
assert ab_bc[0]==bc_ab[0] and sum(ab_bc)==sum(bc_ab)
# Explicit selected port experiment for both hidden configurations: B-C.
assert apply(ab_bc,AB,p)[0]!=apply(bc_ab,AB,p)[0]
# One available contact per stage, fixed dose: reachable set not convex.
left=apply(x,AB,p); right=apply(x,edges[2],p)
mid=tuple((a+c)/2 for a,c in zip(left,right))
assert mid not in tuple(apply(x,e,p) for e in edges)
N=0; noncommute=0; equal=0
for t in product((300,350,400),repeat=3):
    z=tuple(map(F,t))
    for e,f in product(edges,repeat=2):
        for a,c in product((F(1,8),F(1,4),F(3,8)),repeat=2):
            u=apply(apply(z,e,a),f,c); v=apply(apply(z,f,c),e,a)
            for y in (u,v):
                assert sum(y)==sum(z) and min(y)>=min(z) and max(y)<=max(z)
                assert math.prod(y)>=math.prod(z) # exactly equivalent to sum log for equal C
            N+=1
            if u!=v: noncommute+=1
            else: equal+=1
print(json.dumps({"checks":N,"ordered_endpoints_differ":noncommute,"equal":equal,
 "AB_then_BC":[str(t) for t in ab_bc],"BC_then_AB":[str(t) for t in bc_ab],
 "entropy_change_J_per_K":[sum(math.log(float(u/v)) for u,v in zip(y,x)) for y in (ab_bc,bc_ab)],
 "next_AB_A_K":[str(apply(y,AB,p)[0]) for y in (ab_bc,bc_ab)],
 "unreachable_midpoint":[str(t) for t in mid]}, indent=2))
