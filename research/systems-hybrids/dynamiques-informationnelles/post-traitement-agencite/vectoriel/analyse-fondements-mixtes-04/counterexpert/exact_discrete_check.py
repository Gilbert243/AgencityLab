"""Exact algebraic verification with integer collars and centered blocks."""
from fractions import Fraction as Q
from random import Random
from pathlib import Path
import json
rng=Random(20270101)
checks=0
for n in [2,3,5,8,25,50,100]:
 for dimension in [1,2,3,5]:
  for _ in range(20):
   x=[[rng.randrange(-100000,100000) for __ in range(dimension)] for i in range(n+2)]
   y=[[rng.randrange(-100000,100000) for __ in range(dimension)] for i in range(n+2)]
   # Integer n-times-centered vectors incl collars. 
   xx=[[n*x[i][j]-sum(x[k][j] for k in range(1,n+1)) for j in range(dimension)] for i in range(n+2)]
   yy=[[n*y[i][j]-sum(y[k][j] for k in range(1,n+1)) for j in range(dimension)] for i in range(n+2)]
   dot=lambda u,v:sum(a*c for a,c in zip(u,v))
   ub=sum(dot(xx[i],yy[i+1])-dot(xx[i],yy[i-1])+dot(yy[i],xx[i+1])-dot(yy[i],xx[i-1]) for i in range(1,n+1))
   edge=dot(xx[n],yy[n+1])+dot(yy[n],xx[n+1])-dot(xx[1],yy[0])-dot(yy[1],xx[0])
   assert ub==edge
   checks+=1
result={'integer_checks':checks,'exact_failures':0,'seed':20270101,'scope':'centered finite-vector arbitrary independent adjacent blocks plus collars; algebraic verification, not new physical trajectories'}
print(result)
(Path(__file__).resolve().parent/'resultats'/'exact_integer_check.json').write_text(json.dumps(result,indent=2)+'\n')
