"""Reexamine archived B4 gap, preserve all row provenance and exact lower bound."""
import gzip,json,sys
from pathlib import Path
from collections import Counter
from common import historical
parent=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/workspace/shared/recherche-B-campagne/B4')
P=json.load(open(parent/'PROTOCOLE.json'))
cx={c['id']:c for c in P['contexts']}
cases={};counts=Counter()
for line in gzip.open(parent/'raw.jsonl.gz','rt'):
 r=json.loads(line)
 if r['status']!='NO_GUARANTEE' or not r['off']: continue
 c={**cx[r['ctx']],**r['resource'],**{k:r[k] for k in ('known','reversible','wait','kind','width')}}
 h=historical(c)
 assert h['offline'] and not h['causal']
 counts['offline_only']+=1
 if not h['pointwise']:continue
 counts['pointwise_only']+=1
 k=json.dumps({x:c[x] for x in ('worlds','demands','known','keys','H','C','reversible','wait','kind','width')},sort_keys=True)
 if k not in cases:
  cases[k]={**c,'id':'r'+str(len(cases)),'cohort':'retrospective_gap','archived_rows':[],'historical':h}
 cases[k]['archived_rows'].append(r['id'])
counts['unique_gaps']=len(cases)
counts['max_ideal_post_bits']=max(c['historical']['ideal_post_bits'] for c in cases.values())
Path('retrospective.json').write_text(json.dumps(dict(counts=counts,cases=list(cases.values())),indent=2)+'\n')
print(json.dumps(counts))
assert counts['pointwise_only']==590
