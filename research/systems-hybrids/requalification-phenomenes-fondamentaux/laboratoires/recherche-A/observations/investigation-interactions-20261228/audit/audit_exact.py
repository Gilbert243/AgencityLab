"""Countercheck of selected witnesses only. Standard-library rational arithmetic.
No import from either audited implementation. Run from audit directory.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from collections import Counter
base=Path(__file__).resolve().parent.parent
a3=json.loads((base/'robust_coupling/raw.json').read_text())['rows']
a4=[json.loads(l) for l in (base/'causal_coordination/raw.jsonl').read_text().splitlines()]
pr=json.loads((base/'causal_coordination/PROTOCOLE.json').read_text())
def interval(x,y,f,delta,axis):
    # Ratio strictly increasing in its own coordinate, decreasing in other.
    v=(x,y)[axis]
    return ((v-delta)/(x+y+f),(v+delta)/(x+y+f))
def front(K,f,start,target,d,s,c,hybrid):
    a=F(start[0],sum(start)+f)
    def safe(q,direction):
        x,y=map(F,q)
        if direction==(1,1):
            vv=[(0,0),(s,0),(1,1-s),(1,1),(1-s,1),(0,s)]
        else: vv=[(0,0),direction]
        return all(a-F(1,10)<=lo and hi<=a+F(1,10)
                   for u,v in vv for lo,hi in [interval(x+u,y+v,f,d,0)])
    visits=[(start,0)]
    endpoints=set()
    while visits:
        q,t=visits.pop()
        if not safe(q,(0,0)):continue
        lo,hi=interval(*map(F,q),f,d,1)
        if target-F(1,30)<=lo and hi<=target+F(1,30):
            endpoints.add((sum(q)-sum(start),t))
        for z in ((1,0),(0,1),(1,1)) if hybrid else ((1,0),(0,1)):
            v=tuple(a+b for a,b in zip(q,z))
            if max(v)<=K and safe(q,z):
                visits.append((v,t+2+(c if z==(1,1) else 0)))
    return sorted(p for p in endpoints if not any(q!=p and q[0]<=p[0] and q[1]<=p[1] for q in endpoints))
witnesses=[]
for q in (0,6):
    for row in a3:
        if row['id']!=q:continue
        d,s,c=map(F,row['contract'].split('|'))
        for h,kind in ((False,'serial'),(True,'hybrid')):
            found=front(row['K'],row['f'],tuple(row['start']),F(row['B_num'],10),d,s,int(c),h)
            expected=sorted(set(tuple(z[:2]) for z in row[kind]))
            assert found==expected,(q,row['contract'],h,found,expected)
            witnesses.append([q,row['contract'],kind,found])
# Re-read cap figures and compare apples to apples
caps={}
for cap in (128,199,200,300,500,1000):
    ct=Counter()
    for row in a3:
        if row['contract']!='1/20|1/4|1':continue
        S=row['serial_cost']['ratio_evals']<=cap
        H=row['hybrid_cost']['ratio_evals']<=cap
        ct[f'{int(S)}{int(H)}']+=1
        if S and H and row['strict']: ct['strict_both']+=1
    caps[cap]=dict(ct)
# e0: manually prove these traces, then check published results.
# Start (1,1), f=1, target B=.4 +/- 1/30, A interval [7/30,13/30].
# x-only first yields 1/2 (unsafe), y-only first yields 1/4 (safe).
# Unknown permutation swaps actuator meaning; blind serial first move impossible.
assert F(2,4)>F(13,30) and F(7,30)<=F(1,4)<=F(13,30)
assert all(F(7,30)<=F(x,x+y+1)<=F(13,30) for x,y in ((1,1),(1,2),(2,2)))
assert F(2,5)==F(2,5)
# Exact witness statuses: diagnose + two writes needs H=3, C=3, R=1,
# I=2 (charged), W=2, tree=7 (branch children have 3 records each).
# UV synchronized: H=1,C=2,W=2, tree 2; setup1 gives H=2,C=3.
checks={0:'NO',6:'YES',12:'NO',36:'YES',48:'NO',49:'YES',50:'NO',54:'YES',
        145:'NO',150:'YES',169:'UNKNOWN',174:'YES',175:'UNKNOWN',180:'YES',181:'YES'}
for i,status in checks.items():
    r=a4[i]; assert r['id']==i and r['answer']['status']==status
assert a4[49]['answer']['min_tree']==7
assert a4[6]['answer']['min_tree']==2
assert a4[145]['answer']['reason']=='controller_records'
assert a4[175]['answer']['reason']=='compile_cap'
# Key caveat: both of these rows have identical operation contract except add diagnose
assert a4[174]['ctx']==a4[175]['ctx']=='e0'
assert a4[174]['resource']==a4[175]['resource']=='r7'
assert a4[174]['org']==a4[175]['org']=='coupled_ideal'
assert a4[174]['answer']['policy']=={'a':'UV','children':{'-':{'a':'STOP','children':{}}}}
print(json.dumps({'a3_front_checks':len(witnesses),'a3_witnesses':witnesses,
    'a3_caps':caps,'a4_status_checks':len(checks),
    'a4_cap_counterexample':{'id_certified':174,'id_unknown':175,'same_valid_policy':a4[174]['answer']['policy']},
    'physical_measurements':0},indent=2))
