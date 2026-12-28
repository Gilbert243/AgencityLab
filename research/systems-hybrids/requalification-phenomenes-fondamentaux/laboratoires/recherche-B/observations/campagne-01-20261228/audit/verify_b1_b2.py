"""Independent tuple-state oracle; does not import the qualified rail engine.
Usage: python verify_b1_b2.py ../B1-B2/observations-B1-B2.json
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from hashlib import sha256
from heapq import heappop, heappush
from pathlib import Path
import json, sys

PAD = "ABACD"
KEYS = ("slot", "rails", "stock", "cycles", "lock", "timer")

def state(d):
    return tuple(d[k] for k in KEYS)

def mechanics(d):
    return frozenset(d["kinds"]), d["finite_cycles"], d["cap"], frozenset(d["policy_deny"])

def actions(s, m):
    p, rails, stock, cycles, lock, timer = s
    kinds, finite, cap, denied = m
    if lock == 2:
        return ()
    if lock == 1:
        if "hold" in kinds and "wait" not in denied:
            return (("wait", 1, (p, rails, stock, cycles, 1 if timer == 2 else 0, timer-1)),)
        return ()
    out=[]
    if "slide" in kinds and (not finite or cycles):
        for action, q in (("left", p-1), ("right", p+1)):
            if action not in denied and 0 <= q <= 4 and (rails // (2**min(p,q))) % 2:
                out.append((action, 1, (q,rails,stock,cycles-int(finite),0,0)))
    if stock:
        if "clip" in kinds:
            for edge in (p-1,p):
                if 0 <= edge < 4 and f"clip{edge}" not in denied:
                    out.append((f"clip{edge}",2,(p,rails ^ 2**edge,stock-1,cycles,0,0)))
        if "renew" in kinds and cycles < cap and "renew" not in denied:
            out.append(("renew",2,(p,rails,stock-1,cap,0,0)))
    if "seal" in kinds and "seal" not in denied:
        out.append(("seal",1,(p,rails,stock,cycles,2,0)))
    if "hold" in kinds and "hold" not in denied:
        out.append(("hold",1,(p,rails,stock,cycles,1,2)))
    return tuple(out)

@cache
def reachable(s, m, H, C):
    # Dijkstra over depth-augmented state, not historical frontier code.
    q = [(0,0,s,())]; best={(0,s):0}; cheapest={}; witness={}
    while q:
        cost, depth, t, trace = heappop(q)
        if cost != best[depth,t]: continue
        f = PAD[t[0]]
        if f not in cheapest:
            cheapest[f] = cost
            witness[f] = trace
        if depth == H: continue
        for a, price, u in actions(t,m):
            new=cost+price
            if new <= C and new < best.get((depth+1,u), C+1):
                best[depth+1,u]=new
                heappush(q,(new,depth+1,u,trace+(a,)))
    return frozenset(t for _,t in best), cheapest, witness

@cache
def causal(s,m,H,C,n):
    if n==0: return True
    S,_,_=reachable(s,m,H,C)
    return all(any(PAD[t[0]]==d and causal(t,m,H,C,n-1) for t in S) for d in sorted(set(PAD)))

@cache
def probability(s,m,H,C,q,target):
    if PAD[s[0]]==target: return Fraction(1)
    if H == 0: return Fraction(0)
    vals=[Fraction(0)]
    for a,price,u in actions(s,m):
        if price>C: continue
        if a in ("left","right"):
            stopped=(*u[:4],2,0)
            vals.append((1-q)*probability(u,m,H-1,C-price,q,target)+q*probability(stopped,m,H-1,C-price,q,target))
        else:
            vals.append(probability(u,m,H-1,C-price,q,target))
    return max(vals)

def add_resources(s, stock=0, cycles=0, cap=4):
    return (*s[:2],s[2]+stock,min(cap,s[3]+cycles),*s[4:])

filename=Path(sys.argv[1])
data=json.loads(filename.read_text())
summary=defaultdict(Counter)
synergies=[]
horizon_pairs=[]
errors=[]
for r in data["B1"]:
    s, t, prev=map(state,(r["initial"],r["state"],r["previous"]))
    m=mechanics(r["model"]); H,C=r["H"],r["C"]; k=r["step"]; pc=r["prefix_cost"]
    split=r["split"]; ct=summary[split]
    before=reachable(s,m,H,C)[1]; after=reachable(t,m,H,C)[1]; prev_opt=reachable(prev,m,H,C)[1]
    assert before==r["before"] and after==r["after"] and prev_opt==r["previous_options"],r
    assert any(a==r["a"] and v==t for a,_,v in actions(prev,m)),r
    lost=set(before)-set(after); opened=set(after)-set(before)
    assert sorted(lost)==r["lost"] and sorted(opened)==r["opened"],r
    assert r["current"]==[PAD[prev[0]],PAD[t[0]]],r
    ct["prefix_contracts"]+=1; ct["loss"]+=bool(lost); ct["opening_fresh"]+=bool(opened)
    same=PAD[prev[0]]==PAD[t[0]]
    ct["same_present_loses_options"]+=same and bool(set(prev_opt)-set(after))
    ct["same_present_opens_options"]+=same and bool(set(after)-set(prev_opt))
    ct["same_present_same_set_cost_change"]+=same and set(prev_opt)==set(after) and prev_opt!=after
    if k<=H and pc<=C:
        glob=reachable(t,m,H-k,C-pc)[1]; assert glob==r["global"]
        assert set(glob)<=set(before) and all(pc+glob[f]>=before[f] for f in glob)
        ct["global_prefix_controls"]+=1
        if opened and len(horizon_pairs)<6:
            horizon_pairs.append({"split":split,"j":r["j"],"H":H,"C":C,"prefix_step":k,"prefix_cost":pc,
                "before":before,"after_fresh":after,"after_global":glob,"opened_only_fresh":sorted(opened),
                "initial":r["initial"],"state":r["state"],"action":r["a"],"model":r["model"]})
    else: assert r["global"] is None
    # Raw prior external comparison counts are not represented in this independent Dijkstra.
for r in data["causal_controls"]:
    s,m=state(r["s"]),mechanics(r["model"]); H,C=r["H"],r["C"]
    wins=[causal(s,m,H,C,n) for n in (1,2,3)]
    assert wins==r["causal"],r
    ct=summary[r["split"]];ct["all_functions_single"]+=1;ct["all_functions_not_guaranteed_3_rounds"]+=not wins[-1]

for r in data["B2"]:
    s,m=state(r["state"]),mechanics(r["model"]); H,C=r["H"],r["C"]
    release=(*m[:3],frozenset())
    versions={"actual":(s,m),"extra_stock":(add_resources(s,stock=1,cap=m[2]),m),
              "extra_cycle":(add_resources(s,cycles=1,cap=m[2]),m),"policy_release":(s,release),
              "extra_both":(add_resources(s,stock=1,cycles=1,cap=m[2]),m)}
    ff={k:reachable(t,mm,H,C)[1] for k,(t,mm) in versions.items()}
    assert ff==r["matched"],r
    ct=summary[r["split"]];ct["resource_matched_contracts"]+=1
    for treatment,name in (("extra_stock","stock_opens"),("extra_cycle","cycles_open"),("policy_release","policy_opens")):
        assert set(ff["actual"])<=set(ff[treatment])
        ct[name]+=bool(set(ff[treatment])-set(ff["actual"]))
    assert set(ff["extra_stock"])|set(ff["extra_cycle"])<=set(ff["extra_both"])
    plus=set(ff["extra_both"])-(set(ff["extra_stock"])|set(ff["extra_cycle"]))
    ct["synergy_stock_cycles"]+=bool(plus)
    if plus:
        t,mm=versions["extra_both"]
        synergies.append({"split":r["split"],"j":r["j"],"H":H,"C":C,"state":r["state"],"model":r["model"],
            "gains":{f:{"cost":ff["extra_both"][f],"witness":reachable(t,mm,H,C)[2][f]} for f in sorted(plus)}})
    for f in sorted(set(PAD)):
        qs=[Fraction(q) for q in data["config"]["jam_probs"]]
        vals=[probability(s,m,H,C,q,f) for q in qs]
        listed=[Fraction(r["probabilities"][str(q)][f]) for q in qs]
        assert vals==listed and vals==sorted(vals,reverse=True),r
        ct["probability_monotone_controls"]+=1
        ct["existential_but_not_certain_q1_5"]+=0<vals[1]<1

for split,ct in summary.items():
    for key,count in ct.items():
        assert count==data["summary"][split][key],(split,key,count,data["summary"][split][key])
result={"raw_sha256":sha256(filename.read_bytes()).hexdigest(),"B1_rows":len(data["B1"]),"B2_rows":len(data["B2"]),
        "causal_rows":len(data["causal_controls"]),"exact_probability_values":len(data["B2"])*4*4,
        "independently_recomputed_summary":{k:dict(v) for k,v in summary.items()},
        "synergy_witnesses":synergies,"fresh_horizon_witnesses":horizon_pairs,
        "Dijkstra_cache":str(reachable.cache_info()),"bellman_cache":str(probability.cache_info()),"divergences":errors}
print(json.dumps(result,indent=2))
