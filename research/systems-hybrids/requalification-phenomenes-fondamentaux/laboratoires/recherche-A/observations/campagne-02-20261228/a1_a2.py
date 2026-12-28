"""Post-observation extension of immutable campaign 01 data; no physical measurements.
usage python a1_a2.py FIRST_CAMPAIGN_DIRECTORY OUTPUT_DIRECTORY
"""
from fractions import Fraction as F
from itertools import combinations,product
from collections import Counter,deque
from pathlib import Path
import json,sys
src=Path(sys.argv[1]); out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
def load(name):return json.loads((src/'resultats'/name).read_text())
def dump(name,obj): (out/name).write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':'))+'\n')
def solve(M,b):
 a=[list(map(F,r))+[F(v)] for r,v in zip(M,b)];n=len(a)
 for k in range(n):
  p=next((i for i in range(k,n) if a[i][k]),None)
  if p is None:return None
  a[k],a[p]=a[p],a[k];v=a[k][k];a[k]=[x/v for x in a[k]]
  for j in range(n):
   if j!=k:
    v=a[j][k];a[j]=[x-v*y for x,y in zip(a[j],a[k])]
 return tuple(r[-1] for r in a)
def margin(row):
 # Max radius of an axis-aligned execution-error box such that every perturbation remains in all bands and domain.
 L=row['L'];t=row['tol'];cs=[(1,0,1,L),(-1,0,1,0),(0,1,1,L),(0,-1,1,0),(0,0,-1,0)]
 for a,b,c in row['ts']:
  norm=abs(a)+abs(b);cs += [(a,b,norm,F(c+t,4)),(-a,-b,norm,F(t-c,4))]
 feas=[]
 for sub in combinations(cs,3):
  x=solve([r[:3] for r in sub],[r[3] for r in sub]);
  if x is not None and all(sum(q*v for q,v in zip(r[:3],x))<=r[3] for r in cs):feas.append(x)
 return max(feas,key=lambda x:x[2]) if feas else None
rows=[];counts=Counter()
for r in load('A1-refine.json')['rows']:
 v=margin(r);assert (v is not None)==r['joint'];counts['old_feasibility_concordance']+=1
 grids={}
 for n in (1,2,3,4,6,8,12,16,24):
  # Integer arithmetic using same exact scaled band; not ignoring zero-width regions.
  grids[n]=sum(all((c-r['tol'])*n<=4*(a*x+b*y)<=(c+r['tol'])*n for a,b,c in r['ts']) for x in range(r['L']*n+1) for y in range(r['L']*n+1))
  if v is not None and v[2]>=F(1,2*n):assert grids[n]>0;counts['nearest_grid_guarantees']+=1
 assert [grids[n] for n in (1,2,4,8)]==r['refs'];counts['old_grid_counts_concordance']+=4
 if v is not None:
  counts['feasible']+=1;counts['positive_margin' if v[2]>0 else 'zero_margin']+=1
  if grids[8]==0 and grids[12]>0:counts['non_dyadic_rescue_at_12']+=1
  for d in (F(1,100),F(1,1000),F(1,16)):
   if v[2]>=d:counts['robust_at_'+str(d)]+=1
 rows.append({'split':r['split'],'j':r['j'],'L':r['L'],'ts':r['ts'],'tol':r['tol'],'max_box_radius':str(v[2]) if v is not None else None,'center':[str(z) for z in v[:2]] if v is not None else None,'grid_counts':grids})
dump('A1-robustesse.json',{'counts':dict(counts),'rows':rows})
# A2: augment horizon/budget states by peak deviation; compute exact required conservation band,
# including terminal constraint at original tolerance. Two independent algorithms on same edges.
def a2(row,coupled=False):
 start=tuple(row['start']);a=tuple(row['coef']);z=row['z'];tol=row['tol'];goal=row['target'];cost=tuple(row['cost']);H=row['horizon'];E=row['resource'];pol=row['policy']
 def dev(q):return abs(a[0]*q[0]+a[1]*q[1]-z)
 def target(q):return sum(q)==goal and dev(q)<=tol
 def nxt(q,r,l):
  for ds in product((-1,0,1),repeat=2):
   if not any(ds) or (not coupled and sum(bool(d) for d in ds)!=1):continue
   if ds[1]<0 and pol=='up' or ds[1] and l:continue
   qq=tuple(q[i]+ds[i] for i in range(2));rr=tuple(r[i]-abs(ds[i]) for i in range(2))
   if any(x<0 or x>3 for x in qq) or min(rr)<0:continue
   yield qq,rr,l or (bool(ds[1]) and pol=='latch'),sum(cost[i]*abs(ds[i]) for i in range(2))
 layers={(start,(2,2),False,0):0};goals=[]
 for h in range(H+1):
  goals.extend((h,spent,peak) for (q,r,l,spent),peak in layers.items() if target(q)); nxtlayer={}
  for (q,r,l,spent),peak in layers.items():
   for qq,rr,ll,c in nxt(q,r,l):
    if spent+c>E:continue
    k=(qq,rr,ll,spent+c);p=max(peak,dev(qq));nxtlayer[k]=min(nxtlayer.get(k,p),p)
  layers=nxtlayer
 return sorted({g for g in goals if not any(all(y<=x for x,y in zip(g,h)) and g!=h for h in goals)})
raws=load('A2.json');counts2=Counter();rows2=[]
for r in raws:
 p=a2(r);q=a2(r,True);t=bool(p);c=any(x[2]<=r['tol'] for x in p)
 assert t==r['terminal'] and c==r['continuous'];counts2['old_terminal_continuous_checks']+=2
 assert not t or q;assert not c or any(x[2]<=r['tol'] for x in q)
 if t and not c:counts2['temporary_loss_required']+=1
 if q and not t:counts2['coupled_terminal_rescue']+=1
 if any(x[2]<=r['tol'] for x in q) and not c:counts2['coupled_continuous_rescue']+=1
 if p and q and min(x[2] for x in q)<min(x[2] for x in p):counts2['coupled_peak_reduction']+=1
 if len(p)>1:counts2['serial_pareto_multiple']+=1
 rows2.append({**{k:r[k] for k in ('split','j','start','coef','z','target','policy','cost','tol','horizon','resource')},'serial':p,'coupled':q})
dump('A2-frontieres.json',{'counts':dict(counts2),'rows':rows2})
print(json.dumps({'A1':dict(counts),'A2':dict(counts2)},indent=2))
