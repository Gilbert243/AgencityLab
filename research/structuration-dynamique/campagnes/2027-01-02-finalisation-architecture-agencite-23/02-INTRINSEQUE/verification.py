"""Finite exact algebraic witnesses for campaign 23 step 8 (Python 3 + SymPy)."""
import json
from itertools import product
from sympy import I, Matrix, Rational, diag, eye, expand, simplify, conjugate, re, im

def eq(a, c):
    return simplify(a-c) == 0

def val(c):
    c = expand(c)
    return [str(simplify(re(c))), str(simplify(im(c)))]

checks = dict(accretive_identity=0, nullity=0, reversal=0, mirror=0, spectral_positivity=0)
# Equal-dimensional, budget-normalised abstract internal mechanism chart.
# Each port is scalar; source injections are selected contrasts, not physical signals.
# The signed couplings are transported through a reflection (not time reversal).
examples = []
for d in [(1,2,3), (2,1,1), (3,2,1)]:
    D = diag(*d)
    for k, m, nu in product([-1,0,1], [-1,0,1], [0,1,2]):
        K = Matrix([[0,-k,0],[k,0,-m],[0,m,0]])
        A = D+K+I*nu*eye(3)
        R = A.inv()
        Rminus = (D+K-I*nu*eye(3)).inv()
        mirror = diag(-1,1,-1)
        Rmirror = (mirror*A*mirror).inv()
        for j, intensity in product(range(3), [0,1,2]):
            z = eye(3)[:,j]*intensity
            w = (R*z).applyfunc(simplify)
            c = simplify((z.H*w)[0])
            assert eq(re(c), (w.H*D*w)[0])
            assert eq(im(c), -im((w.H*K*w)[0])-nu*(w.H*w)[0])
            checks["accretive_identity"] += 1
            assert ((c == 0) == (intensity == 0))
            if intensity:
                assert simplify(re(c)) > 0
            checks["nullity"] += 1
            assert eq((z.H*Rminus*z)[0], conjugate(c))
            checks["reversal"] += 1
            zm = mirror*z
            assert eq((zm.H*Rmirror*zm)[0],c)
            checks["mirror"] += 1
        if d==(1,2,3) and nu==1 and (k,m) in [(0,0),(1,0),(1,1)]:
            examples.append({"D":d, "K_couplings":[k,m],"nu":nu,
                             "diagonals":[val(R[j,j]) for j in range(3)],
                             "response_ij":[[val(R[i,j]) for j in range(3)] for i in range(3)]})
# At lag s=pi, unit frequency pairs produce signs e^(i*pi*k)=(-1)^k.
# A positive measure of exercise can have zero single-lag readout.
spectral = []
for w0, w1, w2 in product(range(4), repeat=3):
    m = w0+w1+w2
    z = w0-w1+w2
    assert abs(z) <= m
    # For integer lags pi*n the correlation matrix is PSD since it is a Gram matrix.
    for coeffs in product([-1,0,1],repeat=3):
        gram = sum(coeffs[i]*coeffs[j]*(w0+w1*(-1 if (i-j)%2 else 1)+w2)
                   for i,j in product(range(3), repeat=2))
        assert gram >= 0
        checks["spectral_positivity"] += 1
    if m>0 and z==0:
        spectral.append([w0,w1,w2])
# Non-strict dissipation: invertible pure skew generator, static readout vanishes for real z.
K = Matrix([[0,-1],[1,0]])
z = Matrix([1,0])
assert (z.T*K.inv()*z)[0] == 0 and K.inv()*z != Matrix([0,0])
print(json.dumps({"status":"passed","exact_checks":checks,
                  "examples_accretive":examples,
                  "nonzero_spectral_cancellation_weights":spectral,
                  "semidefinite_counterexample":{"D":"0","K":"[[0,-1],[1,0]]","nu":0,
                                                 "z":[1,0],"readout":[0,0],"w":[0,-1]}},
                 ensure_ascii=False,sort_keys=True,indent=2))
