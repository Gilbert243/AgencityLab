import json,collections,gzip,hashlib
from pathlib import Path
P=json.load(open('PROTOCOLE.json'));cs={c['id']:c for c in P['contexts']}
rows={}
for line in open('raw.jsonl'):
 r=json.loads(line);key=tuple(r[k] for k in ['ctx','resource','org','sensor']);assert key not in rows;rows[key]=r
stats=collections.defaultdict(collections.Counter); cstats=collections.defaultdict(lambda:collections.defaultdict(collections.Counter)); examples={}; orgstats=collections.defaultdict(lambda:collections.defaultdict(collections.Counter)); triples=collections.defaultdict(collections.Counter)
def status(r):return r['answer']['status']
def save(k,rs):examples.setdefault(k,[r['id'] for r in rs])
def compare(co,name,x,y,monotone=False):
 a,b=status(x),status(y);m=cstats[co][name];m['pairs']+=1;m[a+'->'+b]+=1
 if a=='UNKNOWN' or b=='UNKNOWN':m['unqualified']+=1;return
 m['decided']+=1
 if a!=b:save(co+'-'+name+'-'+a+'_'+b,[x,y])
 if monotone:assert not(a=='YES' and b=='NO'),(name,x,y)
def quartet(co,name,items):
 a=[status(r) for r in items];m=cstats[co][name];m['quartets']+=1
 if 'UNKNOWN' in a:m['unqualified']+=1;return
 p=''.join('1' if s=='YES' else '0' for s in a);m[p]+=1
 if p in ('0001','0111','0101','0011'):save(co+'-'+name+'-'+p,items)
for k,x in rows.items():
 co=cs[k[0]]['cohort'];m=stats[co];m[status(x)]+=1;m['rows']+=1
 orgstats[co][k[2]][status(x)]+=1
 if status(x)=='YES':
  m['replayed_worlds']+=x['replay']['scenarios']
  assert x['replay']['records']==x['answer']['min_tree']
 if status(x)=='NO' and all(v=='YES' for v in x['offline']):m['offline_only']+=1;save(co+'-offline_only',[x])
 if k[2]=='serial':
  ideal=rows[(k[0],k[1],'coupled_ideal',k[3])]
  paid1=rows[(k[0],k[1],'coupled_setup1',k[3])]
  paid2=rows[(k[0],k[1],'coupled_setup2',k[3])]
  compare(co,'coupled_ideal_vs_serial',x,ideal,True)
  compare(co,'coupled_setup1_vs_serial',x,paid1)
  compare(co,'coupled_setup2_vs_serial',x,paid2)
  for paid,name in [(paid1,'setup1'),(paid2,'setup2')]:
   if status(x)=='NO' and status(ideal)=='YES':
    triples[co][name+'_original_gain']+=1
    triples[co][name+'_after_'+status(paid)]+=1
    if status(paid)=='NO':save(co+'-'+name+'-annulled',[x,ideal,paid])
  if k[3]=='none':
   for sensor in ('diagnose','feedback1'):
    quartet(co,'coupling_and_'+sensor,[x,ideal,rows[(k[0],k[1],'serial',sensor)],rows[(k[0],k[1],'coupled_ideal',sensor)]])
 if k[3]=='none':
  for sensor in ('diagnose','feedback1','feedback2','snapshot','both'):
   compare(co,sensor+'_vs_none',x,rows[(k[0],k[1],k[2],sensor)],True)
 if k[3]=='feedback2':
  compare(co,'feedback_price2_to_1',x,rows[(k[0],k[1],k[2],'feedback1')],True)
 if k[3]=='snapshot':
  compare(co,'feedback1_vs_snapshot',x,rows[(k[0],k[1],k[2],'feedback1')])
 if k[3]=='diagnose':
  compare(co,'feedback1_vs_diagnose',x,rows[(k[0],k[1],k[2],'feedback1')])
 if k[1] in ('r6','r8'):
  compare(co,'memory_'+k[1]+'_to_r3',x,rows[(k[0],'r3',k[2],k[3])],True)
 if k[1]=='r7':
  y=rows[(k[0],'r3',k[2],k[3])]
  compare(co,'compile_cap12_to_r3',x,y)
  if status(x)!='UNKNOWN' and status(y)!='UNKNOWN':assert status(x)==status(y)
# Exact witness context controls (not cherry-picked for population counts).
witness={}
for context in ('e0','e1','e2','e4'):
 for resource in ('r0','r2','r3','r6'):
  for org in ('serial','coupled_ideal','coupled_setup1'):
   for sensor in ('none','diagnose','feedback1'):
    q=rows[context,resource,org,sensor];witness['/ '.join((context,resource,org,sensor))]={k:q[k] for k in ['id','answer','offline','replay']}
out=dict(stats=stats,by_org=orgstats,contrasts=cstats,setup_loss=triples,example_ids=examples,witnesses=witness)
Path('summary.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
with open('raw.jsonl','rb') as f,open('raw.jsonl.gz','wb') as g:
 with gzip.GzipFile(fileobj=g,mode='wb',mtime=0,filename='') as z:z.write(f.read())
print(json.dumps(dict(stats=stats,by_org=orgstats,contrasts=cstats,setup_loss=triples,example_ids=examples)))
print('raw sha256',hashlib.sha256(Path('raw.jsonl').read_bytes()).hexdigest())
print('gzip sha256',hashlib.sha256(Path('raw.jsonl.gz').read_bytes()).hexdigest())
