"""A3 continuation: exact monotonic reachability, minimax detour, BFS/A* and beam comparators.
All conductances, resources, costs are synthetic. No physical energy measures.
Usage: python a3.py FIRST_CAMPAIGN_DIRECTORY OUTPUT_DIRECTORY
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter,deque
from heapq import heappush,heappop
from pathlib import Path
import json,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);data=json.loads((src/'resultats/A3-diagnose.json').read_text())
rows=[];agg={s:Counter() for s in ('exploration','confirmation')}
for r in data:
 K,f,x,y,n=(r[k] for k in ('K','f','x','y','numerator'));start=(x,y);A=F(x,x+y+f);B=F(n,10)
 vs=list(product(range(x,K+1),range(y,K+1)));eA={q:abs(F(q[0],sum(q)+f)-A) for q in vs};eB={q:abs(F(q[1],sum(q)+f)-B) for q in vs};goal={q for q in vs if eA[q]<=F(1,10) and eB[q]<=F(1,30)}
 def nxt(q):return (v for v in ((q[0]+1,q[1]),(q[0],q[1]+1)) if v in eA)
 # Exact lexicographic resource frontier: for each DAG vertex derive best old-task peak, and (within old tolerance) minimal B-error peak.
 old={start:F(0)};peak={start:eB[start]};mono={start};strict={start};parents={};ppeak={}
 for u in sorted(vs,key=lambda q:(sum(q),q)):
  for v in nxt(u):
   if u in old:
    val=max(old[u],eA[v]);old[v]=min(old.get(v,val),val)
   if eA[v]>F(1,10):continue
   if u in mono and eB[v]<=eB[u]:mono.add(v)
   if u in strict and eB[v]<eB[u]:strict.add(v)
   if u in peak:
    val=max(peak[u],eB[v]);
    if v not in peak or val<peak[v]:peak[v]=val;ppeak[v]=u
 # exact BFS/A* (same feasible writes; heuristic is distance to tolerance-valid goal, precomputation counted).
 def search(astar):
  if not goal:return None,0,0
  def h(u):return min(abs(v[0]-u[0])+abs(v[1]-u[1]) for v in goal) if astar else 0
  heap=[(h(start),0,start)];seen={start:0};expanded=edges=0
  while heap:
   _,g,u=heappop(heap)
   if g!=seen[u]:continue
   expanded+=1
   if u in goal:return g,expanded,edges
   for v in nxt(u):
    edges+=1
    if eA[v]>F(1,10):continue
    if v not in seen or g+1<seen[v]:seen[v]=g+1;heappush(heap,(g+1+h(v),g+1,v))
  return None,expanded,edges
 def beam(w):
  layer={start};expanded=0
  for depth in range(2*K):
   if layer&goal:return depth,expanded
   expanded+=len(layer);cands={v for u in layer for v in nxt(u) if eA[v]<=F(1,10)}
   layer=set(sorted(cands,key=lambda q:(eB[q],eA[q],q))[:w])
   if not layer:break
  return None,expanded
 bs,be,bed=search(False);ast,ae,aed=search(True);assert bs==ast==r['reachable']
 feasible=bs is not None;assert feasible==bool(goal&peak.keys())
 ss=agg[r['split']];ss['cases']+=1;ss['bfs_expanded']+=be;ss['astar_expanded']+=ae;ss['bfs_edges']+=bed;ss['astar_edges']+=aed;ss['astar_goal_enumeration_states']+=len(vs);ss['reachable']+=feasible
 beams={str(w):beam(w) for w in (1,2,4,8)}
 for w,(v,e) in beams.items():ss['beam_'+w+'_success']+=v is not None;ss['beam_'+w+'_expanded']+=e
 if r['gap']:ss['old_greedy_gap']+=1
 # Finite state graph obstruction to any B-error-monotone path is distinct from positive initial barrier.
 mv=bool(goal&mono);st=bool(goal&strict);bpeak=min((peak[v] for v in goal&peak.keys()),default=None)
 if feasible:
  ss['nonincreasing_path']+=mv;ss['strict_descent_path']+=st;ss['requires_some_B_uphill_step']+=not mv;ss['positive_peak_above_initial']+=bpeak>eB[start];ss['old_gap_but_monotone_path']+=bool(r['gap'] and mv)
  if r['gap'] and bpeak>eB[start]:ss['old_gap_positive_initial_barrier']+=1
 min_old=min((old[v] for v in goal&old.keys()),default=None)
 path=[]
 if feasible:
  v=min(goal&peak.keys(),key=lambda v:(peak[v],sum(v),v));path=[v]
  while v!=start:v=ppeak[v];path.append(v)
  path.reverse();assert max(eB[v] for v in path)==bpeak and all(eA[v]<=F(1,10) for v in path)
 rows.append({'split':r['split'],'K':K,'f':f,'start':start,'B_num':n,'old_gap':r['gap'],'native_optimum':bs,'monotone_B':mv,'strict_B':st,'min_peak_B':str(bpeak) if bpeak is not None else None,'initial_error_B':str(eB[start]),'minimum_old_peak_to_terminal':str(min_old) if min_old is not None else None,'B_minimax_path':path,'BFS':[bs,be,bed],'Astar':[ast,ae,aed],'beam':beams,'precomp_states':len(vs)})
res={'summary':{k:dict(v) for k,v in agg.items()},'rows':rows};(out/'A3-barrieres.json').write_text(json.dumps(res,separators=(',',':'))+'\n');print(json.dumps(res['summary'],indent=2))
