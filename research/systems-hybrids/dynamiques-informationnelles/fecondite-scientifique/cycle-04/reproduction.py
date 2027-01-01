import math
import itertools
from collections import Counter

def mi(rows, i, j):
    n = len(rows)
    joint = Counter((r[i], r[j]) for r in rows)
    a = Counter(r[i] for r in rows)
    c = Counter(r[j] for r in rows)
    return sum(k/n * math.log2(k*n/(a[x]*c[y])) for (x,y),k in joint.items())

for label, f in [('direct', lambda c,z:c), ('common_source',lambda c,z:z), ('xor',lambda c,z:c^z)]:
    rows=[(c,z,f(c,z)) for c,z in itertools.product(range(2),repeat=2)]
    print(label, mi(rows,0,2), sum(mi([r for r in rows if r[1]==z],0,2)/2 for z in range(2)),sum(f(0,z)!=f(1,z) for z in range(2))/2)
q=2*(1-math.exp(-1))
print('mechanical',1,2,2,2)
print('electrical',q,q*q/2,2*q,2*q-q*q/2)
print('thermal',2,2*(1/300-1/350))
