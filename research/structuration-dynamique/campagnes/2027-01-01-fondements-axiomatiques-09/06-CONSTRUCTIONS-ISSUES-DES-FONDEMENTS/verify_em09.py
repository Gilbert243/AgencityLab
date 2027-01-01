import sympy as s
from fractions import Fraction as F
import json
p1,p2,c1,c2,r,E=s.symbols('p1 p2 c1 c2 r E', positive=True)
C=c1+c2; P=p1+p2; q=p1-c1*P/C
W=p1**2/(2*c1)+p2**2/(2*c2)
H=q*q/(2*c1)+q*q/(2*c2)
assert s.factor(W-P**2/(2*C)-H)==0
d1=-r*(p1-c1*E); d2=-r*(p2-c2*E)
assert s.factor((d1-c1*(d1+d2)/C)+r*q)==0
loss=r*((p1-c1*E)**2/c1+(p2-c2*E)**2/c2)
assert s.factor(loss-r*(P-C*E)**2/C-2*r*H)==0
assert s.factor(s.diff(W,p1)*d1+s.diff(W,p2)*d2-E*(d1+d2)+loss)==0
n=0
for t in range(1,9):
    lo=1-F(1,4)**t; hi=1-F(1,16)**t
    for j in range(101):
        mix=F(j,100)*lo+(1-F(j,100))*hi
        assert lo<=mix<=hi
        n+=1
assert F(15,16)-F(3,4)==F(3,16)
print(json.dumps({'symbolic_identities':4,'rational_mixture_checks':n,'Q_slow_t1':'3/4','Q_fast_t1':'15/16','difference_t1':'3/16','physical_experiments':0}))
