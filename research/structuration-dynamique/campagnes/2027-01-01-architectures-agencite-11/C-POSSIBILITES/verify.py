from fractions import Fraction as F
from itertools import product, combinations
from collections import defaultdict
import json

# Physical family: n equal force channels, reserve duration J/F in {0,1,2}.
# Three unit horizons recover the two positive durations via known formula.
def signature(state):
    def integral(t,d):
        d=min(t,d)
        return t*d-d*d/F(2)
    return tuple(sum(integral(t,F(v)) for v in state) for t in (F(1),F(2),F(3)))

def disable(state,i):
    st=list(state);st[i]=0;return tuple(st)

def observations(x,labels):
    return (signature(x), *(signature(disable(x,i)) for i in labels))

N=4
states=list(product(range(3),repeat=N))
results={}
for k in range(N+1):
    rows=[]
    for labels in combinations(range(N),k):
        groups=defaultdict(list)
        for x in states: groups[observations(x,labels)].append(x)
        # Equality iff matching observed labels' reserves and multiset of unprobed reserves.
        for xs in groups.values():
            canonical={(tuple(x[i] for i in labels),tuple(sorted(x[i] for i in range(N) if i not in labels))) for x in xs}
            assert len(canonical)==1
        assert len(groups)==len({(tuple(x[i] for i in labels),tuple(sorted(x[i] for i in range(N) if i not in labels))) for x in states})
        rows.append((len(groups), max(map(len,groups.values()))))
    results[k]={"label_sets":len(rows),"classes":sorted(set(r[0] for r in rows)),"largest_fibre":max(r[1] for r in rows)}
assert results[3]["classes"]==[81]
assert results[2]["classes"]!=[81]
# Distinction with destructive test: if one cannot reset, testing output then
# disabling more labels is a different contract. Here independent identical preparations.
print(json.dumps({"states":len(states),"baseline_then_single_label_disable":results},indent=2))
