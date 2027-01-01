"""Exact algebraic tests, not simulations or new physical laws.
Python 3 / SymPy 1.14.0.
"""
import sympy as s
import itertools,json
from pathlib import Path
q,p,Q,phi,S=s.symbols('q p Q phi S',real=True)
z=s.Matrix([q,p,Q,phi,S])
m,k,L,C0,c,T0,Cth,a,g,R0,r=s.symbols('m k L C0 c T0 Cth a g R0 r',positive=True)
C=C0*s.exp(c*q)
U=Cth*T0*s.exp((S-a*q)/Cth)
H=p**2/(2*m)+k*q**2/2+Q**2/(2*C)+phi**2/(2*L)+U
gradH=s.Matrix([s.diff(H,t) for t in z])
T=s.diff(H,S);v=p/m;i=phi/L;R=R0*(1+r*T)
J=s.Matrix([[0,1,0,0,0],[-1,0,0,0,0],[0,0,0,1,0],[0,0,-1,0,0],[0,0,0,0,0]])
eS=s.eye(5)[:,4]
dm=s.eye(5)[:,1]-v/T*eS;de=s.eye(5)[:,3]-i/T*eS
M=T*g*dm*dm.T+T*R*de*de.T
F=(J*gradH+M*eS).applyfunc(s.simplify)
assert J.T==-J and M.T==M
assert J*eS==s.zeros(5,1) and (M*gradH).applyfunc(s.simplify)==s.zeros(5,1)
assert s.simplify(gradH.dot(F))==0
assert s.simplify(eS.dot(F)-(g*v**2+R*i**2)/T)==0
groups={'M':[0,1],'Th':[4],'EM':[2,3]}
projection={}
for n in [1,2]:
 for names in itertools.combinations(groups,n):
  kept=sum([groups[name] for name in names],[]);omitted=[j for j in range(5) if j not in kept]
  derivatives=[(str(z[u]),str(z[w]),s.simplify(s.diff(F[u],z[w]))) for u in kept for w in omitted]
  witness=[(u,w,str(expr)) for u,w,expr in derivatives if expr!=0]
  assert witness
  projection['+'.join(names)]={'nonprojectable':True,'witness_derivatives':witness}
# Same test in thermodynamic internal energy coordinate U (fixed other extensive coordinates);
# U(q,S) is strictly increasing in S and T=U/Cth.
u=s.symbols('U',positive=True)
zU=s.Matrix([q,p,Q,phi,u]);TU=u/Cth;RU=R0*(1+r*TU)
FU=s.Matrix([v,-k*q+a*TU+Q**2*c/(2*C)-g*v,i,-Q/C-RU*i,-a*TU*v+g*v**2+RU*i**2])
HU=p**2/(2*m)+k*q**2/2+Q**2/(2*C)+phi**2/(2*L)+u
assert s.simplify(s.Matrix([s.diff(HU,j) for j in zU]).dot(FU))==0
projection_U={}
for n in [1,2]:
 for names in itertools.combinations(groups,n):
  kept=sum([groups[name] for name in names],[]);omitted=[j for j in range(5) if j not in kept]
  derivatives=[(str(zU[j]),str(zU[l]),s.simplify(s.diff(FU[j],zU[l]))) for j in kept for l in omitted]
  witness=[(j,l,str(expr)) for j,l,expr in derivatives if expr!=0]
  assert witness
  projection_U['+'.join(names)]={'nonprojectable':True,'witness_derivatives':witness}
# One-way coupling: heat production remains, but the mechanical+EM field closes if a=r=0.
assert all(s.simplify(s.diff(FU[j].subs({a:0,r:0}),u))==0 for j in [0,1,2,3])
assert s.simplify(FU[4].subs({a:0,r:0})-(g*v**2+R0*i**2))==0
# Three individually well-defined Poisson brackets on the SAME 3D manifold, summed without compatibility.
x,y,w=s.symbols('x y z')
coords=[x,y,w]
P=[s.Matrix([[0,x,0],[-x,0,0],[0,0,0]]),s.Matrix([[0,0,0],[0,0,y],[0,-y,0]]),s.Matrix([[0,0,-w],[0,0,0],[w,0,0]])]
def jacobi(A):
 return s.expand(sum(A[0,l]*s.diff(A[1,2],coords[l])+A[1,l]*s.diff(A[2,0],coords[l])+A[2,l]*s.diff(A[0,1],coords[l]) for l in range(3)))
assert all(jacobi(A)==0 for A in P)
total=sum(P,s.zeros(3));assert jacobi(total)==x+y+w
# Noncommuting structural transformations
R1=s.Matrix([[0,1],[-1,0]]);R2=s.Matrix([[0,s.Rational(1,2)],[-2,0]])
initial=s.Matrix([1,0])
Omega=s.Matrix([[0,1],[-1,0]])
assert all(R.T*Omega*R==Omega for R in [R1,R2])
assert R2*R1*initial==s.Matrix([-s.Rational(1,2),0])
assert R1*R2*initial==s.Matrix([-2,0])
A=s.Matrix([[s.Rational(1,2),s.Rational(1,2),0],[s.Rational(1,2),s.Rational(1,2),0],[0,0,1]])
B=s.Matrix([[1,0,0],[0,s.Rational(1,2),s.Rational(1,2)],[0,s.Rational(1,2),s.Rational(1,2)]])
Ti=s.Matrix([400,300,300])
tBA=B*A*Ti;tAB=A*B*Ti
assert sum(tBA)==sum(tAB)==sum(Ti) and tBA!=tAB
result={'status':'exact algebraic verification, classical structures, no new b','Hdot':'0','Sdot':str(s.simplify(F[4])),
 'projection_entropy':projection,'projection_internal_energy':projection_U,'one_way_limit':'a=r=0 closes M+EM while heat is produced','Jacobi_each':[str(jacobi(A)) for A in P],'Jacobi_sum':str(jacobi(total)),
 'oscillator_1_then_2':list(map(str,R2*R1*initial)),'oscillator_2_then_1':list(map(str,R1*R2*initial)),
 'thermal_A_then_B':list(map(str,tBA)),'thermal_B_then_A':list(map(str,tAB)),
 'thermal_entropy_difference_BA_minus_AB_over_C':str(s.simplify(s.log(s.prod(tBA)/s.prod(tAB))))}
out=Path(__file__).with_name('results.json')
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
