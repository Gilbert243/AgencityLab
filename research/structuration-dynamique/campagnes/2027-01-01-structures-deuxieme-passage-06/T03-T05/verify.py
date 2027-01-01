"""Small exact algebraic checks accompanying the proofs; no physical simulations."""
import json
import sympy as s

out={}
# EM1: normal jump in E in same vacuum has surface charge equal to D_n jump.
eps,Eminus,Eplus=s.symbols("eps Eminus Eplus",real=True)
jump=s.expand(eps*Eplus-eps*Eminus)
assert s.simplify(jump-eps*(-Eminus+Eplus))==0
out["EM1"]={"vacuum_normal_jump_surface_charge":str(jump),
             "scope":"illustrative jump check; distributional pullback theorem proved in text"}

# EM2: energy exchange cancellation in scalar component and exact susceptibilities.
E,P,V,f,om,eps,gamma=s.symbols("E P V f om eps gamma",real=True,positive=True)
storage=(V**2+om**2*P**2)/(2*eps*f)
deriv=s.diff(storage,P)*V+s.diff(storage,V)*(eps*f*E-om**2*P-gamma*V)
assert s.simplify(deriv-E*V+gamma*V**2/(eps*f))==0
x=s.symbols("x",real=True)
chi_a=1/(2-x)
chi_b=s.Rational(1,3)/(1-x)+s.Rational(2,3)/(4-x)
assert chi_a.subs(x,0)==chi_b.subs(x,0)==s.Rational(1,2)
assert s.limit(x*chi_a,x,s.oo)==s.limit(x*chi_b,x,s.oo)==-1
assert chi_a.subs(x,3)==-1 and chi_b.subs(x,3)==s.Rational(1,2)
out["EM2"]={"energy_derivative":str(s.simplify(deriv)),"chi_zero":"1/2 (both)",
            "asymptotic_dimensionless_x_chi":"-1 (both)","chi_at_x3":{"A":"-1","B":"1/2"}}

# EM3: lossless three-channel realization with one dark internal channel and one coupled.
r=s.Rational
U=s.Matrix([[r(3,5),r(4,5),0],[-r(4,5),r(3,5),0],[0,0,1]])
assert U.T*U==s.eye(3)
A=U[:1,:1];B=U[:1,1:];C=U[1:,:1];D=U[1:,1:]
assert (s.eye(2)-D).det()==0
u_ext,t=s.symbols("x t",real=True)
inner=s.Matrix([-2*u_ext,t])
assert (s.eye(2)-D)*inner==C*s.Matrix([u_ext])
y=A*s.Matrix([u_ext])+B*inner
assert y==s.Matrix([-u_ext])
out["EM3"]={"U":str(U),"det_I_minus_D":"0","u_internal":str(inner.T),
            "y_external":str(y[0]),"external_power_conserved":True}

# ME1: twisted symplectic matrix, Lorentz term and no magnetic work.
e,Bz,px,py,m,Vx,Vy=s.symbols("e Bz px py m Vx Vy",real=True,nonzero=True)
sigma=s.Matrix([[0,Bz],[-Bz,0]])
W=(-e*sigma).row_join(s.eye(2)).col_join((-s.eye(2)).row_join(s.zeros(2)))
assert W.det()==1
X=s.Matrix([px/m,py/m,-Vx+e*Bz*py/m,-Vy-e*Bz*px/m])
assert s.simplify(X.T*W-s.Matrix([[Vx,Vy,px/m,py/m]]))==s.zeros(1,4)
assert s.simplify((s.Matrix([px,py]).T*sigma*s.Matrix([px,py]))[0])==0
out["ME1"]={"det_twisted_form":"1","X":str(X.T),"magnetic_work":"0"}

# ME2: Legendre transformation and pull-in.
q,d,k,eA,Q,Vc=s.symbols("q d k eA Q Vc",real=True,positive=True)
energy=k*q*q/2+Q**2*(d-q)/(2*eA)
charge=s.solve(s.diff(energy,Q)-Vc,Q)[0]
reduced=s.simplify((energy-Vc*Q).subs(Q,charge))
assert s.simplify(reduced-(k*q*q/2-eA*Vc**2/(2*(d-q))))==0
schur=s.diff(energy,q,2)-s.diff(energy,q,Q)**2/s.diff(energy,Q,2)
assert s.simplify(schur.subs(Q,charge)-s.diff(reduced,q,2))==0
v2=2*k*q*(d-q)**2/eA
rigidity=s.simplify(s.diff(reduced,q,2).subs(Vc**2,v2))
assert s.simplify(rigidity-k*(d-3*q)/(d-q))==0
vcrit=s.simplify(v2.subs(q,d/3))
assert vcrit==8*d**3*k/(27*eA)
out["ME2"]={"fixed_charge_rigidity":str(s.diff(energy,q,2)),
            "fixed_voltage_branch_rigidity":str(rigidity),"critical_voltage_squared":str(vcrit)}

# ME3: conserved norm and power in two-mode real symmetric Hermitian reduction;
# this check covers a representative real symmetric matrix, text proves general Hermitian case.
q,p,m,k,w,g,h=s.symbols("q p m k w g h",real=True,nonzero=True)
a,beta,c,d=s.symbols("a beta c d",real=True)
z=s.Matrix([a+s.I*beta,c+s.I*d])
Omega=s.Matrix([[w+g*q,h*q],[h*q,w-g*q]])
Oz=Omega.diff(q)
norm=s.simplify((z.conjugate().T*z)[0])
H=s.simplify(p*p/(2*m)+k*q*q/2+(z.conjugate().T*Omega*z)[0])
zdot=-s.I*Omega*z
pdot=-k*q-s.simplify((z.conjugate().T*Oz*z)[0])
Zvars=[q,p,a,beta,c,d]
Zrate=[p/m,pdot,s.re(zdot[0]),s.im(zdot[0]),s.re(zdot[1]),s.im(zdot[1])]
dd=lambda X:s.simplify(sum(s.diff(X,v)*dv for v,dv in zip(Zvars,Zrate)))
assert dd(norm)==0 and dd(H)==0
N=s.symbols("N",positive=True)
F=-s.simplify((z.conjugate().T*Oz*z)[0])
assert s.simplify(F.subs({a:s.sqrt(N),beta:0,c:0,d:0}))==-g*N
assert s.simplify(F.subs({a:0,beta:0,c:s.sqrt(N),d:0}))==g*N
out["ME3"]={"norm_derivative":"0","total_energy_derivative":"0",
            "equal_energy_pure_mode_forces":["-g*N","g*N"],
            "scope":"example uses h=0 for the two pure states as diagonal uncoupled modes; forces at q=0 independent of h in those pure preparations"}

print(json.dumps({"sympy":s.__version__,"tests":"all passed","checks":out},ensure_ascii=False,indent=2))
