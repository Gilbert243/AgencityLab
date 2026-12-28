"""Comparison on genuinely equal starts, policies consuming the same predeclared resource contract."""
import json,collections
from pathlib import Path
P=Path(__file__).resolve().parent.parent
tr=collections.defaultdict(dict)
for line in (P/'L2-traces.jsonl').open():
 z=json.loads(line)
 if z['policy'] in ('approx','full','region','adaptive'):
  tr[z['scenario'],z['continuousContract'],z['budget'],z['round']][z['policy']]=z
tot=collections.defaultdict(collections.Counter)
for (s,c,b,j),d in tr.items():
 for x,y in [('approx','full'),('region','full'),('adaptive','full'),('approx','region')]:
  a,brow=d[x],d[y];v=tot[(x,y,c,str(b))]
  v['pairs']+=1
  if not(a['eligible'] and brow['eligible']):
   v['only_first_eligible']+=a['eligible'] and not brow['eligible'];v['only_second_eligible']+=brow['eligible'] and not a['eligible'];continue
  v['both_eligible']+=1
  if a['qBefore']!=brow['qBefore']:
   v['different_start']+=1;continue
  v['same_start']+=1
  v['same_path']+=a['path']==brow['path']
  aj=a['joint'] and (not c or a['continuous']);bj=brow['joint'] and (not c or brow['continuous'])
  v['first_contract_joint']+=aj;v['second_contract_joint']+=bj
  v['first_valid_win']+=aj and not bj;v['second_valid_win']+=bj and not aj
  for label,z in [('first',a),('second',brow)]:
   mb=z['memory'];cost=z['cost']
   v[label+'_local_bits_sum']+=mb['localAfter'];v[label+'_local_peak']=max(v[label+'_local_peak'],mb['localAfter'])
   v[label+'_workspace_peak']=max(v[label+'_workspace_peak'],mb['workspaceLogicalEstimate'])
   v[label+'_external_peak']=max(v[label+'_external_peak'],mb['externalAfter'])
   v[label+'_predicates_sum']+=cost['predicates']+cost['prepPredicates']
   v[label+'_mask_ops_sum']+=cost['maskOps']+cost['prepMaskOps']
   v[label+'_writes_sum']+=z['writes']
   v[label+'_edges_sum']+=cost['edges']
   v[label+'_material_checks_sum']+=cost['materialChecks']
   v[label+'_policy_mask_reads_sum']+=cost['policyMaskReads']
   v[label+'_sort_comparisons_sum']+=cost['sortComparisons']+cost['prepSortComparisons']
  # no exact strategy should beat another exact strategy on equal starting state and history
  if {x,y}<={'region','full','adaptive'}:assert aj==bj
s={'|'.join(map(str,k)):dict(v) for k,v in tot.items()}
(P/'audit'/'L2-matched-costs.json').write_text(json.dumps(s,indent=2)+'\n')
for k,z in s.items():
 if k.endswith('|True|None') or (k.startswith('approx|region') and k.endswith('|True|64')):
  print(k,z)
