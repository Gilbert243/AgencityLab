"""Exact rational certification of the selected late-separation profiles.
Usage: python certify_examples.py air.zip resultat.json > certificats.json
HiGHS supplies a candidate active basis only. All inequalities and dual
feasibility/equality checks are then independently evaluated with Fraction.
"""
import csv, io, json, sys, zipfile, itertools
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog

archive, result_file = sys.argv[1:3]
with zipfile.ZipFile(archive) as z:
    raw=z.read("AirQualityUCI.csv")
data=[]
for row in csv.DictReader(io.StringIO(raw.decode("latin1")),delimiter=";"):
    if not row["Date"]:continue
    try:
        y=F(row["CO(GT)"].replace(",","."))
        x=F(row["PT08.S1(CO)"].replace(",","."))
        data.append(None if x==-200 or y==-200 else ((x-1000)/1000,y))
    except (TypeError,ValueError,ZeroDivisionError):data.append(None)

def solve3(mat,rhs):
    mat=[list(map(F,row))+[F(r)] for row,r in zip(mat,rhs)]
    for j in range(3):
        p=next((k for k in range(j,3) if mat[k][j]),None)
        if p is None:return None
        mat[j],mat[p]=mat[p],mat[j]
        q=mat[j][j];mat[j]=[v/q for v in mat[j]]
        for k in range(3):
            if k!=j:
                q=mat[k][j];mat[k]=[v-q*w for v,w in zip(mat[k],mat[j])]
    return [r[-1] for r in mat]

def dot(a,c):return sum(x*y for x,y in zip(a,c))
def cert(old, query=None, eq=None, minimize_query=False, eh=None):
    # minimize E>=0; E bounds historical residual unless minimize_query,
    # when history is fixed and E bounds query residual.
    M=[];R=[]
    for x,y in old:
        M.extend(([x,F(1),F(0 if minimize_query else -1)],[-x,F(-1),F(0 if minimize_query else -1)]))
        slack=eh if minimize_query else F(0)
        R.extend((y+slack,-y+slack))
    if query is not None:
        x,y=query
        M.extend(([x,F(1),F(-1 if minimize_query else 0)],[-x,F(-1),F(-1 if minimize_query else 0)]))
        slack=F(0) if minimize_query else eq
        R.extend((y+slack,-y+slack))
    # express E>=0 as inequality so exact dual uses only inequalities
    M.append([F(0),F(0),F(-1)]);R.append(F(0))
    c=[F(0),F(0),F(1)]
    r=linprog([0,0,1],A_ub=np.array(M,dtype=float),b_ub=np.array(R,dtype=float),
              bounds=[(None,None)]*3,method="highs")
    assert r.success,r.message
    support=[i for i,v in enumerate(r.ineqlin.marginals) if abs(v)>1e-8]
    active=[i for i,v in enumerate(r.ineqlin.residual) if abs(v)<1e-7]
    assert set(support)<=set(active) and len(support)<=3,(support,active)
    for extra in itertools.combinations(sorted(set(active)-set(support)),3-len(support)):
        ids=support+list(extra)
        mat=[M[i] for i in ids]
        primal=solve3(mat,[R[i] for i in ids])
        dual=solve3(list(zip(*mat)),c)
        if primal is None or dual is None:continue
        if any(dot(row,primal)>rhs for row,rhs in zip(M,R)):continue
        if any(v>0 for v in dual):continue
        if any(sum(mat[k][j]*dual[k] for k in range(3))!=c[j] for j in range(3)):continue
        if dot(c,primal)!=dot([R[i] for i in ids],dual):continue
        return {"optimum":str(primal[2]),"decimal":float(primal[2]),"primal":[str(v) for v in primal],
                "dual_active_inequality_zero_based":ids,"dual":[str(v) for v in dual],
                "num_inequalities":len(M),"exact_checks":"PASS"}
    raise RuntimeError("No verified exact primal-dual active basis")
res=json.load(open(result_file))
out=[]
for example in res["late_separation_examples"]:
    start=example["row_index_zero_based"]
    a=[v for v in data[start:start+24] if v is not None]
    c=[v for v in data[start+24:start+48] if v is not None]
    q=data[start+48]
    eh,eq=F(str(example["E_h"])),F(str(example["E_q"]))
    ctl={"old_union":cert(a+c),"A_query":cert(a,q,eq),
         "B_query":cert(c,q,eq),"union_query":cert(a+c,q,eq),
         "union_fix_history_min_query":cert(a+c,q,minimize_query=True,eh=eh)}
    assert F(ctl["old_union"]["optimum"])<=eh
    assert F(ctl["A_query"]["optimum"])<=eh and F(ctl["B_query"]["optimum"])<=eh
    assert F(ctl["union_query"]["optimum"])>eh
    assert F(ctl["union_fix_history_min_query"]["optimum"])>eq
    out.append({"index":start,"E_h":str(eh),"E_q":str(eq),"query":[str(v) for v in q],
                "certificates":ctl,
                "extra_historical": str(F(ctl["union_query"]["optimum"])-eh),
                "extra_final": str(F(ctl["union_fix_history_min_query"]["optimum"])-eq)})
print(json.dumps({"profiles":len(out),"exact_lp_certificates":5*len(out),"divergences":0,"cases":out},indent=2))
