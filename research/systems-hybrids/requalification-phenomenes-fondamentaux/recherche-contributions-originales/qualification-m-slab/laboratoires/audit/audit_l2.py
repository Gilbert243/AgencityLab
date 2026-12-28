#!/usr/bin/env python3
"""Independent held-out L2 direct invocation, validators and source mutation.
No oracle functions or predicates imported from L2 except tested runScenario.
"""
import pathlib, hashlib, json, subprocess, random, itertools, math, base64, sys, gzip
ROOT=pathlib.Path(__file__).resolve().parent
L2=ROOT.parent/'L2'/'l2.mjs'
SEED=2026122817
POLICIES=['params','summary','region','redundant','limited','approx','full','archive','archive-limited','adaptive']
def task(a,lo,hi=None):return {'a':a,'lo':lo,'hi':lo if hi is None else hi}
def round_(a,lo,hi=None,cap=8,H=5):return {'task':task(a,lo,hi),'cap':cap,'H':H}
def scenario(id,start,rounds,K=4,family='calibration'):return dict(id=id,start=start,rounds=rounds,K=K,family=family,regime='independent-reserved')
def cases():
    fixed=[
      scenario('independent-old-only',[2,2],[round_([1,0],2),round_([1,0],3)]),
      scenario('independent-terminal-recovery',[2,2],[round_([1,-1],0),round_([0,1],3)]),
      scenario('independent-no-write',[2,2],[round_([1,1],4),round_([1,0],2)]),
      scenario('independent-budget-barrier',[1,1],[round_([0,1],1),round_([1,0],4,H=1)]),
      scenario('independent-material-contradiction',[1,1],[round_([1,0],3,4,cap=8),round_([0,1],3,4,cap=5)],family='allocation'),
      scenario('independent-invalid-material-start',[3,3],[round_([1,1],6,cap=8),round_([0,1],1,3,cap=4)],family='allocation'),
      scenario('independent-hidden-past-a',[2,2],[round_([1,0],2),round_([1,1],5)]),
      scenario('independent-hidden-past-z',[2,2],[round_([0,1],2),round_([1,1],5)]),
      scenario('independent-archive-reads',[2,2],[round_([1,0],2),round_([0,1],2),round_([1,1],4),round_([1,0],2),round_([0,1],1,4)])
    ]
    rng=random.Random(SEED)
    for j in range(24):
        K=rng.randint(2,6);start=[rng.randint(1,K),rng.randint(1,K)]
        family=['calibration','allocation'][j%2];r=[]
        for i in range(4):
            a=[rng.randint(-3,3),1] if family=='calibration' else rng.choice([[1,0],[0,1],[1,1],[1,-1]])
            lo=rng.randint(-4,2*K+2);width=rng.choice([0,1,2,3]);cap=2*K if family=='calibration' else rng.randint(2,2*K)
            r.append(round_(a,lo,lo+width,cap,rng.randint(0,6)))
        fixed.append(scenario('independent-random-%02d'%j,start,r,K,family))
    return fixed
def valid(q,t):return t['lo']<=sum(x*y for x,y in zip(q,t['a']))<=t['hi']
def excess(q,t):
    x=sum(x*y for x,y in zip(q,t['a']))
    return max(0,t['lo']-x,x-t['hi'])
def material(q,r):return sum(q)<=r['cap']
def enumerate_ref(c,old,start,r,continuous):
    P=list(itertools.product(range(1,c['K']+1),repeat=2))
    D=[p for p in P if material(p,r)]
    O={p for p in D if all(valid(p,t) for t in old)}
    N={p for p in D if valid(p,r['task'])}
    z=dict(staticCount=len(O&N),oldCount=len(O),newCount=len(N),minWrites=None)
    start=tuple(start)
    if start not in D:return dict(z,status='INVALID_MATERIAL_START')
    if continuous and start not in O:return dict(z,status='INVALID_RETAINED_START')
    reach={start}
    for depth in range(r['H']+1):
        if reach & O & N:return dict(z,status='YES',minWrites=depth)
        nextset=O if continuous else D
        reach=reach|{p for p in nextset if any(sum(abs(a-b) for a,b in zip(p,q))==1 for q in reach)}
    return dict(z,status='NO')
def invoke(source,cases,policies=POLICIES,budgets=(None,48)):
    js="""import {readFileSync} from 'node:fs'; const x=JSON.parse(readFileSync(0,'utf8'));const m=await import('data:text/javascript;base64,'+x.source);const result=[];for(const c of x.cases)for(const p of x.policies)for(const cont of [false,true])for(const k of x.budgets)result.push(...m.runScenario(c,p,cont,k));console.log(JSON.stringify(result));"""
    p=subprocess.run(['node','--input-type=module','-e',js],input=json.dumps({'source':base64.b64encode(source.encode()).decode(),'cases':cases,'policies':policies,'budgets':budgets}),text=True,capture_output=True,check=True,timeout=120)
    return json.loads(p.stdout)
def audit(rows,C):
    stats={'assertions':0,'rows':len(rows),'oracles':0,'statuses':{},'failures':[]}
    def check(truth,label,z):
        stats['assertions']+=1
        if not truth:
            stats['failures'].append({'label':label,'scenario':z['scenario'],'policy':z['policy'],'round':z['round'],'continuous':z['continuousContract'],'budget':z['budget']})
    prev={}
    for z in rows:
        c=C[z['scenario']];j=z['round'];r=c['rounds'][j];old=[x['task'] for x in c['rounds'][:j]]
        group=(z['scenario'],z['policy'],z['continuousContract'],z['budget'])
        prior=prev.setdefault(group,{'q':c['start'],'acquired':[],'archive':0})
        q=z['qAfter'];path=z['path'];start=z['qBefore'];K=c['K']
        check(start==prior['q'] and path[0]==start and path[-1]==q,'state continuity',z)
        check(len(path)-1<=r['H'] and all(1<=x<=K and isinstance(x,int) for p in path for x in p),'bounds',z)
        check(all(sum(abs(a-b) for a,b in zip(x,y))==1 for x,y in zip(path,path[1:])),'single writes',z)
        check(len(path)==1 or all(material(p,r) for p in path),'material path',z)
        old_sat=all(valid(q,t) for t in old);new_sat=valid(q,r['task']);continuous=all(all(valid(p,t) for t in old) and material(p,r) for p in path)
        negatives=[excess(q,t) for t in old]; flags=[all(valid(p,t) for t in old) for p in path]
        expected={'oldSAT':old_sat,'newSAT':new_sat,'joint':old_sat and new_sat and material(q,r),'continuous':continuous,'restored':any(not flags[i] and any(flags[i+1:]) for i in range(len(flags))), 'initialRecovery':not flags[0] and flags[-1], 'temporaryLossRestored':flags[0] and any(not flags[i] and any(flags[i+1:]) for i in range(len(flags))), 'retainedPreviouslyAcquired':all(valid(q,t) for t in prior['acquired']),
                  'violationsOld':sum(x>0 for x in negatives),'violationNew':excess(q,r['task']),'maxViolationOld':max([0]+negatives),'sumViolationOld':sum(negatives),'writes':len(path)-1}
        for k,v in expected.items():check(z[k]==v,'evaluator '+k,z)
        for cont,field in [(False,'oracleTerminal'),(True,'oracleContinuous')]:
            ref=enumerate_ref(c,old,start,r,cont);obs=z[field]
            for k,v in ref.items():check(obs[k]==v,'oracle '+field+' '+k,z)
            if obs['witness'] is not None:
                w=obs['witness']
                check(w[0]==start and len(w)-1==ref['minWrites'] and all(valid(w[-1],t) for t in old+[r['task']]) and all(material(p,r) for p in w),'oracle witness '+field,z)
                check(all(sum(abs(a-b) for a,b in zip(x,y))==1 for x,y in zip(w,w[1:])),'oracle witness writes',z)
                if cont:check(all(all(valid(p,t) for t in old) for p in w),'oracle witness continuous',z)
            else:check(ref['status']!='YES','missing witness',z)
            stats['oracles']+=1
            k=obs['status'];stats['statuses'][k]=stats['statuses'].get(k,0)+1
        memory=z['memory'];qbits=2*(K-1).bit_length()
        check(memory['qBits']==qbits and memory['localAfter']==memory['auxAfter']+qbits,'encoded persistent params',z)
        if z['eligible'] and z['budget'] is not None:check(memory['localAfter']<=z['budget'],'fixed capacity budget',z)
        after=z['retainedAfter'];policy=z['policy'];kind=after['kind']
        if kind=='params':check(memory['auxAfter']==0,'parameter-only no hidden auxiliary',z)
        if kind=='region':check(memory['auxAfter']==K*K and set(after)=={'kind','mask'},'region bits',z)
        if kind=='approx':check(memory['auxAfter']==((K+1)//2)**2 and set(after)=={'kind','blocks'},'approx region bits',z)
        if kind in ('summary','full','limited','redundant'):check(memory['auxAfter']==5+32*len(after['records']) and set(after)=={'kind','records'},'record bits',z)
        if kind=='adaptive':check(memory['auxAfter']==2+(K*K if after['mode']=='region' else 5+32*len(after['records'])),'adaptive mode bits',z)
        if policy=='params':check(set(after)=={'kind'},'parameters state no hidden field',z)
        check(memory['workspaceLogicalEstimate']>=qbits,'workspace minimum estimate',z)
        if policy.startswith('archive'):
            reads=z['cost']['archiveReadRecords'];writes=z['cost']['archiveWriteRecords']
            expected_reads=min(prior['archive'],2 if policy=='archive-limited' else 24)
            # Ineligibility can occur before planning; eligible cases must account
            # at least for all records requested by strategy.
            if z['eligible']:check(reads==expected_reads and z['cost']['archiveReadBits']==5+32*reads,'archive read charge',z)
            else:check(reads==0 and z['cost']['archiveReadBits']==0,'ineligible archive no reads',z)
            check(memory['externalAfter']==5+32*after['recordsStored'] and set(after)=={'kind','recordsStored'},'archive persistence charge',z)
            check(z['cost']['archiveWriteBits']==37*writes,'external write bits',z)
            check(after['recordsStored']-prior['archive']==writes,'archive writes',z)
            prior['archive']=after['recordsStored']
        else:check(z['cost']['archiveReadRecords']==0 and z['cost']['archiveWriteRecords']==0 and z['cost']['archiveReadBits']==0 and z['cost']['archiveWriteBits']==0,'no undeclared accesses',z)
        if z['eligible'] and new_sat and material(q,r):prior['acquired'].append(r['task'])
        prior['q']=q
    return stats
def leakage(rows):
    by={(z['scenario'],z['policy'],z['continuousContract'],z['budget'],z['round']):z for z in rows}
    checks=[]
    for cont,budget in itertools.product([False,True],[None,48]):
        a=by[('independent-hidden-past-a','params',cont,budget,1)]
        c=by[('independent-hidden-past-z','params',cont,budget,1)]
        eq=(a['qBefore']==c['qBefore'] and a['retainedBefore']==c['retainedBefore'] and a['task']==c['task'] and a['path']==c['path'] and a['cost']==c['cost'])
        checks.append({'contract':[cont,budget],'same_policy_decision':eq,'different_evaluator_oldSAT':a['oldSAT']!=c['oldSAT']})
    return checks
def main():
    src=L2.read_text();cs=cases();C={c['id']:c for c in cs}
    rows=invoke(src,cs)
    report=audit(rows,C);leaks=leakage(rows)
    if not all(z['same_policy_decision'] for z in leaks):report['failures'].append({'label':'hidden past leak'})
    # Actual in-memory source mutants, each run on the same fixed cases.
    ms=[
     ('feasibility_union','jointMask=oldMask&newMask&cm','jointMask=(oldMask|newMask)&cm'),
     ('drop_old_evaluator','allOld=q=>old.every(t=>sat(q,t))','allOld=q=>true'),
     ('omit_params_cost','localAfter:qBits+auxBits(next,c.K)','localAfter:auxBits(next,c.K)'),
     ('illegal_jump','t[j]+=d;','t[j]+=2*d;'),
     ('undercharge_archive','m.archiveReadRecords+=rows.length','m.archiveReadRecords+=0'),
     ('leak_hidden_history','const om=retainedMask(state,c.K,m,','const om=state.kind===\'params\'?recordsMask(c.K,old,m,true):retainedMask(state,c.K,m,')]
    mutants=[]
    for name,old,new in ms:
        if old not in src:
            mutants.append({'mutation':name,'status':'source changed, NOT TESTED'});continue
        try:
            mutrows=invoke(src.replace(old,new,1),cs[:9])
            diff=audit(mutrows,{c['id']:c for c in cs[:9]})['failures']
            leak=leakage(mutrows)
            result={'mutation':name,'detected':bool(diff) or any(not z['same_policy_decision'] for z in leak),'failure_count':len(diff),'example':diff[:1]}
        except subprocess.CalledProcessError as e:result={'mutation':name,'status':'mutation caused execution error','detected':True,'error':e.stderr[-200:]}
        mutants.append(result)
    out={'seed':SEED,'source_sha256':hashlib.sha256(src.encode()).hexdigest(),'scenarios':cs,'audit':report,'hidden_past_pairs':leaks,'mutants':mutants}
    (ROOT/'L2-contre-expertise.json').write_text(json.dumps(out,indent=2)+'\n')
    raw=''.join(json.dumps(x)+'\n' for x in rows).encode()
    (ROOT/'L2-traces-reservees.jsonl.gz').write_bytes(gzip.compress(raw,mtime=0))
    print(json.dumps({'rows':len(rows),'scenario_count':len(cs),'assertions':report['assertions'],'failures':len(report['failures']),'first_failures':report['failures'][:4],'oracles':report['oracles'],'hidden_past':leaks,'mutants':mutants}))
if __name__=='__main__':main()

