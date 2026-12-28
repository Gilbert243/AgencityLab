"""Post-observation deterministic analyses and matched contrasts.
All comparisons use a fixed state/contract and only one externally changed
coordinate. No new action or physically feasible unlocking is assumed.
"""
import gzip,json
from collections import Counter
from pathlib import Path
from verify import (HERE,tup,bounded_oracle,dijkstra,costs,connectivity,jointly)
rows=list(map(json.loads,gzip.open(HERE/'observations-B3.jsonl.gz','rt')))
out={}
pairs=[]
witnesses={}
for g in ('exploratory','holdout'):
    rr=[r for r in rows if r['corpus']==g]
    result=Counter()
    for r in rr:
        a=tup(r['after']); ini=tup(r['initial']);H=r['horizon']; C=r['budget']
        c=r['bounded']['service']['cost'] if r['bounded']['service'] else float('inf')
        if 'service' in r['beforeF'] and 'service' not in r['afterF']:
            result['lost_service_'+r['status']['service']]+=1
        if r['beforeF'] and r['after_joint']['cost'] is None and all(r['bounded'][f] is not None for f in r['beforeF']):
            cjoint=jointly(dijkstra(a),set(r['beforeF']))
            result['separate_vs_joint_global' if cjoint is None else 'separate_vs_joint_outside_contract']+=1
        for f in ('service','portA','portB','redundant'):
            if not r['before'][f] and r['bounded'][f]:
                flag='extra' if r['disturbance'].get('extra',0) else 'no_extra'
                result['opened_function_'+flag]+=1
                if flag=='no_extra' and 'opened_without_extra' not in witnesses:
                    witnesses['opened_without_extra']=r['id']
        if r['continuous'] is not None and a!=ini and any(r['bounded'][k] and not r['continuous']['bounded'][k] for k in r['bounded']):
            result['continuous_target_loss_after_change']+=1
            witnesses.setdefault('continuous_target_loss_after_change',r['id'])
        # Lock removed counterfactual: no resource addition or changes to actual
        # transition rules. An exogenous replacement of lock coordinate only.
        variants=[]
        if a[2]:
            variants.append(('unlock_only',a[:2]+(0,)+a[3:]))
        missing=(~a[0])&6
        if missing&~a[4]:
            variants.append(('stock_only',a[:4]+(a[4]|missing,)+a[5:]))
        for name,z in variants:
            s=costs(bounded_oracle(z,H,C),ini)['service']
            zz=s if s is not None else float('inf')
            result[name+'_pairs']+=1
            result[name+'_service_improves']+=zz<c
            result[name+'_service_enables']+=zz<c and c==float('inf')
            result[name+'_service_worsens']+=zz>c
            if zz<c:witnesses.setdefault(name+'_improves',r['id'])
            pairs.append({'id':r['id'],'kind':name,'initial_after':list(a),'modified':list(z),'H':H,'C':C,'cost_before':None if c==float('inf') else c,'cost_after':s})
    out[g]=dict(result)
out['witnesses']=witnesses
out['matched_rows']=len(pairs)
assert all(out[g].get(k,0)==0 for g in ('exploratory','holdout') for k in ('unlock_only_service_worsens','stock_only_service_worsens'))
(HERE/'analyses-complementaires.json').write_text(json.dumps(out,indent=2)+'\n')
with gzip.GzipFile(HERE/'comparaisons-appariees.jsonl.gz','wb',mtime=0) as f:
    f.write(('\n'.join(json.dumps(x,separators=(',',':')) for x in pairs)+'\n').encode())
print(json.dumps(out,indent=2))
