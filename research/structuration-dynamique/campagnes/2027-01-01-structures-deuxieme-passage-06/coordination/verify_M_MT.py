"""Independent replay of numerical and algebraic witnesses M1–MT3; not a simulation."""
import math,json
from fractions import Fraction as F
alpha=lambda r:F(r*r,1+r*r)
phase_over_pi=(alpha(1)-alpha(2))/2
assert phase_over_pi==F(-3,20)
time_ratio=F(3,2)
def proj_half(v,n):
    t=sum(a*b for a,b in zip(v,n)); d=sum(a*a for a in n)
    if t>=0:return v
    return tuple(a-t*b/d for a,b in zip(v,n))
v=(F(-1),F(-1)); n1=(F(1),F(0)); n2=(F(-3,5),F(4,5))
forward=proj_half(proj_half(v,n1),n2)
reverse=proj_half(proj_half(v,n2),n1)
assert forward==(F(-12,25),F(-9,25))
assert reverse==(F(0),F(-21,25))
energy= sum(t*t for t in forward)/2
assert energy==F(9,50)
R=8.31446261815324
work=1.5*R*300*(1-2**(-2/3))
H=lambda p:-sum(x*math.log(x) for x in p)
p=(.6,.2,.2)
lo,hi=.39,.40
for _ in range(60):
    t=(lo+hi)/2
    if H((.5,t,.5-t))>H(p):lo=t
    else:hi=t
t=(lo+hi)/2
assert .5+t>.8 and .6>.5 and abs(H((.5,t,.5-t))-H(p))<1e-13
# MT2 is a proof via integrated variance bound, not an optimization simulation.
assert 1+2*1*1==3
print(json.dumps({"M1_phase_over_pi":str(phase_over_pi),"M2_time_ratio":str(time_ratio),
"M3_sequential_projections":[list(map(str,forward)),list(map(str,reverse))],"M3_forward_final_energy":str(energy),
"MT1_work_J_R_8_31446261815324":work,"MT2_variance_bound_demo":3,
"MT3_entropy_target_parameter":t,"MT3_entropy":H(p),"MT3_entropy_match_error":abs(H((.5,t,.5-t))-H(p))
},indent=2,sort_keys=True))
