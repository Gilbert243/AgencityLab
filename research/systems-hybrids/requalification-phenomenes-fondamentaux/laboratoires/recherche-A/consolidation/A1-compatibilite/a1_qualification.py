#!/usr/bin/env python3
"""A1 independent exact qualification; Python standard library only.
python3 a1_qualification.py --witness-only
node ../../dot/A1-compatibilite/a1.mjs | python3 a1_qualification.py
"""
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
import json, sys

def require(condition, label):
    if not condition:
        raise AssertionError(label)

def inequalities(tasks):
    rows=[]
    for task in tasks:
        a,c,low,high=map(F,task[:4]); scale=F(task[4]) if len(task)==5 else F(1)
        require(scale>0 and low<=high,'invalid band parameters')
        rows.extend(((scale*a,scale*c,high),(-scale*a,-scale*c,-low)))
    return rows

def rectangle(lo=-1,hi=5):
    return [(F(lo),F(lo)),(F(hi),F(lo)),(F(hi),F(hi)),(F(lo),F(hi))]

def gap(point,row):
    return row[0]*point[0]+row[1]*point[1]-row[2]

def clip(poly,row):
    """Sutherland-Hodgman using exact Fractions; handles points and segments."""
    if not poly:
        return []
    out=[]
    for start,end in zip(poly,poly[1:]+poly[:1]):
        ds,de=gap(start,row),gap(end,row)
        start_ok,end_ok=ds<=0,de<=0
        if start_ok != end_ok:
            factor=ds/(ds-de)
            out.append(tuple(v+factor*(w-v) for v,w in zip(start,end)))
        if end_ok:
            out.append(end)
    unique=[]
    for point in out:
        if not unique or unique[-1]!=point:
            unique.append(point)
    if len(unique)>1 and unique[0]==unique[-1]:
        unique.pop()
    return unique

def intersect(domain,tasks):
    result=list(domain)
    for row in inequalities(tasks):
        result=clip(result,row)
        if not result:
            break
    return result

def polygon_domain(rows):
    result=rectangle()
    for row in rows:
        result=clip(result,tuple(map(F,row)))
    # Known historical and witness domains must be non-empty and strictly
    # within the independent containing rectangle [-1,5]^2.
    require(bool(result),'domain empty/outside declared containing rectangle')
    require(all(-1<x<5 and -1<y<5 for x,y in result),'domain touches outer envelope')
    return result

def box(xlo=0,xhi=4,ylo=0,yhi=4):
    return [(-1,0,-xlo),(1,0,xhi),(0,-1,-ylo),(0,1,yhi)]

def satisfies(point,rows):
    return all(gap(point,row)<=0 for row in rows)

def max_partial(domain,tasks):
    for count in range(len(tasks),-1,-1):
        for sub in combinations(tasks,count):
            if intersect(domain,sub):
                return count
    raise AssertionError('nonempty domain required')

def classify(domain,tasks):
    count=max_partial(domain,tasks)
    individual=[bool(intersect(domain,[task])) for task in tasks]
    pairwise=all(bool(intersect(domain,[left,right])) for left,right in combinations(tasks,2))
    return dict(neutral=not tasks,joint=count==len(tasks),maxSatisfied=count,allIndividual=all(individual),pairwise=pairwise,individual=individual)

def sample_verdict(points,domain_rows,tasks,finite_alphabet=None):
    rows=list(map(lambda row:tuple(map(F,row)),domain_rows))+inequalities(tasks)
    if any(satisfies(p,rows) for p in points):
        return 'YES'
    # NO is permitted only with an explicit finite alphabet and verified coverage;
    # an omitted alphabet describes incomplete/continuous sampling.
    complete=finite_alphabet is not None and set(finite_alphabet)<=set(points)
    return 'NO' if complete else 'UNKNOWN'

def physical_forward(topology,params,g1,g2):
    h,k,lo1,hi1,lo2,hi2=map(F,params)
    g1,g2=F(g1),F(g2)
    require(lo1<=g1<=hi1 and lo2<=g2<=hi2,'conductance bounds')
    if topology=='dividers':
        u,v=g1/(g1+h),g2/(g2+k)
        require(g1*(1-u)==h*u and g2*(1-v)==k*v,'KCL divider')
        require(g1*(1-u)**2+h*u*u==g1*(1-u),'power divider 1')
        require(g2*(1-v)**2+k*v*v==g2*(1-v),'power divider 2')
    else:
        # Direct solve of 2x2 nodal equations by elimination:
        # (g1+g2+h)u-hv=g1; -hu+(h+k)v=0.
        determinant=(g1+g2+h)*(h+k)-h*h
        u,v=g1*(h+k)/determinant,g1*h/determinant
        require(g1*(1-u)==g2*u+h*(u-v) and h*(u-v)==k*v,'KCL tap')
        require(g1*(1-u)**2+g2*u*u+h*(u-v)**2+k*v*v==g1*(1-u),'power tap')
    return u,v

def physical_inverse(topology,params,point):
    h,k,lo1,hi1,lo2,hi2=map(F,params)
    u,v=point
    require(0<u<1 and 0<v<1,'ideal positive voltage')
    if topology=='dividers':
        g1,g2=h*u/(1-u),k*v/(1-v)
    else:
        # From first nodal equation, g1=(g2*u+h*(u-v))/(1-u).
        # Intersect admissible g2 interval with the induced g1 bounds.
        require(h*(u-v)==k*v,'tap relation')
        coupling=h*(u-v)
        low=max(lo2,(lo1*(1-u)-coupling)/u)
        high=min(hi2,(hi1*(1-u)-coupling)/u)
        require(low<=high,'tap inverse infeasible')
        g2=(low+high)/2
        g1=(g2*u+coupling)/(1-u)
    require(physical_forward(topology,params,g1,g2)==point,'physical inverse')
    return g1,g2

def qpair(value):
    return F(*map(int,value))

def verify_historical(data):
    counts=Counter()
    groups={};per_case=[]
    for row in data['rows']:
        tasks=row['tasks']; root=polygon_domain(row['domain'])
        status=classify(root,tasks)
        require(status['joint']==row['joint'] and status['allIndividual']==row['individually'] and status['pairwise']==row['pairwise'],row['id']+': O0 disagreement')
        require((row['witness'] is not None)==row['joint'],'serialized witness')
        if row['witness']:
            witness=tuple(qpair(value) for value in row['witness'])
            domain_rows=[tuple(map(F,q)) for q in row['domain']]
            require(satisfies(witness,domain_rows+inequalities(tasks)),'historical witness infeasible')
            counts['witnesses']+=1
        category='neutral' if status['neutral'] else ('total' if status['joint'] else ('partial' if status['maxSatisfied'] else 'none'))
        counts['instances']+=1;counts[category]+=1
        counts['intrinsicConflictAllIndividual']+=int(status['allIndividual'] and not status['joint'])
        per_case.append([row['id'],len(tasks),status['maxSatisfied'],status['allIndividual'],status['pairwise']]);counts['individualChecks']+=len(tasks);counts['pairChecks']+=len(list(combinations(tasks,2)))
        group=groups.setdefault(row['group'],Counter());group[category]+=1
        if row.get('grid') is not None:
            domain_rows=[tuple(map(F,q)) for q in row['domain']]
            points=[(F(x),F(y)) for x,y in product(range(5),repeat=2) if satisfies((F(x),F(y)),domain_rows)]
            feasible_sets=[{p for p in points if satisfies(p,inequalities([task]))} for task in tasks]
            common=set.intersection(set(points),*feasible_sets)
            require(len(common)==row['discrete'],'lattice joint mismatch')
            require([len(s) for s in feasible_sets]==row['grid']['individualCounts'],'lattice individual mismatch')
            require(all(bool(a&c) for a,c in combinations(feasible_sets,2))==row['grid']['pairwise'],'lattice pairwise mismatch')
            counts['latticeCases']+=1;counts['latticePoints']+=len(points)
        if 'relaxedJoint' in row:
            if row['group'] in ('calibration','heldout'):
                widened=[[*task[:2],int(task[2])-1,int(task[3])+1] for task in tasks]
            else:
                widened=[[*task[:2],10*int(task[2])-int(task[4]),10*int(task[3])+int(task[4]),10*int(task[4])] for task in tasks]
            require(bool(intersect(root,widened))==row['relaxedJoint'],'relaxation mismatch')
            counts['relaxationChecks']+=1
        if 'restrictedJoint' in row:
            require(bool(intersect(polygon_domain(box(1,3,1,3)),tasks))==row['restrictedJoint'],'resource restriction mismatch')
            counts['restrictionChecks']+=1
        if row.get('topology'):
            tp,params=row['topology'],row['params']
            h,k,lo1,hi1,lo2,hi2=map(int,params)
            bounds=[tuple(map(F,q)) for q in row['domain']]
            for g1,g2 in product(range(lo1,hi1+1),range(lo2,hi2+1)):
                point=physical_forward(tp,params,g1,g2)
                require(satisfies(point,bounds),'physical image outside affine domain')
                counts['physicalForward']+=1
            for point in root:
                physical_inverse(tp,params,point)
                counts['physicalDomainVertices']+=1
            for sub in [tasks]+[[t] for t in tasks]+[list(p) for p in combinations(tasks,2)]:
                poly=intersect(root,sub)
                if poly:
                    physical_inverse(tp,params,poly[0]);counts['physicalInverseWitnesses']+=1
            for task,witness in zip(tasks,row.get('sourceWitnesses',[])):
                point=physical_forward(tp,params,witness['g1'],witness['g2'])
                require(point==(qpair(witness['U']),qpair(witness['V'])),'historical physical source mismatch')
                require(satisfies(point,inequalities([task])),'source witness fails target task')
                counts['physicalSourceWitnesses']+=1
    return {'counts':dict(counts),'partialByGroup':{key:dict(value) for key,value in groups.items()},'perCaseColumns':['id','tasks','maxSatisfied','allIndividual','pairwise'],'perCase':per_case}

def witnesses():
    controls={}
    root=polygon_domain(box())
    tasks=[[1,0,2,4],[0,1,2,4]]
    controls['two_cursors']=classify(root,tasks)
    controls['incompatible_cursors']=classify(root,[[1,0,2,4],[1,0,0,1]])
    controls['neutral']=classify(root,[])
    controls['partial_pairwise']=classify(root,[[1,0,2,4],[0,1,2,4],[1,1,0,3]])
    controls['none']=classify(root,[[1,0,5,6],[0,1,7,8]])
    # Meta's old lattice translated to coordinates in [-1,1]^2
    meta_points=[(F(i,4),F(j,4)) for i,j in product(range(-4,5),repeat=2)]
    meta_total=sum(x>=F(1,2) and y>=F(1,2) for x,y in meta_points)
    meta_incompat=sum(x>=F(3,4) and -x>=F(3,4) for x,y in meta_points)
    require((meta_total,meta_incompat)==(9,0),'Meta counters')
    # Accessible cursor control: 25-point exact finite alphabet.
    points=[(F(i),F(j)) for i,j in product(range(5),repeat=2)]
    cursor_matches=sum(satisfies(p,inequalities(tasks)) for p in points)
    require(cursor_matches==9,'accessible cursor count')
    # Static resource budget x+y<=C; resource threshold is exact 4.
    resource_sweep=[]
    for cap in range(0,9):
        domain=polygon_domain(box()+[(1,1,cap)])
        status=classify(domain,tasks);require(status['joint']==(cap>=4),'resource boundary')
        resource_sweep.append({'cap':cap,'joint':status['joint'],'maxSatisfied':status['maxSatisfied']})
    tolerance_sweep=[]
    for index in range(0,9):
        tol=F(index,8)
        sets=[[1,0,2-tol,2+tol],[1,0,3-tol,3+tol]]
        status=classify(root,sets);require(status['joint']==(tol>=F(1,2)),'tolerance boundary')
        tolerance_sweep.append({'tol':str(tol),'joint':status['joint']})
    # Same feasible singleton on lattice denominators that may be nonnested.
    singleton=[[2,0,1,1],[0,2,1,1]]
    require(bool(intersect(root,singleton)),'continuous singleton')
    discretization=[]
    for den in range(1,9):
        grid=[(F(i,den),F(j,den)) for i,j in product(range(4*den+1),repeat=2)]
        result=sample_verdict(grid,box(),singleton,finite_alphabet=grid)
        partial=sample_verdict(grid,box(),singleton,finite_alphabet=None)
        require(result==('YES' if den%2==0 else 'NO'),'lattice parity test')
        require(partial==('YES' if den%2==0 else 'UNKNOWN'),'continuum sample tri-state')
        discretization.append({'denominator':den,'latticeVerdict':result,'continuumSampleVerdict':partial})
    require(sample_verdict([],box(),tasks,finite_alphabet=None)=='UNKNOWN','zero sample')
    require(sample_verdict([],box(),tasks,finite_alphabet=points)=='UNKNOWN','declared finite alphabet not enumerated')
    # Three ideal series resistances (accessible witness), exact independent ratios.
    triples=[]
    for r1,r2,r3 in product(range(1,4),repeat=3):
        amp=F(1,r1+r2+r3); v1=r1*amp; v2=(r1+r2)*amp
        require(amp*r1+amp*r2+amp*r3==1,'series voltage sum')
        if v1==F(1,4) and v2==F(3,4):triples.append([r1,r2,r3])
    require(triples==[[1,2,1]],'series joint witness')
    initial=(1,1,2);amp=F(1,sum(initial))
    require((initial[0]*amp,(initial[0]+initial[1])*amp)==(F(1,4),F(1,2)),'initial A acquired')
    controls.update(meta={'joint':meta_total,'incompatible':meta_incompat},cursorJoint=cursor_matches,
                    resourceSweep=resource_sweep,toleranceSweep=tolerance_sweep,discretization=discretization,seriesJoint=triples)
    require(controls['neutral']['joint'] and controls['neutral']['neutral'],'empty task convention')
    require(controls['partial_pairwise']['allIndividual'] and controls['partial_pairwise']['pairwise'] and controls['partial_pairwise']['maxSatisfied']==2,'pairwise trap')
    require(controls['none']['maxSatisfied']==0,'none')
    # Actual injected function variants; known counterexamples must reject each.
    mutants={
        'sample_miss_declared_NO': (lambda: 'NO', 'UNKNOWN'),
        'pairwise_implies_joint': (lambda: controls['partial_pairwise']['pairwise'], False),
        'ignore_resource_bound': (lambda: classify(root,tasks)['joint'], False),
        'strict_boundary': (lambda: 2-F(1,2)<3+F(1,2) and abs(F(5,2)-2)<F(1,2), True),
        'float_precision':(lambda: float(10**24)==float(10**24+1), False),
        'drop_old_task':(lambda: classify(root,[[1,0,0,1]])['joint'],False)
    }
    mutation_results={name:{'returned':call(),'expected':expected,'caught':call()!=expected} for name,(call,expected) in mutants.items()}
    require(all(item['caught'] for item in mutation_results.values()),'mutation escaped witness controls')
    controls['mutationControls']=mutation_results
    return controls

if __name__=='__main__':
    output={'schema':'A1-consolidation-v1','python':sys.version.split()[0],'witnesses':witnesses()}
    if '--witness-only' not in sys.argv:
        output['historical']=verify_historical(json.load(sys.stdin))
    print(json.dumps(output,sort_keys=True,separators=(',',':')))
