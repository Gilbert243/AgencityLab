"""Checks of bilinear experiment/rank and second-order limit. No physical data."""
import sympy as s
import json
import itertools
cases=0
for m in range(1,6):
    for r in range(m+1):
        for sc in range(m+1):
            for k in range(max(0,r+sc-m),min(r,sc)+1):
                U=list(range(r))
                V=list(range(k))+list(range(r,r+sc-k))
                B=[]
                for i in U:
                    for j in V:
                        u=s.eye(m)[:,i];v=s.eye(m)[:,j]
                        B.append(list((u*v.T+v*u.T)/2))
                rank=s.Matrix(B).rank() if B else 0
                assert rank==r*sc-k*(k-1)//2
                cases+=1
t=s.symbols('t',positive=True)
A=s.Matrix([[1,0,0],[1,t,0],[1,t,0],[1,2*t,t*t]])
assert s.Matrix([[1,-1,-1,1]])*A==s.Matrix([[0,0,t*t]])
C=s.Matrix([[1,0],[1,1],[1,1],[1,2]])
e4=s.Matrix([0,0,0,1])
res=e4-C*(C.T*C).inv()*C.T*e4
assert (res.T*res)[0]==s.Rational(1,4)
checks=[]
for gamma in (s.Rational(1,5),s.Rational(1),s.Rational(3)):
    for eps in (s.Rational(1,100),s.Rational(1,10000)):
        Aeps=A.subs(t,eps)
        for order in (2,4):
            R=(s.eye(3)+gamma/eps**order*Aeps.T*Aeps).inv()
            expected=s.diag(0,1/(1+2*gamma),1) if order==2 else s.diag(0,0,1/(1+gamma/4))
            error=max(abs(float(i)) for i in R-expected)
            assert error<0.05 if eps==s.Rational(1,100) else error<0.001
            checks.append({"gamma":str(gamma),"t":str(eps),"order":order,"max_entry_error":error})
print(json.dumps({"dimension_checks":cases,"mixed_difference":"t^2 h3 (exact)","effective_resnorm2":"1/4 (exact)","limit_checks":checks},indent=2))
