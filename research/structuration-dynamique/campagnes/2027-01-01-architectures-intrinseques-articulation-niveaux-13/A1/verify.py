from fractions import Fraction as F
from itertools import product, combinations
import json, math

def rowmul(v,A):
    return tuple(sum(x*A[i][j] for i,x in enumerate(v)) for j in range(len(v)))
def matvec(A,x):
    return tuple(sum(a*v for a,v in zip(row,x)) for row in A)
def contact(n,i,j,p=F(1,4)):
    M=[[F(int(a==c)) for c in range(n)] for a in range(n)]
    M[i][i]-=p;M[j][j]-=p;M[i][j]+=p;M[j][i]+=p
    return tuple(map(tuple,M))
def rank(rows,n):
    w=[list(r) for r in rows]; rr=0
    for j in range(n):
        pivot=next((i for i in range(rr,len(w)) if w[i][j]),None)
        if pivot is None: continue
        w[rr],w[pivot]=w[pivot],w[rr]
        p=w[rr][j];w[rr]=[a/p for a in w[rr]]
        for i in range(rr+1,len(w)):
            a=w[i][j];w[i]=[v-a*s for v,s in zip(w[i],w[rr])]
        rr+=1
    return rr
A=contact(4,1,2); B=contact(4,0,1); C=(F(1),F(0),F(0),F(0))
s=(F(400),F(300),F(350),F(300)); t=(F(400),F(300),F(300),F(350))
assert sum(s)==sum(t)
fixed=[C]
for P in (A,B):
    v=C
    for _ in range(4):
        v=rowmul(v,P);fixed.append(v)
assert rank(fixed,4)==2
for P in (A,B):
    u,v=s,t
    for _ in range(5):
        assert u[0]==v[0]
        u,v=matvec(P,u),matvec(P,v)
switchrow=rowmul(rowmul(C,B),A)
assert rank(fixed+[switchrow],4)==3
s1=matvec(B,matvec(A,s));t1=matvec(B,matvec(A,t))
assert s1[0]-t1[0]==F(25,8)

def graph(table):
    n=len(table);return [(i,j) for i,j in combinations(range(n),2)
            if any(a is not None and c is not None and a!=c for a,c in zip(table[i],table[j]))]
def chromatic(n,edges):
    for q in range(1,n+1):
        for colors in product(range(q),repeat=n):
            if all(colors[i]!=colors[j] for i,j in edges): return q
# Thermal late selector: three possible hidden warm receivers.
states=[]
for i in range(3):
    r=[F(300)]*3;r[i]=F(350);states.append((F(400),*r))
table=[[matvec(contact(4,0,j),x)[0] for j in (1,2,3)] for x in states]
assert all(sum(x)==F(1350) for x in states)
local=max(len(set(col)) for col in zip(*table)); chi=chromatic(3,graph(table))
assert (local,chi)==(2,3)
# Exhaust all tables for three internal states and two contexts with
# absent / two possible physical outputs; every graph-color code checked
# against explicit reconstruction without using adjacency.
counts=0;gap=0;degenerate=0
for values in product((None,0,1),repeat=6):
    rows=[values[i:i+2] for i in (0,2,4)]
    if any(all(v is None for v in r) for r in rows):continue
    if any(all(v is None for v in col) for col in zip(*rows)):continue
    e=graph(rows); q=chromatic(3,e)
    q2=None
    for k in range(1,4):
        for code in product(range(k),repeat=3):
            decoded={}
            feasible=True
            for i,row in enumerate(rows):
                for j,value in enumerate(row):
                    if value is None:continue
                    key=(code[i],j)
                    if key in decoded and decoded[key]!=value:feasible=False
                    decoded[key]=value
            if feasible:q2=k;break
        if q2 is not None:break
    assert q==q2
    l=max(len({v for v in col if v is not None}) for col in zip(*rows))
    assert q>=l
    counts+=1;gap+=(q>l);degenerate+=(q==1)
print(json.dumps({"fixed_context_observable_rank":2,"switched_rank":3,
 "switch_A_temperature":[str(s1[0]),str(t1[0])],"difference_K":str(s1[0]-t1[0]),
 "late_selector_output_table_K":[[str(y) for y in x] for x in table],
 "late_selector_alphabet_early_context":local,"late_context":chi,
 "tables_checked":counts,"strict_context_advantage":gap,"degenerate":degenerate},indent=2))
