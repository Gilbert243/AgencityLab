"""L1 finite exact terminal and bounded rational convex oracle. Stdlib Python.
Historical A1 clipping and A4 path packing imported unchanged; repo checkout or explicit
--a-ref path for isolated qualification. No original campaign; reserved seeds not run.
"""
from fractions import Fraction as F
from itertools import combinations,product
from functools import lru_cache
from collections import Counter
import argparse,hashlib,json,math,random,sys,importlib.util
from pathlib import Path

def module(name,path,sha):
    data=path.read_bytes()
    assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==sha
    spec=importlib.util.spec_from_file_location(name,path); obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj);return obj
def references(explicit):
    if explicit:
        base=Path(explicit)
        return module('old_a1',base/'a1_qualification.py','7d8720a5868e14dbd4b24989757bb4b80eda752f'),module('old_a4',base/'audit_a4.py','69bd655511c80aae020f79acbc548ffc4e14d2e2')
    for par in Path(__file__).resolve().parents:
        base=par/'laboratoires/recherche-A/consolidation'
        if base.exists():
            return module('old_a1',base/'A1-compatibilite/a1_qualification.py','7d8720a5868e14dbd4b24989757bb4b80eda752f'),module('old_a4',base/'A4-information-memoire/audit_a4.py','69bd655511c80aae020f79acbc548ffc4e14d2e2')
    raise RuntimeError("Historical references absent; supply --a-ref")
def bits(n):return max(0,(max(1,n)-1).bit_length())
def indices(mask,limit):return [i for i in range(limit) if mask>>i&1]
def intersect_masks(seq,univ):
    acc=univ
    for val in seq:acc &= val
    return acc
def finite_instance(N,histories,suffixes,summary=None,cap=100000):
    """Histories and suffixes are lists of exact masks. Infeasible h,q is outside
    promise, recorded, not forced to succeed. No objective; any witness accepted."""
    U=(1<<N)-1
    if type(N)!=int or not 1<=N<=4096 or len(histories)>128 or len(suffixes)>128 or not suffixes or any(type(x)!=int or x<0 or x>U for h in histories for x in h) or any(type(x)!=int or x<0 or x>U for x in suffixes):
        raise ValueError("invalid finite alphabet")
    olds=[intersect_masks(h,U) for h in histories]
    eligible=[i for i,v in enumerate(olds) if v]
    matrix=[[olds[i]&q for q in suffixes] for i in eligible]
    n=len(eligible); m=len(suffixes)
    if not n: return dict(status="NO_ELIGIBLE_HISTORIES",old_masks=olds,upper=0,lower=0,suffix_cells=[],classes=[])
    allidx=(1<<n)-1
    visits=0
    @lru_cache(None)
    def block(mask):
        nonlocal visits
        visits+=1
        result=[]
        for j in range(m):
            candidates=[matrix[i][j] for i in indices(mask,n) if matrix[i][j]]
            choices=intersect_masks(candidates,U) if candidates else U
            if not choices:return None
            result.append((choices&-choices).bit_length()-1)
        return tuple(result)
    # Pairwise incompatibility clique yields certified lower bound by greedy construction.
    # Greedy bound remains valid if optimum cannot be computed.
    clique=[]
    for i in range(n):
        if all(block((1<<i)|(1<<j)) is None for j in clique):clique.append(i)
    lo=len(clique)
    # singleton upper bound, certificate with explicit shared witness each suffix
    best=tuple(1<<i for i in range(n))
    nodes=0
    if n>18:
        state="UNKNOWN"
    else:
        @lru_cache(None)
        def solve(mask):
            nonlocal nodes
            nodes+=1
            if nodes>cap:raise TimeoutError
            if not mask:return ()
            if block(mask) is not None:return (mask,)
            lowbit=mask&-mask; rest=mask^lowbit
            bestlocal=tuple(1<<i for i in indices(mask,n))
            sub=rest
            while True:
                subset=sub|lowbit
                if block(subset) is not None:
                    candidate=(subset,)+solve(mask^subset)
                    if len(candidate)<len(bestlocal):bestlocal=candidate
                if sub==0:break
                sub=(sub-1)&rest
            return bestlocal
        try:
            best=solve(allidx); lo=len(best);state="YES_EXACT"
        except TimeoutError:
            state="UNKNOWN"
    observed=None
    if summary is not None:
        if len(summary)!=len(histories):raise ValueError('summary length')
        classes={}
        for j,i in enumerate(eligible):classes[summary[i]]=classes.get(summary[i],0)|(1<<j)
        observed=all(block(mask) is not None for mask in classes.values())
    cert=[{"history_indices":[eligible[j] for j in indices(mask,n)],"witness_indices":block(mask)} for mask in best]
    # independent explicit verification of each witness and partition coverage.
    flat=[x for g in cert for x in g['history_indices']]
    assert sorted(flat)==eligible
    for g in cert:
        for j,q in enumerate(suffixes):
            for i in g['history_indices']:
                if olds[i]&q: assert (1<<g['witness_indices'][j])&olds[i]&q
    return dict(status=state,eligible=eligible,old_masks=olds,distinct_old_masks=len(set(olds)),
        suffix_cells=[[(x!=0) for x in row] for row in matrix],lower=lo,upper=len(best),
        classes=cert,additional_fixed_message_bits=[bits(lo),bits(len(best))],
        current_summary_sufficient=observed,configuration_fixed_bits=bits(N),message_contract="global code, no free state side information (name additional_fixed_message_bits is relative to zero known bits, not auxiliary memory bound)",clique_history_indices=[eligible[j] for j in clique],
        oracle_work={"unique_block_tests":visits,"dp_states":nodes},
        decoder_table_cells=len(best)*m,decoder_witness_index_bits=len(best)*m*bits(N))
def conditional_finite(N,histories,suffixes,observed,cap=100000):
    if len(observed)!=len(histories):raise ValueError('observation length')
    groups={}
    for i,key in enumerate(observed):groups.setdefault(key,[]).append(i)
    results=[finite_instance(N,[histories[i] for i in ids],suffixes,cap=cap) for ids in groups.values()]
    lo=max([z['lower'] for z in results],default=0);hi=max([z['upper'] for z in results],default=0)
    return {"classes_per_observed_group":[[list(ids),z['lower'],z['upper']] for ids,z in zip(groups.values(),results)],
            "message_classes_interval":[lo,hi],"fixed_extra_bits_interval":[bits(lo),bits(hi)],
            "observation_is_declared_free_not_memoryless":True,"exact":all(z['status']!='UNKNOWN' for z in results)}
def brute_partition(N,histories,suffixes):
    # Independent sets + restricted growth partitions, no masks in core logic.
    U=set(range(N))
    old=[]
    for h in histories:
        old.append(set.intersection(U,*[set(indices(x,N)) for x in h]))
    eligible=[i for i,v in enumerate(old) if v]
    options=[[old[i]&set(indices(q,N)) for q in suffixes] for i in eligible]
    groups=[]; opt=len(eligible); tested=0
    def valid(group):
        for j in range(len(suffixes)):
            common=U.copy()
            for i in group:
                if options[i][j]:common.intersection_update(options[i][j])
            if not common:return False
        return True
    def walk(i):
        nonlocal opt,tested
        if i==len(eligible):
            tested+=1;opt=min(opt,len(groups));return
        for g in groups:
            g.append(i)
            if valid(g):walk(i+1)
            g.pop()
        groups.append([i]);walk(i+1);groups.pop()
    walk(0)
    return opt,tested

# compact exact rational closed polytopes on box; all constraints row (coeff, rhs)
def boxrows(box):
    d=len(box);r=[]
    for i,(lo,hi) in enumerate(box):
        if lo>hi:raise ValueError("box")
        r.extend([(tuple(F(k==i) for k in range(d)),F(hi)),(tuple(-F(k==i) for k in range(d)),-F(lo))])
    return r
def pointok(x,rows):return all(sum(a*u for a,u in zip(row,x))<=rhs for row,rhs in rows)
def gaussian(rows):
    n=len(rows)
    A=[list(map(F,row))+[F(rhs)] for row,rhs in rows]
    for col in range(n):
        ip=next((i for i in range(col,n) if A[i][col]),None)
        if ip is None:return None
        A[col],A[ip]=A[ip],A[col]
        v=A[col][col];A[col]=[x/v for x in A[col]]
        for i in range(n):
            if i!=col:
                v=A[i][col];A[i]=[x-v*y for x,y in zip(A[i],A[col])]
    return tuple(A[i][-1] for i in range(n))
def vertex(box,rows,cap=100000):
    d=len(box)
    if not 1<=d<=3 or any(len(x)!=d for x,_ in rows):raise ValueError('dimension')
    if any(isinstance(v,float) for lohi in box for v in lohi) or any(isinstance(v,float) for coeff,rhs in rows for v in (*coeff,rhs)):
        raise ValueError('rational input requires explicit rational values')
    R=boxrows(box)+[(tuple(map(F,row)),F(rhs)) for row,rhs in rows]
    tested=0
    for sub in combinations(R,d):
        if tested>=cap:return dict(status='UNKNOWN',tested=tested,witness=None)
        tested+=1
        x=gaussian(sub)
        if x is not None and pointok(x,R):return dict(status='YES',tested=tested,witness=list(map(str,x)))
    return dict(status='NO_CERTIFIED',tested=tested,witness=None,certificate='exhaust all d-row independent active sets in bounded nonempty polyhedron; none feasible')
def clip_oracle(a1,box,rows):
    (lo,hi),(ly,hy)=box
    poly=[(F(lo),F(ly)),(F(hi),F(ly)),(F(hi),F(hy)),(F(lo),F(hy))]
    for coeff,rhs in rows:poly=a1.clip(poly,tuple(map(F,coeff))+(F(rhs),))
    assert all(pointok(p,boxrows(box)+rows) for p in poly)
    return bool(poly)
def eliminate(box,rows,cap=100000):
    # Independent exact Fourier-Motzkin feasibility, no active set enumeration.
    R=boxrows(box)+[(tuple(map(F,row)),F(rhs)) for row,rhs in rows]
    for _ in range(len(box)):
        pos=[(row,rhs) for row,rhs in R if row[-1]>0]
        neg=[(row,rhs) for row,rhs in R if row[-1]<0]
        out=[(row[:-1],rhs) for row,rhs in R if row[-1]==0]
        if len(pos)*len(neg)+len(out)>cap:raise TimeoutError('FM intermediate row cap')
        for p,pc in pos:
            for q,qc in neg:
                out.append((tuple((-q[-1])*i+p[-1]*j for i,j in zip(p[:-1],q[:-1])),(-q[-1])*pc+p[-1]*qc))
        # positive scaling is immaterial, keyed exact rows for finite test
        R=list(set(out))
    return all(rhs>=0 for _,rhs in R)

def _rational_classes(box,histories,suffixes,cap=100000):
    """Terminal promise in compact rational affine box. No general nonconvex
    continuum claims. Exact vertex + independent FM per active intersection.
    Search cap applies to partition visits, not feasibility (bounded d,m)."""
    if not suffixes or len(histories)>12:raise ValueError("rational class domain")
    if any(isinstance(v,float) for lohi in box for v in lohi) or any(isinstance(v,float) for region in histories+suffixes for coeff,rhs in region for v in (*coeff,rhs)):
        raise ValueError("rational input must be explicit")
    def checked(rows):
        result=vertex(box,rows)
        if result['status']=='UNKNOWN':raise TimeoutError
        assert (result['status']=='YES')==eliminate(box,rows)
        return result
    eligible=[i for i,h in enumerate(histories) if checked(h)['status']=='YES']
    n=len(eligible)
    if not n:return dict(status="NO_ELIGIBLE_HISTORIES",lower=0,upper=0)
    matrix=[[checked(histories[i]+q)['status']=='YES' for q in suffixes] for i in eligible]
    @lru_cache(None)
    def block(mask):
        result=[]
        for j,q in enumerate(suffixes):
            members=[eligible[i] for i in indices(mask,n) if matrix[i][j]]
            R=list(q) if members else []
            for i in members:R+=histories[i]
            z=checked(R)
            if z['status']!='YES':return None
            result.append(z['witness'])
        return result
    best=tuple(1<<i for i in range(n));clique=[]
    for i in range(n):
        if all(block((1<<i)|(1<<j)) is None for j in clique):clique.append(i)
    lo=len(clique);nodes=0
    @lru_cache(None)
    def solve(mask):
        nonlocal nodes
        nodes+=1
        if nodes>cap:raise TimeoutError
        if not mask:return ()
        if block(mask) is not None:return (mask,)
        lsb=mask&-mask;rest=mask^lsb;sub=rest
        current=tuple(1<<i for i in indices(mask,n))
        while True:
            g=lsb|sub
            if block(g) is not None:
                candidate=(g,)+solve(mask^g)
                if len(candidate)<len(current):current=candidate
            if not sub:break
            sub=(sub-1)&rest
        return current
    try:
        best=solve((1<<n)-1);lo=len(best);status='YES_EXACT'
    except TimeoutError:
        status='UNKNOWN'
    cert=[{"history_indices":[eligible[j] for j in indices(mask,n)],"witnesses":block(mask)} for mask in best]
    for g in cert:
        for j,q in enumerate(suffixes):
            for i in g['history_indices']:
                if matrix[eligible.index(i)][j]:assert pointok(tuple(map(F,g['witnesses'][j])),boxrows(box)+histories[i]+q)
    return dict(status=status,lower=lo,upper=len(best),matrix=matrix,classes=cert,oracle_partition_states=nodes,
                message_bits_interval=[bits(lo),bits(len(best))],domain="bounded rational closed affine; witnesses rational; continuous memory representation not bounded")

def rational_classes(box,histories,suffixes,cap=100000):
    try:return _rational_classes(box,histories,suffixes,cap)
    except TimeoutError:
        return dict(status="UNKNOWN",lower=None,upper=None,certificate=None,reason="feasibility oracle computation cap; eligible universe may be undetermined")
def finite_affine(points,rows):
    return sum(1<<i for i,p in enumerate(points) if pointok(p,rows))
def slab_test(T):
    # M-SLAB only separate labelled adversarial control on witness alphabet.
    N=2*T; M=40*N*N+4*N+4
    points=[(F(k),F(k*k)) for k in range(1,N+1)]
    def historical(j,s):
        first=2*j-1;last=2*j; sig=1-2*s
        # F=4y-4(first+last+sig)x + 4 first last+2 sig(first+last)-1
        c=(-4*(first+last+sig),4); offset=4*first*last+2*sig*(first+last)-1
        return [(c,M-offset),(tuple(-v for v in c),offset)]
    def query(j):
        first=2*j-1;last=2*j
        c=(-8*(first+last),8); offset=8*first*last
        return [(c,1-offset),(tuple(-v for v in c),1+offset)]
    histories=[[finite_affine(points,historical(j,s)) for j,s in enumerate(seq,1)] for seq in product(range(2),repeat=T)]
    suffixes=[finite_affine(points,query(j)) for j in range(1,T+1)]
    r=finite_instance(N,histories,suffixes)
    assert r['status']=='YES_EXACT' and r['lower']==2**T
    known=[finite_instance(N,histories,[q])['upper'] for q in suffixes]
    assert known==[2]*T
    # Explicit changed contract: at most one violated historical task (suffix exact).
    relaxed=[[sum(1<<i for i in range(N) if sum(not (t>>i&1) for t in h)<=1)] for h in histories]
    relaxed_result=finite_instance(N,relaxed,suffixes)
    assert relaxed_result['upper']==1
    return {"T":T,"label":"adversarial_control_M_SLAB_witness_alphabet_not_whole_real_domain","result":r,
            "known_single_suffix_class_counts":known,
            "changed_contract_one_historical_violation_allowed":relaxed_result}
def causal(allowed,requests,trans,start):
    """Complete common-history group; hidden past imposes allowed set, observed
    requests cumulative; same state trajectory shared; all requests adversarial.
    No promise filtering, no protected history revelation. One transition/round.
    Terminal or continuous enforcement at discrete states only."""
    if start not in allowed or any(not r for r in requests):raise ValueError("invalid causal contract")
    @lru_cache(None)
    def win(state,past,step):
        if step==len(requests):return True
        return all(any(nextstate in allowed and all(nextstate in req for req in past+(want,)) and win(nextstate,past+(want,),step+1)
                       for nextstate in trans[state]) for want in requests[step])
    return win(start,(),0)
def causal_certificate(allowed,requests,trans,start,node_cap=100000):
    """Return explicit finite strategy tree or exhaustive counter-status.
    Same declared causal contract; independent verification traverses tree."""
    if start not in allowed or any(not r for r in requests):raise ValueError("invalid causal contract")
    explored=0
    def search(state,past,step):
        nonlocal explored
        explored+=1
        if explored>node_cap:raise TimeoutError
        if step==len(requests):return []
        result=[]
        for want in requests[step]:
            found=False
            for nxt in sorted(trans[state]):
                if nxt not in allowed or not all(nxt in req for req in past+(want,)):continue
                sub=search(nxt,past+(want,),step+1)
                if sub is not None:
                    result.append({"request":sorted(want),"next":nxt,"children":sub});found=True;break
            if not found:return None
        return result
    try:tree=search(start,(),0)
    except TimeoutError:return {"status":"UNKNOWN","policy":None,"explored_nodes":explored}
    if tree is None:return {"status":"NO_CERTIFIED","policy":None,"explored_nodes":explored}
    def check(state,past,step,children):
        if step==len(requests):return not children
        if len(children)!=len(requests[step]):return False
        for want,node in zip(requests[step],children):
            nxt=node['next']
            if sorted(want)!=node['request'] or nxt not in trans[state] or nxt not in allowed or not all(nxt in req for req in past+(want,)):return False
            if not check(nxt,past+(want,),step+1,node['children']):return False
        return True
    assert check(start,(),0,tree)
    return {"status":"YES","policy":tree,"explored_nodes":explored}
def causal_paths(allowed,requests,trans,start):
    # Enumerate complete demand sequences; pack consistent maps over observable
    # demand-history + state prefix. This is separate from recursive AND/OR.
    seqs=list(product(*requests)); lists=[]
    for seq in seqs:
        paths=[]
        def walk(state,prefix,actions,t):
            if t==len(seq):paths.append(actions);return
            for nxt in trans[state]:
                if nxt in allowed and all(nxt in req for req in seq[:t+1]):
                    key=(tuple(seq[:t+1]),prefix)
                    walk(nxt,prefix+(nxt,),actions+((key,nxt),),t+1)
        walk(start,(start,),(),0); lists.append(paths)
    def pack(i,m):
        if i==len(lists):return True
        return any(pack(i+1,{**m,**dict(p)}) for p in lists[i] if all(key not in m or m[key]==val for key,val in p))
    return pack(0,{})
def qualification(a1,a4):
    tests=Counter();report={}
    # Exhaustive fixed finite 3 histories, one suffix all 8 masks, other fixed full.
    # All 8^3*8 scenarios, including empty, no filters.
    N=3; U=7
    for hs in product(range(8),repeat=3):
        for q in range(8):
            histories=[[x] for x in hs]; suf=[q,U]
            z=finite_instance(N,histories,suf); v,_=brute_partition(N,histories,suf)
            assert z['lower']==z['upper']==v;tests['finite_exact_partitions']+=1
            tests['finite_'+z['status']]+=1
    # Structured and ordinary random qualification independently predefined.
    rng=random.Random(7319)
    for i in range(240):
        N=4; histories=[[rng.randrange(16),rng.randrange(16)] for _ in range(5)]
        suf=[rng.randrange(16) for _ in range(3)]
        z=finite_instance(N,histories,suf);v,_=brute_partition(N,histories,suf)
        assert z['lower']==z['upper']==v;tests['random_partitions']+=1
    # Pairwise but collective incompatible (3 pair masks, joint none)
    examples={
     'pairwise_not_collective':(3,[[3],[5],[6]],[7]),
     'singleton':(3,[[1],[2],[4]],[7]),
     'common':(3,[[3],[5],[7]],[7]),
     'nested':(4,[[15],[7],[3]],[15,3]),
     'redundant':(3,[[7,3],[3,3]],[7]),
     'incompatible_old':(2,[[1,2],[3]],[3]),
     'different_futures':(4,[[3],[5]],[6,7]),
     'nonconvex_finite':(4,[[9],[6]],[15]),
     'current_summary':(3,[[3],[5]],[7])}
    for name,(nn,hs,q) in examples.items():
        z=finite_instance(nn,hs,q,summary=[0]*len(hs))
        report[name]=z
    assert report['pairwise_not_collective']['upper']==2 and len(report['pairwise_not_collective']['clique_history_indices'])==1
    assert report['common']['upper']==1 and report['redundant']['upper']==1
    assert report['different_futures']['upper']==2
    # A4 historical path-packing direct reuse on finite one-step hidden groups.
    # A4 requires acquired initial state; supply 0 in all old masks; goals avoid 0.
    for masks in product((3,5,7),repeat=3):
        for goal in (2,4,6):
            olds=[x|1 for x in masks]
            model=dict(H=3,P=1,Q=3,A=3,old=[[bool(x>>i&1) for i in range(3)] for x in olds],
                       goal=[[bool(goal>>i&1) for i in range(3)]],trans=[[[0,1,2] for _ in range(3)]],
                       moveCost=[1,1,1],historyCost=1,sensorCost=1)
            cfg=dict(steps=1,abstractBudget=1,historyReads=0,materialReads=0,historyBits=0,sensorBits=0,
                     visibleQ=True,visibleInitial=True,continuous=True)
            a4.validate_contract(model,cfg)
            worlds=[w for w in a4.concrete_worlds(model) if olds[w[1]]&goal]
            cnt=a4.exact_pack(model,cfg,worlds)
            z=finite_instance(3,[[x] for x in olds],[goal],summary=[0]*3)
            assert (cnt==len(worlds))==z['current_summary_sufficient'];tests['A4_common_one_step']=tests['A4_common_one_step']+1
    # Rationals and real polytope feasibility: exact rational witnesses of compact
    # closed rational affine domain, hence same YES/NO over R and Q only here.
    for d in (1,2,3):
        box=[(F(-1),F(2))]*d
        for i in range(120):
            rows=[(tuple(F(rng.randrange(-3,4),rng.randrange(1,5)) for _ in range(d)),F(rng.randrange(-4,5),rng.randrange(1,5))) for _ in range(4)]
            z=vertex(box,rows);expect=eliminate(box,rows)
            assert (z['status']=='YES')==expect;tests['rational_vertex_FM']+=1
            if d==2: assert clip_oracle(a1,box,rows)==expect;tests['A1_clip_reuse']+=1
    # Exact near-boundary and lower-dimensional / degenerate box cases
    delta=F(1,10**24); rr=[((1,),1),((-1,),-(1+delta))]
    z=vertex([(0,2)],rr);assert z['status']=='NO_CERTIFIED' and not eliminate([(0,2)],rr)
    report['rational_precision_trap']={'result':z,'float_collapses':float(1+delta)==1.0}
    assert vertex([(F(1,3),F(1,3))],[((1,),F(1,3))])['status']=='YES'
    assert vertex([(0,2)],rr,cap=0)['status']=='UNKNOWN'
    report['rational_cap']=vertex([(0,2)],rr,cap=0)
    report['grid_versus_rational']={'grid_mask':finite_affine([(F(0),),(F(1),)], [((1,),F(1,2)),((-1,),-F(1,2))]),
       'rational':vertex([(0,1)],[((1,),F(1,2)),((-1,),-F(1,2))])}
    # Partition cap unknown interval certified independently
    cap=finite_instance(3,[[3],[5],[6]],[7],cap=0)
    assert cap['status']=='UNKNOWN' and cap['lower']<=2<=cap['upper']
    report['partition_cap']=cap
    # Causal example: one irreversible choice when future goal is unknown.
    trans={0:{1,2},1:{1},2:{2}};allowed=frozenset({0,1,2})
    seq=((frozenset({1,2}),),(frozenset({1}),frozenset({2})))
    assert not causal(allowed,seq,trans,0) and not causal_paths(allowed,seq,trans,0)
    assert all(causal(allowed,((seq[0][0],),(last,)),trans,0) for last in seq[1])
    report['causal_known_vs_unknown']={"each_offline":True,"causal":False,"model":"one irreversible move then self-loop"}
    for edges in product(range(8),repeat=3):
        trans={i:set(indices(mask,3)) for i,mask in enumerate(edges)}
        z=causal(allowed,seq,trans,0);w=causal_paths(allowed,seq,trans,0)
        cert=causal_certificate(allowed,seq,trans,0)
        assert z==w==(cert['status']=='YES');tests['causal_two_stage']+=1;tests['causal_'+str(z)]+=1
        tests['verified_causal_policy_or_exhaustive_certificate']+=1
    report['causal_certificates']={'cap':causal_certificate(allowed,seq,{0:{1,2},1:{1},2:{2}},0,node_cap=0),'negative':causal_certificate(allowed,seq,{0:{1,2},1:{1},2:{2}},0),
      'positive':causal_certificate(allowed,seq,{0:{1,2},1:{1,2},2:{1,2}},0)}
    assert report['causal_certificates']['cap']['status']=='UNKNOWN'
    report['mslab']=[slab_test(T) for T in range(1,4)]
    # Nondegenerate rational triangle: every pair of histories intersects, not triple.
    H=[[((1,0),0)],[((0,1),0)],[((-1,-1),-1)]]
    box=[(0,2),(0,2)]
    assert all(vertex(box,H[i]+H[j])['status']=='YES' for i,j in combinations(range(3),2))
    assert vertex(box,sum(H,[]))['status']=='NO_CERTIFIED'
    report['rational_collective']=rational_classes(box,H,[[]])
    assert report['rational_collective']['lower']==2
    report['conditioned_known_state']=conditional_finite(3,[[3],[5],[6]],[7],[0,1,2])
    assert report['conditioned_known_state']['fixed_extra_bits_interval']==[0,0]
    report['rational_partition_cap']=rational_classes(box,H,[[]],cap=0)
    assert report['rational_partition_cap']['status']=='UNKNOWN'
    # Known query prior to encoding may permit less than hidden query.
    report['known_query_vs_unknown']={'unknown':report['different_futures']['upper'],
       'known_query_counts':[finite_instance(4,[[3],[5]],[q])['upper'] for q in [6,7]]}
    # Compare class partition on 1D rational boxes against independent explicit
    # finite landmark set of every interval endpoint, resolving all intersections.
    for _ in range(120):
        intervals=[sorted([F(rng.randrange(7),3),F(rng.randrange(7),3)]) for _ in range(4)]
        Q=[sorted([F(rng.randrange(7),3),F(rng.randrange(7),3)]) for _ in range(2)]
        bands=lambda u:[((1,),u[1]),((-1,),-u[0])]
        HH=[bands(x) for x in intervals];QQ=[bands(x) for x in Q]
        rational=rational_classes([(0,2)],HH,QQ)
        p=[(x,) for x in sorted({F(0),F(2),*(v for it in intervals+Q for v in it)})]
        finite=finite_instance(len(p),[[finite_affine(p,h)] for h in HH],[finite_affine(p,q) for q in QQ])
        assert rational['lower']==rational['upper']==finite['upper'];tests['rational_class_landmark_checks']+=1
    # Mutants are exact wrong answers, compared against independently known control.
    mutant=[]
    def detect(name,wrong,correct):
        assert wrong!=correct;mutant.append({'name':name,'detected':True,'wrong':wrong,'correct':correct})
    # Each erroneous comparator below is an executable controlled alteration
    # of the corresponding semantic rule, evaluated on a witness.
    pairmask=[3,5,6]
    mutant_partition=1 if all(x&y for x,y in combinations(pairmask,2)) else 3
    detect('pairwise_as_collective',mutant_partition,report['pairwise_not_collective']['upper'])
    detect('union_as_intersection',(3|5),(3&5))
    detect('float_boundary',float(1+delta)<=float(1),vertex([(0,2)],rr)['status']=='YES')
    detect('budget_exhaustion_as_NO','NO' if report['partition_cap']['status']=='UNKNOWN' else report['partition_cap']['status'],report['partition_cap']['status'])
    detect('clairvoyant_as_causal',report['causal_known_vs_unknown']['each_offline'],report['causal_known_vs_unknown']['causal'])
    detect('ignore_incompatible_old',len([[1,2],[3]]),len(report['incompatible_old']['eligible']))
    detect('ignore_current_message_count',bits(len(set([0,0,0]))),report['singleton']['additional_fixed_message_bits'][0])
    detect('free_state_in_global_code',report['singleton']['additional_fixed_message_bits'][0],conditional_finite(3,[[1],[2],[4]],[7],[0,1,2])['fixed_extra_bits_interval'][0])
    # Explicit validation invalid start, no hidden future request access.
    try:causal(frozenset({1}),((frozenset({1}),),),{0:{1},1:{1}},0)
    except ValueError:tests['rejected_invalid_start']+=1
    else:raise AssertionError('initial old not acquired')
    try:vertex([(0,2)],[((1.0,),1)])
    except ValueError:tests['rejected_float_input']+=1
    else:raise AssertionError('float silently accepted')
    report['mutations']=mutant
    return {'counts':dict(tests),'controls':report,'qualification_seed':7319,
      'reserved_future':{'seeds':[99271,99272,99273],'executed':False},'python':sys.version.split()[0],
      'status':'qualified_under_declared_finite_and_bounded_rational_contracts'}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--a-ref');arg=ap.parse_args()
    a1,a4=references(arg.a_ref);print(json.dumps(qualification(a1,a4),sort_keys=True,indent=2))
