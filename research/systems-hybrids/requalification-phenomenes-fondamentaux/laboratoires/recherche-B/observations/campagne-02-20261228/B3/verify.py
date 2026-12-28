import gzip,json,collections
ED=[(0,1),(1,3),(0,2),(2,3),(1,2)]
F=['p','e','lock','free','stock','allowed','repl']
def key(s):return tuple(s[x] for x in F)
def action(s):
 p,e,l,f,k,a,r=s
 for i,(u,v) in enumerate(ED):
  bit=1<<i
  if e&bit:
   if not l&bit:yield (p,e^bit,l,f+1,k,a,r),1,'disconnect:'+str(i)
  elif f and a&bit and p&(1<<u) and p&(1<<v):yield (p,e|bit,l,f-1,k,a,r),1,'connect:'+str(i)
 for j in (1,2):
  bit=1<<j
  if not p&bit and k&bit:yield (p|bit,e,l,f,k^bit,a,r|bit),2,'install:'+str(j)
def mask(s):
 p,e,*_=s
 def path(a,z):
  if not p&(1<<a) or not p&(1<<z):return False
  seen={a}
  for _ in range(4):
   for i,(u,v) in enumerate(ED):
    if e&(1<<i) and ({u,v}&seen):seen|={u,v}
  return z in seen
 cap=min(sum(bool(m&(1<<u))!=bool(m&(1<<v)) for i,(u,v) in enumerate(ED) if e&(1<<i)) for m in range(16) if m&1 and not m&8)
 return int(path(0,3))+2*int(path(0,1))+4*int(path(0,2))+8*int(cap>=2)
def dfs(s,H,C):
 out={}
 def rec(t,h,c):
  if (t,h) not in out or out[t,h]>c:out[t,h]=c
  if h==H:return
  for u,v,_ in action(t):
   if c+v<=C:rec(u,h+1,c+v)
 rec(s,0,0)
 return {(t,h,c) for (t,h),c in out.items() if not any(g<h and out.get((t,g),float('inf'))<=c for g in range(h))}
def joint(s,H,C):
 d={}
 for t,h,c in dfs(s,H,C):
  m=mask(t)
  for q in range(1,16):
   if q&m==q:d[q]=min(d.get(q,float('inf')),c)
 return {str(q):v for q,v in d.items()}
r=[json.loads(x) for x in gzip.open('raw.jsonl.gz','rt')]
n=0;futures=0;witness=0
# Deterministic every 17th/13th across all corpus; all strict witnesses' first instances additionally.
chosen=set(x['id'] for i,x in enumerate(r) if i%17==0 or x['corpus']=='holdout' and i%13==0)
for mode in ('future','renew'):
 for name in ('joint_original','role_configuration','serial_configuration','full_state'):
  for corpus in ('development','holdout'):
   x=next((x for x in r if x['corpus']==corpus and mode+':'+name in x['witnesses']),None)
   if x:chosen.add(x['id'])
for x in r:
 if x['id'] not in chosen:continue
 independent={(t,h,c) for t,h,c in dfs(key(x['after']),x['H'],x['C']) if mask(t)&1}
 actual={(key(y['s']),y['h'],y['c']) for y in x['candidates']}
 assert independent==actual,x['id']
 n+=1
 for i,y in enumerate(x['candidates']):
  t=key(x['after']);c=0
  for op in y['path']:
   u,v,_=next(a for a in action(t) if a[2]==op);t=u;c+=v
  assert t==key(y['s']) and c==y['c']
  for mode,H,C in [('future',x['Htot']-y['h'],x['Ctot']-y['c']),('renew',x['Hrenew'],x['Crenew'])]:
   assert joint(t,H,C)==y[mode]['joint'],(x['id'],mode,i)
   futures+=1
 for k,w in x['witnesses'].items():
  mode,lv=k.split(':')
  a=x['candidates'][w['partial']];q=str(w['demand'])
  assert q in a[mode]['joint'] and all(q not in y[mode]['joint'] for y in x['candidates'] if lv in y['tags'])
  witness+=1
print(json.dumps(dict(oracle_cases=n,future_joint_profiles=futures,strict_witnesses_rechecked=witness,errors=0)))
