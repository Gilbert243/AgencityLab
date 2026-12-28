"""A1+A2+A3 exact rational model. No experimental energy data. Python stdlib.
Run: python experiment.py /workspace/shared/recherche-A-campagne2/A3-barrieres.json
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from pathlib import Path
import json,sys,time,hashlib
source=Path(sys.argv[1])
all_rows=json.loads(source.read_text())['rows']
# Existing observation corpus, no claim independent holdout. All previous greedy gaps,
# plus deterministic 12 monotone reachable and 12 infeasible per original split.
rows=[]
for split in ('exploration','confirmation'):
    group=[r for r in all_rows if r['split']==split]
    rows += [r for r in group if r['old_gap']]
    rows += [r for r in group if r['native_optimum'] is not None and r['monotone_B']][:12]
    rows += [r for r in group if r['native_optimum'] is None][:12]
# Each physical write takes 2 time ticks. Pair takes 2+coord ticks.
# Every command uses one per-coordinate write, pair two total.
# Box static execution offsets (not accumulating). Timing skew is bounded |alpha-beta|<=skew.
def frac(v):return str(v)
def ratio(q,f,which): return q[which]/(q[0]+q[1]+f)
def extremes(q,d,delta,skew,kind,f,i,counts):
    if d==(1,1):
        s=skew
        progresses={(F(0),F(0)),(s,F(0)),(F(1),1-s),(F(1),F(1)),(1-s,F(1)),(F(0),s)}
    else:progresses={(F(0),F(0)),(F(d[0]),F(d[1]))}
    vals=[]
    for (a,b),(u,v) in product(progresses,product((-delta,delta),repeat=2)):
        q2=(q[0]+a+u,q[1]+b+v)
        # q>=1, |u|<=1/10; K is command limit, not physical upper bound.
        assert min(q2)>0
        vals.append(ratio(q2,f,i));counts['ratio_evals']+=1
    return min(vals),max(vals)
def deviation(bounds,reference):return max(abs(v-reference) for v in bounds)
def path_search(r,delta,skew,coord,hybrid,counts):
    K=r['K'];f=F(r['f']);start=tuple(r['start']);A=ratio(tuple(map(F,start)),f,0);B=F(r['B_num'],10)
    ta=F(1,10);tb=F(1,30)
    cells=list(product(range(start[0],K+1),range(start[1],K+1)))
    # Goal qualification is identical for both mechanisms. Charge preprocessing all valid terminal cells.
    goals=set();err={}
    for q in cells:
        a=extremes(q,(0,0),delta,skew,0,f,0,counts);b=extremes(q,(0,0),delta,skew,0,f,1,counts)
        err[q]=(deviation(a,A),deviation(b,B));counts['terminal_cells']+=1
        if err[q][0]<=ta and err[q][1]<=tb:goals.add(q)
    if err[start][0]>ta:return []
    # State q uniquely determines write count because only increases are permitted.
    # Exact best time to every q via DAG. Track path certificate.
    best={start:(0,())}
    dirs=[(1,0),(0,1)]+([(1,1)] if hybrid else [])
    for q in sorted(cells,key=lambda q:(sum(q),q)):
        if q not in best:continue
        counts['expanded']+=1
        ticks,path=best[q]
        for d in dirs:
            p=tuple(q[i]+d[i] for i in range(2))
            if p not in err:continue
            counts['edge_checks']+=1
            if deviation(extremes(q,d,delta,skew,0,f,0,counts),A)>ta:continue
            ct=ticks+2+(coord if d==(1,1) else 0)
            if p not in best or ct<best[p][0]:best[p]=(ct,path+(d,))
    # Pareto minimal vectors writes, total time ticks; exact endpoint count and trace.
    cand=[]
    for q in goals&best.keys():
        t,path=best[q];w=sum(q)-sum(start)
        cand.append((w,t,q,path))
    nondom=[z for z in cand if not any(y[:2]!=z[:2] and y[0]<=z[0] and y[1]<=z[1] for y in cand)]
    return sorted(nondom)
def metrics(front):
    return [[w,t,list(q),list(path)] for w,t,q,path in front]
def dominates(front1,front2):
    return all(any(a[0]<=z[0] and a[1]<=z[1] for a in front1) for z in front2)
# Independent exhaustive path enumeration over individual commands for all tiny witnesses.
def brute(r,delta,skew,coord,hybrid):
    K=r['K'];f=F(r['f']);start=tuple(r['start']);A=ratio(tuple(map(F,start)),f,0);B=F(r['B_num'],10)
    found=set();checks=0;counts=Counter()
    def visit(q,t):
        nonlocal checks
        checks+=1
        if deviation(extremes(q,(0,0),delta,skew,0,f,0,counts),A)>F(1,10):return
        if deviation(extremes(q,(0,0),delta,skew,0,f,1,counts),B)<=F(1,30):found.add((sum(q)-sum(start),t))
        for d in ((1,0),(0,1),(1,1)) if hybrid else ((1,0),(0,1)):
            p=(q[0]+d[0],q[1]+d[1])
            if max(p)>K:continue
            if deviation(extremes(q,d,delta,skew,0,f,0,counts),A)<=F(1,10):visit(p,t+2+(coord if d==(1,1) else 0))
    visit(start,0)
    return {p for p in found if not any(q!=p and q[0]<=p[0] and q[1]<=p[1] for q in found)},checks
contracts=[(F(0),F(0),0),(F(0),F(1),0),(F(1,20),F(1,4),1),(F(1,20),F(1,4),2),(F(1,20),F(1,4),3),(F(1,10),F(1),3)]
out=[];agg={};oracle=0;t0=time.perf_counter()
for delta,skew,coord in contracts:
    key=f'{delta}|{skew}|{coord}'
    cc=agg[key]=Counter()
    for j,r in enumerate(rows):
        cS=Counter();cH=Counter()
        s=path_search(r,delta,skew,coord,False,cS);h=path_search(r,delta,skew,coord,True,cH)
        assert dominates(h,s)
        # Compare same budget at every nondominated hybrid vector. If no serial vector
        # satisfies <= writes and <= time, hybrid strictly extends feasible downset.
        strict=[z for z in h if not any(y[0]<=z[0] and y[1]<=z[1] for y in s)]
        cls='strict' if strict else ('both' if h else 'neither')
        cc[cls]+=1;cc['hybrid_only']+=bool(h and not s);cc['same_write_faster']+=bool(s and h and any(z[0]==w[0] and z[1]<w[1] for z in h for w in s));cc['shorter_min_writes']+=bool(s and h and min(z[0] for z in h)<min(z[0] for z in s))
        cc['serial_feasible']+=bool(s);cc['hybrid_feasible']+=bool(h)
        for label,c in [('serial',cS),('hybrid',cH)]:
            for k,v in c.items():cc[label+'_'+k]+=v
        if j<4 or strict and j%3==0:
            u,a=brute(r,delta,skew,coord,False);v,b=brute(r,delta,skew,coord,True);oracle+=a+b
            assert u=={p[:2] for p in s};assert v=={p[:2] for p in h}
        out.append({'id':j,'split':r['split'],'K':r['K'],'f':r['f'],'start':r['start'],'B_num':r['B_num'],'old_gap':r['old_gap'],'contract':key,'serial':metrics(s),'hybrid':metrics(h),'strict':bool(strict),'serial_cost':dict(cS),'hybrid_cost':dict(cH)})
res={'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'rows':out,'summary':agg,'oracle_prefixes':oracle,'n_observed_states':len(rows),'execution_seconds':time.perf_counter()-t0}
Path('raw.json').write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps({k:v for k,v in res.items() if k!='rows'},indent=2))
