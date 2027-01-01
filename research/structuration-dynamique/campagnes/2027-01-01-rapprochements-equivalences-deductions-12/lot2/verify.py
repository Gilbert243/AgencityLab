from fractions import Fraction as F
from itertools import product
import json
def pos(a):return max(a,0)
n=0
for p in product(range(-3,4),repeat=3):
    Pp=sum(map(pos,p)); Pm=sum(pos(-a) for a in p)
    assert Pp-pos(sum(p))==min(Pp,Pm)
    n+=1
C=F(1,1000); A=F(1,1000); h=F(1,1000)
def W(s,t):return (t*t-s*s)/(2*C)
Wp=[W(A,A+h),W(A+h,A)]; Wm=[W(A,A-h),W(A-h,A)]
assert sum(Wp)==sum(Wm)==0
assert A>=h>0
assert sum(map(pos,Wp))-sum(map(pos,Wm))==h*h/C
# Separate starting preparations for individual comparisons; signed marginal cross term.
rows=[]
for a,r,s in product(range(-3,4),repeat=3):
    E=lambda z:F(z*z,2)
    joint=E(a+r+s)-E(a); independent=E(a+r)+E(a+s)-2*E(a)
    assert joint-independent==r*s
    # Sequential signed work telescopes.
    assert (E(a+r)-E(a))+(E(a+r+s)-E(a+r))==joint
    assert (E(a+s)-E(a))+(E(a+r+s)-E(a+s))==joint
    rows.append((a,r,s))
print(json.dumps({"power_port_cases":n,"finite_difference_cases":len(rows),"C_m_per_N":float(C),"A_m":float(A),"h_m":float(h),"work_order_plus_minus_J":[float(x) for x in Wp],"work_order_minus_plus_J":[float(x) for x in Wm],"gross_increase_J":float(sum(map(pos,Wp))-sum(map(pos,Wm)))},indent=2))
