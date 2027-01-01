"""Analytic/arithmetic witnesses and ODE model checks, not experimental data."""
import sympy as s
import numpy as np
from scipy.integrate import solve_ivp
from math import log
import json

q,v,g,d,k,m,T,C,H,Tr,F,u,x,R=s.symbols("q v g d k m T C H Tr F u x R",real=True)
de=s.simplify(k*q*v+v*(-k*q-d*v-g*x+F)+x*(g*v-R*x+u)+d*v*v+R*x*x-H*(T-Tr))
assert s.expand(de-(F*v+x*u-H*(T-Tr)))==0
sigma=s.factor((d*v*v+R*x*x-H*(T-Tr))/T+H*(T-Tr)/Tr-(d*v*v+R*x*x)/T)
assert s.simplify(sigma-H*(T-Tr)**2/(T*Tr))==0
R1=s.diag(1,2)
R2=s.Matrix([[2,1],[1,2]])
I=s.eye(2)
assert s.Matrix([list(Q) for Q in (I,R1,R2)]).rank()==3
a=s.Matrix([1,1]); b=s.Matrix([1,-1])
assert (a.T*R2*a)[0]==6 and (b.T*R2*b)[0]==2

# Four hidden modes, first two have identical thermal constitutive rate profiles.
# One visible circuit, mass-spring, internal heating; all parameters chosen.
m0,k0,d0,C0,g0=2.,3.,0.1,10.,0.8
def rates(T):return np.array([1+0.02*(T-300),1+0.02*(T-300),2.,1.])
def ry(T):return 0.5+0.02*(T-300)
def full(t,w):
    q,v,y,T=w[:4]; h=w[4:]
    r=rates(T); p=(r*h*h).sum()
    return np.r_[v,(-k0*q-d0*v-g0*y)/m0,g0*v-ry(T)*y,
                 (d0*v*v+ry(T)*y*y+p)/C0,-r*h]
def red(t,w):
    q,v,y,T=w[:4]; e=w[4:]
    r=rates(T)[[0,2,3]]; p=(2*r*e).sum()
    return np.r_[v,(-k0*q-d0*v-g0*y)/m0,g0*v-ry(T)*y,
                 (d0*v*v+ry(T)*y*y+p)/C0,-2*r*e]
def project(w):return np.r_[w[:4],0.5*(w[4]**2+w[5]**2),0.5*w[6]**2,0.5*w[7]**2]
w0=np.array([0.5,-0.3,0.7,300.,1.,2.,0.5,1.5])
ts=np.linspace(0,4,401)
sfull=solve_ivp(full,(0,4),w0,t_eval=ts,rtol=1e-10,atol=1e-12)
sred=solve_ivp(red,(0,4),project(w0),t_eval=ts,rtol=1e-10,atol=1e-12)
assert sfull.success and sred.success
proj=np.stack([project(w) for w in sfull.y.T],axis=1)
maxerr=np.max(abs(proj-sred.y))
def en(w):return 0.5*k0*w[0]**2+0.5*m0*w[1]**2+0.5*w[2]**2+C0*(w[3]-300)+0.5*np.sum(w[4:]**2)
eng=np.array([en(w) for w in sfull.y.T])
assert maxerr<1e-7 and np.max(abs(eng-eng[0]))<1e-7 and np.min(np.diff(sfull.y[3]))>=-1e-10

# Equal total hidden energy, distinct allocation to unequal damping profiles:
wA=np.array([0.5,-0.3,0.7,300.,1.,0.,0.,0.])
wB=np.array([0.5,-0.3,0.7,300.,0.,0.,1.,0.])
sA=solve_ivp(full,(0,4),wA,t_eval=ts,rtol=1e-10,atol=1e-12)
sB=solve_ivp(full,(0,4),wB,t_eval=ts,rtol=1e-10,atol=1e-12)
assert sA.success and sB.success and en(wA)==en(wB)
tempdiff=float(np.max(abs(sA.y[3]-sB.y[3])))
qdiff=float(np.max(abs(sA.y[0]-sB.y[0])))
assert tempdiff>1e-4 and qdiff>1e-7
print(json.dumps({"symbolic_energy_and_entropy":"PASS","quadratic_moment_span_rank":3,
"noncommuting_power_W":[6,2],"same_total_hidden_energy_initial_temperature_rates_K_per_s":[0.1,0.2],
"ode_points_per_run":len(ts),"ode_full_reduced_max_abs_coordinate_difference":float(maxerr),
"closed_energy_max_residual_J":float(np.max(abs(eng-eng[0]))),
"same_initial_energy_distinct_allocation_max_T_gap_K":tempdiff,
"same_initial_energy_distinct_allocation_max_q_gap_m_model":qdiff,
"scope":"concentrated illustrative model integration, no experimental data"},indent=2))
