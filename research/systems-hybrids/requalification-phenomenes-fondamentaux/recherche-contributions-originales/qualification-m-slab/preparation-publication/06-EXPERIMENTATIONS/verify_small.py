"""Independent exact rational check of published family; finite regression, not proof."""
import json
from fractions import Fraction as F
count={'selected_witness_checks':0,'critical_continuous_checks':0,'grid_wrong_sign_checks':0}
for T in range(1,17):
 N=2*T; M=40*N*N+4*N+4; L=64*N*N+16
 def q(j,x,y):
  a,c=2*j-1,2*j
  return y-(a+c)*x+a*c
 def f(j,x,y,sigma):
  return 4*q(j,x,y)-4*sigma*(x-F(4*j-1,2))-1
 for i in range(1,T+1):
  a,c=2*i-1,2*i
  for bit in (0,1):
   x=a+bit;y=x*x
   for j in range(1,T+1):
    for sigma in (1,-1):
     if j==i and sigma!=(-1)**bit: continue
     assert 0<=f(j,x,y,sigma)<=M
     count['selected_witness_checks']+=1
   assert q(i,x,y)==0
   assert f(i,x,y,-(-1)**bit)==-3
   count['grid_wrong_sign_checks']+=1
  for typ,eta in ((1,F(1,M+1)),(2,F(2,2*M+L))):
   x=F(a+c,2);qq=(1+eta)/8 if typ==1 else (1+eta*L/2)/8
   y=F(a*a+c*c,2)+qq
   assert q(i,x,y)==qq
   if typ==1: assert abs(8*qq)==1+eta
   else: assert all(abs(2*(1+s*8*qq)/L-1)<=1+eta for s in (1,-1))
   for j in range(1,T+1):
    for sigma in (1,-1):
     assert abs(2*f(j,x,y,sigma)/M-1)<=1+eta
     count['critical_continuous_checks']+=1
print(json.dumps(dict(T_max=16,**count,divergences=0),indent=2))
