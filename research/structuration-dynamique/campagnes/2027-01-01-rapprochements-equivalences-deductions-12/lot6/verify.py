from itertools import product, combinations
from fractions import Fraction as F
from collections import defaultdict
import json

def rank(matrix):
    a=[list(map(F,row)) for row in matrix]
    if not a:return 0
    r=0
    for c in range(len(a[0])):
        p=next((j for j in range(r,len(a)) if a[j][c]),None)
        if p is None:continue
        a[r],a[p]=a[p],a[r]
        d=a[r][c];a[r]=[x/d for x in a[r]]
        for j in range(r+1,len(a)):
            if a[j][c]:
                d=a[j][c];a[j]=[x-d*y for x,y in zip(a[j],a[r])]
        r+=1
        if r==len(a):break
    return r

def forest(edges):
    parent=list(range(6))
    def root(x):
        while parent[x]!=x:x=parent[x]
        return x
    for i,j in edges:
        a,b=root(i),root(j+3)
        if a==b:return False
        parent[a]=b
    return True

def components(edges):
    connected=[set([k]) for k in range(6)]
    for i,j in edges:
        a=next(s for s in connected if i in s)
        b=next(s for s in connected if j+3 in s)
        if a is not b:
            connected.remove(a);connected.remove(b);connected.append(a|b)
    return len(connected)

def potentials_exist(edges,h):
    adj=defaultdict(list)
    for (i,j),cost in zip(edges,h):
        adj[i].append((j+3,cost));adj[j+3].append((i,cost))
    pot={}
    for v in range(6):
        if v in pot:continue
        pot[v]=0;queue=[v]
        for u in queue:
            for w,c in adj[u]:
                expected=c-pot[u]
                if w in pot:
                    if pot[w]!=expected:return False
                else:pot[w]=expected;queue.append(w)
    return True

all_edges=list(product(range(3),repeat=2))
n_graph=n_criteria=n_forests=0
hist=defaultdict(int)
for mask in range(1,1<<9):
    edges=[e for k,e in enumerate(all_edges) if mask>>k&1]
    n_graph+=1
    M=[[int(v==i or v==j+3) for i,j in edges] for v in range(6)]
    r=rank(M);dim=len(edges)-6+components(edges)
    assert len(edges)-r==dim
    hist[dim]+=1
    # Targets: additive budget, non-additive threshold, multiplicative interaction,
    # arbitrary signed response; every graph has feasible strictly positive
    # distribution by taking uniform edge probabilities (induced marginals).
    for h in ([i+j for i,j in edges],[int(i+j<=2) for i,j in edges],
              [i*j for i,j in edges],[(3*i+2*j+i*j)%5-2 for i,j in edges]):
        assert (rank(M+[h])==r)==potentials_exist(edges,h)
        n_criteria+=1
    weights={e:1+(3*e[0]+e[1])%7 for e in edges}
    keep=[]
    for e in sorted(edges,key=lambda e:(-weights[e],e)):
        if forest(keep+[e]):keep.append(e)
    measured=[e for e in edges if e not in keep]
    assert len(measured)==dim
    min_cost=sum(weights[e] for e in measured)
    brute=[]
    for m in range(1<<len(edges)):
        retained=[e for k,e in enumerate(edges) if m>>k&1]
        if forest(retained):
            brute.append(sum(weights[e] for e in edges if e not in retained))
            n_forests+=1
    assert min_cost==min(brute)
    # Fixed marginals + individual probabilities of measured edges gives unique distribution.
    extra=[[int(e==f) for e in edges] for f in measured]
    assert rank(M+extra)==len(edges)

# Binary three-domain joint distribution. Known pairwise marginals have one remaining direction.
triples=list(product((0,1),repeat=3))
M3=[[int(x[i]==a and x[j]==b) for x in triples] for i,j in combinations(range(3),2) for a,b in product((0,1),repeat=2)]
even=[F(1,4) if sum(t)%2==0 else F(0) for t in triples]
odd=[F(1,4) if sum(t)%2==1 else F(0) for t in triples]
def dot(a,b):return sum((x*y for x,y in zip(a,b)),F(0))
assert [dot(row,even) for row in M3]==[dot(row,odd) for row in M3]
assert rank(M3)==7
h=[int(sum(t)<=1) for t in triples]
assert (dot(h,even),dot(h,odd))==(F(1,4),F(3,4))
assert rank(M3+[h])==8
assert rank(M3+[[int(i==0) for i in range(8)]])==8
# All compatible couplings for uniform pairwise marginals in this binary case:
for k in range(17):
    p=F(k,16);joint=[p*e+(1-p)*o for e,o in zip(even,odd)]
    assert dot(h,joint)==F(3,4)-p/2

# Blackwell failure under local marginal equivalence: parity vs independent channels.
signals=list(product((0,1),repeat=2))
alpha={theta:{s:F(1,2) if s[0]^s[1]==theta else F(0) for s in signals} for theta in (0,1)}
beta={theta:{s:F(1,4) for s in signals} for theta in (0,1)}
for theta,axis,value in product((0,1),repeat=3):
    assert sum(alpha[theta][s] for s in signals if s[axis]==value)==sum(beta[theta][s] for s in signals if s[axis]==value)==F(1,2)
def bayes_correct(channel):
    return sum(max(channel[t][s]/2 for t in (0,1)) for s in signals)
assert bayes_correct(alpha)==1 and bayes_correct(beta)==F(1,2)
print(json.dumps({"graphs":n_graph,"cycle_dimension_counts":dict(sorted(hist.items())),"target_criteria":n_criteria,"forest_candidates_checked":n_forests,"triple_pair_marginal_rank":rank(M3),"triple_success_even":str(dot(h,even)),"triple_success_odd":str(dot(h,odd)),"triple_mixture_grid":17,"joint_bayes_correct_alpha":str(bayes_correct(alpha)),"joint_bayes_correct_beta":str(bayes_correct(beta))},indent=2))
