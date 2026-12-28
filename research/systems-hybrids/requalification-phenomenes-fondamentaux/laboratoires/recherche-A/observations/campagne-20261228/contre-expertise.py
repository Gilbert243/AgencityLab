"""Contrôle indépendant des sorties A1 et A3. Python stdlib, rationnels exacts."""
import json,hashlib,itertools
from fractions import Fraction as F
from collections import deque,Counter
from pathlib import Path
P=Path(__file__).resolve().parent/'resultats'
read=lambda n:json.loads((P/(n+'.json')).read_text())
# Une intersection bornée de demi-plans non vide admet un point extrême, y compris segment/point.
def feasible(L, tasks):
    h=[(1,0,L),(-1,0,0),(0,1,L),(0,-1,0)]
    for a,c,low,high in tasks: h.extend([(a,c,high),(-a,-c,-low)])
    for (a,c,k),(d,e,v) in itertools.combinations(h,2):
        det=a*e-c*d
        if not det: continue
        x,y=F(k*e-c*v,det),F(a*v-k*d,det)
        if all(i*x+j*y<=w for i,j,w in h):return True
    return False
out={'manifest':0,'A1_joint':0,'A1_grid':0,'A1_refine_joint':0,'A1_refine_grid':0,'A3_paths':0,'A3_gap':0,'A3_split':{},'A4_aggregation':{}}
for v in read('manifest-execution')['checks']:
    b=(P/(v['id']+'.json')).read_bytes();assert len(b)==v['bytes'] and hashlib.sha256(b).hexdigest()==v['sha256'];out['manifest']+=1
for r in read('A1')['rows']:
    L,s,t=r['L'],r['scale'],r['tol'];tasks=[(a,c,F(s*z+1-t,s),F(s*z+1+t,s)) for a,c,z in r['ts']]
    assert feasible(L,tasks)==r['joint'];out['A1_joint']+=1
    n=sum(all(low<=a*x+c*y<=high for a,c,low,high in tasks) for x,y in itertools.product(range(L+1),repeat=2))
    assert n==r['grid'];out['A1_grid']+=1
for r in read('A1-refine')['rows']:
    L,t=r['L'],r['tol'];tasks=[(a,c,F(z-t,4),F(z+t,4)) for a,c,z in r['ts']];assert feasible(L,tasks)==r['joint'];out['A1_refine_joint']+=1
    for N,expected in zip([1,2,4,8],r['refs']):
        # multiply to compare integers, independent of the JS discrete oracle
        cnt=sum(all(N*(z-t)<=4*(a*x+c*y)<=N*(z+t) for a,c,z in r['ts']) for x,y in itertools.product(range(L*N+1),repeat=2))
        assert cnt==expected;out['A1_refine_grid']+=1
for r in read('A3-diagnose'):
    K,f=r['K'],r['f'];start=(r['x'],r['y']); A=F(start[0],sum(start)+f); B=F(r['numerator'],10)
    old=lambda p:abs(F(p[0],sum(p)+f)-A)<=F(1,10)
    goal=lambda p:abs(F(p[1],sum(p)+f)-B)<=F(1,30)
    assert not goal(start)
    q=deque([(start,0)]); seen={start}; distance=None
    while q:
        p,h=q.popleft()
        if goal(p):distance=h;break
        for z in [(p[0]+1,p[1]),(p[0],p[1]+1)]:
            if max(z)<=K and z not in seen and old(z):seen.add(z);q.append((z,h+1))
    assert distance==r['reachable'];out['A3_paths']+=1
    gap=distance is not None and not any(x[0] for x in r['greedy']);assert gap==r['gap'];out['A3_gap']+=gap
    split=out['A3_split'].setdefault(r['split'],[0,0,0]);split[0]+=1;split[1]+=distance is not None;split[2]+=gap
    if gap:
        path=list(map(tuple,r['path']));assert path[0]==start and len(path)==distance+1 and goal(path[-1]) and all(old(p) for p in path)
        assert all((a[0]+1,a[1])==b or (a[0],a[1]+1)==b for a,b in zip(path,path[1:]))
# A2: exhaustive layered enumeration with per-coordinate write counts, latch and budget.
# The augmented state is reduced to q + counts: remaining energy and latches are determined.
out['A2_static']=0;out['A2_dynamic']=0
for r in read('A2'):
    start=tuple(r['start']);co=tuple(r['coef']);z,tol=r['z'],r['tol'];target=r['target'];cost=r['cost'];budget=r['resource'];H=r['horizon'];policy=r['policy']
    old=lambda q:abs(sum(a*c for a,c in zip(q,co))-z)<=tol
    goal=lambda q:old(q) and sum(q)==target
    assert sum(goal(q) for q in itertools.product(range(4),repeat=2))==r['static'];out['A2_static']+=1
    for strict,k in [(False,'T'),(True,'C')]:
        seen={(start,(0,0))};layer=set(seen);d=0 if goal(start) else None
        for h in range(1,H+1):
            nxt=set()
            for q,w in layer:
                for j in (0,1):
                    if w[j]>=2 or (j==1 and policy=='latch' and w[j]):continue
                    for delta in (-1,1):
                        if j==1 and policy=='up' and delta<0:continue
                        a=list(q);a[j]+=delta;c=list(w);c[j]+=1; a,c=tuple(a),tuple(c)
                        if not 0<=a[j]<=3 or sum(a*b for a,b in zip(c,cost))>budget or strict and not old(a):continue
                        if (a,c) not in seen:nxt.add((a,c))
            if d is None and any(goal(x[0]) for x in nxt):d=h
            seen.update(nxt);layer=nxt
        assert d==r['min'+k] and len(seen)==r['states'+k];out['A2_dynamic']+=1
for r in read('A2-diagnose'):
    c=r['c']; k=c['old'][0]['c'][0]; tol=c['old'][0]['max']; budget=c['start']['e'];assert r['continuous']==(tol>=k and budget>=4) and r['terminal']==(budget>=4)
out['A2_diagnose']=len(read('A2-diagnose'))
# A4: audit des agrégats et des relations d'inclusion, pas un oracle indépendant de politique.
for r in read('A4-strat'):
    s=out['A4_aggregation'].setdefault(r['split'],dict(n=0,static=0,offline=0,base=0,history=0,material=0,both=0,feedback=0,feedback_not_both=0));s['n']+=1;s['static']+=all(r['staticWorld']);s['offline']+=all(r['single'])
    for k,v in r['q'].items():s[k]+=v['ok'];assert not v['ok'] or all(r['single'])
    assert not r['q']['base']['ok'] or all(x['ok'] for x in r['q'].values())
    s['feedback_not_both']+=r['q']['feedback']['ok'] and not r['q']['both']['ok']
print(json.dumps(out,indent=2))
