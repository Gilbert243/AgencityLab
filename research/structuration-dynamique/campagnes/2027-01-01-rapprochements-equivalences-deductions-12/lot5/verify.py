import sympy as s
import json
t=s.symbols("t",real=True)
w=15*t**2*(1-t)**2
Y=s.integrate(w,(t,0,t))
# xi2' = -2(w+w'), xi1'=-2*w-w'
xi=s.Matrix([-2*Y-w,-2*Y-2*w])
S=s.diag(1,2);C=s.Matrix([1,1]);N=s.Matrix([1,-1]);T=s.Integer(1)
u=-(xi+S.inv()*xi.diff(t))[0]
assert (xi.diff(t)+S*(xi+C*u)).applyfunc(s.simplify)==s.zeros(2,1)
assert xi.subs(t,0)==s.zeros(2,1) and xi.subs(t,1)==-C
assert xi.diff(t).subs(t,0)==s.zeros(2,1) and xi.diff(t).subs(t,1)==s.zeros(2,1)
assert (u.subs(t,0),u.subs(t,1))==(0,1)
d=xi.subs(t,1)-xi.subs(t,0)
metric=(d.T*S.inv()*d)[0]/T
a=(N.T*S.inv()*d)[0]
gap=12*a*a/(T**3*(N.T*S*N)[0])
q=s.integrate((xi.diff(t).T*S.inv()*xi.diff(t))[0],(t,0,1))
# Work input through port with A=3, F=1/2 Au^2 + u C^T xi + 1/2 xi^Txi.
F=3*u*u/2+u*(C.T*xi)[0]+(xi.T*xi)[0]/2
force=3*u+(C.T*xi)[0]
work=s.integrate(force*u.diff(t),(t,0,1))
assert work == F.subs(t,1)-F.subs(t,0)+q
assert q>=metric+gap
# Exhaustive exact spectral cut checks when eigenvalues are rationals and endpoint displacement is C*delta
checks=0
for a0 in range(1,5):
 for a1 in range(1,5):
  for c0 in range(-2,3):
   for c1 in range(-2,3):
    for delta in (s.Rational(1,2),s.Integer(1),s.Integer(2)):
     d=s.Matrix([c0,c1])*delta
     ss=s.diag(a0,a1)
     m=(d.T*ss.inv()*d)[0]
     norm=(d.T*d)[0]
     assert norm/max(a0,a1)<=m<=norm/min(a0,a1)
     checks+=1
qinf=s.Rational(3,2)/(1-s.sqrt(2)*s.tanh(s.sqrt(2)/2))
assert float(qinf)>float(metric+gap) and float(qinf)<float(q)
print(json.dumps({"xi_path":[str(s.expand(x)) for x in xi],"control":str(s.expand(u)),"static_schur":1,
"endpoint_metric_bound":str(metric),"additional_constraint_bound":str(gap),"combined_bound":str(metric+gap),
"one_feasible_protocol_dissipation":str(q),"exact_infimum":str(qinf),"exact_infimum_numeric":float(qinf),"reversible_energy_change":str(F.subs(t,1)-F.subs(t,0)),
"port_work":str(work),"spectral_exact_checks":checks},indent=2))
