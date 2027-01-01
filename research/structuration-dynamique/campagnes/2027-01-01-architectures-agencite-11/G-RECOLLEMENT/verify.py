"""Rational exact constitutive-sector control, no physical experiments."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
def solve(k,a):
    k=tuple(map(F,k));a=tuple(map(F,a))
    A=sum(a); C=sum(1/z for z in k)
    r=-A/C
    x=tuple(a_i+r/k_i for a_i,k_i in zip(a,k))
    E=sum(k_i*(x_i-a_i)**2/2 for x_i,a_i,k_i in zip(x,a,k))
    assert sum(x)==0
    assert all(k_i*(x_i-a_i)==r for x_i,a_i,k_i in zip(x,a,k))
    assert E==A*A/(2*C)
    # Any feasible displacement d with sum d=0 has increased energy by 1/2 sum k_i d_i².
    for d in [(F(1),F(-1),F(0)),(F(0),F(1),F(-1))]:
        Etest=sum(k_i*(x_i+d_i-a_i)**2/2 for x_i,d_i,a_i,k_i in zip(x,d,a,k))
        assert Etest-E == sum(k_i*d_i*d_i/2 for d_i,k_i in zip(d,k))
    return x,r,E
n=0
for k in product([1,2,4],repeat=3):
    for a in product([-1,0,1],repeat=3):
        solve(k,a);n+=1
a=solve([1,1,1],[0,0,0]); z=solve([1,1,1],[1,1,1])
assert a[0]==z[0] and a[1:]!=z[1:] and z[2]==F(3,2)
w=solve([1,1,1],[1,-1,0]);assert w[2]==a[2] and w[0]!=a[0]
j=solve([1,2,4],[1,1,1]);assert j[2]==F(18,7) and j[1]==F(-12,7)
def serial(t):return {"x":[str(i) for i in t[0]],"force":str(t[1]),"energy":str(t[2])}
res={"exact_cases":n,"two_feasible_variations_each":2*n,"zero":serial(a),"uniform_free_stroke":serial(z),"balanced_free_stroke":serial(w),"different_stiffness":serial(j),"status":"conditional quasi-static elastic model; not material experiment"}
print(json.dumps(res,indent=2))
Path(__file__).with_name('resultats.json').write_text(json.dumps(res,indent=2)+'\n')
