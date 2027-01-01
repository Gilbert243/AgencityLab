"""Analytic witnesses for the candidate architecture. No material data."""
import sympy as s
import json, itertools
from math import exp, log
d,g,R,v,T=s.symbols("d g R v T",positive=True)
i=g*v/R
assert s.simplify(v*(-d*v-g*i)+d*v*v+R*i*i)==0
assert s.simplify((d*v*v+R*i*i)-(d+g*g/R)*v*v)==0
# Exhaustive finite test with one common interface bit and a distinct
# private local bit on each side. Cross-project private variables either
# before or after joining, keeping the common interface until the last step.
X=list(itertools.product(range(2),repeat=3))
relations=[{X[i] for i in range(8) if m>>i&1} for m in range(256)]
locals_project=[{(x,j) for x,j,l in Rr} for Rr in relations]
checks=0
for n,A in enumerate(relations):
    for k,B in enumerate(relations):
        joined={(a,b) for a,j,l in A for b,j2,l2 in B if j==j2}
        Ap,Bp=locals_project[n],locals_project[k]
        reduced_by_interface={(a,b) for a,j in Ap for b,j2 in Bp if j==j2}
        assert joined==reduced_by_interface
        checks+=1
A={0}; B={1}; Bprime={0}
assert all((A,B,Bprime)) and not A&B and A&Bprime
# Full nominal histories analytic samples; different d, g²/R, equal kappa.
v0=1.; m=1.; C=10.; T0=300.
def state(t,d,ge):
    k=d+ge
    v=v0*exp(-k*t/m)
    q=m*v0/k*(1-exp(-k*t/m))
    T=T0+m*v0*v0/(2*C)*(1-exp(-2*k*t/m))
    return q,v,T
points=101
max_gap=max(abs(x-y) for j in range(points) for x,y in zip(state(j/50,1,1),state(j/50,0,2)))
energy_res=max(abs(.5*m*state(j/50,1,1)[1]**2+C*(state(j/50,1,1)[2]-T0)-.5*m*v0*v0) for j in range(points))
assert max_gap==0 and energy_res<1e-10
vs=state(0.5,1,1)[1]
postA=vs*exp(-1.)
postB=vs
assert abs(postA-postB)>0.1
assert abs(-log(postA/vs)-1)<1e-12
print(json.dumps({"coherent_jointure_exact_checks":checks,
"nominal_M_Th_sample_points":points,"nominal_M_Th_max_gap":max_gap,
"closed_energy_max_residual":energy_res,"switch_preparation_v_m_per_s":vs,
"one_second_after_open_model_A_v":postA,"one_second_after_open_model_B_v":postB,
"nominal_damping":2,"post_open_A_damping":1,"post_open_B_damping":0,
"scope":"mathematical model witnesses, no material validation"},indent=2))
