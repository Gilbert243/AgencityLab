"""Analytical witnesses and small exact/numeric checks. No simulation of a material."""
import json,math,cmath,itertools
import sympy as s
out={}
# EM1-08: electrostatic series composition and sphere energy
C1,C2,V1,V2,Vi=s.symbols('C1 C2 V1 V2 Vi',positive=True)
en=C1*(V1-Vi)**2/2+C2*(Vi-V2)**2/2
vi=s.solve(s.diff(en,Vi),Vi)[0];eq=s.factor(en.subs(Vi,vi))
assert s.simplify(eq-C1*C2*(V1-V2)**2/(2*(C1+C2)))==0
C=s.Matrix([[C1,-C1,0],[-C1,C1+C2,-C2],[0,-C2,C2]])
assert C*s.ones(3,1)==s.zeros(3,1)
assert C.rank()==2
r,Ri,Ro,eps,Q=s.symbols('r Ri Ro eps Q',positive=True)
Er=Q/(4*s.pi*eps*r*r)
energy=s.integrate(eps*Er**2*4*s.pi*r*r/2,(r,Ri,Ro))
assert s.simplify(energy-Q*Q*(1/Ri-1/Ro)/(8*s.pi*eps))==0
out["trace_capacitance"]={"sphere_energy":str(s.factor(energy)),"series_energy":str(eq),"rank":2}

# EM2-08: constructive positive spectral measures match arbitrary finite probe values + moments
z=s.symbols("z"); rational_cases=[]; demo=None
for m in range(5):
 for k in range(4):
  n=m+k+3; poles=list(map(s.Integer,range(2,n+2))); probes=[s.Rational(i,k+2) for i in range(1,k+1)]
  # explicit example uses x=1 instead; both below first pole
  P=s.prod(z-a for a in poles);N=z*s.prod(z-x for x in probes)
  residues=[s.cancel(N.subs(z,a)/s.diff(P,z).subs(z,a)) for a in poles]
  assert any(w>0 for w in residues) and any(w<0 for w in residues)
  for j in range(-1,m+1):assert s.simplify(sum(w*a**j for w,a in zip(residues,poles)))==0
  chi=s.factor(sum(w/(a-z) for w,a in zip(residues,poles)))
  assert s.cancel(chi+N/P)==0
  assert all(chi.subs(z,x)==0 for x in probes)
  other=s.Rational(1,k+3)
  if other in probes:other=s.Rational(1,k+5)
  assert chi.subs(z,other)!=0
  rational_cases.append((m,k,n))
poles=list(map(s.Integer,[2,3,4,5,6]));P=s.prod(z-a for a in poles);N=z*(z-1)
weights=[s.cancel(N.subs(z,a)/s.diff(P,z).subs(z,a)) for a in poles]
probe=s.Rational(1,2)
chiA=sum(w/(a-probe) for w,a in zip(weights,poles) if w>0)
chiB=sum(-w/(a-probe) for w,a in zip(weights,poles) if w<0)
assert chiA-chiB==-s.Rational(8,10395)
assert all(sum(w*a**j for w,a in zip(weights,poles))==0 for j in [-1,0,1])
out["positive_spectral_interpolation"]={"cases":len(rational_cases),"poles":list(map(str,poles)),"signed_weights":list(map(str,weights)),
  "matched_moments":[-1,0,1],"matched_probe":"1","other_probe":"1/2","chiA":str(chiA),"chiB":str(chiB),"difference":str(chiA-chiB)}

# EM3-08: unitarity/loss identity; limits of feedback as coupling goes to zero
r,rho,cp=s.symbols("r rho cp",real=True)
num=r*r+rho*rho-2*r*rho*cp;den=1+r*r*rho*rho-2*r*rho*cp
assert s.factor(den-num)==(rho-1)*(rho+1)*(r-1)*(r+1)
d,c=s.symbols('d c',real=True)
target=(d-1-s.I*c)/(d+1-s.I*c)
delta=s.symbols('delta',positive=True,real=True)
term=(1-d*delta)*(1+s.I*c*delta)
linear=s.cancel(((1-delta)-term)/(1-(1-delta)*term))
assert s.simplify(s.limit(linear,delta,0)-target)==0
out["feedback_limit"]={"joint_limit":"(d-1-i*c)/(d+1-i*c)","energy_defect_identity":str(s.factor(den-num))}
cases=[]
for d0,c0 in itertools.product([0,0.5,1,2],[0,1,3]):
 delta0=1e-6; rr=1-delta0; a=(1-d0*delta0)*cmath.exp(1j*c0*delta0)
 H=(rr-a)/(1-rr*a)
 want=complex(d0-1,-c0)/complex(d0+1,-c0)
 err=abs(H-want);assert err<1e-5
 cases.append([d0,c0,abs(H),abs(want),err])
out["feedback_limit"]["numerical_cases"]=cases
for n0 in [1,10,100]:
 # finite buildup at fixed n, delta→0. For n*delta→tau, response→ -1+2exp(-tau)
 delta0=1e-7; rr=1-delta0
 y=rr-(1+rr)*(1-rr**n0)
 assert abs(y-1)<0.001
out["finite_buildup"]=[]
for tau in [0.1,1,3]:
 delta0=1e-6; rr=1-delta0;n0=round(tau/delta0);y=rr-(1+rr)*(1-rr**n0)
 want=-1+2*math.exp(-tau)
 assert abs(y-want)<3e-6
 out["finite_buildup"].append([tau,y,want])

# EM2+EM3: calibration-matched passive material pair, near-singular phase-port compose
# Geometry normalized omega L/c=1; loop phase of A selected exactly zero.
D=float(chiB-chiA)
out["composed_discriminant"]=[]
for eta in [1e-2,1e-3,1e-4,1e-5]:
 ca=float(chiA);cb=float(chiB);delta0=eta*D/2;rr=1-delta0
 # rationalized expression, avoids cancellation
 phi=eta*D/(math.sqrt(1+eta*cb)+math.sqrt(1+eta*ca))
 ex=cmath.exp(1j*phi);HA=-1;HB=(rr-ex)/(1-rr*ex)
 assert abs(HA-HB)>1.3
 out["composed_discriminant"].append({"oscillator_scale":eta,"delta":delta0,"phase_diff":phi,"HA":[-1,0],"HB":[HB.real,HB.imag],"difference":abs(HA-HB)})
print(json.dumps({"sympy":s.__version__,"assertions":"all passed","results":out},indent=2))
