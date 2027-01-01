from itertools import product
from collections import Counter
import json
n=3
arcs=list(product(range(n),repeat=2))
counts=Counter()
for mask in range(1<<len(arcs)):
    E={e for k,e in enumerate(arcs) if mask & (1<<k)}
    reach={(i,i) for i in range(n)}|E
    weak=reach|{(j,i) for (i,j) in reach}
    for k in range(n):
        for i,j in arcs:
            if (i,k) in reach and (k,j) in reach:reach.add((i,j))
            if (i,k) in weak and (k,j) in weak:weak.add((i,j))
    assert reach <= weak
    for i,j in arcs:
        counts['checks']+=1
        counts['unreachable_same_component']+=((i,j) in weak and (i,j) not in reach)
        counts['reachable']+=((i,j) in reach)
# Exact affine example Hq=(1,1), q_d=q_c, q=(1/2,1/2,1/2) unique
from fractions import Fraction as F
def H(q):return (q[0]+q[2],q[1]+q[2])
q=(F(1,2),F(1,2),F(1,2))
assert H(q)==(1,1) and q[1]==q[2] and sum(q)==F(3,2)
w=(1,1,0);v=(0,0,1)
assert H(w)==H(v)==(1,1) and sum(w)==2 and sum(v)==1
counts['affine_witness_total']='3/2'
print(json.dumps(counts,sort_keys=True))

