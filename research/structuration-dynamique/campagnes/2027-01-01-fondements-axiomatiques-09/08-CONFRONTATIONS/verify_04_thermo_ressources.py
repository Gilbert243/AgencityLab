"""Exact rational checks, no physical experiment."""
from fractions import Fraction as F
from itertools import combinations
import json, math
slow=(F(3,4),F(3,16))
fast=(F(15,16),F(15,256))
cuts=[J for k in range(3) for J in combinations(range(2), k)]
def content(x,J): return sum((x[j] for j in J),F(0))
def cap(c,J): return min(F(1),content(c,J))
def feasible(x,c):return all(content(x,J)<=cap(c,J) for J in cuts)
assert sum(slow)==F(15,16) and sum(fast)==F(255,256)
c=(F(1),F(1,10))
assert feasible(fast,c) and not feasible(slow,c)
assert slow[1]-c[1]==F(7,80)
c=(F(4,5),F(3,20))
rows=[]
for J in cuts:
    vals=(content(slow,J),content(fast,J))
    assert min(vals)<=cap(c,J)
    rows.append({"cut":J,"min":str(min(vals)),"max":str(max(vals)),"capacity":str(cap(c,J))})
hi=(c[0]-slow[0])/(fast[0]-slow[0])
lo=(slow[1]-c[1])/(slow[1]-fast[1])
assert hi==F(4,15) and lo==F(16,55) and hi<lo
for n in range(1001):
    w=F(n,1000)
    assert not feasible(tuple((1-w)*s+w*f for s,f in zip(slow,fast)),c)
assert 2*math.log(4)>1 and fast[0]<1
print(json.dumps({"slow":[str(x) for x in slow],"fast":[str(x) for x in fast],"late_cut_deficit":str(F(7,80)),"min_per_cut_checks":rows,"common_w_lower":str(lo),"common_w_upper":str(hi),"grid_witness_checks":1001,"pointwise_initial_W":2*math.log(4),"pointwise_cap_W":1,"slot_total_J":str(fast[0]),"status":"PASS analytic counterexample and rational checks; grid is illustrative only"},indent=2))
