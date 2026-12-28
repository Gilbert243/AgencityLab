"""Independent per-world trace oracle: no import of common or repair."""
import json,itertools,collections
from pathlib import Path
P=json.load(open('PROTOCOLE.json'));R=json.load(open('retrospective.json'))['cases'];H=P['holdout'];CS={c['id']:c for c in R+H}
def out(mask,p,h):
 selected={i for i in (0,1) if mask>>(i^p)&1}
 return sum(2**i for i in selected if h&(1<<i))
def base_obs(p,h,c):
 if c['kind']=='none':return 'base',0,0,0
 if c['kind']=='continuity':return f'q{(1+2*p)//c["width"]}',1 if c['width']>2 else 2,1,1
 if c['kind']=='health':return f'health{h}',2,1,2
 return f'{p}/{h}',3,1,3
def sensed(p,h,code):
 if code==0:return '-',0,0,0
 if code==1:return str(p),1,1,1
 if code==2:return str(h),2,1,2
 return f'{p}/{h}',3,1,3
def traces(p,h,d,c,m,dt,timing,fprice):
 ob,bc,bt,bb=base_obs(p,h,c)
 if c['known']:ob+=f' demand={d}'
 prefix=ob;rows=[]
 for pre in (range(4) if timing in ('pre','adaptive') else (0,)):
  pref,pc,pt,pb=sensed(p,h,pre)
  for a,fb in itertools.product(range(4),(False,True)):
   if not a and not c['wait']:continue
   n=a.bit_count()
   if n>c['keys']:continue
   postlabel=f'{out(a,p,h) if fb else "-"} demand={d}'
   for post in (range(4) if not pre and timing in ('post','adaptive') else (0,)):
    after,sc,st,sb=sensed(p,h,post)
    # Enumerate final state and recourse code independently of solver.
    opts=[('stop',a,0,0)]
    if c['reversible'] and n==1:opts.append(('switch',3-a,0,1))
    for b in (1,2):
     if not a&b:opts.append(('add'+str(b-1),a|b,1,1))
    for r,z,k,e in opts:
     if out(z,p,h)&d!=d:continue
     cost=pc+sc+fprice*fb
     if n+k>c['keys'] or n+e>c['C'] or bt+pt+st+n+e>c['H']+dt+bt or cost>m:continue
     if bc+n+e+cost>c['C']+bc+m or int(bool(pre))+int(bool(post))+int(bool(fb))+bt>bt+2 or bb+pb+sb+2*fb>bb+5:continue
     rows.append((((pre,pref),((a,fb),postlabel),(post,after),(r,'END')),prefix))
 return rows
def oracle(c,m,dt,timing,price,limit=100000):
 groups=collections.defaultdict(list);choices=0;traces_n=0
 for w,d in itertools.product(c['worlds'],c['demands']):
  p,h=w['perm'],w['health'];ob=base_obs(p,h,c)[0]+(f' demand={d}' if c['known'] else '')
  seq=[r for r,pr in traces(p,h,d,c,m,dt,timing,price)]
  if not seq:return 'NO',choices,traces_n
  groups[ob].append(seq);traces_n+=len(seq)
 def compatible(a,b):
  for (act1,ob1),(act2,ob2) in zip(a,b):
   if act1!=act2:return False
   if ob1!=ob2:return True
  return True
 def pick(seq,index,chosen):
  nonlocal choices
  if index==len(seq):return True
  for t in seq[index]:
   if choices>=limit:raise TimeoutError
   choices+=1
   if all(compatible(t,u) for u in chosen) and pick(seq,index+1,chosen+[t]):return True
  return False
 try:
  valid=all(pick(sorted(rows,key=len),0,[]) for rows in groups.values())
 except TimeoutError:return 'UNKNOWN',choices,traces_n
 return ('YES' if valid else 'NO'),choices,traces_n
if __name__=='__main__':
 ids={r['id'] for r in R[:8]+H[:12]+H[96:104]};summary=collections.Counter();checks=[];fault=[]
 for line in open('raw.jsonl'):
  r=json.loads(line)
  if r['case'] not in ids or r['m'] not in (0,1,3):continue
  a,b,t=oracle(CS[r['case']],r['m'],r['dt'],r['timing'],r['price'])
  summary['queries']+=1;summary[a]+=1;summary['choices']+=b;summary['traces']+=t
  if a!='UNKNOWN' and a!=r['status']:fault.append([r['id'],a,r['status']])
  checks.append(dict(id=r['id'],status=a,choices=b,traces=t))
 Path('independent-results.json').write_text(json.dumps(dict(summary=summary,failures=fault,checks=checks),separators=(',',':'))+'\n')
 print(json.dumps(dict(summary=summary,failures=fault)))
 assert not fault
