"""Symbolic verification of a standard GENERIC electro-thermo-mechanical model.
No novel physical law or definition of agency is claimed."""
import sympy as s
q,p,Q,lam,S=s.symbols("q p Q lambda S", real=True)
m,L=s.symbols("m L",positive=True)
gamma=s.symbols("gamma",nonnegative=True)
C=s.Function("C")(q); V=s.Function("V")(q); U=s.Function("U")(S,q)
T=s.diff(U,S); R=s.Function("R")(T)
z=s.Matrix((q,p,Q,lam,S))
H=p**2/(2*m)+V+lam**2/(2*L)+Q**2/(2*C)+U
gH=s.Matrix([H.diff(k) for k in z]); eS=s.eye(5)[:,4]
J=s.diag(s.Matrix([[0,1],[-1,0]]),s.Matrix([[0,1],[-1,0]]),s.zeros(1))
v=p/m; i=lam/L
dm=s.eye(5)[:,1]-v/T*eS; de=s.eye(5)[:,3]-i/T*eS
M=T*gamma*dm*dm.T+T*R*de*de.T
F=s.simplify(J*gH+M*eS)
assert J+J.T==s.zeros(5)
assert J*eS==s.zeros(5,1)
assert M-M.T==s.zeros(5)
assert s.simplify(M*gH)==s.zeros(5,1)
assert s.simplify((gH.T*F)[0])==0
assert s.simplify((eS.T*F)[0]-(gamma*v*v+R*i*i)/T)==0
print("Hdot=0: verified")
print("Sdot=(gamma*v²+R*i²)/T: verified")
print("F=",F)
# Partial projections: nonzero derivatives wrt omitted coordinates are exact
# witnesses of nonautonomous reduced dynamics.
for description,obs,hidden in (
("mechanics",(0,1),(2,3,4)),
("EM",(2,3),(0,1,4)),
("thermal",(4,),(0,1,2,3)),
("mechanics+EM",(0,1,2,3),(4,)),
("mechanics+thermal",(0,1,4),(2,3)),
("EM+thermal",(2,3,4),(0,1))):
 D=s.Matrix([F[j] for j in obs]).jacobian([z[j] for j in hidden]).applyfunc(s.simplify)
 nonzero=[str(D[j,k]) for j in range(D.rows) for k in range(D.cols) if D[j,k]!=0]
 print(description,"obstructions:",nonzero)
 assert nonzero
