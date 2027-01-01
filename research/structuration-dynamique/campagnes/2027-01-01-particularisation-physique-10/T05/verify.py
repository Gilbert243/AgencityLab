"""Exact rational checks of the two physical contracts; not measurements."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
# normalized K=2, coupling=-1, M=3/4, omega=1
K, M, w, c = F(2), F(3,4), F(1), F(-1)
def stiffness(R):
    den=M*M+(w*R)**2
    return K-c*c*M/den,c*c*w*R/den
s1=stiffness(F(3,4)); s2=stiffness(F(3))
assert s1==(F(4,3),F(2,3)) and s2==(F(98,51),F(16,51))
assert s1[1]/s2[1]==F(17,8)
# Work per cycle / (pi X^2) equals normalized resistor's integrated heat.
for R in (F(1,10),F(3,4),F(1),F(3),F(100)):
    assert stiffness(R)[1] == R*w*c*c/(M*M+(w*R)**2)
# Capacitor-pair exact energy derivative and exchange symmetry.
def dyn(q1,q2,x,p,V1,V2,force,eta,R=F(1),k=F(2),mass=F(1)):
    v=p/mass
    h=1-x
    dq1,dq2=(V1-h*q1)/R,(V2-h*q2)/R
    dp=-k*x+(q1*q1+q2*q2)/2+force-eta*v
    # differential of H
    dH=(k*x-(q1*q1+q2*q2)/2)*v+v*dp+h*(q1*dq1+q2*dq2)
    balance=force*v+V1*dq1+V2*dq2-eta*v*v-R*(dq1*dq1+dq2*dq2)
    assert dH==balance
    return v,dp,dq1+dq2,2*(q1*dq1+q2*dq2)
checks=0
for q1,q2,x,p,v,force,eta in product(map(F,[-2,0,1,2]),map(F,[-2,0,1,2]),
                                     (F(0),F(1,4),F(3,4)),map(F,[-1,0,2]),
                                     map(F,[-1,0,1]),map(F,[-1,2]),map(F,[0,1])):
    a=dyn(q1,q2,x,p,v,v,force,eta)
    z=dyn(q2,q1,x,p,v,v,force,eta)
    assert a==z
    # closed (S,N) equations
    S=q1+q2; N=q1*q1+q2*q2
    assert N>=S*S/2
    assert a[2:]==(2*v-(1-x)*S,2*v*S-2*(1-x)*N)
    checks+=1
a=dyn(F(1),F(2),F(1,4),F(0),F(1),F(0),F(0),F(0))
z=dyn(F(2),F(1),F(1,4),F(0),F(1),F(0),F(0),F(0))
assert a[3]-z[3]==-2
result={"dc_stiffness":str(K-c*c/M),"stiffness_R_3_4":[str(x) for x in s1],
"stiffness_R_3":[str(x) for x in s2],"cycle_loss_ratio":str(s1[1]/s2[1]),
"symmetric_equivariance_and_balance_exact_cases":checks,
"selective_delta_N_dot":str(a[3]-z[3]),"selective_delta_F_dot":str((a[3]-z[3])/2),
"status":"analytic witnesses and exact rational checks; no material experiment"}
print(json.dumps(result,indent=2))
Path(__file__).with_name("verification.json").write_text(json.dumps(result,indent=2)+"\n")
