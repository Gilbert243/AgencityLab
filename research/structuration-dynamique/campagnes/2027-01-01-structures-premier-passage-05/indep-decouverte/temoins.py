"""Exact symbolic checks of structural examples. Requires sympy."""
import sympy as s

m, w1, w2 = s.symbols('m w1 w2', positive=True)
def R(w): return s.Matrix([[0, 1/(m*w)],[-m*w,0]])
J = s.Matrix([[0,1],[-1,0]])
for w in (w1,w2):
    assert s.simplify(R(w).T*J*R(w)-J)==s.zeros(2)
assert s.simplify(R(w2)*R(w1))==s.diag(-w1/w2,-w2/w1)
assert s.simplify(R(w1)*R(w2))==s.diag(-w2/w1,-w1/w2)
print('oscillator A then B:',R(2).subs(m,1)*R(1).subs(m,1)*s.Matrix([1,0]))
print('oscillator B then A:',R(1).subs(m,1)*R(2).subs(m,1)*s.Matrix([1,0]))

h=s.Rational(1,2)
A=s.Matrix([[h,h,0],[h,h,0],[0,0,1]])
B=s.Matrix([[1,0,0],[0,h,h],[0,h,h]])
x=s.Matrix([400,300,300])
one=s.ones(1,3)
assert A*A==A and B*B==B
assert one*A==one and one*B==one
assert B*x==x and B*A*x!=A*B*x
assert (B*A).eigenvals()=={s.Integer(1):1,s.Rational(1,4):1,s.Integer(0):1}
dS_BA = s.log(s.Rational(350,400))+2*s.log(s.Rational(325,300))
dS_AB = s.log(s.Rational(350,400))+s.log(s.Rational(350,300))
assert s.simplify(dS_BA-dS_AB-s.log(s.Rational(325**2,350*300)))==0
print('thermal A then B:',B*A*x)
print('thermal B then A:',A*B*x)
print('thermal entropy difference per heat capacity:',float(dS_BA-dS_AB))
print('thermal product eigenvalues:',(B*A).eigenvals())
