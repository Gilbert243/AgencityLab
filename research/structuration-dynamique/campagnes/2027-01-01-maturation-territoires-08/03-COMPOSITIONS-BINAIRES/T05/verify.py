"""Structural witnesses only; no physical simulation."""
import json
import sympy as s
from fractions import Fraction as F
from math import isclose
I=s.eye(2)
K=I; C=s.diag(2,s.Rational(1,2)); M=I
A=s.diag(4,0); B=s.diag(0,4)
ka=K-C*(M+A).inv()*C.T
kb=K-C*(M+B).inv()*C.T
assert ka==s.diag(s.Rational(1,5),s.Rational(3,4))
assert kb==s.diag(-3,s.Rational(19,20))
roots={}
for R in (1,10,100):
    fn=lambda x:x*x+x+1-4/(1+R*x)
    l,h=0.,2.
    assert fn(l)<0<fn(h)
    for _ in range(100):
        x=(l+h)/2
        if fn(x)<0:l=x
        else:h=x
    x=(l+h)/2
    assert x>0 and abs(fn(x))<1e-12
    roots[R]=x
sx=s.Matrix([[0,1],[1,0]])
sy=s.Matrix([[0,-s.I],[s.I,0]])
sz=s.diag(1,-1)
ux=(I-s.I*sx)/s.sqrt(2)
uz=(I-s.I*sz)/s.sqrt(2)
v=s.Matrix([1,0])
def obs(u):return [s.simplify((u.conjugate().T*P*u)[0]) for P in (sx,sy,sz)]
assert obs(uz*ux*v)==[1,0,0]
assert obs(ux*uz*v)==[0,-1,0]
assert (ux.conjugate().T*ux).applyfunc(s.simplify)==I
assert (uz.conjugate().T*uz).applyfunc(s.simplify)==I
# Woodbury directional identity for an explicit non-diagonal matrix case
N=s.Matrix([[3,1],[1,2]])
d=s.Matrix([[1],[2]])
lhs=N.inv()-(N+d*d.T).inv()
rhs=N.inv()*d*(1+(d.T*N.inv()*d)[0])**-1*d.T*N.inv()
assert (lhs-rhs).applyfunc(s.simplify)==s.zeros(2)
print(json.dumps({"ME2_K_Ax":str(ka),"ME2_K_Ay":str(kb),"ME2_unstable_rates":roots,
                  "ME2_Woodbury_example":"exact PASS","ME3_X_then_Z":[1,0,0],"ME3_Z_then_X":[0,-1,0],
                  "ME3_unitarity":"exact PASS","scope":"symbolic and numerical arithmetic only"},indent=2))
