from itertools import product
import json
from fractions import Fraction as F

def summarize(w):
    s=[0]
    for x in w: s.append(s[-1]+x)
    return s[-1],min(s),max(s)
def merge(x,y):
    d,l,h=x;e,m,k=y
    return d+e,min(l,d+m),max(h,d+k)
def domain(w,c):
    d,l,h=summarize(w)
    return -l,c-h
def valid(w,c,r):
    if not 0<=r<=c:return False
    for x in w:
        r+=x
        if not 0<=r<=c:return False
    return True
def affine_summary(w,c):
    A,D=F(1),F(0);lo,hi=F(0),F(c)
    for a,d in w:
        A,D=a*A,a*D+d
        lo,hi=max(lo,-D/A),min(hi,(c-D)/A)
    return A,D,lo,hi
def acomp(x,y):
    A,D,l,h=x;B,E,m,k=y
    return B*A,B*D+E,max(l,(m-D)/A),min(h,(k-D)/A)
def aval(w,c,r):
    if not 0<=r<=c:return False
    for a,d in w:
        r=a*r+d
        if not 0<=r<=c:return False
    return True

n=0;cuts=0;tests=0;period=0
for length in range(6):
    for w in product(range(-2,3),repeat=length):
        n+=1
        d,l,h=summarize(w)
        for i in range(length+1):
            cuts+=1
            assert merge(summarize(w[:i]),summarize(w[i:]))==summarize(w)
        for c in range(7):
            lo,hi=domain(w,c)
            assert (lo<=hi)==(c>=h-l)
            for r in range(c+1):
                tests+=1
                assert valid(w,c,r)==(lo<=r<=hi)
                if d==0:
                    period+=1
                    assert valid(w*4,c,r)==valid(w,c,r)
affine_count=0;affine_cuts=0;affine_tests=0
alphabet=list(product((F(1,2),F(1),F(2)),(F(-1),F(0),F(1))))
for length in range(4):
    for w in product(alphabet,repeat=length):
        for c in (1,2,3):
            affine_count+=1
            su=affine_summary(w,c)
            for i in range(length+1):
                z=acomp(affine_summary(w[:i],c),affine_summary(w[i:],c))
                # Empty intervals can have different numerical endpoints: equal empty relations.
                assert z[:2]==su[:2]
                assert z[2:]==su[2:] or (z[2]>z[3] and su[2]>su[3])
                affine_cuts+=1
            for q in range(2*c+1):
                r=F(q,2);affine_tests+=1
                assert aval(w,c,r)==(su[2]<=r<=su[3])
# Counterexample minimum capacities of separately feasible tasks are incompatible.
x=(2,-2); y=(-2,2)
assert summarize(x)==(0,0,2) and summarize(y)==(0,-2,0)
assert domain(x,2)==(0,0) and domain(y,2)==(2,2)
assert domain(x+y,2)==(2,0) and domain(x+y,4)==(2,2)
# identical total and extremes, distinct feasibility under leakage
# u=+1,-1,0, v=+1,0,-1; alpha=.5, compare r domain.
leak=lambda w:tuple((F(1,2),F(x)) for x in w)
u=(1,-1,0);v=(1,0,-1)
assert summarize(u)==summarize(v)
# Multiresource boundary: support of prefix displacements in each facet normal.
def prefixes(w):
    P=[(0,0)]
    for x,y in w: P.append((P[-1][0]+x,P[-1][1]+y))
    return P
def support(P,a):
    return max(sum(x*y for x,y in zip(p,a)) for p in P)
directions=((1,0),(0,1),(-1,0),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1))
joint=0
for length in range(5):
    for w in product(((1,0),(-1,0),(0,1),(0,-1)),repeat=length):
        P=prefixes(w)
        for i in range(length+1):
            X,Y=prefixes(w[:i]),prefixes(w[i:])
            for a in directions:
                assert support(P,a)==max(support(X,a),sum(x*y for x,y in zip(X[-1],a))+support(Y,a))
                joint+=1
w1=((1,0),(0,1),(-1,0),(0,-1));w2=((1,0),(-1,0),(0,1),(0,-1))
P,Q=prefixes(w1),prefixes(w2)
assert all(support(P,a)==support(Q,a) for a in directions[:4])
assert support(P,(1,1))==2 and support(Q,(1,1))==1
print(json.dumps({"shared_capacity_support_checks":joint,"shared_capacity_counterexample":[support(P,(1,1)),support(Q,(1,1))],"signed_words":n,"signed_composition_cuts":cuts,"signed_feasibility_checks":tests,
"zero_net_repetition_checks":period,"affine_words_capacity_cases":affine_count,
"affine_cuts":affine_cuts,"affine_feasibility_checks":affine_tests,
"nonadditive_required_capacity":{"separate":[2,2],"concatenated_min":4,"repeat_min":2},
"same_summary_leakage":{"summary":summarize(u),"affine_summary_u":list(map(str,affine_summary(leak(u),3))),"affine_summary_v":list(map(str,affine_summary(leak(v),3)))}},indent=2))
