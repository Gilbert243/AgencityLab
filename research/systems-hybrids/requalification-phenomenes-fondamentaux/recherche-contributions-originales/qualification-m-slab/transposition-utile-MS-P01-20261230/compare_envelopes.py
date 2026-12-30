"""Classical exact polygon retention baseline for the seven late-separation profiles.
Usage: python compare_envelopes.py air.zip resultat.json > enveloppes.json
Coordinates are rational; no timing/energy or device-RAM inference.
"""
import csv, io, json, sys, zipfile
from fractions import Fraction as F
with zipfile.ZipFile(sys.argv[1]) as z:
    raw=z.read("AirQualityUCI.csv")
data=[]
for row in csv.DictReader(io.StringIO(raw.decode("latin1")),delimiter=";"):
    if not row["Date"]:continue
    try:
        y=F(row["CO(GT)"].replace(",","."))
        x=F(row["PT08.S1(CO)"].replace(",","."))
        data.append(None if x==-200 or y==-200 else ((x-1000)/1000,y))
    except (TypeError,ValueError,ZeroDivisionError):data.append(None)

def clip(poly,x,y,s,err):
    def f(p):return s*(x*p[0]+p[1]-y)-err
    out=[]
    for a,c in zip(poly,poly[1:]+poly[:1]):
        u,v=f(a),f(c)
        if u<=0:out.append(a)
        if (u<0<v) or (v<0<u):
            t=u/(u-v)
            out.append((a[0]+t*(c[0]-a[0]),a[1]+t*(c[1]-a[1])))
    clean=[]
    for p in out:
        if not clean or clean[-1]!=p:clean.append(p)
    if len(clean)>1 and clean[0]==clean[-1]:clean.pop()
    return clean
def polytope(rows,err):
    x,y=rows[0];u,v=next(r for r in rows if r[0]!=x)
    p=[]
    for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]:
        r=y+s*err;w=v+t*err;a=(w-r)/(u-x);p.append((a,r-x*a))
    peak=len(p)
    for xx,yy in rows:
        for sign in [-1,1]:
            p=clip(p,xx,yy,sign,err)
            peak=max(peak,len(p))
    return p,peak
def size(v):return len(json.dumps(v,separators=(",",":"),ensure_ascii=True).encode("ascii"))
def enc(p):return [[str(a),str(c)] for a,c in p]
res=json.load(open(sys.argv[2])); report=[]
for example in res["late_separation_examples"]:
    k=example["row_index_zero_based"];err=F(str(example["E_h"]));eq=F(str(example["E_q"]))
    a=[v for v in data[k:k+24] if v is not None]; c=[v for v in data[k+24:k+48] if v is not None];q=data[k+48]
    row={"index":k,"historical_bound":str(err),"final_bound":str(eq),"comparators":{}}
    for label,rows in [("A",a),("B",c),("union",a+c)]:
        p,peak=polytope(rows,err)
        before=len(p)
        for s in [-1,1]:p=clip(p,*q,s,eq)
        after=len(p)
        # Size proxies: exact rational archive vs final vertex list of the
        # feasible polygon (before query); no headers/provenance/allocator.
        p0,_=polytope(rows,err)
        assert before>0,"Each old system feasible"
        assert (after>0)==(label!="union"),(k,label,before,after)
        row["comparators"][label]={"historical_records":len(rows),"raw_strip_inequalities":2*len(rows),
                                   "vertices_before_query":before,"peak_vertices_after_initial_pair":peak,
                                   "vertices_after_query":after,"archive_json_bytes":size(enc(rows)),
                                   "vertex_json_bytes":size(enc(p0))}
    report.append(row)
print(json.dumps({"profiles":len(report),"exact_polygon_checks":3*len(report),"divergences":0,
                  "cases":report},indent=2))
