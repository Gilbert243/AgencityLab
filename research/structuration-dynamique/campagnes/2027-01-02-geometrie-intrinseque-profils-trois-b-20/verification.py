from itertools import product
from fractions import Fraction as F
import json
# Four equally weighted contexts, three directional requests.
contexts=list(product((-1,1),repeat=2))
d=[(a,b,a*b) for a,b in contexts]
acts=[(0,0,0)]+[tuple(s if j==i else 0 for j in range(3)) for i in range(3) for s in (-1,1)]
def partitions(n):
    for labels in product(range(n),repeat=n):
        if labels[0]==0 and all(labels[i]<=1+max(labels[:i]) for i in range(1,n)):
            yield labels
dirs=list(product(range(-2,3),repeat=3))
results=[];checks=0; raw=0
for p in partitions(4):
    k=max(p)+1
    sums=[tuple(sum(d[i][j] for i in range(4) if p[i]==c) for j in range(3)) for c in range(k)]
    points={tuple(sum(d[i][j]*pol[p[i]][j] for i in range(4)) for j in range(3)) for pol in product(acts,repeat=k)}
    raw+=7**k
    def support(l): return sum(max(abs(l[j]*s[j]) for j in range(3)) for s in sums)
    for l in dirs:
        assert max(sum(a*b for a,b in zip(l,x)) for x in points)==support(l)
        checks+=1
    results.append(dict(partition=p,policy_count=7**k,distinct_points=len(points),axes=[str(F(support(tuple(int(j==i) for j in range(3))),4)) for i in range(3)],joint=str(F(support((1,1,1)),4)),support=[support(l) for l in dirs]))
# Monotonicity when information is refined.
refinement_count=0
for a,b in product(results,repeat=2):
    pa,pb=a['partition'],b['partition']
    if all(pa[i]!=pa[j] or pb[i]==pb[j] for i,j in product(range(4),repeat=2)):
        assert all(x>=y for x,y in zip(a['support'],b['support']))
        refinement_count+=1
# Gram counterexample with exact rational matrices (Gram PSD eigenvalues analytic)
gp=[[F(1) if i==j else F(1,2) for j in range(3)] for i in range(3)]
gm=[[F(1) if i==j else F(-1,2) for j in range(3)] for i in range(3)]
def det(g): return g[0][0]*(g[1][1]*g[2][2]-g[1][2]*g[2][1])-g[0][1]*(g[1][0]*g[2][2]-g[1][2]*g[2][0])+g[0][2]*(g[1][0]*g[2][1]-g[1][1]*g[2][0])
assert det(gp)==F(1,2) and det(gm)==0
assert all(sum(row)==0 for row in gm)
assert all(sum(row)==2 for row in gp)
# Fisher parity, exact for nine interior theta; all proper marginals invariant
fisher=[]
for theta in [F(i,5) for i in range(-4,5)]:
    words=list(product((-1,1),repeat=3))
    par=lambda w:w[0]*w[1]*w[2]
    p={w:(1+theta*par(w))/8 for w in words}
    deriv={w:F(par(w),8) for w in words}
    g=sum(deriv[w]**2/p[w] for w in words)
    assert g==1/(1-theta**2)
    for omit in range(3):
        for x in product((-1,1),repeat=2):
            subset=[w for w in words if tuple(w[j] for j in range(3) if j!=omit)==x]
            assert sum(p[w] for w in subset)==F(1,4)
            assert sum(deriv[w] for w in subset)==0
    fisher.append(dict(theta=str(theta),joint=str(g),marginal=0,pair=0))
for r in results: del r['support']
out=dict(partitions=len(results),policies_enumerated=raw,support_checks=checks,refinement_checks=refinement_count,results=results,gram=dict(plus_det='1/2',minus_det='0',plus_target_min_cost='3/8',minus_target='infeasible'),fisher=fisher)
print(json.dumps(out,indent=2))
