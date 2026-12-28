"""Instrument de qualification A — deux ensembles de ressorts parallèles, charges imposées.
Python 3 standard, calcul rationnel. Aucune mesure physique. Sans infrastructure.
Exécuter python3 ressorts.py > ressorts.json.
"""
from fractions import Fraction as F
from itertools import product
from collections import deque
import json

def deflections(state, forces=(1,1), stiffness=1):
    if min(state)<=0 or stiffness<=0: raise ValueError("positive stiffness")
    return tuple(F(f,stiffness*n) for f,n in zip(forces,state))

def states(limit, stock):
    return [q for q in product(range(1,limit+1),repeat=2) if sum(q)<=stock]

def neighbours(q, limit, stock, mode):
    # unit costs count changes in installed modules, not time, force or energy.
    vectors=[(1,0),(-1,0),(0,1),(0,-1)]
    if mode=="synchronized":
        vectors+= [(1,1),(-1,-1),(1,-1),(-1,1)]
    if mode=="transfer-only":
        vectors=[(1,-1),(-1,1)]
    for v in vectors:
        n=tuple(x+d for x,d in zip(q,v))
        if min(n)>=1 and max(n)<=limit and sum(n)<=stock:
            yield n,sum(map(abs,v))

def solve(initial, limit, stock, old, new, mode, H, W, continuous):
    if not old(initial): return {"status":"INVALID_INITIAL"}
    # Include resource spent and time; shortest events by BFS. No unbounded graph.
    es={(initial,0,0):None}; todo=deque(es)
    while todo:
        q,h,w=todo.popleft()
        if old(q) and new(q):
            root=(q,h,w); trace=[]
            while root is not None:
                trace.append(root); root=es[root]
            trace.reverse()
            return {"status":"YES","events":h,"writes":w,"trace":[list(z[0]) for z in trace],
                    "retained_vertices":all(old(z[0]) for z in trace),"explored":len(es)}
        if h==H: continue
        for n,cost in neighbours(q,limit,stock,mode):
            if w+cost>W or (continuous and not old(n)): continue
            z=(n,h+1,w+cost)
            if z not in es: es[z]=(q,h,w);todo.append(z)
    return {"status":"NO","explored":len(es)}

def independent_paths(initial,limit,stock,old,new,mode,H,W,continuous):
    # Enumerate time-unrolled candidate tuples from the full legal state set, deriving
    # action conditions separately, no call to neighbours/solve. No pruning by visit.
    if not old(initial): return "INVALID_INITIAL"
    S=states(limit,stock)
    R=[(initial,0)]
    for h in range(H+1):
        if any(old(q) and new(q) for q,w in R): return "YES"
        if h==H: break
        X=[]
        for q,w in R:
            for n in S:
                d=tuple(y-x for x,y in zip(q,n));m=sum(map(abs,d))
                legal=(m==1 if mode=="local" else (max(map(abs,d))==1 and m>0 if mode=="synchronized" else m==2 and sum(d)==0 and max(map(abs,d))==1))
                if legal and w+m<=W and (not continuous or old(n)):
                    X.append((n,w+m))
        R=X
    return "NO"

def main():
    # Raw data: all cases retained; no fitting. Old functions fixed before tests.
    old_hold=lambda q:deflections(q)[0]<=F(1,2)
    new_hold=lambda q:deflections(q)[1]<=F(1,2)
    eq=lambda q:deflections(q)[0]==deflections(q)[1]
    new_two=lambda q:max(deflections(q))<=F(1,2)
    cases=[
      ("budget_conflict",3,(2,1),old_hold,new_hold,"local",3,4,False,"NO"),
      ("budget_slack",4,(2,1),old_hold,new_hold,"local",1,1,True,"YES"),
      ("no_change_needed",4,(2,2),old_hold,new_hold,"local",0,0,True,"YES"),
      ("budget_nominal_but_transfer_restriction",4,(2,1),old_hold,new_hold,"transfer-only",3,6,False,"NO"),
      ("local_terminal",4,(1,1),eq,new_two,"local",2,2,False,"YES"),
      ("local_continuous",4,(1,1),eq,new_two,"local",2,2,True,"NO"),
      ("synchronized_equal_stiffness",4,(1,1),eq,new_two,"synchronized",1,2,True,"YES"),
      ("coordinated_but_insufficient_writes",4,(1,1),eq,new_two,"synchronized",1,1,True,"NO"),
      ("invalid_initial",4,(1,1),old_hold,new_hold,"local",2,2,False,"INVALID_INITIAL")]
    rows=[]
    for name,R,q,old,new,mode,H,W,continuous,expected in cases:
        common=[x for x in states(4,R) if old(x) and new(x)]
        result=solve(q,4,R,old,new,mode,H,W,continuous)
        check=independent_paths(q,4,R,old,new,mode,H,W,continuous)
        assert result["status"]==check==expected,(name,result,check)
        rows.append({"id":name,"stock":R,"start":q,"mode":mode,"H":H,"W":W,"continuous_vertices":continuous,"joint_states":common,"expected":expected,"result":result,"independent":check})
    # Sensitivity independent of case selection: all stock 2..6, horizon 0..3,
    # modes, write budgets 0..4, with old equal deflection and new both <=1/2.
    property_count=0
    for R,mode,H,W,cont in product(range(2,7),("local","synchronized","transfer-only"),range(4),range(5),(True,False)):
        q=(1,1)
        v=solve(q,4,R,eq,new_two,mode,H,W,cont)["status"]
        w=independent_paths(q,4,R,eq,new_two,mode,H,W,cont)
        assert v==w,(R,mode,H,W,cont,v,w);property_count+=1
    # Equilibrium and ideal stored elastic energy (not transformation work)
    balance=0
    for q in states(4,6):
        z=deflections(q)
        assert all(F(n)*x==1 for n,x in zip(q,z))
        assert all(F(n)*x*x/2==F(1,2*n) for n,x in zip(q,z));balance+=1
    # A4 past requirement hidden; q=(2,2), now exactly three installed modules.
    worlds=(0,1);actions=((1,2),(2,1))
    truth=lambda world,target:target[world]>=2 and sum(target)==3
    assert all(any(truth(w,a) for a in actions) for w in worlds)
    no_history=[a for a in actions if all(truth(w,a) for w in worlds)]
    known=[p for p in product(actions,repeat=2) if all(truth(w,p[w]) for w in worlds)]
    assert not no_history and len(known)==1
    # At ideal synchronized fractional activation, q1=q2=1+t -> z1=z2,
    # equality holds for all t in [0,1] analytically. Check exact sample.
    for j in range(11):
        t=F(j,10); q=(F(1)+t,F(1)+t)
        z1,z2=deflections(q)
        assert q[0]*z1==1 and q[1]*z2==1 and z1==z2 and sum(q)<=4
        assert (max(z1,z2)<=F(1,2))==(j==10)
    return {"model":"parallel-springs-static-ideal-v1","rows":rows,"exhaustive_cross_checks":property_count,"equilibrium_energy_balance_states":balance,
            "information":{"worlds":2,"actions":2,"common_policy_count":len(no_history),"history_conditioned_policies":len(known),"note":"One bit distinguishes the histories, not the total controller memory."},
            "physical_validation":False}
if __name__=="__main__":
    print(json.dumps(main(),ensure_ascii=False,indent=2))
