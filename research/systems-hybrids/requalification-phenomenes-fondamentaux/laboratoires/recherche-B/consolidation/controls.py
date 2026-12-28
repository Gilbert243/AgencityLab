"""Independent finite controls for B1–B4, fixed population; no physical claims."""
from itertools import product
import json
from collections import deque
N=4; F=(0,0,1,1); E=tuple((i,j) for i in range(N) for j in range(N) if i!=j)
def edges(mask):
 return tuple(tuple(v for k,(u,v) in enumerate(E) if u==s and mask>>k&1) for s in range(N))
def reach(g,x,h):
 current={x}; result={x}
 for _ in range(h):
  current={v for u in current for v in g[u]}; result|=current
 return result
def walks(g,x,h):
 out=[(x,)]
 for _ in range(h):
  out += [p+(v,) for p in tuple(out) if len(p)==_+1 for v in g[p[-1]]]
 return out
def restoration(g,x,h,exact=False):
 q=deque([(x,False,0)]); seen={(x,False,0)}
 while q:
  u,other,r=q.popleft()
  if other and (u==x if exact else F[u]==F[x]): return r
  if r<h:
   for v in g[u]:
    t=(v,other or F[v]!=F[x],r+1)
    if t not in seen: seen.add(t);q.append(t)
 return None
def restoration_oracle(g,x,h,exact=False):
 return min((len(p)-1 for p in walks(g,x,h) if any(F[v]!=F[x] for v in p) and (p[-1]==x if exact else F[p[-1]]==F[x])),default=None)
def fun(g,x,h): return {F[v] for v in reach(g,x,h)}
def check(pop=range(4096)):
 c={k:0 for k in ['graphs','reach_oracle','all_edge_removal','global_budget','fresh_horizon_opens','restoration_exact_oracle','restoration_function_oracle','function_not_exact','same_function_fewer_states','same_function_more_states']}
 for m in pop:
  g=edges(m);c['graphs']+=1
  for x in range(N):
   for h in range(4):
    xs=reach(g,x,h); assert xs=={p[-1] for p in walks(g,x,h)};c['reach_oracle']+=1
    for exact in [False,True]:
     r=restoration(g,x,h,exact);o=restoration_oracle(g,x,h,exact);assert r==o
     c['restoration_exact_oracle' if exact else 'restoration_function_oracle']+=1
    if restoration(g,x,h)!=None and restoration(g,x,h,True)==None: c['function_not_exact']+=1
    if h:
     for v in g[x]:
      assert fun(g,v,h-1)<=fun(g,x,h);c['global_budget']+=1
      if fun(g,v,h)-fun(g,x,h):c['fresh_horizon_opens']+=1
      if fun(g,v,h)==fun(g,x,h):
       c['same_function_fewer_states']+=len(reach(g,v,h))<len(xs)
       c['same_function_more_states']+=len(reach(g,v,h))>len(xs)
   for k in range(len(E)):
    if m>>k&1:
     smaller=edges(m & ~(1<<k))
     for h in range(4):
      assert reach(smaller,x,h)<=reach(g,x,h);c['all_edge_removal']+=1
 return c
def blind_worlds():
 # All 16 payoff matrices (binary success for 2 worlds x 2 actions).
 c={'matrices':0,'offline_yes_blind_no':0,'offline_yes_blind_yes':0,'offline_no':0,'observation_not_useful':0,'naive_false_certificates':0}
 for a,b,d,e in product((False,True),repeat=4):
  M=((a,b),(d,e));c['matrices']+=1
  offline=all(any(row) for row in M); common=any(all(row[j] for row in M) for j in range(2))
  # Independently enumerate the two constant policies and four complete-map policies.
  assert common==any(all(M[i][j] for i in range(2)) for j in range(2))
  assert offline==any(all(M[i][p[i]] for i in range(2)) for p in product(range(2),repeat=2))
  if offline: c['offline_yes_blind_yes' if common else 'offline_yes_blind_no']+=1
  else: c['offline_no']+=1
  if offline==common:c['observation_not_useful']+=1
  if any(M[0]) and not common:c['naive_false_certificates']+=1
 return c
def mutants():
 g=edges((1<<0)|(1<<6)) # positive checks separately below
 # Fixed witnesses showing that incorrect policies are rejected.
 line=((1,),(0,2),(1,3),(2,));replacement=((2,),(),(1,),())
 tests={
 'fresh_equals_global': any(fun(line,v,h)-fun(line,x,h) for x in range(4) for v in line[x] for h in range(1,4)),
 'function_equals_exact': restoration(replacement,0,2)==2 and restoration(replacement,0,2,True) is None,
 'offline_implies_causal': blind_worlds()['offline_yes_blind_no']>0,
 'partial_information_always_harms': blind_worlds()['offline_yes_blind_yes']>0,
 'state_count_equals_function_count': len(reach(line,1,1))!=len(fun(line,1,1)),
 'all_edges_removal_allows_gains': reach(((1,),(),(),()),0,1) != reach(((),(),(),()),0,1),
 }
 assert all(tests.values()); return tests
if __name__=='__main__':
 print(json.dumps({'population':'all directed 4-state graphs, horizons 0–3; all 16 binary two-world payoff matrices','graph':check(),'decision':blind_worlds(),'negative_controls':mutants(),'scope':'exact finite model; no physical measurements or new scientific claims'},indent=2,sort_keys=True))
