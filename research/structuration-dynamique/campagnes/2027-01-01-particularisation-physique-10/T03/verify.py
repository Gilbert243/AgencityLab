import sympy as S
from itertools import permutations
import json
I=S.I
z=S.symbols('z1:5', positive=True)
c=S.symbols('c1:5', real=True); s=S.symbols('s1:5', real=True)
mat=lambda j:S.Matrix([[c[j],I*z[j]*s[j]],[I*s[j]/z[j],c[j]]])
matrices=[mat(j) for j in range(4)]
J=S.Matrix([[0,1],[1,0]])
for M in matrices: assert J*M.T*J==M
tr4=S.trace(S.prod(matrices))
exp=2*S.prod(c)
for a in range(4):
 for d in range(a+1,4):
  exp-=(z[a]/z[d]+z[d]/z[a])*s[a]*s[d]*S.prod(c[k] for k in range(4) if k not in (a,d))
x=z[0]*z[2]/(z[1]*z[3]);exp+=S.prod(s)*(x+1/x)
assert S.simplify(tr4-exp)==0
assert S.simplify(matrices[0]*matrices[1]-matrices[1]*matrices[0]+s[0]*s[1]*(z[0]/z[1]-z[1]/z[0])*S.diag(1,-1))==S.zeros(2)
M=[m.subs(dict(zip(z,[1,2,3,4]))).subs(dict.fromkeys(c,S.Rational(3,5))).subs(dict.fromkeys(s,S.Rational(4,5))) for m in matrices]
checks=0
for n in (1,2,3):
 ts=set()
 for p in permutations(range(n)):
  A=S.prod(M[x] for x in p)
  assert A.det()==1
  ts.add(S.trace(A));checks+=1
 assert len(ts)==1
traces={}
for p in permutations(range(4)):
 A=S.prod(M[x] for x in p); rev=S.prod(M[x] for x in reversed(p))
 assert J*A.T*J==rev and A.det()==1 and S.trace(A)==S.trace(rev)
 traces[''.join(str(x+1) for x in p)]=str(S.trace(A));checks+=1
assert traces['1234']=='-178/75' and traces['1324']=='-82/75'
A=M[0]*M[1];R=M[1]*M[0];L=sum(A)
rho=lambda U:(U[0,0]+U[0,1]-U[1,0]-U[1,1])/sum(U)
assert S.simplify(rho(A)-rho(R)-2*(A[0,0]-A[1,1])/L)==0
assert S.simplify(S.Abs(rho(A))**2-S.Abs(rho(R))**2)==0
assert A==S.Matrix([[S.Rational(1,25),I*S.Rational(36,25)],[I*S.Rational(18,25),-S.Rational(23,25)]])
print(json.dumps({'symbolic_trace_commutator':2,'permutation_checks':checks,'traces':traces,'reflection_difference':str(S.simplify(rho(A)-rho(R))),'physical_experiments':0},indent=2))
