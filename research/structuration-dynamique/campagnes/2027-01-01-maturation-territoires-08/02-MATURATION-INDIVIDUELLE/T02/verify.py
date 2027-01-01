"""Campagne 08 T2: vérifications rationnelles et numériques indépendantes."""
from fractions import Fraction as F
from math import log
import json

# T1 composition: same cone with graph complete vs sparse restrictions,
# all integer direction vectors, prefix decomposition (strict ordering).
tested=0
for a in range(-8,9):
 for d in range(-8,9):
  v=(a,d,-a-d)
  if a <= 0 and a+d <= 0:
   q12=-a; q23=-a-d
   assert (-q12, q12-q23, q23)==v
   tested+=1

# T2: same first entropy jet, different equilibrium energy transfer.
C_h=F(1); T_h=F(500); T_c=F(300)
equilibria=[]
for C_c in [F(1),F(3)]:
 q=(T_h-T_c)/(1/C_h+1/C_c)
 assert T_h-q/C_h==T_c+q/C_c
 equilibria.append(str(q))
assert equilibria==["100","150"]

# T3: strictly complete network family, single thermal mode, different hidden allocation.
def dot(x,y): return sum(a*c for a,c in zip(x,y))
def mv(A,x): return tuple(dot(row,x) for row in A)
def lap(k12,k23,k13):
 return ((k12+k13,-k12,-k13),(-k12,k12+k23,-k23),(-k13,-k23,k13+k23))
v=(F(1),F(0),F(-1)); w=(F(1),F(-2),F(1))
sigma=[]
evaluations=0
for idx in range(1,100):
 k13=F(idx,200)
 k12=k23=1-2*k13
 L=lap(k12,k23,k13)
 assert mv(L,v)==v
 assert mv(L,w)==tuple(3*k12*x for x in w)
 for D in range(1,101):
  T=(F(400+D),F(400),F(400-D))
  q12=k12*D; q23=k23*D; q13=k13*2*D
  flux=(-q12-q13,q12-q23,q13+q23)
  assert flux==(-D,0,D)
  ent=(q12*(1/T[1]-1/T[0]),q23*(1/T[2]-1/T[1]),q13*(1/T[2]-1/T[0]))
  assert sum(ent)==sum(x/t for x,t in zip(flux,T))
  assert ent[2]/sum(ent)==2*k13
  evaluations+=1
 if idx in (25,75):
  sigma.append({"k13":str(k13),"k12":str(k12),"direct_entropy_fraction":str(2*k13),"orthogonal_eigenvalue":str(3*k12)})

# Exact dimension d(d+1)/2 from number of coefficients of symmetric complement.
dimension_checks=[{"n":n,"r":r,"dim":(n-1-r)*(n-r)//2} for n in range(2,9) for r in range(n)]
print(json.dumps({"prefix_witnesses":tested,"equilibrium_transfers_J":equilibria,"exact_family_evaluations":evaluations,"examples":sigma,"dimension_count":dimension_checks},indent=2))
