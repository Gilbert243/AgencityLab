"""Separate deterministic seeded confirmation of A3 cheap nonmonotone beam rule. Not a physical test."""
from fractions import Fraction as F
from itertools import product
from collections import deque,Counter
from random import Random
from pathlib import Path
import json,sys
out=Path(sys.argv[1]);rng=Random(2026122903);rows=[];cnt=Counter()
for j in range(2500):
 K=rng.randrange(8,17);f=rng.randrange(1,10);start=(rng.randrange(1,K+1),rng.randrange(1,K+1));A=F(start[0],sum(start)+f);B=F(rng.randrange(1,40),40);at=F(rng.randrange(1,11),100);bt=F(rng.randrange(1,6),100);down=bool(j%2)
 if abs(F(start[1],sum(start)+f)-B)<=bt:cnt['already_acquired']+=1;continue
 def ea(q):return abs(F(q[0],sum(q)+f)-A)
 def eb(q):return abs(F(q[1],sum(q)+f)-B)
 def goal(q):return ea(q)<=at and eb(q)<=bt
 def adj(q):
  ds=((1,0),(0,1),(-1,0),(0,-1)) if down else ((1,0),(0,1));vs=[(q[0]+dx,q[1]+dy) for dx,dy in ds];return [v for v in vs if all(1<=x<=K for x in v) and ea(v)<=at]
 def bfs():
  vis={start:None};q=deque([start]);expanded=0
  while q:
   u=q.popleft();expanded+=1
   if goal(u):
    path=[]
    while u is not None:path.append(u);u=vis[u]
    return path[::-1],expanded
   for v in adj(u):
    if v not in vis:vis[v]=u;q.append(v)
  return None,expanded
 def beam(width):
  layer={start};seen={start};parents={start:None};expanded=0
  while layer:
   hits=sorted(v for v in layer if goal(v))
   if hits:
    u=hits[0];path=[]
    while u is not None:path.append(u);u=parents[u]
    return path[::-1],expanded
   expanded+=len(layer);cand={}
   for u in sorted(layer):
    for v in adj(u):
     if v not in seen:cand[v]=u
   layer=set(sorted(cand,key=lambda p:(eb(p),ea(p),p))[:width]);seen|=layer
   parents.update({v:cand[v] for v in layer})
  return None,expanded
 path,ex=bfs();key='reversible' if down else 'up_only';cnt[key+'_need']+=1;cnt[key+'_bfs']+=bool(path)
 methods={str(w):beam(w) for w in (1,2,4)}
 for w,(p,e) in methods.items():
  if p: assert path and len(p)>=len(path);cnt[key+'_beam'+w]+=bool(p)
  if path and not p:cnt[key+'_beam'+w+'_false_negative']+=1
  if path and p and len(p)>len(path):cnt[key+'_beam'+w+'_extra_writes']+=1
 rows.append({'j':j,'K':K,'f':f,'start':start,'B':str(B),'tolA':str(at),'tolB':str(bt),'contract':key,'optimal':path,'bfs_expanded':ex,'beam':{w:{'path':v[0],'expanded':v[1]} for w,v in methods.items()}})
(out/'A3-stress.json').write_text(json.dumps({'seed':2026122903,'counts':dict(cnt),'rows':rows},separators=(',',':'))+'\n');print(json.dumps(dict(cnt),indent=2))
