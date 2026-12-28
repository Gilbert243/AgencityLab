#!/usr/bin/env python3
"""Run directly against L1 from independent reserved fixtures frozen beforehand."""
import hashlib, importlib.util, itertools, json, pathlib, sys, types
from fractions import Fraction as F
from heldout_oracle import terminal_check,optimum
ROOT=pathlib.Path(__file__).resolve().parent
L1=ROOT.parent/'L1'/'l1.py'
SRC=L1.read_text()
def load(text,name):
    module=types.ModuleType(name); module.__file__=str(L1)
    exec(compile(text,str(L1),'exec'),module.__dict__)
    return module
def mask(xs):
    return sum(1<<x for x in xs)
def expected_partition(row):
    c=row['case']; return row['reference']['minimum_classes'] if any(c['old']) else 0
def records():
    return json.loads((ROOT/'heldout.json').read_text())['cases']
def run_finite(mod):
    out=[]
    for row in records():
        c=row['case']; n=len(c['universe']); old=[[mask(h)] for h in c['old']]; q=[mask(s) for s in c['query']]
        expected=expected_partition(row)
        x=mod.finite_instance(n,old,q,summary=[0]*len(old))
        assert(x['lower']==x['upper']==expected),(c['id'],expected,x)
        if not expected:
            assert x['status']=='NO_ELIGIBLE_HISTORIES'
            out.append({'id':c['id'],'status':x['status'],'expected':0}); continue
        assert x['status']=='YES_EXACT'
        eligible=[i for i,h in enumerate(c['old']) if h]
        labels=[None]*len(old)
        for gid,group in enumerate(x['classes']):
            for i in group['history_indices']:
                assert labels[i] is None; labels[i]=gid
                for j,req in enumerate(c['query']):
                    if set(c['old'][i])&set(req):
                        assert group['witness_indices'][j] in c['old'][i] and group['witness_indices'][j] in req
        assert sorted(i for i,k in enumerate(labels) if k is not None)==eligible
        labels=[0 if t is None else t for t in labels]
        assert terminal_check(c,labels)[0]
        assert x['current_summary_sufficient']==terminal_check(c,[0]*len(old))[0]
        assert x['additional_fixed_message_bits']==[(expected-1).bit_length()]*2
        out.append({'id':c['id'],'status':x['status'],'expected':expected,'classes':x['classes']})
    return out
def rational(mod):
    cases=[
     ('rational-singleton',[(F(-1),F(1))],[((7,),1),((-7,),-1)],'YES'),
     ('rational-contradiction',[(F(-1),F(1))],[((7,),1),((-7,),-F(1000000001,1000000000))],'NO_CERTIFIED'),
     ('degenerate-box',[(F(1,7),F(1,7)),(F(-2),F(2))],[((1,1),F(3,7)),((-1,-1),-F(3,7))],'YES'),
     ('lower-dimensional-oblique-segment',[(F(0),F(1)),(F(0),F(1))],[((1,1),1),((-1,-1),-1)],'YES'),
     ('three-dimensional-point',[(F(-1),F(1))]*3,[((7,0,0),1),((-7,0,0),-1),((0,5,0),-2),((0,-5,0),2),((0,0,13),11),((0,0,-13),-11)],'YES'),
     ('zero-normal-contradiction',[(F(-1),F(1))]*2,[((0,0),-1)],'NO_CERTIFIED')]
    out=[]
    for id,box,rows,expected in cases:
        x=mod.vertex(box,rows)
        assert x['status']==expected,(id,x)
        if x.get('witness'):
            v=list(map(F,x['witness']))
            assert all(lo<=z<=hi for z,(lo,hi) in zip(v,box))
            assert all(sum(a*z for a,z in zip(coeff,v))<=rhs for coeff,rhs in rows)
        out.append({'id':id,'status':x['status'],'witness':x['witness'],'tested':x['tested']})
    assert mod.vertex([(0,1)],[],cap=0)['status']=='UNKNOWN'
    return out
def limits(mod):
    x=mod.finite_instance(3,[[3],[5],[6]],[7],cap=0)
    assert x['status']=='UNKNOWN' and x['lower']<=2<=x['upper']
    return x
def causal(mod):
    # Request at first step does not yet reveal which final branch will appear.
    # One static solution for either branch, no shared causal policy on this graph.
    allowed=frozenset(range(5))
    trans={0:{1,2},1:{3},2:{4},3:{3},4:{4}}
    demands=[[frozenset(range(5))],[frozenset([3]),frozenset([4])]]
    assert not mod.causal(allowed,demands,trans,0)
    # If a first move may stay at decision node, future flexibility only if both
    # terminal branches are then reachable from the observed decision.
    trans2={0:{0,1,2},1:{3},2:{4},3:{3},4:{4}}
    assert not mod.causal(allowed,demands,trans2,0)
    trans3={**trans,0:{1,2},1:{3,4}}
    assert mod.causal(allowed,demands,trans3,0)
    try:
        bad=mod.causal(frozenset([1]),[[frozenset([1])]],{0:{1},1:{1}},0)
        initial_invalid='rejected_or_FALSE' if not bad else 'BUG_ACCEPTED_INVALID_START'
    except ValueError:initial_invalid='rejected_or_FALSE'
    return {'invalid_start':initial_invalid,'valid_cases':3}
def conditional(mod):
    results=[]
    for row in records():
        c=row['case']; observed=[i%2 for i in range(len(c['old']))]
        n=len(c['universe']);old=[[mask(h)] for h in c['old']];q=[mask(s) for s in c['query']]
        expected=[]
        for o in sorted(set(observed)):
            sub=[h for i,h in enumerate(c['old']) if observed[i]==o]
            expected.append(optimum({**c,'old':sub})['minimum_classes'] if any(sub) else 0)
        z=mod.conditional_finite(n,old,q,observed)
        assert z['exact'] and z['message_classes_interval']==[max(expected)]*2
        assert z['fixed_extra_bits_interval']==[(max(1,max(expected))-1).bit_length()]*2
        results.append({'id':c['id'],'expected_per_group':expected,'observed':z})
    return results
def rational_partitions(mod):
    cases=[
        ('rational-pairwise-triangle',[(0,2),(0,2)],[[((-1,0),-1)],[((0,-1),-1)],[((1,1),1)]],[[]],2),
        ('rational-disjoint-future-discloses',[(0,4)],[[((1,),1)],[((-1,),-3)]],[[((1,),1)],[((-1,),-3)]],1),
        ('rational-disjoint-common-query',[(0,4)],[[((1,),1)],[((-1,),-3)]],[[]],2),
        ('rational-fully-incompatible',[(0,1)],[[((1,),-1)],[((-1,),-2)]],[[]],0)
    ]
    out=[]
    for id,box,hs,qs,expected in cases:
        z=mod.rational_classes(box,hs,qs)
        assert z['lower']==z['upper']==expected,(id,z)
        out.append({'id':id,'expected':expected,'result':z})
    cutoff=mod.rational_classes([(0,2),(0,2)],cases[0][2],cases[0][3],cap=0)
    assert cutoff['status']=='UNKNOWN' and cutoff['lower']<=2<=cutoff['upper']
    invalid=mod.finite_instance(2,[[0],[0]],[3])
    assert invalid['status']=='NO_ELIGIBLE_HISTORIES' and invalid['lower']==invalid['upper']==0
    return out
def mutate():
    mutants=[
      ('collective_truncated','intersect_masks(candidates,U) if candidates else U','intersect_masks(candidates[:2],U) if candidates else U',run_finite),
      ('impossible_branches_not_ignored','if matrix[i][j]]',']',run_finite),
      ('classes_counted_as_bits','return max(0,(max(1,n)-1).bit_length())','return n',run_finite),
      ('DP_cutoff_as_exact','state="UNKNOWN"','state="YES_EXACT"',limits),
      ('vertex_cutoff_as_certified','dict(status=\'UNKNOWN\',tested=tested,witness=None)','dict(status=\'NO_CERTIFIED\',tested=tested,witness=None)',rational)]
    results=[]
    for name,old,new,run in mutants:
        assert old in SRC,name
        try:run(load(SRC.replace(old,new),name))
        except (AssertionError,TypeError,ValueError,KeyError) as e:results.append({'mutation':name,'detected':True,'reason':str(e)[:220]})
        else:results.append({'mutation':name,'detected':False})
    return results
def main():
    m=load(SRC,'l1_audited')
    z={'source_sha256':hashlib.sha256(SRC.encode()).hexdigest(),'finite':run_finite(m),'rational':rational(m),
       'cutoff':limits(m),'causal':causal(m),'conditional':conditional(m),'rational_partitions':rational_partitions(m),'mutations':mutate()}
    (ROOT/'L1-contre-expertise.json').write_text(json.dumps(z,indent=2)+'\n')
    print(json.dumps({'finite':len(z['finite']),'rational':len(z['rational']),'conditional':len(z['conditional']),'rational_partitions':len(z['rational_partitions']),'causal':z['causal'],'mutations':z['mutations']}))
if __name__=='__main__':main()

