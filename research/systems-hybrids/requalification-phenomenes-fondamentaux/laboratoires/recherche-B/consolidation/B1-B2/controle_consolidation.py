"""Qualification only; does not sample physical devices or launch research.
Independent oracle: DFS with other_step; historical oracle: layered search.
Predeclared complete finite population P; no pruning by results.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "dot/B1-possibilites-futures"))
from rail import *
from collections import Counter
import sys
from pathlib import Path

HCS=((1,1),(2,2),(3,4))
MECH=Model(("slide","clip","seal","hold","renew"),True,3)
MODELS=(MECH,replace(MECH,policy_deny=("left",)),
        replace(MECH,jam=Fraction(1,3),kinds=("slide",)))
def stage(s,m,h,c):
    S,F,_=oracle(s,m,h,c)
    SS,FF,_=enumerate_paths(s,m,h,c)
    assert (S,F)==(SS,FF)
    return S,F

def classify():
    """Each example isolates one cause; negative, neutral, positive are controls."""
    r={}
    # No intervention: neutral by identity, and still multiple alternatives.
    s=State(slot=1,cycles=3)
    S,F=stage(s,MECH,3,5)
    r["neutral_identity"]={"functions":F,"states":len(S),"simultaneous":[function(s)]}
    # Reversible slide (no consumption) but refreshed horizon changes alternatives.
    m=Model(); s=State(slot=2)
    t=nominal(s,"right",m)
    _,F=stage(s,m,1,1)
    _,G=stage(t,m,1,1)
    _,R=stage(t,m,0,0)
    r["reversible"]={"before":F,"fresh_after":G,"remaining_after":R,
        "fresh_open":sorted(G.keys()-F.keys()),"fresh_lost":sorted(F.keys()-G.keys()),
        "global_open":sorted(R.keys()-F.keys()),"actual_return":stage(t,m,1,1)[0].get(s)}
    assert G.keys()-F.keys() and F.keys()-G.keys() and R.keys()<=F.keys()
    assert r["reversible"]["actual_return"]==1
    # permanent within the model, not absolute physics
    s=State(slot=1,cycles=3)
    t=nominal(s,"seal",MECH)
    assert not transitions(t,MECH)
    r["structural_model_lock"]={"before":s.__dict__,"after":t.__dict__,
        "after_actions":[],"current_preserved":function(t)==function(s),
        "finite_contract_return":stage(t,MECH,20,20)[0].get(s)}
    # temporary lock has explicit release path 2 waits; no other action while held
    t=nominal(s,"hold",MECH)
    assert all(a=="wait" for a,_,_ in transitions(t,MECH))
    u=nominal(t,"wait",MECH); v=nominal(u,"wait",MECH)
    assert v==s
    r["temporary"]={"after":t.__dict__,"restore_cost_H1":stage(t,MECH,1,1)[0].get(s),
        "restore_cost_H2":stage(t,MECH,2,2)[0].get(s),
        "after_H1":stage(t,MECH,1,1)[1],"after_H4":stage(t,MECH,4,5)[1]}
    # Pure budget/horizon limitation (same state/model)
    s=State(slot=1,stock=1,cycles=0)
    r["budget"] = {"same_state":s.__dict__, "low":stage(s,MECH,2,1)[1],
        "high":stage(s,MECH,2,3)[1]}
    assert "C" not in r["budget"]["low"] and "A" in r["budget"]["high"]
    # Consumption: stock is not spontaneously created (renew costs one)
    s=State(slot=1,stock=1,cycles=0)
    t=nominal(s,"renew",MECH)
    assert t.stock==0 and t.cycles==MECH.cap
    r["consumed_resource"]={"before":s.__dict__,"after":t.__dict__,
        "exact_state_return_impossible_in_model":True,"invariant":"stock never increases",
        "function_retained":function(t)==function(s)}
    # Material topology vs policy. With no stock disabled edge cannot be restored.
    s=State(slot=1,rails=15,stock=1,cycles=3)
    t=nominal(s,"clip1",MECH)
    assert t.stock==0 and t.rails==13
    assert all(q.rails==t.rails for q in stage(t,MECH,6,12)[0])
    r["material_topology"]={"state":t.__dict__,"missing_edge":1,"fresh_reach":stage(t,MECH,4,8)[1],
        "after_replacement_given_new_stock":stage(replace(t,stock=1),MECH,4,8)[1],
        "conditional_invariant":"stock=0 forbids clip/renew; rails cannot change"}
    # same material state, change external policy; no supposedly irreversible physical loss
    s=State(slot=2,cycles=3)
    denied=replace(MECH,policy_deny=("right",))
    r["policy"]={"state_same":True,"allowed":stage(s,MECH,1,1)[1],"denied":stage(s,denied,1,1)[1],
                 "restore_by_policy_change":stage(s,MECH,1,1)[1]}
    assert r["policy"]["allowed"]==r["policy"]["restore_by_policy_change"]
    # Zero jam and certain jam controls; positive probability is not guarantee.
    for q in (Fraction(0),Fraction(1,3),Fraction(1)):
        m=replace(MECH,jam=q,kinds=("slide",))
        p=max_probability(State(slot=0,cycles=3),m,"C",3,3)
        assert p==(1-q)**2
        r[f"jam_{q}"]={"hypothesis":str(q),"p":str(p),"possible":p>0,"guaranteed":p==1}
    # distinct alternatives; one cursor cannot simultaneously occupy A and B
    s=State(slot=0,cycles=3)
    allstates,F=stage(s,MECH,3,5)
    simultaneous={tuple([function(t)]) for t in allstates}
    assert len(F)>1 and all(len(x)==1 for x in simultaneous)
    r["alternatives_not_simultaneous"]={"all_functions":F,"sets_of_simultaneous":sorted(simultaneous)}
    return r

def global_check():
    # Population exactly as historical: 5 slots ×16 rail masks ×2 stock ×4 cycles ×4 locks.
    # For each prefix from all models and HCS, compare BOTH oracles on before and after,
    # with global budget/time remaining, even in hypothetical jam outcomes.
    n=0; agg=Counter(); fresh_only=Counter(); inverse=Counter()
    for pos,rails,stock,cycles,locktimer in product(range(5),range(16),range(2),range(4),[(0,0),(1,1),(1,2),(2,0)]):
        s=State(pos,rails,stock,cycles,*locktimer)
        for m in MODELS:
            for h,c in HCS:
                S,F=stage(s,m,h,c)
                for a,u,p in transitions(s,m):
                    if COST[a]>c:continue
                    T,G=stage(u,m,h-1,c-COST[a])
                    assert T.keys()<=S.keys() and G.keys()<=F.keys()
                    assert all(S[v]<=COST[a]+v_cost for v,v_cost in T.items())
                    assert all(F[f]<=COST[a]+w for f,w in G.items())
                    # Fresh horizon: potentially opens/losses; still distinct experiment.
                    _,fresh=stage(u,m,h,c)
                    op,lo=fresh.keys()-F.keys(),F.keys()-fresh.keys()
                    category=("both" if op and lo else "open" if op else "loss" if lo else "same")
                    agg[category]+=1
                    fresh_only["fresh_opening_prefixes"]+=bool(op)
                    fresh_only["global_opening_prefixes"]+=bool(G.keys()-F.keys())
                    inverse["global_no_extra_state_prefixes"]+=1
                    n+=1
    assert sum(agg.values())==n and fresh_only["global_opening_prefixes"]==0
    return {"prefix_checks":n,"fresh_categories":dict(agg),"opens":dict(fresh_only),"state_inclusions":dict(inverse)}

def mutations():
    # Compare three corrupted versions to independent unmodified oracle on known witness.
    # Mutation does not change historical file: each wrong result computed explicitly.
    m=MECH
    out=[]
    s=State(slot=1,cycles=0)
    correct=stage(s,m,1,1)[1]; wrong=stage(s,replace(m,finite_cycles=False),1,1)[1]
    out.append(("ignore_cycles",correct,wrong))
    s=State(slot=2,cycles=3); denied=replace(m,policy_deny=("right",))
    out.append(("ignore_policy",stage(s,denied,1,1)[1],stage(s,m,1,1)[1]))
    s=State(slot=1,cycles=3); t=nominal(s,"hold",m)
    out.append(("skip_waits",stage(t,m,1,1)[1],stage(replace(t,lock=0,timer=0),m,1,1)[1]))
    s=State(slot=2); fixed=Model()
    t=nominal(s,"right",fixed)
    out.append(("renew_global_budget",stage(t,fixed,0,0)[1],stage(t,fixed,1,1)[1]))
    s=State(slot=1,rails=13,cycles=3)
    # First witness is intentionally neutral at function level: both neighbouring
    # pads are A. Preserve this discovery instead of miscalling it a failure.
    S,F=stage(s,m,1,1); T,G=stage(replace(s,rails=15),m,1,1)
    neutral={"mutation":"ignore_missing_segment_at_alias","function_detected":F!=G,
             "position_detected":{q.slot for q in S}!={q.slot for q in T},
             "correct_functions":F,"mutant_functions":G,
             "correct_positions":sorted({q.slot for q in S}),"mutant_positions":sorted({q.slot for q in T})}
    assert not neutral["function_detected"] and neutral["position_detected"]
    s=State(slot=2,rails=13,cycles=3)
    out.append(("ignore_missing_segment",stage(s,m,1,1)[1],stage(replace(s,rails=15),m,1,1)[1]))
    res=[{"mutation":label,"correct":a,"mutant":z,"detected":a!=z} for label,a,z in out]
    assert all(x["detected"] for x in res)
    return {"detected_function_mutations":res,"neutral_alias":neutral}


def probability_independent(s,m,demand,h,budget):
    # Direct recursive enumeration; independent transition function; independent
    # weights determined by explicit jam outcome state. No cached Bellman values.
    if PADS[s.slot]==demand:return Fraction(1)
    if h==0:return Fraction(0)
    vals=[Fraction(0)]
    for a,c in COST.items():
        if c>budget:continue
        outcomes=other_step(s,a,m)
        if not outcomes:continue
        if a in ("left","right") and m.jam:
            weights=[m.jam if t.lock==2 else 1-m.jam for t in outcomes]
        else:weights=[Fraction(1)]*len(outcomes)
        assert sum(weights)==1
        vals.append(sum(w*probability_independent(t,m,demand,h-1,budget-c)
                        for w,t in zip(weights,outcomes)))
    return max(vals)

def probability_checks():
    n=0
    for pos,rails,cycles,q,task,h in product(range(5),(0,5,10,15),range(4),(Fraction(0),Fraction(1,3),Fraction(1)),sorted(set(PADS)),range(4)):
        s=State(pos,rails,0,cycles)
        m=replace(MECH,jam=q,kinds=("slide",))
        assert max_probability(s,m,task,h,h)==probability_independent(s,m,task,h,h)
        n+=1
    return n

def main():
    raw={"population": "fixed cartesian enumeration; all admissible prefix outcomes","horizon_budget_pairs":HCS,
        "classifications":classify(),"global_vs_fresh":global_check(),
        "mutation_controls":mutations(),"independent_probability_cases":probability_checks(),"physical_measurement":False,
        "platform":platform.platform(),"python":platform.python_version()}
    print(json.dumps(raw,indent=2,sort_keys=True))
if __name__=="__main__":main()
