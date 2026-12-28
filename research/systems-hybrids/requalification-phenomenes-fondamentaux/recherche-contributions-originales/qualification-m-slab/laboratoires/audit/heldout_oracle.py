#!/usr/bin/env python3
"""Independent held-out finite terminal oracle; no import of L1/L2.
The cases and seeds are fixed before reading their implementations.
This is a qualification fixture, not an original scientific campaign.
"""
import itertools, math, random, json, pathlib, hashlib
from fractions import Fraction as F
OUT=pathlib.Path(__file__).resolve().parent
SEED=2026122809
def partitions(n):
    if not n:
        yield ()
        return
    def rgs(prefix):
        if len(prefix)==n:
            yield tuple(prefix)
            return
        for x in range(max(prefix)+2):
            yield from rgs(prefix+[x])
    yield from rgs([0])

def terminal_check(case, labels):
    """Exhaust outputs for each (message, query) independently of set-intersection code."""
    U=case['universe']; olds=case['old']; queries=case['query']
    if len(labels)!=len(olds) or any(not isinstance(x,int) or x<0 for x in labels):
        raise ValueError('invalid encoding')
    outputs={}
    no=0
    for msg in sorted(set(labels)):
        for j,q in enumerate(queries):
            relevant=[i for i,c in enumerate(labels) if c==msg and any(x in olds[i] and x in q for x in U)]
            if not relevant:
                outputs[f'{msg}:{j}']=None
                continue
            witnesses=[x for x in U if x in q and all(x in olds[i] for i in relevant)]
            if not witnesses:
                no+=1
                outputs[f'{msg}:{j}']=None
            else:
                outputs[f'{msg}:{j}']=witnesses[0]
    return no==0, outputs, no
def optimum(case):
    counts={}
    best=None
    for p in partitions(len(case['old'])):
        ok,w,n=terminal_check(case,p)
        k=len(set(p))
        counts[k]=counts.get(k,0)+1
        if ok and (best is None or k<best[0]):
            best=(k,p,w)
    assert best is not None
    return {'minimum_classes':best[0], 'minimum_fixed_bits':(best[0]-1).bit_length(),
            'encoding':best[1], 'witnesses':best[2], 'partitions_searched':sum(counts.values()),
            'old_feasible':[bool(h) for h in case['old']],
            'joint_feasible':[[any(x in h and x in q for x in case['universe']) for q in case['query']] for h in case['old']]}

def fixture(id,U,old,query,expected,notes):
    return {'id':id,'universe':U,'old':old,'query':query,'expected':expected,'notes':notes}

def cases():
    fixed=[
        fixture('heldout-pairwise-triangle',[0,1,2],[[0,1],[1,2],[0,2]],[[0,1,2]],2,'Every pair has a witness; collective class fails.'),
        fixture('heldout-identical-history',[0,1,2],[[1],[1],[1]],[[0,1,2],[]],1,'Identical feasible region; empty query excluded by feasible-branch promise.'),
        fixture('heldout-no-common-but-promised-branches',[0,1],[[0],[1]],[[0],[1]],1,'Future query identifies relevant history; no artificial conflict.'),
        fixture('heldout-singletons',[0,1,2],[[0],[1],[2]],[[0,1,2]],3,'Every branch feasible; shared suffix requires distinct outputs.'),
        fixture('heldout-nested',[0,1,2],[[0,1,2],[0,1],[1]],[[1],[0,2],[0,1,2]],1,'Nested histories under conditional promise: one compromise suffices.'),
        fixture('heldout-unobservable-old-impossible',[0,1,2],[[],[0,2],[1,2]],[[0,1,2],[2]],1,'Impossible old history never contributes under explicit promise.'),
        fixture('heldout-query-common-only-for-two',[0,1,2,3],[[0,1],[2,3],[1,2]],[[0,2],[1,3]],3,'Different queries induce different conflicts.'),
        fixture('heldout-common-with-redundancy',[0,1,2,3],[[0,1,2],[1,2,3],[1,2],[1,2]],[[0,1,3],[0,2,3]],1,'Redundant histories do not force extra distinctions.')
    ]
    rng=random.Random(SEED)
    for j in range(64):
        n=rng.randint(2,6);u=list(range(rng.randint(2,6)))
        old=[[x for x in u if rng.randrange(2)] for h in range(n)]
        qs=[[x for x in u if rng.randrange(2)] for q in range(rng.randint(1,4))]
        fixed.append(fixture('heldout-random-%02d'%j,u,old,qs,None,'Uniform independent inclusion, no postfilter; empty branches retained.'))
    return fixed

def exact_linear_grid(bounds, constraints):
    """Independent evaluation by exact Fraction dot products. Bounds are grid axes."""
    points=list(itertools.product(*bounds))
    return [p for p in points if all(F(lo)<=sum(F(a)*F(x) for a,x in zip(A,p))<=F(hi) for A,lo,hi in constraints)]
def l2_controls():
    # Designed with arbitrary unitless rational values; same terminal calibration
    # witness model and resource allocation as planned, no physical measures.
    calibration=[
        {'id':'cal-preserve-no-write','axes':[list(range(-2,4)),list(range(-2,4))],
         'initial':[1,1],'requirements':[([0,1],1,1),([1,1],2,2),([2,1],3,3)]},
        {'id':'cal-compatible-adjust','axes':[list(range(-2,4)),list(range(-2,4))],
         'initial':[0,1],'requirements':[([0,1],1,1),([1,1],2,3),([2,1],5,5)]},
        {'id':'cal-new-alone-incompatible','axes':[list(range(-2,4)),list(range(-2,4))],
         'initial':[1,1],'requirements':[([0,1],1,1),([1,1],2,2),([1,1],3,3)]},
        {'id':'cal-finite-vs-rational','axes':[list(range(-2,4)),list(range(-2,4))],
         'initial':[0,0],'requirements':[([0,1],0,0),([2,1],1,1)]},
    ]
    allocation=[
        {'id':'allocation-reserve-compatible','axes':[list(range(5)),list(range(5))],
         'initial':[1,1],'requirements':[([1,1],0,4),([1,0],1,4),([0,1],2,4)]},
        {'id':'allocation-physical-incompatible','axes':[list(range(5)),list(range(5))],
         'initial':[1,1],'requirements':[([1,1],0,4),([1,0],3,4),([0,1],3,4)]}
    ]
    rows=[]
    for c in calibration+allocation:
        old=c['requirements'][:-1];new=c['requirements'][-1:]
        rows.append({**c,'old':exact_linear_grid(c['axes'],old),'new':exact_linear_grid(c['axes'],new),
                     'joint':exact_linear_grid(c['axes'],c['requirements'])})
    return rows

def mutations(rows):
    counts={}
    for row in rows:
        case=row['case']; ans=row['reference']
        expected=ans['minimum_classes']
        # Deliberate pair-only mutant: a class is accepted whenever each pair is legal.
        def pair_mutant(labels):
            return all(terminal_check({'universe':case['universe'],'old':[case['old'][i],case['old'][j]],'query':case['query']},[0,0])[0]
                       for i in range(len(labels)) for j in range(i+1,len(labels)) if labels[i]==labels[j])
        min_pair=min(len(set(p)) for p in partitions(len(case['old'])) if pair_mutant(p))
        if min_pair!=expected:counts['pairwise_instead_of_collective']=counts.get('pairwise_instead_of_collective',0)+1
        # Deliberate promise mutant: include incompatible histories as if solveable.
        def bad(labels):
            for m in set(labels):
                group=[case['old'][i] for i,x in enumerate(labels) if x==m]
                for q in case['query']:
                    if not any(x in q and all(x in h for h in group) for x in case['universe']):return False
            return True
        possible=[len(set(p)) for p in partitions(len(case['old'])) if bad(p)]
        if not possible or min(possible)!=expected:counts['incompatible_branch_included']=counts.get('incompatible_branch_included',0)+1
        # Deliberate cost mutant: count labels rather than fixed-capacity bits.
        if expected!=ans['minimum_fixed_bits']:counts['classes_as_bits']=counts.get('classes_as_bits',0)+1
    return counts

def main():
    result=[]
    for c in cases():
        ref=optimum(c)
        if c['expected'] is not None:assert ref['minimum_classes']==c['expected'],c['id']
        result.append({'case':c,'reference':ref})
    obs={'seed':SEED,'finite_contract':'fixed code, terminal, no archive, q revealed after encoding, feasible histories conditional on q, constructive unrestricted output',
         'cases':result,'l2_controls':l2_controls(),'mutations_detected':mutations(result)}
    data=json.dumps(obs,indent=2,sort_keys=True)+'\n'
    (OUT/'heldout.json').write_text(data)
    print(json.dumps({'cases':len(result),'partitions':sum(x['reference']['partitions_searched'] for x in result),'mutations':obs['mutations_detected'],'l2_controls':len(obs['l2_controls']),'sha256':hashlib.sha256(data.encode()).hexdigest()}))
if __name__=='__main__':main()

