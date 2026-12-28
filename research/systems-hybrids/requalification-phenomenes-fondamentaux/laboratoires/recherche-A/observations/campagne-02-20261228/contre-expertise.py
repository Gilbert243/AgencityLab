"""Independent explicit path enumeration on A2, independent rational checks on A3 witnesses.
Uses output of second and immutable first campaigns. No reuse of dynamic-programming functions."""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
import json,sys
D=Path(sys.argv[1]);A=Path(sys.argv[2]);rows=json.loads((D/'A2-frontieres.json').read_text())['rows'];counts={'A2_contracts':0,'A2_path_prefixes':0,'A3_paths':0,'A3_edges':0,'A3_stress_paths':0}
for j,r in enumerate(rows):
 # All 1134, at most four writes per starting inventory, small enough exhaustive.
 for coupled in (False,True):
  acc=set();Q=tuple(r['start']);cost=tuple(r['cost']);a=r['coef'];z=r['z'];limit=r['tol'];goal=r['target']
  def walk(path,nwrites,spent,locked,peak):
   counts['A2_path_prefixes']+=1;q=path[-1];depth=len(path)-1
   if sum(q)==goal and abs(sum(i*k for i,k in zip(a,q))-z)<=limit:acc.add((depth,spent,peak))
   if depth==r['horizon']:return
   # Enumerate all destination coordinates directly, then compare their coordinate differences.
   for v in product(range(4),repeat=2):
    ds=tuple(v[i]-q[i] for i in range(2));ws=tuple(abs(i) for i in ds)
    if max(ws)!=1 or not coupled and sum(ws)!=1:continue
    if ws[1] and (locked or r['policy']=='up' and ds[1]<0):continue
    neww=tuple(nwrites[i]+ws[i] for i in range(2));e=spent+sum(cost[i]*ws[i] for i in range(2))
    if max(neww)>2 or e>r['resource']:continue
    walk(path+[v],neww,e,locked or bool(ws[1] and r['policy']=='latch'),max(peak,abs(sum(i*k for i,k in zip(a,v))-z)))
  walk([Q],(0,0),0,False,0)
  exact=sorted(g for g in acc if not any(all(i<=k for i,k in zip(h,g)) and h!=g for h in acc));assert [list(x) for x in exact]==r['coupled' if coupled else 'serial'];counts['A2_contracts']+=1
for r in json.loads((D/'A3-barrieres.json').read_text())['rows']:
 path=r['B_minimax_path'];f=r['f'];start=r['start'];A0=F(start[0],sum(start)+f);B=F(r['B_num'],10)
 if not path:continue
 counts['A3_paths']+=1;assert path[0]==start and abs(F(path[-1][1],sum(path[-1])+f)-B)<=F(1,30)
 peak=max(abs(F(x[1],sum(x)+f)-B) for x in path);assert peak==F(r['min_peak_B']);assert all(abs(F(x[0],sum(x)+f)-A0)<=F(1,10) for x in path)
 for q,v in zip(path,path[1:]):assert sorted(v[i]-q[i] for i in range(2))==[0,1];counts['A3_edges']+=1
for r in json.loads((D/'A3-stress.json').read_text())['rows']:
 for path in [r['optimal'],*(x['path'] for x in r['beam'].values())]:
  if not path:continue
  counts['A3_stress_paths']+=1;f=r['f'];a=F(r['start'][0],sum(r['start'])+f)
  assert path[0]==r['start'] and abs(F(path[-1][1],sum(path[-1])+f)-F(r['B']))<=F(r['tolB'])
  assert all(1<=min(q)<=max(q)<=r['K'] and abs(F(q[0],sum(q)+f)-a)<=F(r['tolA']) for q in path)
  assert all(sum(abs(q[i]-v[i]) for i in range(2))==1 and (r['contract']=='reversible' or all(v[i]>=q[i] for i in range(2))) for q,v in zip(path,path[1:]))
print(json.dumps(counts,indent=2))
