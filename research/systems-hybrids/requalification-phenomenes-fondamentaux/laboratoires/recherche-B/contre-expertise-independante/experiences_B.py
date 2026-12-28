"""Recherche B : tests finis independants, sans bibliotheque externe.
Pas de validation physique et aucune originalite scientifique revendiquee.
Commande: python3 experiences_B.py
"""
import json
from collections import deque

N=4
FUNCTION=(0,0,1,1)
EDGES=tuple((i,j) for i in range(N) for j in range(N) if i!=j)

def graph_from_bits(mask):
    graph=[[] for _ in range(N)]
    for k,(u,v) in enumerate(EDGES):
        if mask & (1<<k): graph[u].append(v)
    return tuple(tuple(row) for row in graph)

def bfs(graph,start,budget):
    seen={(start,budget)}
    queue=deque([(start,budget)])
    while queue:
        u,r=queue.popleft()
        if r:
            for v in graph[u]:
                t=(v,r-1)
                if t not in seen:
                    seen.add(t)
                    queue.append(t)
    return {u for u,r in seen}

def paths(graph,start,budget):
    # Independent oracle: complete enumeration without BFS visited-set.
    found={start}
    def visit(u,remaining):
        if remaining:
            for v in graph[u]:
                found.add(v)
                visit(v,remaining-1)
    visit(start,budget)
    return found

def options(graph,start,budget):
    return {FUNCTION[v] for v in bfs(graph,start,budget)}

def restore(graph,start,budget,exact=False):
    # Must visit the alternative function and then return to old function.
    queue=deque([(start,budget,False,(start,))])
    seen={(start,budget,False)}
    while queue:
        u,r,acquired,path=queue.popleft()
        if acquired and (u==start if exact else FUNCTION[u]==FUNCTION[start]):
            return path
        if r:
            for v in graph[u]:
                learned=acquired or FUNCTION[v]!=FUNCTION[start]
                key=(v,r-1,learned)
                if key not in seen:
                    seen.add(key)
                    queue.append((v,r-1,learned,path+(v,)))
    return None

def witnesses():
    # Meta AI: same present and future functions, different restorability.
    g=((3,),(2,),(1,),())
    assert options(g,0,1)==options(g,1,1)=={0,1}
    assert restore(g,0,12) is None
    assert restore(g,1,1) is None
    assert restore(g,1,2)==(1,2,1)
    # New control: same function restored without initial configuration.
    replacement=((2,),(),(1,),())
    assert restore(replacement,0,2)==(0,2,1)
    assert restore(replacement,0,20,exact=True) is None
    # B4: two indistinguishable worlds, two admissible actions L/R.
    # Target function is realized by state 2 only in this separate model.
    responses={"world0":{"L":2,"R":3},"world1":{"L":3,"R":2}}
    worlds=tuple(responses)
    offline=all(any(responses[w][a]==2 for a in ("L","R")) for w in worlds)
    causal=any(all(responses[w][a]==2 for w in worlds) for a in ("L","R"))
    assert offline and not causal
    return {"B1_B2":{"present_same":True,"future_sets_same_at_one_step":True,
                      "restorable_from_0":False,"restorable_from_1_budget_1":False,
                      "restorable_from_1_budget_2":True},
            "B3":{"functional_path":[0,2,1],"returns_to_original_state":False},
            "B4":{"every_world_individually_solvable":offline,
                  "common_action_without_observation":causal,
                  "one_bit_state_identification_suffices":True}}

def census():
    # All 2^12 simple directed graphs (self-loops excluded), no cherry-picking.
    counts={"graphs":0,"oracle_comparisons":0,"budget_monotonicity":0,
            "same_present_same_future":0,"same_present_different_future":0,
            "both_can_reach_other_function":0,"both_restorable":0,
            "one_restorable":0,"neither_restorable":0,
            "edge_removal_monotonicity":0}
    for mask in range(1<<len(EDGES)):
        g=graph_from_bits(mask)
        counts["graphs"]+=1
        signatures={}
        for start in (0,1):
            for r in range(4):
                x=bfs(g,start,r)
                assert x==paths(g,start,r),("oracle divergence",mask,start,r)
                counts["oracle_comparisons"]+=1
                signatures[start,r]={FUNCTION[v] for v in x}
                if r:
                    assert signatures[start,r-1] <= signatures[start,r]
                    counts["budget_monotonicity"]+=1
        field="same_present_same_future" if signatures[0,2]==signatures[1,2] else "same_present_different_future"
        counts[field]+=1
        if 1 in signatures[0,2] and 1 in signatures[1,2]:
            counts["both_can_reach_other_function"]+=1
        k=int(restore(g,0,3) is not None)+int(restore(g,1,3) is not None)
        counts[("neither_restorable","one_restorable","both_restorable")[k]]+=1
        if mask:
            smaller=graph_from_bits(mask & (mask-1))
            assert bfs(smaller,0,3)<=bfs(g,0,3)
            counts["edge_removal_monotonicity"]+=1
    assert counts["graphs"]==4096 and counts["oracle_comparisons"]==32768
    assert counts["both_restorable"]>0 and counts["one_restorable"]>0 and counts["neither_restorable"]>0
    return counts

def adverse_controls():
    # A reversible system can lose one-step options even without consumption:
    # 0 <-> 1 <-> 2 <-> 3, start at 1 versus 2, budget 1.
    line=((1,), (0,2), (1,3), (2,))
    before=bfs(line,1,1)
    after=bfs(line,2,1)
    assert before=={0,1,2} and after=={1,2,3}
    # Partial observation need not hurt if the same action works in all worlds.
    compatible={"world0":{"L":2,"R":3},"world1":{"L":2,"R":3}}
    common=any(all(compatible[w][a]==2 for w in compatible) for a in ("L","R"))
    assert common
    return {"fully_reversible_can_change_finite_horizon_options":True,
            "before_states":sorted(before),"after_states":sorted(after),
            "indistinguishable_worlds_can_admit_common_action":common}

if __name__=="__main__":
    print(json.dumps({"contracts":"finite digraph, unit cost per transition; budgets 0 to 3",
       "witnesses":witnesses(),"exhaustive":census(),"adverse_controls":adverse_controls(),
       "limits":"abstract graphs, no material validation, not evidence of international originality"},
       ensure_ascii=False,sort_keys=True,indent=2))
