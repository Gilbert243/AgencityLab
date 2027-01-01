"""Finite checks of T6 analytical witnesses, not a material simulation."""
from fractions import Fraction as F
from itertools import product
import math
import cmath
import json
import random

def tr(M): return [list(x) for x in zip(*M)]
def mm(A, B): return [[sum(a*c for a,c in zip(row,col)) for col in tr(B)] for row in A]
def add(A,B): return [[a+c for a,c in zip(row,other)] for row,other in zip(A,B)]
def neg(A): return [[-x for x in row] for row in A]
def sub(A,B): return add(A,neg(B))
def sym(A): return [[(a+c)/2 for a,c in zip(row,other)] for row,other in zip(A,tr(A))]
def blk(M, r, c): return [[M[i][j] for j in c] for i in r]
def inv2(M):
    a,c=M[0]; d,e=M[1]; det=a*e-c*d
    assert det
    return [[e/det,-c/det],[-d/det,a/det]]
def psd2(M): return M[0][0]>=0 and M[1][1]>=0 and M[0][0]*M[1][1]-M[0][1]*M[1][0]>=0
def schur(M):
    I=(0,1); J=(2,3)
    return sub(blk(M,I,I),mm(mm(blk(M,I,J),inv2(blk(M,J,J))),blk(M,J,I)))

# E1 generalized singular quartic: q*=-cuberoot(t) for a=g=1,
# t=-q^3. G-F0=-3 q^4/4; response excess/C normalization=1/(3 q^2).
quartic={}
for v in [F(1),F(1,2),F(1,4),F(1,8),F(-1),F(-1,2),F(-1,4),F(-1,8)]:
    t=-v**3
    G=v**4/4+t*v
    assert G==-3*v**4/4
    assert v**3+t==0
    quartic[str(t)]={"q":str(v),"dual_energy":str(G),"excess_over_T":str(1/(3*v*v))}
assert F(quartic[str(F(-1,8))]["excess_over_T"])/F(quartic["-1"]["excess_over_T"]) == 4

# E2: arbitrary S=A^T A + I >0, arbitrary K antisymmetric, 2+2.
rng=random.Random(1729)
I=(0,1); J=(2,3)
count=0
for _ in range(512):
    A=[[F(rng.randint(-3,3)) for _ in range(4)] for _ in range(4)]
    S=add(mm(tr(A),A),[[F(i==j) for j in range(4)] for i in range(4)])
    W=[[F(rng.randint(-3,3)) for _ in range(4)] for _ in range(4)]
    K=sub(W,tr(W)); L=add(S,K)
    actual=neg(mm(inv2(blk(L,J,J)),blk(L,J,I)))
    minimum=neg(mm(inv2(blk(S,J,J)),blk(S,J,I)))
    delta=sub(actual,minimum)
    correction=mm(mm(tr(delta),blk(S,J,J)),delta)
    assert sym(schur(L))==add(schur(S),correction)
    assert psd2(correction)
    assert schur(tr(L))==tr(schur(L))
    # Separate nonsingular changes of coordinates (conjugate fluxes).
    T=[[F(1),F(2)],[F(0),F(1)]]
    V=[[F(2),F(0)],[F(1),F(1)]]
    P=[row+[F(0),F(0)] for row in T]+[[F(0),F(0)]+row for row in V]
    assert schur(mm(mm(tr(P),L),P))==mm(mm(tr(T),schur(L)),T)
    count+=1

# E2 counterexample: internal skew h != monotone increase of correction,
# k fixed to 2, S=I; effective external coefficient is 1+4/(1+h^2).
counter={}
for h in range(6):
    counter[str(h)]=str(1+F(4,1+h*h))
assert F(counter["0"])>F(counter["1"])>F(counter["2"])

# E2 singular graph limit, 2 external and 1 internal.
# S=diag(1,2,0), K_13=1, K_31=-1. Ideal closure forces x1=0 and j2=2*x2;
# j1 is arbitrary. Finite epsilon makes j1=(1+1/eps)*x1.
graph_cases=0
for eps in [F(1,10),F(1,100),F(1,1000)]:
    for j1,x2 in product(range(-4,5),repeat=2):
        x1=F(j1)/(1+1/eps); y=x1/eps
        assert -x1+eps*y==0
        assert x1+y==j1
        j=mm([[F(1),F(0),F(1)],[F(0),F(2),F(0)],[F(-1),F(0),eps]],
             [[x1],[F(x2)],[y]])
        assert j==[[F(j1)],[2*F(x2)],[F(0)]]
        assert abs(x1)<=abs(j1)*eps
        graph_cases+=1

# E3 two reservoirs; concentrated T=600 K, fixed p=1 W.
# All nonnegative splits alpha can be realized with nonnegative conductances.
network=[]
for numerator in range(21):
    alpha=F(numerator,20); J1=alpha; J2=1-alpha
    T=F(600); T1=F(300); T2=F(400)
    K1=J1/(T-T1); K2=J2/(T-T2)
    production=1/T+J1*(1/T1-1/T)+J2*(1/T2-1/T)
    assert K1>=0 and K2>=0 and K1*(T-T1)+K2*(T-T2)==1
    assert production==J1/T1+J2/T2
    assert 1/T2<=production<=1/T1
    network.append({"alpha":str(alpha),"K1":str(K1),"K2":str(K2),"entropy_rate":str(production)})

# E1 + E3 dynamic charge relaxation (linearisation around T0>0).
# e^(i omega t), heat capacity C*=C_Q+T0*g^2/(a+i omega R).
# On a cycle resistor heat integral=pi*R*omega*|qhat|^2;
# entropy to quadratic order=Q_diss/T0.
dynamic=[]; worst=0.0
for a,R,w in product([0.5,2.0,4.0],[0.1,1.0,10.0],[0.01,1.0,100.0]):
    T0=300.; g=0.7; C0=1.2; amp=.1
    qhat=-g*amp/complex(a,w*R)
    C=C0+T0*g*g/complex(a,w*R)
    analytic=math.pi*R*w*abs(qhat)**2
    loss_identity=-math.pi*amp*amp*C.imag/T0
    assert math.isclose(analytic,loss_identity,rel_tol=1e-12)
    n=2048; period=2*math.pi/w
    numeric=sum(R*(1j*w*qhat*cmath.exp(2j*math.pi*i/n)).real**2 for i in range(n))*period/n
    err=abs(numeric-analytic)/analytic
    assert err<1e-11
    worst=max(worst,err)
    dynamic.append({"a":a,"R":R,"omega":w,"capacity_real":C.real,"capacity_imag":C.imag,"heat_per_cycle":analytic})

print(json.dumps({"E1_quartic":quartic,"E2_exact_matrix_checks":count,
    "E2_internal_skew_counterexample":counter,"E2_singular_graph_checks":graph_cases,
    "E3_two_reservoir_splits":network,"E1_E3_dynamic_checks":dynamic,
    "dynamic_max_relative_discrepancy":worst,"material_experiments":0,"status":"PASS"},indent=2,sort_keys=True))
