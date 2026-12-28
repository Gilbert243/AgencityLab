"""Post-observation targeted trace rechecks, distinct from preregistered 243."""
import independent as ind
import json
from pathlib import Path
ids={2400,2401,2406,2407,2412,2413,1610,1622,1623,1624,2617,2629,4536,4542,4548,145,156}
rows=[]
for line in open('raw.jsonl'):
 q=json.loads(line)
 if q['id'] not in ids:continue
 a,b,off,n=ind.oracle(ind.CS[q['ctx']],ind.RS[q['resource']],ind.OS[q['org']],ind.SS[q['sensor']])
 assert a!='UNKNOWN' and a==q['answer']['status'] and off==q['offline']
 if q['answer']['reason'] in ('success','controller_records'):assert b==q['answer']['min_tree']
 rows.append(dict(id=q['id'],status=a,min_tree=b,offline=off,choices=n))
assert len(rows)==len(ids)
Path('independent-witnesses-results.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps(dict(contracts=len(rows),choices=sum(x['choices'] for x in rows),failures=0)))
