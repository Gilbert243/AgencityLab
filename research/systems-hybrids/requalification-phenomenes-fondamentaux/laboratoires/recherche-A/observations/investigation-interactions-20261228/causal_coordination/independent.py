"""Independent trace oracle with exact box corners and explicit path compatibility.
No imported DP solver for policies; compare recorded answers by ID.
"""
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
from itertools import product
import json
P=json.load(open('PROTOCOLE.json'))
CS={q['id']:q for q in P['contexts']}; RS={q['id']:q for q in P['resources']};OS={q['id']:q for q in P['orgs']};SS={q['id']:q for q in P['sensors']}
def admissible(c,x,y,plant,terminal=False):
 f=plant['f'];di=F(c['delta']);start=c['start'];a0=F(start[0],sum(start)+f);tola=F(c['tolA']);val=F(c['B']);tolb=F(c['tolB'])
 if not(1<=x<=c['K'] and 1<=y<=c['K']):return False
 for u,v in product([F(x)-di,F(x)+di],[F(y)-di,F(y)+di]):
  a=u/(u+v+f); b=v/(u+v+f)
  if abs(a-a0)>tola or (terminal and abs(b-val)>tolb):return False
 return True
def traces(c,r,o,s,plant):
 H=r['H']-o['setup_time'];E=r['C']-o['setup_cost'];xy=tuple(c['start']);K=c['K'];bits=(K*K-1).bit_length()
 if min(H,E)<0 or not admissible(c,*xy,plant):return []
 out=[]
 def walk(xy,remaining,path):
  t,e,w,reads,info=remaining
  if admissible(c,*xy,plant,True):out.append(path+[('STOP','')])
  if t<=0:return
  pairs=[]
  # Independently enumerate chosen actuator masks; convert actual coordinate by permutation.
  for mask in (1,2,3) if o['couple'] else (1,2):
   ctr=[0,0];names={1:'U',2:'V',3:'UV'};width=mask.bit_count()
   for a in (0,1):
    if mask&(1<<a):ctr[a^plant['perm']]+=1
   new=(xy[0]+ctr[0],xy[1]+ctr[1]);ob=f'{new[0]}/{new[1]}'
   pairs.append((names[mask],new,'-',(1,width,width,0,0)))
   if s['feedback'] is not None:pairs.append((names[mask]+'+feedback',new,ob,(1,width+s['feedback'],width,1,bits)))
  if s['diagnose']:pairs.append(('diagnose',xy,f"{plant['perm']}/{plant['f']}",(1,1,0,1,2)))
  if s['snapshot']:pairs.append(('snapshot',xy,f'{xy[0]}/{xy[1]}',(1,1,0,1,bits)))
  for name,new,ob,cost in pairs:
   nxt=tuple(a-b for a,b in zip(remaining,cost))
   if min(nxt)<0 or not admissible(c,*new,plant):continue
   walk(new,nxt,path+[(name,ob)])
 walk(xy,(H,E,r['W'],r['R'],r['I']),[])
 return out
def oracle(c,r,o,s):
 ts=[traces(c,r,o,s,w) for w in c['worlds']]
 off=[('YES' if l and min(map(len,l))<=r['L'] else 'NO') for l in ts]
 if not all(ts):return 'NO',None,off,0
 # Reconstruct each complete deterministic policy explicitly as map history->action.
 # Map histories contain observations only; they uniquely determine prior actions
 # in any compatible deterministic policy. The map cardinality is exact tree records.
 best=None;used=0;choices=sorted(ts,key=len);CAP=200000
 def dfs(i,tree):
  nonlocal best,used
  if i==len(choices):
   if best is None or len(tree)<best:best=len(tree)
   return
  for trace in choices[i]:
   if used>=CAP:raise TimeoutError
   used+=1
   current=dict(tree);history=()
   for a,ob in trace:
    if history in current and current[history]!=a:break
    current[history]=a;history=history+(ob,)
   else:
    if best is None or len(current)<best:dfs(i+1,current)
 try:dfs(0,{})
 except TimeoutError:return 'UNKNOWN',None,off,used
 return ('YES' if best is not None and best<=r['L'] else 'NO'),best,off,used
results=[];stats=Counter();fails=[]
for line in open('raw.jsonl'):
 row=json.loads(line)
 if row['ctx'] not in {'e0','e1','e2','e3','e4','c0','c1','c2','c3'} or row['resource'] not in {'r0','r1','r2'} or row['org'] not in {'serial','coupled_ideal','coupled_setup1'} or row['sensor'] not in {'none','diagnose','feedback1'}:continue
 a,b,off,n=oracle(CS[row['ctx']],RS[row['resource']],OS[row['org']],SS[row['sensor']]);stats['contracts']+=1;stats['choices']+=n;stats[a]+=1
 got=row['answer']
 if a!='UNKNOWN':
  if got['status']!=a or (got['reason'] in {'controller_records','success'} and got['min_tree']!=b) or off!=row['offline']:fails.append([row['id'],a,b,got,off])
 results.append(dict(id=row['id'],status=a,min_tree=b,offline=off,choices=n))
# Additional arithmetic check across every grid/world, compare direct exact corners to closed margins.
for c in P['contexts']:
 K=c['K'];delta=F(c['delta']);tola=F(c['tolA']);B=F(c['B']);tolb=F(c['tolB'])
 for world,x,y in product(c['worlds'],range(1,K+1),range(1,K+1)):
  f=world['f'];old=F(c['start'][0],sum(c['start'])+f);den=x+y+f
  ca=abs(F(x,den)-old)+delta/den<=tola
  cb=abs(F(y,den)-B)+delta/den<=tolb
  if ca!=admissible(c,x,y,world) or (ca and cb)!=admissible(c,x,y,world,True):fails.append([c['id'],world,x,y])
  stats['corner_checks']+=2
Path('independent-results.json').write_text(json.dumps(dict(stats=stats,fails=fails,cases=results),separators=(',',':'))+'\n')
print(json.dumps(dict(stats=stats,fails=fails)))
assert not fails
