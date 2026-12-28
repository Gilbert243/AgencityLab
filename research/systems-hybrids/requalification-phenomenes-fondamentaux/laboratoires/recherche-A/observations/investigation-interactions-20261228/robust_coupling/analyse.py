import json
from collections import Counter
r=json.load(open('raw.json'));c=Counter()
for x in r['rows']:
 if x['contract']!='1/20|1/4|1':continue
 s,h=x['serial'],x['hybrid'];pS=x['serial_cost']['ratio_evals'];pH=x['hybrid_cost']['ratio_evals']
 for cap in (300,500,1000):
  if pS<=cap and pH<=cap:
   c[f'both_resolved_at_{cap}']+=1;c[f'strict_at_{cap}']+=x['strict']
  elif pS<=cap<pH:c[f'only_serial_resolved_at_{cap}']+=1
  elif pH<=cap<pS:c[f'only_hybrid_resolved_at_{cap}']+=1
  else:c[f'neither_resolved_at_{cap}']+=1
 if s and h:
  d=min(z[1] for z in s)-min(z[1] for z in h)
  if d>0:c['time_saved_ticks_'+str(d)]+=1
 if x['strict']:c['strict_prep_eval_increase']+=pH>pS
print(json.dumps(c,indent=2))
