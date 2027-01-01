"""Small synthetic witnesses for campaign 08. Not physical experiments."""
from itertools import combinations, product
from fractions import Fraction as Q
from functools import reduce
import json, math
import numpy as np
import sympy as sp

def subs(seq):
    seq=list(seq)
    return [frozenset(s) for n in range(len(seq)+1) for s in combinations(seq,n)]
def partitions(seq):
    seq=list(seq)
    if not seq:
        yield (); return
    first,*rest=seq
    for p in partitions(rest):
        yield (frozenset([first]),)+p
        for i,block in enumerate(p):
            yield p[:i]+(block|{first},)+p[i+1:]
def inter(family,U):
    return reduce(lambda x,y:x&y,family,U)
def exact(P,F,U):
    for G in subs(F):
        concrete=bool(inter(G,U))
        abstract=any(all(A&C for A in G) for C in P)
        if concrete!=abstract:return False
    return True
def obstruction_edges(F,U):
    cores=[G for G in subs(F) if G and not inter(G,U)
           and all(inter(G-{A},U) for A in G)]
    return {frozenset(t) for G in cores for t in product(*[sorted(A) for A in G])}
def proper(P,H):
    return not any(E<=C for E in H for C in P)
checks=0; histogram={}
U=frozenset(range(3))
for F in subs([A for A in subs(U) if A]):
    H=obstruction_edges(F,U); P=list(partitions(U))
    good=[]
    for p in P:
        direct=exact(p,F,U); assert direct==proper(p,H)
        checks+=1
        if direct:good.append(len(p))
    histogram[str(min(good))]=histogram.get(str(min(good)),0)+1
# Larger random cases (bounded, not exhaustive)
rng=np.random.default_rng(20270101)
checks4=0
U4=frozenset(range(4)); nonempty=[A for A in subs(U4) if A]
for _ in range(100):
    F=[nonempty[i] for i in sorted(rng.choice(len(nonempty), size=int(rng.integers(0,8)),replace=False))]
    H=obstruction_edges(F,U4)
    for p in partitions(U4):
        assert exact(p,F,U4)==proper(p,H); checks4+=1
# min-plus composition: incompatible min intermediate
L=[0,9]; R=[9,0]
assert min(x+y for x,y in zip(L,R))==9 and min(L)+min(R)==0
# Transition trace quotient: refinement by full predicate + exact costs.
# Controlled deterministic example: four states, same current visible bit but different next signatures.
outputs=[0,0,0,1]
trans=[{0:1},{0:3},{0:2},{0:3}]
costs=[{0:2},{0:2},{0:2},{0:2}]
def partition_signatures(sigs):
    d={}
    return tuple(d.setdefault(v,len(d)) for v in sigs)
P=partition_signatures(outputs); refinement_history=[list(P)]
while True:
    N=partition_signatures([(P[x],tuple((u,costs[x][u],P[y]) for u,y in sorted(trans[x].items()))) for x in range(4)])
    if N==P:break
    P=N;refinement_history.append(list(P))
assert len(set(P))==4
# exact finite commutator / mixed difference at arbitrary initial position.
def shear(z,x,u):
    return z+u*math.prod(x)
commutation_checks=0
for k in range(1,7):
    for _ in range(10):
        x=[int(i) for i in rng.integers(-5,6,k)]
        h=[int(i) for i in rng.integers(-4,5,k)]
        u=int(rng.integers(-4,5))
        diff=sum((-1)**(k-len(S))*shear(0,[x[i]+(h[i] if i in S else 0) for i in range(k)],u)
                 for S in subs(range(k)))
        assert diff==u*math.prod(h);commutation_checks+=1
# Min paths and cut duality for all 4-variable monotone functions.
N=4; allsets=tuple(range(1<<N));mono=0;dual_checks=0
for mask in range(1<<(1<<N)):
    win={s for s in allsets if (mask>>s)&1}
    if any(s in win and (s|1<<i) not in win for s in allsets for i in range(N)):continue
    mono+=1
    paths={s for s in win if all((s^(1<<i)) not in win for i in range(N) if s&(1<<i))}
    cuts={s for s in allsets if all(s&p for p in paths)}
    mincuts={s for s in cuts if all((s^(1<<i)) not in cuts for i in range(N) if s&(1<<i))}
    for s in allsets:
        assert (s in win)==any((p&s)==p for p in paths)
        assert (s not in win)==any((q&(~s))==q for q in mincuts)
        dual_checks+=1
assert mono==168
# General typed stabilizer exact (L_i=[1,0], U_i triangular; nonmatching projected action fails).
Lrow=sp.Matrix([[1,0]])
stabilizer_checks=0
for tau,kappa,xi in product([-2,-1,1,2],[-2,-1,1,2],[-2,0,2]):
    U_i=sp.Matrix([[tau,0],[xi,kappa]])
    assert Lrow*U_i==tau*Lrow and U_i.det()!=0
    stabilizer_checks+=1
assert sp.Matrix([[2,1]])!=2*Lrow
# Regularization limit A(t)=A0+tA1, general rectangular examples.
regularization_checks=0; max_error=0.0
for n,m,r in [(3,4,1),(4,3,2),(5,5,3),(3,2,0),(3,3,3)]:
    for _ in range(6):
        X,_=np.linalg.qr(rng.normal(size=(n,n)))
        Y,_=np.linalg.qr(rng.normal(size=(m,m)))
        diag=np.zeros((m,n))
        for i in range(r):diag[i,i]=i+1
        A0=Y@diag@X.T; A1=rng.normal(size=(m,n))
        K=X[:,r:]; Qc=Y[:,r:]
        E=Qc.T@A1@K
        for gamma in (0.2,1.0,3.0):
            # solve augmented least squares using SVD, not inverse normal equation
            t=1e-5; lam=gamma/(t*t)
            estimate=np.linalg.lstsq(np.vstack([np.eye(n),math.sqrt(lam)*(A0+t*A1)]),np.vstack([np.eye(n),np.zeros((m,n))]),rcond=None)[0]
            predicted=K@np.linalg.solve(np.eye(n-r)+gamma*E.T@E,K.T) if n-r else np.zeros((n,n))
            err=float(np.linalg.norm(estimate-predicted,ord=2))
            max_error=max(max_error,err);assert err<0.002
            regularization_checks+=1
# second-order warning: A1=0, lambda t^2→∞ but response distinct
t=Q(1,100)
higher_order=[Q(1,1)/(1+lam*t**4) for lam in (t**-3,t**-4,t**-5)]
# Affine holonomies with individually fixed points but not simultaneous.
assert (0==-0) and (1==2-1) and not any(x==-x and x==2-x for x in range(-2,3))
# Signed graph switching: K4, 64 edge patterns -> 8 orbits; cycle parity labels exactly characterize.
edges=list(combinations(range(4),2)); signs=list(product([-1,1],repeat=len(edges)))
orbits={}
for s in signs:
    transforms=[tuple(s[k]*v[i]*v[j] for k,(i,j) in enumerate(edges)) for v in product([-1,1],repeat=4)]
    D=dict(zip(edges,s))
    sig=tuple(D[(0,i)]*D[(i,j)]*D[(0,j)] for i,j in combinations(range(1,4),2))
    orbits.setdefault(sig,set()).add(s)
    assert min(transforms)==min(t for t in signs if tuple(dict(zip(edges,t))[(0,i)]*dict(zip(edges,t))[(i,j)]*dict(zip(edges,t))[(0,j)] for i,j in combinations(range(1,4),2))==sig)
assert len(orbits)==8 and all(len(v)==8 for v in orbits.values())
# Static/dynamic distinction, unequal damping triple cycles.
count=0
for rates in product((1,2,3),repeat=3):
    s1=sum(rates);s2=sum(x*y for x,y in combinations(rates,2));s3=math.prod(rates)
    for G in (-2*(s1*s2-s3),-0.5*(s1*s2-s3),0.5*s3,2*s3):
        roots=np.roots([1,s1,s2,s3-G]); stable=max(roots.real)<0
        assert stable==(-((s1*s2-s3))<G<s3);count+=1
print(json.dumps({"boolean_exact_partition_checks_n3":checks,"min_colors_histogram_n3":histogram,"random_n4_checks":checks4,"incompatible_min_cost":{"exact":9,"projected":0},"refinement":refinement_history,"mixed_difference_checks":commutation_checks,"monotone_boolean_functions_n4":mono,"min_path_cut_checks":dual_checks,"stabilizer_checks":stabilizer_checks,"regularization_checks":regularization_checks,"max_spectral_norm_error":max_error,"higher_order_values_t_0_01":[str(x) for x in higher_order],"signed_K4_orbits":len(orbits),"signed_K4_each_orbit":8,"cyclic_Hurwitz_checks":count},indent=2))
