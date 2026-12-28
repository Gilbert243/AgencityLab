"""Historical B4 semantics used as contract, not imported from source implementation."""
from collections import defaultdict
import math
D=(1,2,3)
MEASURE={'none':(0,0,0),'perm':(1,1,1),'health':(2,1,2),'global':(3,1,3)}
def pop(a): return a.bit_count()
def output(mask,w):
 p,h=w
 return (((mask&1)<<1)|((mask&2)>>1) if p else mask)&h
def observe(w,kind,width):
 p,h=w
 if kind=='none':return 'base'
 if kind=='continuity':return f'q{(3 if p else 1)//width}'
 if kind=='health':return f'health{h}'
 if kind=='global':return f'{p}/{h}'
 raise ValueError(kind)
def old_cost(kind,width):return {'none':0,'continuity':1 if width>2 else 2,'health':2,'global':3}[kind]
def old_bits(kind):return {'none':0,'continuity':1,'health':2,'global':3}[kind]
def worldcases(c):return [((w['perm'],w['health']),d) for w in c['worlds'] for d in c['demands']]
def group(sc,key):
 result=defaultdict(list)
 for w,d in sc:result[key(w,d)].append((w,d))
 return sorted(result.items())
def pre_cells(c):return group(worldcases(c),lambda w,d:observe(w,c['kind'],c['width'])+(f' demand={d}' if c['known'] else ''))
def extra_obs(w,s):
 p,h=w
 return {'none':'-','perm':str(p),'health':str(h),'global':f'{p}/{h}'}[s]
def initials(c,H=None,C=None):
 H=c['H'] if H is None else H;C=c['C'] if C is None else C
 return [a for a in range(4) if (a or c['wait']) and pop(a)<=min(c['keys'],H,C)]
def transitions(a,c):
 # (action, next mask, additional native keys, effort, steps)
 r=[('stop',a,0,0,0)]
 if c['reversible'] and pop(a)==1:r.append(('switch',a^3,0,1,1))
 for i in (0,1):
  if not a&(1<<i):r.append(('add'+str(i),a|(1<<i),1,1,1))
 return r
def valid_old(a,r,c):return pop(a)+r[2]<=c['keys'] and pop(a)+r[3]<=c['C'] and pop(a)+r[4]<=c['H']
def old_recourse(w,d,a,c):
 return {r[0] for r in transitions(a,c) if valid_old(a,r,c) and output(r[1],w)&d==d}
def historical(c):
 offline=all(any(old_recourse(w,d,a,c) for a in initials(c)) for w,d in worldcases(c))
 weak=True;strong=True;low=1;details=[]
 for label,sc in pre_cells(c):
  v=[];vstrong=[]
  for a in initials(c):
   if not all(old_recourse(w,d,a,c) for w,d in sc):continue
   # Post labels include exact output of committed mask and actual demand.
   cells=group(sc,lambda w,d:f'{output(a,w)} demand={d}')
   qs=[];ok=True
   for ob,grouped in cells:
    avail=[old_recourse(w,d,a,c) for w,d in grouped]
    if set.intersection(*avail):k=1
    else:
     # Exact minimum choice cover: choose a subset of available recourses
     # whose union covers every possible world. It is an ideal decision-relevant
     # measurement with k labels, not a physically available sensor.
     acts=sorted(set.union(*avail));k=None
     for mask in range(1,1<<len(acts)):
      subset={acts[i] for i in range(len(acts)) if mask&(1<<i)}
      if all(x&subset for x in avail):k=len(subset) if k is None else min(k,len(subset))
     assert k is not None
    qs.append(k);ok &= k==1
   v.append((max(qs),a));vstrong.append(ok)
  weak &= bool(v);strong &= any(vstrong)
  if v:
   best=min(v)
   low=max(low,best[0]);details.append((label,best[0],best[1]))
 return {'offline':offline,'pointwise':weak,'causal':strong,'ideal_post_labels':low if weak else None,'ideal_post_bits':(low-1).bit_length() if weak else None,'choices':details}
