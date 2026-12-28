"""B1/B2: ideal passive patch rail. Standard library; no measurements.
Run Python 3.10+: python3 rail.py
Print raw JSON (including tests). Actions and physics explicitly modelled.
"""
from dataclasses import dataclass, replace
import platform
from itertools import product
from functools import lru_cache
from fractions import Fraction
import json

# Five positions arranged on a rail. Fixed conductive pads:
# positions 0 and 2 wired to terminal A; 1 to B; 3 to C; 4 to D.
PADS = ("A", "B", "A", "C", "D")
ALL = 15
COST = {"left":1, "right":1,"seal":1,"hold":1,"wait":1,"renew":2,
        **{f"clip{i}":2 for i in range(4)}}

@dataclass(frozen=True, order=True)
class State:
    slot: int = 0
    rails: int = ALL # enabled neighbouring rail segments; bit i joins i,i+1
    stock: int = 0 # spare/removable clips available to service/renew
    cycles: int = 8 # remaining permitted slides
    lock: int = 0 # 0 free, 1 temporary hold, 2 permanent seal (model)
    timer: int = 0

@dataclass(frozen=True)
class Model:
    kinds: tuple = ("slide",)
    finite_cycles: bool = False
    cap: int = 8
    policy_deny: tuple = ()
    jam: Fraction = Fraction(0) # conditional probability, hypothetical

def valid(s,m):
    return (0<=s.slot<=4 and 0<=s.rails<=15 and
            0<=s.stock and 0<=s.cycles<=m.cap and
            (s.lock,s.timer) in {(0,0),(1,1),(1,2),(2,0)})

def function(s):
    # Ideal contact: continuity iff wiper occupies pad wired to terminal.
    return PADS[s.slot]

def nominal(s,a,m):
    if a in m.policy_deny:return None
    if a in ("left","right") and "slide" in m.kinds:
        j=s.slot+(1 if a=="right" else -1)
        if (s.lock or not 0<=j<=4 or
            not s.rails&(1<<min(j,s.slot)) or
            (m.finite_cycles and s.cycles==0)):return None
        return replace(s,slot=j,cycles=s.cycles-int(m.finite_cycles))
    if a.startswith("clip") and "clip" in m.kinds:
        i=int(a[4:])
        # Local maintenance socket on either endpoint of this rail segment.
        if s.lock or not s.stock or s.slot not in (i,i+1):return None
        return replace(s,rails=s.rails^(1<<i),stock=s.stock-1)
    if a=="seal" and "seal" in m.kinds and not s.lock:
        return replace(s,lock=2)
    if a=="hold" and "hold" in m.kinds and not s.lock:
        return replace(s,lock=1,timer=2)
    if a=="wait" and s.lock==1 and "hold" in m.kinds:
        return replace(s,lock=int(s.timer>1),timer=s.timer-1)
    if a=="renew" and "renew" in m.kinds and not s.lock and s.stock and s.cycles<m.cap:
        return replace(s,stock=s.stock-1,cycles=m.cap)
    return None

def kernel(s,a,m):
    t=nominal(s,a,m)
    if t is None:return []
    if a in ("left","right") and m.jam:
        # Hypothetical jam after slide; the reached pad remains occupied.
        # Both outcomes consume one cycle if finite_cycles; no physical rates asserted.
        out=[]
        if m.jam<1:out.append((t,1-m.jam))
        out.append((replace(t,lock=2),m.jam))
        return out
    return [(t,Fraction(1))]

def transitions(s,m):
    return [(a,t,p) for a in COST for t,p in kernel(s,a,m)]

# Oracle 1: layered breadth-first search; state-cost labels include elapsed steps.
def oracle(s,m,horizon,budget):
    assert valid(s,m) and horizon>=0 and budget>=0
    frontier={s:0}; all_states={s:0}
    labels=1; edges=0
    for _ in range(horizon):
        new={}
        for u,c in frontier.items():
            for a,t,p in transitions(u,m):
                if c+COST[a]>budget:continue
                edges+=1
                v=c+COST[a]
                if t not in new or v<new[t]:new[t]=v
                if t not in all_states or v<all_states[t]:all_states[t]=v
        frontier=new; labels+=len(new)
    fun={}
    for u,c in all_states.items():
        k=function(u);fun[k]=min(fun.get(k,c),c)
    return all_states,fun,{"labels":labels,"edges":edges}

# Oracle 2: independent direct transition implementation and exhaustive
# enumeration of action sequences (including all positive probability outcomes).
def other_step(s,a,m):
    if a in m.policy_deny:return []
    pos,rails,stock,cycles,lock,timer=tuple(s.__dict__.values())
    res=None
    if a in ("left","right") and "slide" in m.kinds and lock==0:
        nextpos=pos+{"left":-1,"right":1}[a]
        if (0<=nextpos<5 and (rails>>(min(nextpos,pos)))%2 and
            (not m.finite_cycles or cycles>=1)):
            res=State(nextpos,rails,stock,cycles-(1 if m.finite_cycles else 0))
    elif a[:4]=="clip" and "clip" in m.kinds and lock==0 and stock>=1:
        i=int(a[-1])
        if pos==i or pos==i+1:
            res=State(pos,rails^(2**i),stock-1,cycles)
    elif a=="seal" and "seal" in m.kinds and lock==0:
        res=State(pos,rails,stock,cycles,2,0)
    elif a=="hold" and "hold" in m.kinds and lock==0:
        res=State(pos,rails,stock,cycles,1,2)
    elif a=="wait" and lock==1 and "hold" in m.kinds:
        res=State(pos,rails,stock,cycles,1 if timer==2 else 0,timer-1)
    elif a=="renew" and "renew" in m.kinds and lock==0 and stock>=1 and cycles<m.cap:
        res=State(pos,rails,stock-1,m.cap)
    if res is None:return []
    if a in ("left","right") and m.jam>0:
        jammed=State(res.slot,res.rails,res.stock,res.cycles,2,0)
        return ([res] if m.jam!=1 else [])+[jammed]
    return [res]

def enumerate_paths(s,m,horizon,budget):
    states={};nodes=0
    def go(t,h,c):
        nonlocal nodes
        nodes+=1
        states[t]=min(states.get(t,c),c)
        if not h:return
        for a,price in COST.items():
            if c+price<=budget:
                for u in other_step(t,a,m):go(u,h-1,c+price)
    go(s,horizon,0)
    fun={}
    for t,c in states.items():
        k=PADS[t.slot];fun[k]=min(fun.get(k,c),c)
    return states,fun,nodes

# Exact probability: max over action/policy, observed resulting state, no unknown
# parameter inference. Reaching task at any time <= horizon succeeds.
def max_probability(s,m,task,h,budget):
    @lru_cache(None)
    def rec(t,k,c):
        if function(t)==task:return Fraction(1)
        if k==0:return Fraction(0)
        opts=[]
        for a,price in COST.items():
            out=kernel(t,a,m)
            if price<=c and out:
                opts.append(sum(p*rec(u,k-1,c-price) for u,p in out))
        return max(opts,default=Fraction(0))
    return rec(s,h,budget)

# Deterministic sequential causal guarantees. Request learned before action;
# per-request budget restarts, physical resources do not.
def causal(s,m,tasks,rounds,h,budget):
    assert m.jam==0
    @lru_cache(None)
    def win(t,remaining):
        if not remaining:return True
        states,_,_=oracle(t,m,h,budget)
        return all(any(function(u)==d and win(u,remaining-1)
                       for u in states) for d in tasks)
    return win(s,rounds)

# Fully expanded tree comparator for causal decisions, with independent transitions.
def causal_tree(s,m,tasks,rounds,h,budget):
    if not rounds:return True
    states,_,_=enumerate_paths(s,m,h,budget)
    for demand in tasks:
        possible=False
        for u in states:
            if PADS[u.slot]==demand and causal_tree(u,m,tasks,rounds-1,h,budget):
                possible=True;break
        if not possible:return False
    return True

def compare(before,after,m,h,budget):
    S,L,A=oracle(before,m,h,budget); T,R,C=oracle(after,m,h,budget)
    assert (S,L)==enumerate_paths(before,m,h,budget)[:2]
    assert (T,R)==enumerate_paths(after,m,h,budget)[:2]
    return {"before_state":before.__dict__,"after_state":after.__dict__,
            "current":[function(before),function(after)],
            "before_costs":L,"after_costs":R,"before_states":len(S),
            "after_states":len(T),"preserved":sorted(L.keys()&R.keys()),
            "lost":sorted(L.keys()-R.keys()),"opened":sorted(R.keys()-L.keys()),
            "cost_change":{k:R[k]-L[k] for k in sorted(L.keys()&R.keys())},
            "horizon":h,"budget":budget,"states_oracle_work":[A,C],
            "restore_full_initial_state_cost":T.get(before),
            "restore_initial_function_cost":R.get(function(before))}

def run():
    raw={"B1":[],"B2":[],"verification":{},"python":platform.python_version(),"platform":platform.platform()}
    fixed=Model()
    examples = [
      ("preserver",0,"right",1,1),
      ("ouvrir",1,"right",1,1),
      ("fermer",2,"left",1,1),
      ("ouvrir-et-fermer",2,"right",1,1),
      ("cout-sans-perte",0,"right",5,5),
    ]
    for name,pos,a,h,cost in examples:
        s=State(slot=pos);t=nominal(s,a,fixed)
        raw["B1"].append({"case":name,"intervention":a,
                         **compare(s,t,fixed,h,cost)})
    raw["B1"].append({"case":"meme-fonction-futurs-differents","intervention":None,
                      **compare(State(slot=0),State(slot=2),fixed,1,1)})
    raw["B1"].append({"case":"fonctions-differentes-futurs-equivalents","intervention":None,
                      **compare(State(slot=0),State(slot=1),fixed,5,5)})
    # B2 physical wear/reversible vs permanent lock/temporary/policy/renew.
    mech=Model(("slide","clip","seal","hold","renew"),True,3)
    for name,s,a,h,cost,m in [
      ("consommer-et-satisfaire",State(slot=1,cycles=1),"right",2,3,mech),
      ("verrouillage",State(slot=1,cycles=3),"seal",3,5,mech),
      ("temporaire",State(slot=1,cycles=3),"hold",4,5,mech),
      ("renouvellement",State(slot=1,cycles=0,stock=1),"renew",2,3,mech),
      ("ouvrir-topologie",State(slot=1,rails=13,stock=1,cycles=3),"clip1",2,3,mech),
      ("fermer-topologie",State(slot=1,rails=15,stock=1,cycles=3),"clip1",2,3,mech),
    ]:
        t=nominal(s,a,m)
        raw["B2"].append({"case":name,"intervention":a,
                         **compare(s,t,m,h,cost)})
    # Compare the same state under distinct policies (no material alteration).
    s=State(slot=2,cycles=3)
    _,before,_=oracle(s,mech,1,1)
    denied=replace(mech,policy_deny=("right",))
    _,after,_=oracle(s,denied,1,1)
    raw["B2"].append({"case":"politique-versus-matiere","state_unchanged":True,
                       "before":before,"after":after,"lost":sorted(before.keys()-after.keys())})
    # Reversibility at specified time/resource limit instead of absolute status.
    s=State(slot=1,stock=1,cycles=0)
    raw["B2"].append({"case":"budget-versus-impossible",
       "low_budget":oracle(s,mech,2,1)[1],
       "high_budget":oracle(s,mech,2,3)[1]})
    # Jam rate is hypothesized; probability and uniform guarantee distinguished.
    jammed=replace(mech,jam=Fraction(1,3),kinds=("slide",))
    x=State(slot=0,cycles=3)
    p=max_probability(x,jammed,"C",3,3)
    raw["B2"].append({"case":"degradation-probabiliste",
       "hypothetical_jam_probability":"1/3","target":"C","horizon":3,
       "optimal_probability":str(p),"uniform_guarantee":p==1,
       "existential_reachability":"C" in oracle(x,jammed,3,3)[1]})
    # Contract assertions and independent cross-checks.
    a={x["case"]:x for x in raw["B1"]}
    assert not a["preserver"]["lost"] and not a["preserver"]["opened"]
    assert a["ouvrir"]["opened"] and not a["ouvrir"]["lost"]
    assert a["fermer"]["lost"] and not a["fermer"]["opened"]
    assert a["ouvrir-et-fermer"]["lost"] and a["ouvrir-et-fermer"]["opened"]
    assert not a["cout-sans-perte"]["lost"] and any(a["cout-sans-perte"]["cost_change"].values())
    assert a["meme-fonction-futurs-differents"]["current"]==["A","A"]
    assert a["meme-fonction-futurs-differents"]["opened"]
    assert len(set(a["fonctions-differentes-futurs-equivalents"]["current"]))==2
    assert not a["fonctions-differentes-futurs-equivalents"]["lost"]
    assert not a["fonctions-differentes-futurs-equivalents"]["opened"]
    d={x["case"]:x for x in raw["B2"]}
    assert d["verrouillage"]["lost"] and len(d["verrouillage"]["after_costs"])==1
    assert "C" in d["temporaire"]["after_costs"] 
    assert p==Fraction(4,9)
    assert d["consommer-et-satisfaire"]["lost"]==["B"]
    assert d["renouvellement"]["opened"]==["C"]
    assert d["ouvrir-topologie"]["opened"]==["C"]
    assert d["fermer-topologie"]["lost"]==["C"]
    assert d["politique-versus-matiere"]["lost"]==["C"]
    assert d["verrouillage"]["restore_full_initial_state_cost"] is None
    assert d["verrouillage"]["restore_initial_function_cost"]==0
    assert d["temporaire"]["restore_full_initial_state_cost"]==2
    tests=0;pathnodes=0;labels=0;transition_checks=0;resource_checks=0
    for pos,rails,stock,cycles,locktimer in product(range(5),range(16),range(2),range(4),[(0,0),(1,1),(1,2),(2,0)]):
        s=State(pos,rails,stock,cycles,*locktimer)
        for m in (mech,replace(mech,policy_deny=("left",)),jammed):
            assert valid(s,m)
            for a in COST:
                o=kernel(s,a,m)
                assert sorted(t for t,p in o)==sorted(other_step(s,a,m))
                if o:assert sum(p for t,p in o)==1 and all(valid(t,m) for t,p in o)
                for t,prob in o:
                    assert t.stock==s.stock-int(a=="renew" or a.startswith("clip"))
                    expected=(m.cap if a=="renew" else s.cycles-int(a in ("left","right") and m.finite_cycles))
                    assert t.cycles==expected
                    resource_checks+=1
                transition_checks+=1
            for h,c in ((0,0),(2,2),(3,4)):
                x,y,w=oracle(s,m,h,c); X,Y,z=enumerate_paths(s,m,h,c)
                assert (x,y)==(X,Y)
                tests+=1;pathnodes+=z;labels+=w["labels"]
    sensitivity=0
    for pos,rails,cycles in product(range(5),(0,5,10,15),range(4)):
        s=State(pos,rails,1,cycles)
        for h,c in ((0,0),(1,1),(2,2),(3,3)):
            p=oracle(s,mech,h,c)[1]
            later=oracle(s,mech,h+1,c)[1]
            richer=oracle(s,mech,h,c+1)[1]
            assert p.keys()<=later.keys() and p.keys()<=richer.keys()
            assert all(later[k]<=v and richer[k]<=v for k,v in p.items())
            sensitivity+=2
    causal_tests=0
    for pos,rails,stock in product(range(5),(0,5,10,15),range(2)):
        s=State(pos,rails,stock,2)
        for tasks in (("A","B"),("A","C","D")):
            assert causal(s,mech,tasks,2,1,2)==causal_tree(s,mech,tasks,2,1,2)
            causal_tests+=1
    raw["verification"]={"oracle_cases":tests,"path_nodes":pathnodes,
       "layered_labels":labels,"transition_checks":transition_checks,
       "causal_cases":causal_tests,"resource_checks":resource_checks,"sensitivity_cases":sensitivity,"divergences":0,
       "numeric":"integer and exact Fraction, deterministic exhaustive checks"}
    print(json.dumps(raw,indent=2,sort_keys=True))
if __name__=="__main__":run()
