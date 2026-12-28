"""Qualify which fixed holdout contracts are genuinely distinct historically."""
import json,gzip,collections,sys
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/workspace/shared/recherche-B-campagne/B4')
P=json.load(open(p/'PROTOCOLE.json'));cx={c['id']:c for c in P['contexts']}
def K(c):return (tuple(sorted((w['perm'],w['health']) for w in c['worlds'])),tuple(sorted(c['demands'])),c['known'],c['keys'],c['H'],c['C'],c['reversible'],c['wait'],c['kind'],c['width'])
old=set()
for l in gzip.open(p/'raw.jsonl.gz','rt'):
 r=json.loads(l); old.add(K({**cx[r['ctx']],**r['resource'],**{k:r[k] for k in ['known','reversible','wait','kind','width']}}))
s=json.load(open('summary.json'));rows={r['case']:r for r in s['frontiers']}
seen=set();out=[];counts=collections.defaultdict(collections.Counter)
for c in json.load(open('PROTOCOLE.json'))['holdout']:
 k=K(c);status='previous_contract' if k in old else 'new_contract'
 duplicate=k in seen;seen.add(k)
 r=rows[c['id']];co=c['cohort'];m=counts[co];m[status]+=1;m['duplicate_within_holdout']+=duplicate
 if r['history']['offline']:m[status+'_offline']+=1
 if r['history']['causal']:m[status+'_baseline_causal']+=1
 if r['minimum_extra_cost']['adaptive|price1|dt1'] is not None:m[status+'_repaired']+=1
 out.append(dict(case=c['id'],status=status,duplicate_within_holdout=duplicate,baseline=r['history'],paid_repair=r['minimum_extra_cost']['adaptive|price1|dt1']))
Path('holdout-overlap.json').write_text(json.dumps(dict(counts=counts,rows=out),indent=2)+'\n')
print(json.dumps(counts))
