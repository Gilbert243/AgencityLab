"""Reproduce the five horizon curves in the independent T01 report exactly."""
from fractions import Fraction as F
from pathlib import Path
import json
lists=[[(1,1),(1,1)],[(2,1)],[(1,F(1,2)),(1,F(3,2))],[(1,1),(1,0)],[(1,0),(1,1)]]
ts=list(map(F,['0','1/4','1/2','1','3/2','2','3']))
def prof(L,t): return sum(F(f)*min(t,h) for f,h in L)
def integ(L,t): return sum(F(f)*(F(min(t,h))*t-F(min(t,h))**2/2) for f,h in L)
curves=[dict(B=[str(integ(L,t)) for t in ts],G=[str(prof(L,t)) for t in ts]) for L in lists]
assert curves[0]==curves[1] and curves[3]==curves[4] and curves[0]!=curves[2]
r={"times":[str(t) for t in ts],"curves":curves,"status":"exact reproduction of witnesses, not experiments"}
print(json.dumps(r,indent=2))
Path(__file__).with_name("resultats.json").write_text(json.dumps(r,indent=2)+"\n")
