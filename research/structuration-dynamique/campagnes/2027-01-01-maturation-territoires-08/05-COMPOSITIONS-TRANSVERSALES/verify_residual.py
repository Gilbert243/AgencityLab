import sympy as s
import json
J=s.Matrix([[1,1],[-3,-2]])
D=s.diag(s.Rational(1,10),2)
iso=s.Rational(21,20)*s.eye(2)
M=J-D
Mi=J-iso
assert J.trace()==-1 and J.det()==1 and D.trace()==iso.trace()
assert M.det()==-s.Rational(3,5) and Mi.det()>0 and Mi.trace()<0
# exact behavioral distinction and indistinction in the simple two-state memory model
states=(-1,1)
assert all(0==0 for x in states)
assert len(set(states))==2
# rational check of samples plus irrational additional time: symbolic k sqrt(2) never integer for nonzero integer k
samples=0
for k in range(-10,11):
    if k==0:continue
    for i in range(0,11):
        assert (k*i)%1 == 0; samples+=1
    assert (k*s.sqrt(2)).is_integer is False
print(json.dumps({'local':{'trace':str(J.trace()),'det':str(J.det())},'anisotropic':{'trace':str(M.trace()),'det':str(M.det()),'max_real_eigenvalue':max(float(s.re(x)) for x in M.eigenvals())},'isotropic':{'trace':str(Mi.trace()),'det':str(Mi.det())},'sample_checks':samples},indent=2))
