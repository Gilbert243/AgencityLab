"""Synthetic, dimensionless checks. Python 3 + numpy/scipy. No material measurements."""
import json, numpy as np
from scipy.integrate import solve_ivp
from math import sqrt, atan, pi
J=np.array([[0.,-1.],[1.,0.]])
I=np.eye(2)
def M(rho,h):
    return np.block([[-I,I],[h*J/rho,-I/rho]])
def H(rho): return (1+rho)/sqrt(rho)
def expected_static(h): return ((h*h)*I-h*J)/(1+h*h)
checks=0;errors=0;max_delta=0.;max_static=0.
for rho in np.geomspace(1e-3,1e3,101):
    for ratio in np.linspace(0,2,121):
        h=ratio*H(rho)
        ev=np.linalg.eigvals(M(rho,h)); r=np.max(ev.real)
        # skip marginal-equivalence around exact crossing for sign test
        if abs(ratio-1)>1e-8:
            if (r<0) != (ratio<1): errors+=1
            checks+=1
        roots=np.roots([rho*rho,2*rho*(1+rho),(1+rho)**2+2*rho,2*(1+rho),1+h*h])
        max_delta=max(max_delta,abs(r-np.max(roots.real)))
        K=I-np.linalg.inv(I-h*J)
        max_static=max(max_static,np.max(np.abs(K-expected_static(h))))
assert errors==0
cases=[]
for rho,h in [(1,1),(1,1.9),(1,2.1),(.01,3),(.1,3),(1,3),(10,3),(100,3)]:
    A=M(rho,h); ev=np.linalg.eigvals(A); growth=float(max(ev.real))
    sol=solve_ivp(lambda t,y:A@y,(0,50),[1,0,.5,-.25],rtol=1e-10,atol=1e-12,t_eval=np.linspace(0,50,1001))
    norms=np.linalg.norm(sol.y,axis=0)
    # approximate long-time exponential growth by straight-line fit over t=10..30, away from solver tolerance when possible
    mask=(sol.t>=10)&(sol.t<=30)&(norms>1e-8)
    fit=float(np.polyfit(sol.t[mask],np.log(norms[mask]),1)[0]) if mask.sum()>2 else None
    cases.append(dict(rho=rho,h=h,eigen_growth=growth,norm_growth_fit=fit,final_norm=float(norms[-1]),initial_norm=float(norms[0])))
# Static suppression ratio strictly > its infimum for stable equilibria.
delta=.1; target=(1+sqrt(1-delta*delta))/delta
rho_plus=(target**2-2+target*sqrt(target**2-4))/2
out=dict(grid_checks=checks,mismatches=errors,max_realpart_difference_quartic_vs_matrix=max_delta,max_static_matrix_error=max_static,ode_cases=cases,at_rho_1_min_remaining_ratio=0.8,suppression_target=dict(delta=delta,h_min=target,rho_min=1/rho_plus,rho_max=rho_plus))
print(json.dumps(out,indent=2))
