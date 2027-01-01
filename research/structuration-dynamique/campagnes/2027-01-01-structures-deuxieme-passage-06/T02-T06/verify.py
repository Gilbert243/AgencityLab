"""Arithmetic witnesses: conditional models only, no empirical data."""
from fractions import Fraction as F
from math import log

x=(500,400,100); y=(600,200,200)
assert sum(x)==sum(y) and max(y)>max(x)
print("T1 entropy increase / C =", log((y[0]*y[1]*y[2])/(x[0]*x[1]*x[2])))
p0,p1=F(8,11),F(3,11)
jh=p0/2-p1; jc=p0/4-p1
assert jh==-jc==F(1,11)
print("T3 hidden entropy production / k_B =", float(jh)*log(2))
a,d,c=F(4),F(2),F(1)
print("generic positive Hessian Schur",a,a-c*c/d)
print("E1 thermal curvature",a,a+c*c/d)
for k in (F(0),F(1),F(2)):
    r=2-(1+k)*(1-k)/2
    print("E2",k,r)
for t in (600,400):
    j=F(1,t)
    interface=F(1,300)-j
    assert j+interface==F(1,300)
    print("E3",t,j,interface,j+interface)
