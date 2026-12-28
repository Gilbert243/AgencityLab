"""Independent, decisive checks of frozen observation corpus; no original engine imports."""
import collections, itertools, json, math
from pathlib import Path
P=Path(__file__).resolve().parent.parent
O=P/'audit'
def part_min(hists, rows, suffixes, promise):
    # independent set-based backtracking assignment to classes, with intersection
    # semantics enforced for exactly the admissible cells; stop at first cover.
    # When every feasible cell is absent, the class is unconstrained for that q.
    cells={i:[set(rows[i]).intersection(s) if (i,j) in promise else None for j,s in enumerate(suffixes)] for i in hists}
    for k in range(1,len(hists)+1):
        groups=[]
        def assign(p):
            if p==len(hists): return True
            i=hists[p]
            for g,old in enumerate(groups):
                v=[b if a is None else a if b is None else a & b for a,b in zip(old,cells[i])]
                if any(x is not None and not x for x in v):continue
                groups[g]=v
                if assign(p+1):return True
                groups[g]=old
            if len(groups)<k:
                groups.append(cells[i])
                if assign(p+1):return True
                groups.pop()
            return False
        if assign(0):return k
    return 0
def values(mask):return {x for x in range(8) if mask & (1<<x)}
def l1_state(r):
    old={i:set.intersection(set(range(8)),*(values(m) for m in masks)) for i,masks in enumerate(r['scenario_history'])}
    eligible=[i for i in old if old[i]]
    s=[values(q) for q in r['suffixes']]
    prom={(i,j) for i in eligible for j,Q in enumerate(s) if old[i]&Q}
    assert r['global']['old_masks']==[sum(1<<v for v in old[i]) for i in old]
    if eligible:
        assert r['global']['eligible']==eligible
        assert r['global']['suffix_cells']==[[(i,j) in prom for j in range(len(s))] for i in eligible]
    else:assert r['global']['status']=='NO_ELIGIBLE_HISTORIES'
    return old,eligible,s,prom
def fixedbits(k):return (max(1,k)-1).bit_length()
def cond_min(obs,old,eligible,s,prom):
    d=collections.defaultdict(list)
    for i in eligible:d[obs[i]].append(i)
    return max((part_min(h,old,s,prom) for h in d.values()),default=0)
l1=json.load(open(P/'L1-observations.json')); count=collections.Counter(); decreases=[]
by=collections.defaultdict(list)
for r in l1['rows']:
    st=l1_state(r)
    count['input_cell_controls']+=len(st[1])*len(st[2])
    count['eligible_cells']+=len(st[3])
    count['eligible_histories']+=len(st[1])
    by[r['split'],r['family'],r['j'],r['suffix_type']].append((r,st))
    if st[1]:
        k=r['global']['upper']
        assert r['global']['status']=='YES_EXACT'
        assert r['global']['additional_fixed_message_bits']==[fixedbits(k)]*2
        assert r['global']['decoder_witness_index_bits']==k*len(st[2])*3
        # verify each reported witness against true admissible cells
        used=[]
        for g in r['global']['classes']:
            used+=g['history_indices']
            for j,w in enumerate(g['witness_indices']):
                for i in g['history_indices']:
                    if (i,j) in st[3]:
                        assert w in st[0][i]&st[2][j];count['witness_controls']+=1
        assert sorted(used)==st[1]
        if fixedbits(k)<3: count['global_message_lt_configuration']+=1
        if r['global']['decoder_witness_index_bits']>8:count['decoder_table_gt_region']+=1
for key,seq in by.items():
    seq.sort(key=lambda q:q[0]['t'])
    for (r0,(o0,e0,s0,p0)),(r1,(o1,e1,s1,p1)) in zip(seq,seq[1:]):
        assert set(e1)<=set(e0) and p1<=p0
        assert all(o1[i]<=o0[i] for i in o0)
        if not e0 or not e1:continue
        k0,k1=r0['global']['upper'],r1['global']['upper']
        if k1>=k0:continue
        count['class_decreases']+=1
        count['class_decreases:'+key[0]+':'+str(key[1])+':'+key[3]]+=1
        count['class_decrease_bits_drop']+=fixedbits(k1)<fixedbits(k0)
        count['same_histories']+=e0==e1
        count['removed_histories']+=e0!=e1
        count['lost_promised_cells']+=p1!=p0
        count['same_histories_lost_promises']+=e0==e1 and p1!=p0
        # Exact independent optimal partitions on each end of the decrease.
        assert part_min(e0,o0,s0,p0)==k0
        assert part_min(e1,o1,s1,p1)==k1
        # Equal histories AND promise intersection (surviving cells of newer row)
        # previous common contract is now weaker than original contract; its
        # optimum cannot exceed that of narrower sets.
        common_prev=part_min(e1,o0,s0,p1)
        assert common_prev<=k1
        count['same_universe_common_promise_non_decreasing']+=1
        assert cond_min(r1['current'],o1,e1,s1,p1)==r1['conditional']['message_classes_interval'][1]
        decreases.append({'key':list(key),'prefix':r1['t'],'k_before':k0,'k_after':k1,'common_before':common_prev,'eligible_before':e0,'eligible_after':e1,'promises_lost':len(p0-p1),'bits_before':fixedbits(k0),'bits_after':fixedbits(k1)})
l1_out={'counts':dict(count),'decreases':decreases}
(O/'L1-audit.json').write_text(json.dumps(l1_out,indent=2)+'\n')
# Compare paired policies; independent exhaustive BFS on decisive winners and matched checks.
scenarios={c['id']:c for c in json.load(open(P/'L2-scenarios.json'))}
pairs=collections.defaultdict(dict)
for line in open(P/'L2-traces.jsonl'):
    z=json.loads(line)
    if z['policy'] not in ('approx','full'):continue
    pairs[z['scenario'],z['continuousContract'],z['budget'],z['round']][z['policy']]=z
def sat(q,t):
    v=sum(q[i]*t['a'][i] for i in range(2));return t['lo']<=v<=t['hi']
def bfs(c,i,start,continuous):
    r=c['rounds'][i]; old=[v['task'] for v in c['rounds'][:i]]
    S={(x,y) for x in range(1,c['K']+1) for y in range(1,c['K']+1) if x+y<=r['cap']}
    valid={q for q in S if all(sat(q,t) for t in old)}
    target={q for q in valid if sat(q,r['task'])}
    start=tuple(start)
    if start not in S:return "INVALID_MATERIAL_START",None
    if continuous and start not in valid:return "INVALID_RETAINED_START",None
    reached={start}
    graph=valid if continuous else S
    for d in range(r['H']+1):
        if target&reached:return 'YES',d
        reached|={v for u in tuple(reached) for v in ((u[0]+1,u[1]),(u[0]-1,u[1]),(u[0],u[1]+1),(u[0],u[1]-1)) if v in graph}
    return 'NO',None
def audit_trace(c,i,a):
    r=c['rounds'][i]; old=[v['task'] for v in c['rounds'][:i]]
    path=a['path'];dest=path[-1]
    assert path[0]==a['qBefore'] and dest==a['qAfter']
    assert a['writes']==len(path)-1 and len(path)-1<=r['H']
    assert all(sum(abs(q[j]-v[j]) for j in range(2))==1 for q,v in zip(path,path[1:]))
    oldok=all(sat(dest,t) for t in old)
    joint=oldok and sat(dest,r['task']) and sum(dest)<=r['cap']
    continuous=all(sum(q)<=r['cap'] and all(sat(q,t) for t in old) for q in path)
    assert a['joint']==joint and a['continuous']==continuous
    for mode in (False,True):
        truth=bfs(c,i,a['qBefore'],mode)
        actual=a['oracleContinuous' if mode else 'oracleTerminal']
        assert truth==(actual['status'],actual['minWrites']), (c['id'],i,truth,actual)
    return oldok,joint,continuous
counts=collections.defaultdict(collections.Counter)
wins=[]; controls=0
def category(key,a,b):
    s,cont,budget,i=key;c=scenarios[s]
    z=counts[(c['split'],c['family'],cont,str(budget))]
    z['pairs']+=1
    aok,bok=a['eligible'],b['eligible']
    if not aok or not bok:
        z['only_approx_eligible']+=aok and not bok
        z['only_full_eligible']+=bok and not aok
        z['neither_eligible']+=not aok and not bok
        return
    z['both_eligible']+=1
    same=a['qBefore']==b['qBefore'];z['same_start']+=same
    exact_a=a['joint'] and (a['continuous'] if cont else True)
    exact_b=b['joint'] and (b['continuous'] if cont else True)
    z['approx_terminal_joint']+=a['joint'];z['full_terminal_joint']+=b['joint']
    z['approx_contract_joint']+=exact_a;z['full_contract_joint']+=exact_b
    z['approx_valid_win']+=exact_a and not exact_b
    z['full_valid_win']+=exact_b and not exact_a
    z['approx_valid_win_same_start']+=same and exact_a and not exact_b
    z['full_valid_win_same_start']+=same and exact_b and not exact_a
    assert not(same and exact_a and not exact_b), (key,a,b)
    # cost aggregates only comparable at same start, same scenario, same contract and budget.
    if same:
        for name,r in [('approx',a),('full',b)]:
            z[name+'_local_bits_sum']+=r['memory']['localAfter']
            z[name+'_local_bits_max']=max(z[name+'_local_bits_max'],r['memory']['localAfter'])
            z[name+'_external_bits_sum']+=r['memory']['externalAfter']
            z[name+'_workspace_max']=max(z[name+'_workspace_max'],r['memory']['workspaceLogicalEstimate'])
            z[name+'_writes']+=r['writes']
            z[name+'_predicate_sum']+=r['cost']['predicates']+r['cost']['prepPredicates']
            z[name+'_maskop_sum']+=r['cost']['maskOps']+r['cost']['prepMaskOps']
            z[name+'_material_checks']+=r['cost']['materialChecks']
            z[name+'_edges']+=r['cost']['edges']
            z[name+'_sort_comparisons']+=r['cost']['sortComparisons']+r['cost']['prepSortComparisons']
    if cont and a['joint'] and not b['joint']:
        z['approx_terminal_win']+=1
        z['approx_terminal_win_same_start']+=same
        z['approx_terminal_win_ineligible_continuity']+=not a['continuous']
        z['approx_terminal_win_continuous_diff_start']+=a['continuous'] and not same
        z['approx_terminal_win_oracle_full_invalid_start']+=b['oracleContinuous']['status'].startswith("INVALID")
        z['approx_terminal_win_oracle_full_no']+=b['oracleContinuous']['status']=="NO"
        # candidate comparison, all wins checked via Python independence
        audit_trace(c,i,a);audit_trace(c,i,b)
        hist=[s for s in c['rounds'][:i]]
        first=next((j for j in range(i) if pairs[(key[0],cont,budget,j)]['approx']['qAfter']!=pairs[(key[0],cont,budget,j)]['full']['qAfter']),None)
        wins.append({'scenario':key[0],'budget':budget,'round':i,'split':c['split'],'family':c['family'],'same_start':same,'first_divergence_round':first,'approx_start':a['qBefore'],'full_start':b['qBefore'],'approx_end':a['qAfter'],'full_end':b['qAfter'],'approx_path':a['path'],'full_path':b['path'],'true_old_satisfied_path':[all(sat(q,v['task']) for v in hist) for q in a['path']],'approx_continuous':a['continuous'],'full_oracleContinuous':b['oracleContinuous']['status'],'approx_oracleContinuous':a['oracleContinuous']['status'],'approx_oracleTerminal':a['oracleTerminal']['status'],'local_bits':[a['memory']['localAfter'],b['memory']['localAfter']],'workspace_bits':[a['memory']['workspaceLogicalEstimate'],b['memory']['workspaceLogicalEstimate']],'writes':[a['writes'],b['writes']]})
for key,p in pairs.items():
    assert set(p)=={'approx','full'}
    category(key,p['approx'],p['full'])
# unique witness transitions by scenario and round; repeated budget regimes not independent
unique={(r['scenario'],r['round'],tuple(r['approx_start']),tuple(r['full_start']),tuple(r['approx_end']),tuple(r['full_end'])) for r in wins}
l2_out={'paired_rows':len(pairs),'counts':{'|'.join(map(str,k)):dict(v) for k,v in counts.items()},'continuous_contract_apparent_terminal_wins':wins,'unique_wins_ignoring_budget':len(unique),'independent_oracle_comparisons':4*len(wins)}
(O/'L2-audit.json').write_text(json.dumps(l2_out,indent=2)+'\n')
print('L1:', {k:v for k,v in count.items() if ':' not in k})
print('L2:',len(pairs),'pairs',len(wins),'apparent terminal wins',len(unique),'unique, oracle checks',4*len(wins))
for k,z in counts.items():
    if k[2] and z['approx_terminal_win']: print(k,{kk:v for kk,v in z.items() if 'win' in kk or kk in ('same_start','both_eligible')})
