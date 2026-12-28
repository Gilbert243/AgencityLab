"""Predeclare independent exhaustive/confirmatory contexts before outcome calculation."""
import json,random
from itertools import product
from pathlib import Path
contexts=[]
# Full positional/topological slice; policy variants independent of outcomes.
for p,r in product(range(5),range(16)):
    contexts.append(dict(split='exploration',p=p,rails=r,cap=4,deny=[]))
# Distinct contracts with varying cap and asymmetric/maintenance restrictions.
rng=random.Random(2026122902)
policies=[[],['renew'],['left'],['right'],['clip1'],['clip2','renew']]
for i in range(60):
    contexts.append(dict(split='confirmation',p=rng.randrange(5),rails=rng.randrange(16),
                         cap=rng.choice([1,2,3,5]),deny=policies[i%len(policies)]))
P=dict(contexts=contexts,stock_values=[0,1,2,3,4],cycle_values='0..cap',
       budgets=[[1,2],[2,4],[3,5],[4,6],[6,8],[8,12],[10,20]],
       targets=['A','B','C','D'],oracle_contexts='all exploration contexts index divisible by 8; all confirmation index divisible by 6; all stocks/cycles from {0,1,cap} admissible, H=8,C=12 and H=3,C=5',
       model='Original qualified rail, full observation; no jam, initially free; target single pad, not sequential task; slide/clip/renew/hold/seal allowed; no new mechanics; no physical measurements')
Path('PROTOCOLE.json').write_text(json.dumps(P,indent=2)+'\n')
