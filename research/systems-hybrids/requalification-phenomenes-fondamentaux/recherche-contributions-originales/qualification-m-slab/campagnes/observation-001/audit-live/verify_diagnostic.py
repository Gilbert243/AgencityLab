"""Independent post-observation checks; no import/call of L2 or diagnostic.mjs."""
from pathlib import Path
from collections import Counter, defaultdict
import hashlib, json, sys

src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "L2-diagnostic.json"
raw = src.read_bytes()
doc = json.loads(raw)
expected_policies = {"params","summary","region","redundant","limited","approx","full","archive","archive-limited","adaptive"}
checks = Counter()
denom = defaultdict(Counter)
sums = {}
pairs = {}
seen = set()
def check(ok, kind):
    checks[kind] += 1
    if not ok: raise AssertionError(kind)
def sat(q, task):
    return task["lo"] <= sum(x*y for x,y in zip(q,task["a"])) <= task["hi"]
def storage(row,K):
    state=row["retainedAfter"]
    policy=row["policy"]
    aux=0; ext=0
    if policy=="params":
        check(state=={"kind":"params"},"params_state")
    elif policy.startswith("archive"):
        ext=5+32*state["recordsStored"]
        check(set(state)=={"kind","recordsStored"},"archive_state")
        before=row["retainedBefore"]["recordsStored"]
        reads=min(before,2) if policy=="archive-limited" else before
        check(row["cost"]["archiveReadBits"]==5+32*reads,"archive_read_bits")
        check(row["cost"]["archiveWriteBits"]==37,"archive_write_bits")
    elif policy=="region": aux=K*K
    elif policy=="approx": aux=((K+1)//2)**2
    elif policy=="adaptive":
        aux=2+(K*K if state["mode"]=="region" else 5+32*len(state["records"]))
    else: aux=5+32*len(state["records"])
    qbits=2*(K-1).bit_length()
    check(row["memory"]["qBits"]==qbits,"qbits")
    check(row["memory"]["auxAfter"]==aux,"auxbits")
    check(row["memory"]["localAfter"]==qbits+aux,"localbits")
    check(row["memory"]["externalAfter"]==ext,"externalbits")
    if row["eligible"] and row["budget"] is not None:
        check(qbits+aux<=row["budget"],"eligible_budget")

for traces in doc["rows"]:
    first, second = traces
    p,ks,ss,ds,hs,axs = second["scenario"].split("-")
    K,s,d,H,axis=map(int,(ks,ss,ds,hs,axs))
    policy=second["policy"]; budget=second["budget"]
    key=(K,s,d,H,axis,policy,budget)
    check(key not in seen,"unique")
    seen.add(key)
    check(p=="matched" and K in (6,8,10,12) and s in (2,3) and d in (1,2,3) and H in (d,d-1) and axis in (0,1) and policy in expected_policies and budget in (None,64,128),"scenario_domain")
    old={"a":[1,0] if axis==0 else [0,1],"lo":s,"hi":s}
    new={"a":[1,1],"lo":2*s+d,"hi":2*s+d}
    q0=[s,s]; target=[s,s+d] if axis==0 else [s+d,s]
    check(first["task"]==old and first["qBefore"]==q0 and first["qAfter"]==q0 and first["H"]==0 and second["task"]==new and second["qBefore"]==q0 and second["H"]==H,"matched_inputs")
    check(first["cap"]==second["cap"]==2*K and target[0] <= K and target[1] <= K,"material_nonbinding")
    for i,row in enumerate(traces):
        check(row["round"]==i and row["scenario"]==second["scenario"] and row["policy"]==policy and row["budget"]==budget and row["continuousContract"],"row_identity")
        hist=[] if i==0 else [old]
        req=old if i==0 else new
        start=q0
        path=row["path"]
        check(path[0]==start and path[-1]==row["qAfter"],"path_endpoints")
        check(len(path)-1<=row["H"] and len(path)-1==row["writes"],"path_horizon")
        check(all(1<=u<=K and 1<=v<=K and u+v<=2*K for u,v in path),"path_domain")
        check(all(sum(abs(x-y) for x,y in zip(a,b))==1 for a,b in zip(path,path[1:])), "path_atomic")
        end=path[-1]
        old_true=all(sat(end,t) for t in hist)
        new_true=sat(end,req)
        cont=all(sat(q,t) for q in path for t in hist)
        check(row["oldSAT"]==row["oldRealized"]==old_true and row["newSAT"]==row["newRealized"]==new_true and row["joint"]==(old_true and new_true) and row["continuous"]==cont and row["materialFeasible"] and row["validPath"],"truth")
        grid=[(u,v) for u in range(1,K+1) for v in range(1,K+1)]
        nold=sum(all(sat(q,t) for t in hist) for q in grid)
        nnew=sum(sat(q,req) for q in grid)
        joint=sum(all(sat(q,t) for t in hist) and sat(q,req) for q in grid)
        minwrites=0 if i==0 else d
        expected="YES" if minwrites<=row["H"] else "NO"
        for name in ("oracleTerminal","oracleContinuous"):
            oracle=row[name]
            check((oracle["staticCount"],oracle["oldCount"],oracle["newCount"])==(joint,nold,nnew),"oracle_cardinalities")
            check(oracle["status"]==expected and oracle["minWrites"]==(minwrites if expected=="YES" else None),"analytic_oracle")
            w=oracle["witness"]
            if expected=="YES":
                check(w[0]==q0 and w[-1]==(q0 if i==0 else target) and len(w)-1==minwrites,"oracle_witness")
                check(all(1<=u<=K and 1<=v<=K for u,v in w) and all(sum(abs(x-y) for x,y in zip(u,v))==1 for u,v in zip(w,w[1:])),"oracle_witness_edges")
                check(all(sat(w[-1],t) for t in hist+[req]),"oracle_witness_truth")
                if name=="oracleContinuous": check(all(sat(q,t) for q in w for t in hist),"oracle_witness_cont")
            else: check(w is None,"oracle_no_witness")
        storage(row,K)
    regime="adequate" if H==d else "short"
    sk=f"{policy}|{'unbounded' if budget is None else budget}|{regime}"
    denom[sk]["total"]+=1
    denom[sk][second["status"]]+=1
    if second["eligible"]:
        denom[sk]["eligible"]+=1
        denom[sk]["joint"]+=int(second["joint"])
        check(second["status"]=="OK","eligible_status")
        z=sums.setdefault(sk,{"n":0,"joint":0,"continuous":0,"oracleNo":0,"localMax":0,"externalMax":0,"reads":0})
        z["n"]+=1; z["joint"]+=int(second["joint"]); z["continuous"]+=int(second["joint"] and second["continuous"])
        z["oracleNo"]+=int(H<d)
        z["localMax"]=max(z["localMax"],second["memory"]["localAfter"])
        z["externalMax"]=max(z["externalMax"],second["memory"]["externalAfter"])
        z["reads"]+=second["cost"]["archiveReadBits"]
    else:
        check(second["status"] in ("OVERFLOW","INELIGIBLE"),"ineligible_status")
    if policy in ("params","approx"):
        pairs.setdefault((K,s,d,H,policy,budget),{})[axis]=second
check(len(seen)==2880,"full_factorial")
check(sums==doc["summary"],"summary_recomputed")
for (K,s,d,H,policy,budget), pair in pairs.items():
    check(set(pair)=={0,1},"paired_cases")
    x,y=pair[0],pair[1]
    if policy=="params":
        check(x["retainedBefore"]==y["retainedBefore"]=={"kind":"params"} and x["qBefore"]==y["qBefore"] and x["task"]==y["task"],"indistinguishable_params")
        check(x["path"]==y["path"],"identical_params_response")
        check(int(x["joint"])+int(y["joint"])==(1 if H==d else 0),"params_pair_success")
    elif H==d:
        check(x["retainedBefore"]!=y["retainedBefore"],"approx_axis_masks_distinct")
        check(x["joint"] and y["joint"]==(s==2),"approx_specific_pattern")
report={"input_sha256":hashlib.sha256(raw).hexdigest(),"rows":len(seen),"round_records":2*len(seen),"checks":sum(checks.values()),"check_families":dict(checks),"groups_including_ineligible":{k:dict(v) for k,v in sorted(denom.items())}}
print(json.dumps(report,indent=2,sort_keys=True))
