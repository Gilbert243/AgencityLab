"""Audit arithmétique de la table 2 de Li et al. 2025, non reproduction des simulations.
Source: https://doi.org/10.1038/s41467-025-57968-3, table 2, expérience de paramétrisation 2.
"""
import csv, json
from pathlib import Path
rows = [
("SEI",10,.83,4.41,44.45,100.,100.,31.52),
("SEI",25,.15,5.74,41.69,100.,100.,31.00),
("SEI",40,.86,3.77,45.86,100.,100.,31.63),
("SEI+dry",10,.87,6.13,36.25,53.57,35.88,16.91),
("SEI+dry",25,.32,4.05,33.84,38.17,32.89,13.78),
("SEI+dry",40,.86,5.77,37.56,44.36,24.45,14.45),
("5 coupled",10,.42,4.49,25.10,37.64,27.02,11.99),
("5 coupled",25,.88,5.50,22.75,20.58,30.94,10.41),
("5 coupled",40,.57,3.68,31.58,34.18,24.64,12.05),
]
cols=["model","temperature_C","SOH","Res","LLI","LAM_NE","LAM_PE","total"]
def report():
    d=[dict(zip(cols,row)) for row in rows]
    result={"source":"Li et al. 2025 DOI 10.1038/s41467-025-57968-3 Table 2", "kind":"arithmetic audit of published values; not raw measurements or rerun"}
    result["mean_SOH_MPE"]={m:round(sum(r["SOH"] for r in d if r["model"]==m)/3,4) for m in sorted(set(r["model"] for r in d))}
    result["sum_weighted_MPE"]={m:round(sum(r["total"] for r in d if r["model"]==m),2) for m in sorted(set(r["model"] for r in d))}
    result["winners"]={str(t):{k:min((r[k],r["model"]) for r in d if r["temperature_C"]==t) for k in cols[2:]} for t in [10,25,40]}
    result["DM_five_vs_two"]=[{"temperature_C":t,"observable":k,"delta_percentage_points":round(next(r[k] for r in d if r["temperature_C"]==t and r["model"]=="5 coupled")-next(r[k] for r in d if r["temperature_C"]==t and r["model"]=="SEI+dry"),2)} for t in [10,25,40] for k in ["LLI","LAM_NE","LAM_PE"]]
    result["number_DM_improved"]=sum(x["delta_percentage_points"]<0 for x in result["DM_five_vs_two"])
    result["SOH_max"]=max(r["SOH"] for r in d)
    assert result["sum_weighted_MPE"]["5 coupled"]==34.45
    assert result["sum_weighted_MPE"]["SEI+dry"]==45.14
    assert result["number_DM_improved"]==8
    return result
if __name__=="__main__":
    p=Path(__file__).parent
    (p/"audit-batterie.json").write_text(json.dumps(report(),indent=2,ensure_ascii=False)+"\n")
    with (p/"table-publiee-batterie.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n");w.writerow(cols);w.writerows(rows)
    print(json.dumps(report(),indent=2))
