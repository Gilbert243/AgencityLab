"""Exact symbolic checks of a three-block cyclic linearization, not a physical experiment."""
import json
import sympy as s
a1,a2,a3,k12,k23,k31 = s.symbols('a1 a2 a3 k12 k23 k31', real=True)
z=s.Symbol('z')
A=s.Matrix([[-a1,0,k31],[k12,-a2,0],[0,k23,-a3]])
expected=(z+a1)*(z+a2)*(z+a3)-k12*k23*k31
assert s.expand(A.charpoly(z).as_expr()-expected)==0
for i in range(3):
    idx=[j for j in range(3) if i!=j]
    sub=A.extract(idx,idx)
    assert s.expand(sub.charpoly(z).as_expr()-(z+[a1,a2,a3][idx[0]])*(z+[a1,a2,a3][idx[1]]))==0
g=s.Rational(6,5)
pos=A.subs({a1:1,a2:1,a3:1,k12:g,k23:g,k31:g})
neg=A.subs({a1:1,a2:1,a3:1,k12:g,k23:g,k31:-g})
assert s.factor(pos.charpoly(z).as_expr())==s.factor((z+1)**3-g**3)
assert s.factor(neg.charpoly(z).as_expr())==s.factor((z+1)**3+g**3)
assert s.Rational(1,5) in pos.eigenvals()
assert -s.Rational(11,5) in neg.eigenvals()
# Rescaling components leaves the cycle product and conjugacy invariant.
D=s.diag(2,3,5)
S=D*A*D.inv()
assert s.simplify(S[1,0]*S[2,1]*S[0,2]-k12*k23*k31)==0
assert s.expand(S.charpoly(z).as_expr()-A.charpoly(z).as_expr())==0
result={"polynomial":str(expected),"pairs_eigenvalues":"fixed by diagonal decay",
        "gain":str(g),"positive_cycle_polynomial":str(s.factor(pos.charpoly(z).as_expr())),
        "negative_cycle_polynomial":str(s.factor(neg.charpoly(z).as_expr())),
        "positive_cycle_max_real":"1/5","negative_cycle_max_real":"-2/5",
        "conjugation_checked":True,"unit_status":"normalized linearization; no material implementation"}
print(json.dumps(result,indent=2,sort_keys=True))
