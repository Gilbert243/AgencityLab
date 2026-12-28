"""Matched post-analysis of all preregistered rows, no filtering by success."""
from collections import defaultdict,Counter
import gzip,hashlib,json
from pathlib import Path
P=json.load(open('PROTOCOLE.json')); ctx={c['id']:c for c in P['contexts']}
def K(r): return (r['ctx'],tuple(r['resource'][i] for i in ('keys','H','C')),r['known'],r['reversible'],r['wait'],r['kind'],r['width'],r['O'])
rows={}; unique_prediction={}; raw=Path('raw.jsonl')
for line in raw.open():
 r=json.loads(line); k=K(r);rows[k]=(r['status'],r['id'])
 if r['status']!='OBSERVATION_INADMISSIBLE':
  # prediction is independent of advance demand delivery and budget once
  # admitted; ctx contains worlds and demanded set but prediction always tests
  # all 3 masks. Deduplicate by actual worlds, resources, recourse, sensor.
  c=ctx[r['ctx']]
  pk=(r['ctx'][0],tuple(sorted((w['perm'],w['health']) for w in c['worlds'])),k[1],k[3],k[4],k[5],k[6])
  # Representative-naive choice depends on original world ordering; preserve
  # that ordering because all duplicate contexts currently have same order.
  values=tuple((z['a'],tuple(tuple(t) for t in z['cells'])) for z in r['predictions'])
  old=unique_prediction.setdefault(pk,values)
  assert old==values
interactions=defaultdict(lambda:defaultdict(Counter)); examples={}
def inter(name, quartet):
 co=ctx[quartet[0][0]]['cohort'];m=interactions[co][name]
 s=[rows[q][0] for q in quartet]; ids=[rows[q][1] for q in quartet]
 m['quartets']+=1
 if 'OBSERVATION_INADMISSIBLE' in s: m['unavailable']+=1;return
 m['comparable']+=1
 pattern=''.join('1' if t=='GUARANTEED' else '0' for t in s)
 m[pattern]+=1
 if pattern in ('0001','0111','0101','0011'):examples.setdefault(co+'-'+name+'-'+pattern,ids)
 assert pattern in ('0000','0001','0011','0101','0111','1111'),pattern
for k in rows:
 for i,j,name in [(2,4,'known_and_wait'),(3,4,'reversibility_and_wait'),(2,3,'known_and_reversibility')]:
  if not k[i] and not k[j]:
   quartet=[k]
   q=list(k);q[i]=True;quartet.append(tuple(q))
   q=list(k);q[j]=True;quartet.append(tuple(q))
   q=list(k);q[i]=q[j]=True;quartet.append(tuple(q))
   inter(name,quartet)
 if k[5:7]==('none',4) and not k[3]:
  q1=list(k);q1[5:7]=['global',2]
  q2=list(k);q2[3]=True
  q3=list(q1);q3[3]=True
  inter('global_and_reversibility',[k,tuple(q1),tuple(q2),tuple(q3)])
 if k[1]==(1,2,2) and not k[3]:
  q1=list(k);q1[1]=(2,2,2)
  q2=list(k);q2[3]=True
  q3=list(q1);q3[3]=True
  inter('second_key_and_reversibility',[k,tuple(q1),tuple(q2),tuple(q3)])
minimum=defaultdict(Counter); no_width3=defaultdict(Counter)
for k in rows:
 if k[5:7]!=('none',4) or k[7]!=3: continue
 co=ctx[k[0]]['cohort']
 avail=[];alt=[]
 for name,width in P['sensors']:
  for O in P['O']:
   q=list(k);q[5:8]=[name,width,O]
   if rows[tuple(q)][0]=='GUARANTEED':
    avail.append(O)
    if (name,width)!=('continuity',3):alt.append(O)
 minimum[co][str(min(avail)) if avail else 'none']+=1
 no_width3[co][str(min(alt)) if alt else 'none']+=1
pred=defaultdict(Counter)
for pk,values in unique_prediction.items():
 m=pred[pk[0]];m['unique_parameter_groups']+=1
 for a,cells in values:
  for o,d,claim,naive in cells: m[claim]+=1
j={'interactions':interactions,'witness_ids':examples,'minimum_observation_budget':minimum,'without_width3':no_width3,'predictions_deduplicated_within_cohort':pred}
Path('interactions.json').write_text(json.dumps(j,indent=2,sort_keys=True)+'\n')
# Reproducible stream. Preserve full JSONL compressed, including all predictions,
# decisions and policy certificates, not only selected witnesses.
with raw.open('rb') as f,open('raw.jsonl.gz','wb') as dest:
 with gzip.GzipFile(fileobj=dest,mode='wb',filename='',mtime=0,compresslevel=9) as z:
  while data:=f.read(1<<20): z.write(data)
print(json.dumps(j))
print('raw sha256',hashlib.sha256(raw.read_bytes()).hexdigest())
print('gz sha256',hashlib.sha256(Path('raw.jsonl.gz').read_bytes()).hexdigest())
