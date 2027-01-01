#!/usr/bin/env python3
import itertools as it, json, math
from pathlib import Path
E=range(3); A=range(3)
families=[frozenset(a for a in A if mask>>a&1) for mask in range(8)]
partitions=[(0,0,0),(0,0,1),(0,1,0),(0,1,1),(0,1,2)]
checks=0; coverchecks=0; impossible=0; paironly=0
for M in it.product(families,repeat=3):
    feasible=[]
    for h in partitions:
        Z=set(h)
        intersections=all(set.intersection(*(set(M[e]) for e in E if h[e]==z)) for z in Z)
        policy=any(all(s[h[e]] in M[e] for e in E) for s in it.product(A,repeat=max(Z)+1))
        assert intersections==policy
        checks+=1
        if policy: feasible.append(len(Z))
    direct=min(feasible,default=None)
    cover=min((len(c) for n in range(1,4) for c in it.combinations(A,n) if all(M[e]&set(c) for e in E)),default=None)
    assert direct==cover
    coverchecks+=1
    impossible+=direct is None
    if all(M[e]&M[f] for e,f in it.combinations(E,2)) and not set.intersection(*map(set,M)): paironly+=1
phys=[]
for J,u in it.product((-1,1),repeat=2):
    pfinal=J+u
    W1=0.5
    W2=pfinal**2/2-W1
    T1=300+J; T2=T1+u
    Tba=310 if J>0 else 290
    Tbb=310 if u>0 else 290
    S1=math.log(T1/300)-J/Tba
    S2=math.log(T2/T1)-u/Tbb
    assert min(S1,S2)>0
    phys.append({"external":J,"operation":u,"mechanical_velocity":pfinal,"mechanical_work_J":W2,"thermal_temperature_K":T2,"thermal_entropy_steps_J_per_K":[S1,S2],"capacitor_charge_C":pfinal,"capacitor_stored_energy_J":pfinal**2/2,"success":pfinal==0})
assert all(any(r['success'] for r in phys if r['external']==J) for J in (-1,1))
assert not any(all(r['success'] for r in phys if r['operation']==u) for u in (-1,1))
result={"families":coverchecks,"partition_policy_checks":checks,"cover_min_checks":coverchecks,"no_cover":impossible,"pairwise_not_joint":paironly,"physical_histories":phys,"status":"PASS"}
Path(__file__).with_name("resultats.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
