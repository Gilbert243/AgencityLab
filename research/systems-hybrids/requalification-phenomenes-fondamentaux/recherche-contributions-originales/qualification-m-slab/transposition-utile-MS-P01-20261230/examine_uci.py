"""Examen exploratoire de données UCI Air Quality (Vito, 2008), non métrologie.
Usage: python examine_uci.py air.zip > resultat.json
L'archive doit être celle de https://archive.ics.uci.edu/static/public/360/air%2Bquality.zip .
Pas de données simulées ni de modification des mesures.
"""
import csv, io, zipfile, sys, json, hashlib, datetime
import numpy as np
import scipy
from scipy.optimize import linprog
from collections import Counter

archive=sys.argv[1]
raw=open(archive,"rb").read()
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    content=z.read("AirQualityUCI.csv")
rows=[]
for row in csv.DictReader(io.StringIO(content.decode("latin1")),delimiter=";"):
    if not row["Date"]:continue
    t=datetime.datetime.strptime(row["Date"]+" "+row["Time"],"%d/%m/%Y %H.%M.%S")
    try:
        y=float(row["CO(GT)"].replace(",","."))
        x=float(row["PT08.S1(CO)"].replace(",","."))
        value=None if x==-200 or y==-200 else ((x-1000)/1000,y)
    except (TypeError,ValueError):
        value=None
    rows.append((t,value))
# Fixed, disjoint blocks in acquisition order. Each contains two historical
# 24-hour rows groups and the real next observed reference/indication pair.
# Do not select based on agreement with M-SLAB.
blocks=[]
skips=Counter()
for start in range(0,len(rows)-48,49):
    block=rows[start:start+49]
    if any((block[i+1][0]-block[i][0]).total_seconds()!=3600 for i in range(48)):
        skips["non_contiguous_hours"]+=1;continue
    a=[v for t,v in block[:24] if v is not None]
    c=[v for t,v in block[24:48] if v is not None]
    q=block[48][1]
    if len(a)<12 or len(c)<12 or q is None:
        skips["missing_or_under_12"]+=1;continue
    blocks.append((start,block[0][0].isoformat(),block[-1][0].isoformat(),a,c,q))
def min_eps(old, query=None, eps_q=None):
    # Variables: slope A, offset C, common maximum historical residual E.
    # Both regression parameters unrestricted, E>=0. Query residual separately bounded.
    mat=[];rhs=[]
    for x,y in old:
        mat += [[x,1,-1],[-x,-1,-1]]
        rhs += [y,-y]
    if query is not None:
        x,y=query
        mat += [[x,1,0],[-x,-1,0]]
        rhs += [y+eps_q,-y+eps_q]
    r=linprog([0,0,1],A_ub=mat,b_ub=rhs,
              bounds=[(None,None),(None,None),(0,None)],method="highs")
    if not r.success:
        raise RuntimeError(r.message)
    violation=max(np.dot(np.array(mat),r.x)-np.array(rhs))
    if violation>1e-7:raise RuntimeError("primal residual too large")
    return float(r.fun),float(violation)
hist_eps=[0.5,1.0,2.0]
query_eps=[0.1,0.5,1.0]
tol=1e-7
counts={f"{eh}/{eq}":Counter() for eh in hist_eps for eq in query_eps}
examples=[]
block_results=[]
solve_count=0;maxviolation=0.0
def solve(*args):
    global solve_count,maxviolation
    e,v=min_eps(*args);solve_count+=1;maxviolation=max(maxviolation,v)
    return e
for start,ts,tq,a,c,q in blocks:
    base=(solve(a),solve(c),solve(a+c))
    result={"row_index_zero_based":start,"start":ts,"query_time":tq,
            "n_A":len(a),"n_B":len(c),
            "historical_minimax":dict(zip(("A","B","union"),base)),
            "with_query":{}}
    for eq in query_eps:
        req=(solve(a,q,eq),solve(c,q,eq),solve(a+c,q,eq))
        result["with_query"][str(eq)]=dict(zip(("A","B","union"),req))
        for eh in hist_eps:
            v=counts[f"{eh}/{eq}"]
            if max(base[:2])>eh+tol:
                v["history_not_individually_feasible"]+=1;continue
            if max(req[:2])>eh+tol:
                v["query_breaks_individual_feasibility"]+=1;continue
            if base[2]>eh+tol:
                v["already_disjoint_before_query"]+=1;continue
            if req[2]>eh+tol:
                v["late_separation"]+=1
                examples.append({"row_index_zero_based":start,"start":ts,"query_time":tq,
                                 "E_h":eh,"E_q":eq,"base":base,"with_query":req,
                                 "extra_hist_min":req[2]-eh})
            else:
                v["common_witness_after_query"]+=1
    block_results.append(result)
out={"dataset":"Vito (2008) Air Quality UCI DOI 10.24432/C59K5F",
     "archive_sha256":hashlib.sha256(raw).hexdigest(),
     "csv_sha256":hashlib.sha256(content).hexdigest(),
     "rows":len(rows),"valid_CO_pairs":sum(v is not None for t,v in rows),
     "blocks_attempted":len(rows)//49,"blocks_admitted":len(blocks),"skips":dict(skips),
     "historical_bounds_mg_m3":hist_eps,"query_bounds_mg_m3":query_eps,
     "solver":f"scipy {scipy.__version__} highs; numpy {np.__version__}",
     "classification_margin_mg_m3":tol,
     "lp_solves":solve_count,"max_primal_violation_mg_m3":maxviolation,
     "counts":{k:dict(v) for k,v in counts.items()},
     "late_separation_examples":examples,
     "per_block":block_results}
print(json.dumps(out,indent=2,allow_nan=False))
