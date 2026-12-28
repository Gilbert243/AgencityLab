"""Post-analysis: structural sharing of identical subtrees.
This is a constructive comparator, not the globally minimum DAG controller.
"""
from collections import Counter,defaultdict
from pathlib import Path
import json
from solve import Q,make,solve,replay
CS={c['id']:c for c in Q['contexts']};RS={r['id']:r for r in Q['resources']};OS={o['id']:o for o in Q['orgs']};SS={s['id']:s for s in Q['sensors']}
def compact(t):
 registry={};nodes=[]
 def visit(x):
  links=tuple((k,visit(v)) for k,v in sorted(x['children'].items()))
  key=(x['a'],links)
  if key not in registry:
   registry[key]=len(nodes);nodes.append(key)
  return registry[key]
 root=visit(t)
 return root,nodes
def replay_compact(model,r,o,root,nodes):
 for begin in model['start']:
  w=begin;k=root;use=[o['setup_time'],o['setup_cost'],0,0,0]
  depth=0
  while nodes[k][0]!='STOP':
   depth+=1;assert depth<=r['H']
   a=model['byname'][nodes[k][0]];use=[u+v for u,v in zip(use,a[2:7])]
   assert all(v<=r[z] for v,z in zip(use,('H','C','W','R','I')))
   nxt=model['move'](w,a);assert nxt
   w,ob=nxt;k=dict(nodes[k][1])[ob]
  assert model['goal'][w]
stats=defaultdict(Counter);details=[];examples=[]
for line in open('raw.jsonl'):
 row=json.loads(line);a=row['answer'];c=CS[row['ctx']];r=RS[row['resource']];o=OS[row['org']];s=SS[row['sensor']]
 if a['status']=='YES':policy=a['policy'];original='YES'
 elif a['reason']=='controller_records':
  # Reconstruct the exact minimum tree from the same contract: L does not enter
  # search itself; only the record feasibility check at the end. No extra operational budget.
  model=make(c,o,s);new=solve(model,{**r,'L':1000},o);assert new['status']=='YES' and new['min_tree']==a['min_tree'];policy=new['policy'];original='NO'
 else:continue
 root,nodes=compact(policy);total=len(nodes);m=stats[c['cohort']];m['checked']+=1
 model=make(c,o,s);replay_compact(model,r,o,root,nodes)
 m['replayed_worlds']+=len(model['start']);m['tree_records']+=a['min_tree'];m['compact_records']+=total
 if total<a['min_tree']:m['strict_compaction']+=1
 if original=='NO':
  m['tree_memory_failures']+=1
  if total<=r['L']:
   m['constructively_recovered_by_dag']+=1;examples.append(row['id'])
 details.append(dict(id=row['id'],original=original,tree=a['min_tree'],dag=total,L=r['L'],recovered=original=='NO' and total<=r['L'],root=root,nodes=nodes if original=='NO' and total<=r['L'] else None))
Path('controller-comparator-results.json').write_text(json.dumps(dict(stats=stats,examples=examples,details=details),separators=(',',':'))+'\n')
print(json.dumps(dict(stats=stats,examples=examples)))
