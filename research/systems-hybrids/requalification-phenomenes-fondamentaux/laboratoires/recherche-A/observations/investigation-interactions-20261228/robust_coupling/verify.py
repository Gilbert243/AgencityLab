"""Alternative robust inequality implementation; validate all reported frontiers via exhaustive budget-state labels.
Compared to experiment.py, does not calculate ratios or import its functions.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter,deque
import json
r=json.load(open('raw.json'));stats=Counter()
def support(a,c,d,s,maximize):
    if d==(1,1):
        # alpha,beta difference v in [-s,s]; on each half, extrema occur at
        # v=0 or v=+/-s and the allowed extremal synchronized common progress.
        values=[0,a+c,a*s,c*s,a+c-a*s,a+c-c*s]
    else:values=[0,a*d[0]+c*d[1]]
    return (max if maximize else min)(values)
def robust(q,d,lo,hi,f,delta,s,i):
    # chosen component minus bound * total, nonnegative for lo and nonpositive for hi
    a=1-lo if i==0 else -lo;c=1-lo if i==1 else -lo
    lower=a*q[0]+c*q[1]-lo*f+support(a,c,d,s,False)-delta*(abs(a)+abs(c))
    a=1-hi if i==0 else -hi;c=1-hi if i==1 else -hi
    upper=a*q[0]+c*q[1]-hi*f+support(a,c,d,s,True)+delta*(abs(a)+abs(c))
    return lower>=0 and upper<=0
for x in r['rows']:
    delta,s,coord=map(F,x['contract'].split('|'));K=x['K'];start=tuple(x['start']);f=x['f'];A=F(start[0],sum(start)+f);B=F(x['B_num'],10)
    lo=A-F(1,10);hi=A+F(1,10);blo=B-F(1,30);bhi=B+F(1,30)
    for hybrid in (False,True):
        found=set();seen={(start,0)};todo=deque(seen)
        while todo:
            q,t=todo.popleft();stats['nodes']+=1
            if not robust(q,(0,0),lo,hi,f,delta,s,0):continue
            if robust(q,(0,0),blo,bhi,f,delta,s,1):found.add((sum(q)-sum(start),t))
            for d in ((1,0),(0,1),(1,1)) if hybrid else ((1,0),(0,1)):
                p=(q[0]+d[0],q[1]+d[1]);nt=t+2+(coord if d==(1,1) else 0)
                if max(p)>K:continue
                stats['edges']+=1
                if (p,nt) not in seen and robust(q,d,lo,hi,f,delta,s,0):seen.add((p,nt));todo.append((p,nt))
        nondom={z for z in found if not any(y!=z and y[0]<=z[0] and y[1]<=z[1] for y in found)}
        actual=x['hybrid' if hybrid else 'serial']
        assert nondom=={tuple(v[:2]) for v in actual},x
        for w,t,q,path in actual:
            p=start;spent=0;n=0
            for d0 in path:
                d=tuple(d0);assert robust(p,d,lo,hi,f,delta,s,0);p=tuple(p[i]+d[i] for i in range(2));spent+=2+(coord if d==(1,1) else 0);n+=sum(d);stats['certificate_arcs']+=1
            assert p==tuple(q) and spent==t and n==w and robust(p,(0,0),blo,bhi,f,delta,s,1)
            stats['certificates']+=1
        stats['frontiers']+=1
print(json.dumps(dict(stats),indent=2))
