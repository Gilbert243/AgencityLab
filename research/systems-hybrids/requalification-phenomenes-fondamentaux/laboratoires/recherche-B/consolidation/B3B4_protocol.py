"""Small independent controls: component/edge vs allocation, observation costs.
No network, no physical measurements. Exhaustive tiny fixed contract.
"""
from itertools import combinations,product
import json
# Three nodes s=0, t=2, two unit lanes: direct 0-2 and series 0-1-2.
E=((0,2),(0,1),(1,2))
def paths(nodes,edges):
 out=[]
 for p in [(0,2),(0,1,2)]:
  if all(x in nodes for x in p) and all(tuple(sorted((a,c))) in edges for a,c in zip(p,p[1:])):out.append(p)
 return out
def maxflow_cut(nodes,edges):
 if 0 not in nodes or 2 not in nodes:return 0
 return min(sum((a in S)!=(c in S) for a,c in edges if a in nodes and c in nodes)
            for S in ({0},{0,1}) if 0 in S and 2 not in S)
def flow_paths(nodes,edges):return len(paths(nodes,edges))
def graph():
 c={'configs':0,'flow_agreement':0,'at_least_two_edges_but_no_function':0,'component_preserved_function_lost':0}
 for n in product([False,True],repeat=3):
  nodes={i for i,x in enumerate(n) if x}
  for em in product([False,True],repeat=3):
   links={e for e,x in zip(E,em) if x}
   x=flow_paths(nodes,links);y=maxflow_cut(nodes,links)
   assert x==y;c['flow_agreement']+=1;c['configs']+=1
   if len(links)>=2 and not x:c['at_least_two_edges_but_no_function']+=1
   if len(nodes)==3 and x==0:c['component_preserved_function_lost']+=1
 # Replacement witness: lost direct lane, spare two links, minimum restoration 2 cable additions.
 healthy={0,1,2};broken=set()
 assert flow_paths(healthy,broken)==0
 available={(0,1),(1,2)}; feasible=[]
 for k in range(3):
  feasible.append(any(flow_paths(healthy,set(ss))>=1 for ss in combinations(available,k)))
 assert feasible==[False,False,True]
 return c|{'replacement_cost_min':2,'budget_feasible_0_1_2':feasible}
def decisions():
 c={'contracts':0,'oracle_agreement':0,'info_helpful':0,'info_not_needed':0,'unaffordable':0,'observation_too_late':0,'unknown_budget':0}
 # payoff matrices, costs 0/1/2, budget 0..2, before/after. No selection.
 for a,d,e,f in product((0,1),repeat=4):
  M=((a,d),(e,f))
  for cost,h,timing in product(range(3),range(3),('before','after')):
   offline=all(any(row) for row in M)
   constant=any(M[0][j] and M[1][j] for j in range(2))
   guarantee=constant or (timing=='before' and cost<=h and offline)
   # Explicit enumeration: zero-cost no observation, reveal and one action per world.
   policies=[(j,j) for j in range(2)]
   if timing=='before' and cost<=h:policies+=list(product(range(2),repeat=2))
   oracle=any(all(M[i][p[i]] for i in range(2)) for p in policies)
   assert guarantee==oracle
   c['contracts']+=1;c['oracle_agreement']+=1
   c['info_helpful']+=guarantee and not constant
   c['info_not_needed']+=constant
   c['unaffordable']+=offline and not constant and cost>h
   c['observation_too_late']+=offline and not constant and timing=='after'
   # Budget of solver (not physical): if zero policy evaluated, UNKNOWN not false.
   def certify(cap):
    if cap==0:return 'UNKNOWN'
    for p in policies[:cap]:
     if all(M[i][p[i]] for i in range(2)):return 'YES'
    return 'NO' if cap>=len(policies) else 'UNKNOWN'
   assert certify(0)=='UNKNOWN';c['unknown_budget']+=1
   assert certify(len(policies))==('YES' if guarantee else 'NO')
 return c
if __name__=='__main__':print(json.dumps({'graph':graph(),'causal':decisions(),'scope':'toy unit lanes and one irreversible choice, no physical extrapolation'},sort_keys=True,indent=2))
