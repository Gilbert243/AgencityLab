"""Exact closed-form resource characterization and witness checks; stdlib only."""
import json,hashlib,sys,gzip,itertools,math
from collections import Counter
from pathlib import Path
from functools import lru_cache
from importlib.util import spec_from_file_location,module_from_spec
p=Path(sys.argv[1]);raw=p.read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='c8f86423bc06411119a730641a7944f497946e1b'
spec=spec_from_file_location('rail',p); R=module_from_spec(spec);sys.modules['rail']=R;spec.loader.exec_module(R)
Q=json.load(open('PROTOCOLE.json'));PADS=('A','B','A','C','D')

def options(c,k,cy,H,C):
    # Unique simple positional path. Renew as late as possible; no detour is useful.
    p,rail,cap,deny=c['p'],c['rails'],c['cap'],c['deny']
    ans={}
    for q,g in enumerate(PADS):
        d=abs(q-p);direction='left' if q<p else 'right'
        if d and direction in deny:continue
        missing=[i for i in range(min(p,q),max(p,q)) if not rail&(1<<i)]
        if any(f'clip{i}' in deny for i in missing):continue
        renew=max(0,(d-cy+cap-1)//cap)
        if renew and 'renew' in deny:continue
        n=len(missing)+renew; cost=d+2*n; steps=d+n
        if n>k or cost>C or steps>H:continue
        z=[cost,steps,n,q,len(missing),renew]
        if g not in ans or z<ans[g]:ans[g]=z
    return ans
summary={s:Counter() for s in ['exploration','confirmation']}
def cls(v):
    if v==(0,0,0,1):return 'complement'
    if v==(0,1,1,1):return 'substitute'
    if v==(0,1,0,1):return 'stock_only'
    if v==(0,0,1,1):return 'cycle_only'
    if v==(0,0,0,0):return 'all_no'
    if v==(1,1,1,1):return 'saturated'
    raise AssertionError(v)
witness={}
checked=0
with gzip.open('raw.jsonl.gz','wt') as out:
 for i,c in enumerate(Q['contexts']):
    t=summary[c['split']];t['contexts']+=1
    for H,C in Q['budgets']:
        M={(k,cy):options(c,k,cy,H,C) for k in Q['stock_values'] for cy in range(c['cap']+1)}
        for k,cy in M:
            t['states_budget']+=1
            out.write(json.dumps(dict(context=i,H=H,C=C,stock=k,cycles=cy,options=M[k,cy]),separators=(',',':'))+'\n')
            if k==max(Q['stock_values']) or cy==c['cap']:continue
            for target in Q['targets']:
                v=tuple(int(target in M[a,b]) for a,b in ((k,cy),(k+1,cy),(k,cy+1),(k+1,cy+1)))
                tag=cls(v);t['quartet:'+tag]+=1
                if tag in ('complement','substitute'): 
                    witness.setdefault(c['split']+':'+tag,dict(context=i,contract=c,H=H,C=C,stock=k,cycles=cy,target=target,quartet=v,options=[M[a,b].get(target) for a,b in ((k,cy),(k+1,cy),(k,cy+1),(k+1,cy+1))]))
                # Stronger resources should not increase optimal target cost.
                for a,b in ((k+1,cy),(k,cy+1),(k+1,cy+1)):
                    if target in M[k,cy]:
                        assert M[a,b][target][0]<=M[k,cy][target][0]
                        t['cost_monotone']+=1
            t['quartets']+=len(Q['targets'])
    # Independent qualified oracle; selected before looking at results.
    chosen=i%8==0 if c['split']=='exploration' else (i-80)%6==0
    if chosen:
        model=R.Model(('slide','clip','renew','hold','seal'),True,c['cap'],tuple(c['deny']))
        for k,cy in itertools.product((0,1,c['cap']), (0,1,c['cap'])):
            s=R.State(c['p'],c['rails'],k,cy)
            for H,C in ((8,12),(3,5)):
                found={g:z[0] for g,z in options(c,k,cy,H,C).items()}
                expected=R.oracle(s,model,H,C)[1]
                assert found==expected,(i,k,cy,H,C,found,expected)
                checked+=1
# Independently reproduce original two illustrative contexts. All original model
# parameters included explicitly; audit historical mechanism not counted new.
original=[]
for c,k,cy,H,C,g in [(dict(p=4,rails=3,cap=4,deny=['right','renew']),1,1,4,6,'A'),(dict(p=0,rails=3,cap=4,deny=[]),1,3,6,8,'D')]:
    a=[options(c,x,y,H,C).get(g) for x,y in [(k,cy),(k+1,cy),(k,cy+1),(k+1,cy+1)]]
    original.append(dict(context=c,H=H,C=C,stock=k,cycles=cy,target=g,options=a))
result=dict(summary={s:dict(c) for s,c in summary.items()},qualified_oracle_checks=checked,witnesses=witness,original_controls=original,physical_measurements=0)
Path('summary.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
