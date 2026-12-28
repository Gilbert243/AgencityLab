"""Contrôle transversal des contrats B, résultats bruts en entrée.
Ne remplace pas les oracles indépendants internes ; teste les relations logiques
entre les résultats et les témoins de chaque moteur. Python standard.
"""
import json,sys
from pathlib import Path
from fractions import Fraction
def verify(rail,b3,b4):
    checks={}
    def require(pred,key):
        if not pred: raise AssertionError(key)
        checks[key]=checks.get(key,0)+1
    for r in rail["B1"]+rail["B2"]:
        if "before_costs" not in r:continue
        old=r["before_costs"];new=r["after_costs"];a=set(old);c=set(new)
        require(set(r["lost"])==a-c,"lost")
        require(set(r["opened"])==c-a,"opened")
        require(set(r["preserved"])==a&c,"preserved")
        require(r["cost_change"]=={k:new[k]-old[k] for k in sorted(a&c)},"cost_deltas")
        require(old[r["current"][0]]==0 and new[r["current"][1]]==0,"present_function_zero")
        require(all(0<=v<=r["budget"] for v in list(old.values())+list(new.values())),"bounded_cost")
        require(r["restore_initial_function_cost"]==new.get(r["current"][0]),"restore_function")
        if r["restore_full_initial_state_cost"] is not None:
            require(r["restore_initial_function_cost"] is not None and r["restore_full_initial_state_cost"]>=r["restore_initial_function_cost"],"full_restoration_implies_function")
    a={r["case"]:r for r in rail["B1"]};q={r["case"]:r for r in rail["B2"]}
    same=a["meme-fonction-futurs-differents"]
    require(same["current"][0]==same["current"][1] and set(same["before_costs"])!=set(same["after_costs"]),"same_present_different_future")
    diff=a["fonctions-differentes-futurs-equivalents"]
    require(diff["current"][0]!=diff["current"][1] and set(diff["before_costs"])==set(diff["after_costs"]),"different_present_same_future")
    jam=q["degradation-probabiliste"]
    require(jam["existential_reachability"] and not jam["uniform_guarantee"] and Fraction(jam["optimal_probability"])==Fraction(4,9),"chance_distinction")
    for r in b3["raw"]:
        bounded=r["bounded"]["best"];unbounded=r["unbounded"]["best"]
        require(set(bounded)<=set(unbounded),"bounded_subset")
        for k,v in bounded.items():
            require(v["cost"]<=r["budget"] and v["steps"]<=r["horizon"],"restoration_budget")
            require(v["cost"]>=unbounded[k]["cost"],"unbounded_min")
        if "full_state" in bounded:
            require("role_configuration" in bounded and "serial_configuration" in bounded,"full_configuration_implication")
    named={r["id"]:r for r in b3["raw"]}
    require("service" in named["loss_A_alternate_B"]["bounded"]["best"] and "role_configuration" not in named["loss_A_alternate_B"]["bounded"]["best"],"function_not_configuration")
    require("service" not in named["components_present_cables_lost"]["unbounded"]["best"],"components_not_enough")
    require("service" not in named["loss_A_budget3"]["bounded"]["best"] and "service" in named["loss_A_budget3"]["unbounded"]["best"],"budget_not_impossibility")
    for r in b4["raw"]+b4["generatedRows"]:
        st=r["fast"]["status"] if isinstance(r["fast"],dict) else r["fast"]
        et=r["exact"]["status"] if isinstance(r["exact"],dict) else r["exact"]
        off=r["offline"]["uniform"] if isinstance(r["offline"],dict) else r["offline"]
        require(st==et,"causal_oracles_agree")
        if st=="GUARANTEED":require(off,"guarantee_implies_offline")
        o=r["observation"]; width=r["width"]; cost={"none":0,"continuity":1 if width>2 else 2,"health":2,"global":3}[o]
        require((st=="OBSERVATION_INADMISSIBLE")==(cost>r["contract"]["O"]),"observation_budget")
        pred=r.get("predictionForOrientation0") or {}
        for row in pred.get("rows",[]):
            after=[row["d"] in z["after"] for z in row["actual"]]
            expected="YES" if all(after) else "NO" if not any(after) else "UNKNOWN"
            require(row["certified"]==expected,"prediction_certificate")
            for z in row["actual"]:
                require(set(z["after"])<=set(z["before"]) and not z["opened"],"precommitment_union")
    named={r["id"]:r for r in b4["raw"]}
    require(named["known_hidden_coarse"]["fast"]["status"]=="NO_GUARANTEE" and named["known_hidden_local_exact"]["fast"]["status"]=="GUARANTEED","precision")
    require(named["unknown_future_global"]["offline"]["uniform"] and named["unknown_future_global"]["fast"]["status"]=="NO_GUARANTEE","offline_not_causal")
    require(named["unknown_future_two_keys"]["fast"]["status"]=="GUARANTEED" and named["unknown_future_budget_limited"]["fast"]["status"]=="NO_GUARANTEE","resource_change")
    return {"schema":"B-transversal-v1","checks":checks,"total":sum(checks.values()),"mismatch":0,
            "scope":"Audit de cohérence de trois modèles distincts, pas équivalence physique ni nouvelle recherche."}
if __name__=="__main__":
    if len(sys.argv)!=4:raise SystemExit("Usage: python3 controle.py rail.json b3.json b4.json")
    print(json.dumps(verify(*(json.loads(Path(p).read_text()) for p in sys.argv[1:])),ensure_ascii=False,indent=2))
