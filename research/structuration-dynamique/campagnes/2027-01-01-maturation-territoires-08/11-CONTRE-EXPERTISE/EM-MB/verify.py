"""Exact identities and numerical controls, not a simulation or empirical qualification."""
import json,math
import numpy as np
import sympy as s
out={}
r,a,aa=s.symbols('r a aa')
H=lambda x:(r-x)/(1-r*x)
assert s.cancel(H(a)-H(aa)+(1-r*r)*(a-aa)/((1-r*a)*(1-r*aa)))==0
# rational unit-circle arc, phase = +/-delta + O(delta^3)
delta,gamma=s.symbols('delta gamma',positive=True,real=True)
uplus=(1+s.I*delta/2)/(1-s.I*delta/2);uminus=s.conjugate(uplus)
rp=1-delta
Aplus=1-rp*uplus;Aminus=1-rp*uminus
Gram=lambda x:s.factor(x*s.conjugate(x))
assert s.simplify(Gram(Aplus)-Gram(Aminus))==0
reg=1/(1+gamma*Gram(Aplus)/delta**2)
assert s.simplify(s.limit(reg,delta,0)-1/(1+2*gamma))==0
hp=s.cancel(H(uplus).subs(r,rp));hm=s.cancel(H(uminus).subs(r,rp))
assert s.simplify(s.limit(hp,delta,0)+s.I)==0
assert s.simplify(s.limit(hm,delta,0)-s.I)==0
out["Gram_counterexample"]={"Gram":str(Gram(Aplus)),"MB_limit":str(s.limit(reg,delta,0)),
                            "output_limits":[str(s.limit(hp,delta,0)),str(s.limit(hm,delta,0))],
                            "distance":"2"}
# numerical check exact gain resource identity, induced norm finite horizon
out["finite_horizon_norm"]=[]
rng=np.random.default_rng(7)
for d0 in [0.1,0.01,0.001]:
 rr=1-d0;ap=np.exp(1j*d0);am=np.conj(ap);tc=np.sqrt(1-rr**2)
 hp=(rr-ap)/(1-rr*ap);hm=(rr-am)/(1-rr*am)
 v1=-tc/(1-rr*ap);v2=-tc/(1-rr*am)
 assert abs(abs(hp-hm)-abs(ap-am)*abs(v1*v2))<1e-10
 for N in [8,20,64]:
  mat=np.zeros((N,N),complex)
  for j in range(1,N):
   mat[np.arange(j,N),np.arange(N-j)]=-(1-rr**2)*rr**(j-1)*(ap**j-am**j)
  measured=float(np.linalg.norm(mat,2))
  bound=min(2,(1-rr**2)*abs(ap-am)*sum(j*rr**(j-1) for j in range(1,N)))
  simple=(1-rr**2)*abs(ap-am)*N*(N-1)/2
  assert measured<=bound+1e-10 and measured<=simple+1e-10
  out["finite_horizon_norm"].append({"delta":d0,"N":N,"norm":measured,"bound":bound})
# normalized total input energy; fixed limiting scaled duration tau
tau=2.0
S=np.linspace(0,tau,100001)
hplus=1-2*(1-np.exp(-(1-1j)*S))/(1-1j)
hminus=np.conj(hplus)
desired=float(np.trapezoid(np.abs(hplus-hminus)**2,S)/tau)
assert desired>0.05
out["fixed_energy_duration"]={"tau":tau,"integral_limit":desired,"cases":[]}
for d0 in [1e-2,1e-3,1e-4]:
 N=round(tau/d0);n=np.arange(N);rr=1-d0;ap=np.exp(1j*d0)
 plus=rr-(1-rr**2)*ap*(1-(rr*ap)**n)/(1-rr*ap)
 minus=np.conj(plus)
 dist=float(np.sum(np.abs(plus-minus)**2)/N)
 assert abs(dist-desired)<3*d0
 out["fixed_energy_duration"]["cases"].append({"delta":d0,"N":N,"input_energy":1.0,"squared_output_difference":dist})
# small real mode expansion in ME2; use z=delta^2, all constants positive
P,D,N,R,C,k,z,pole=s.symbols('P D N R C k z pole',positive=True,real=True)
Sred=P*pole**2+D*pole+k*z+C**2/N-C**2/(N+R*pole)
slope=(s.diff(Sred,z)/s.diff(Sred,pole)).subs({pole:0,z:0})
assert s.simplify(slope-k/(D+C*C*R/N**2))==0
# P=D=N=R=1,C=2; characteristic reduced S multiplied by N+sigma R.
out["ME2_slow_mode"]={"derivative":str(-s.factor(slope)),"cases":[]}
for delta0,kap in [(d0,ks) for d0 in [0.1,0.01,0.001] for ks in [-1,1]]:
 K=4+kap*delta0**2
 # (s^2+s+K)(1+s)-4 polynomial
 roots=np.roots([1,2,K+1,K-4])
 selected=roots[np.argmin(abs(roots))].real
 expected=-kap*delta0**2/5
 assert abs(selected-expected)<=max(1e-14,3*delta0**4)
 out["ME2_slow_mode"]["cases"].append({"delta":delta0,"kappa":kap,"pole":selected,"first_order":expected})
print(json.dumps({"sympy":s.__version__,"numpy":np.__version__,"checks":"all passed","results":out},indent=2))
