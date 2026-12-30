"""Reproduce partial comparisons on primary source workbooks (not independent experiments)."""
import argparse,bisect,hashlib,json,math,statistics,itertools
from pathlib import Path
import openpyxl

HASHES={'hu.xlsx':'57bca2ca8634340d56c021edcf17b82a627f5f8bd87c707d148a6d3de7c56007',
        'memory_fig1.xlsx':'2fc3564c22514e5ea87586df9df96e1f898adfc410e6be54aac80b8d9327fa11',
        'memory_fig3.xlsx':'72d1486e3d44f8b8854b90945f76d466b752b667ae33f4570c8a659b2c52eb01'}
def numeric(x):return isinstance(x,(float,int)) and math.isfinite(x)
def read(sheet,columns,skip):
    p={j:[] for j in columns}
    for r in itertools.islice(sheet.values,skip,None):
        for j in columns:
            if numeric(r[j]) and numeric(r[j+1]):p[j].append((r[j],r[j+1]))
    return p
def line_integral(p):
    return sum((y[0]-x[0])*(y[1]+x[1])/2 for x,y in zip(p,p[1:]))
def basic(p):
    return {'n':len(p),'first':p[0],'last':p[-1],'x_min':min(x for x,y in p),'x_max':max(x for x,y in p),
            'strictly_decreasing_steps':sum(y[0]<x[0] for x,y in zip(p,p[1:])),
            'strictly_increasing_steps':sum(y[0]>x[0] for x,y in zip(p,p[1:])),
            'signed_integral_raw_units':line_integral(p)}
def at(p,x):
    assert p[0][0]<=x<=p[-1][0]
    k=bisect.bisect_left(p,(x,-math.inf))
    if p[k][0]==x:return p[k][1]
    lo,hi=p[k-1],p[k];return lo[1]+(hi[1]-lo[1])*(x-lo[0])/(hi[0]-lo[0])
def within(p,lo,hi):
    assert lo<hi and p[0][0]<=lo<=hi<=p[-1][0]
    return [(lo,at(p,lo))]+[r for r in p if lo<r[0]<hi]+[(hi,at(p,hi))]
def compare(p,lo,hi):
    v=within(p,lo,hi)
    return {'force_lo':v[0][1],'force_hi':v[-1][1],'secant_slope':(v[-1][1]-v[0][1])/(hi-lo),'work_channel_raw_Nmm':line_integral(v),
            'work_minus_initial_force_raw_Nmm':line_integral(v)-(hi-lo)*v[0][1]}
def main():
    a=argparse.ArgumentParser();a.add_argument('directory',type=Path);a.add_argument('--out',type=Path);args=a.parse_args()
    result={'sources':{},'hu':{},'chen':{}}
    for name,digest in HASHES.items():
        f=args.directory/name; assert hashlib.sha256(f.read_bytes()).hexdigest()==digest,name
        result['sources'][name]={'sha256':digest,'bytes':f.stat().st_size}
    w=openpyxl.load_workbook(args.directory/'hu.xlsx',data_only=True,read_only=True)
    for sheet,cols,skip in [('Fig. 4b',list(range(0,30,3)),4),('Supplementary Fig. 25',[0,3],3)]:
        s=w[sheet]; h=list(itertools.islice(s.values,skip)); d={}
        for j,p in read(s,cols,skip).items():
            z=basic(p); z['labels']=[r[j] for r in h]; reverse=[x[0]-y[0] for x,y in zip(p,p[1:]) if x[0]>y[0]]; z['reverse_excursion_mm']=sum(reverse); z['max_reverse_step_mm']=max(reverse,default=0)
            z['matched_intervals']={}
            for lo,hi in [(0,5),(0,10),(0,15),(4,6),(30,40),(30,50)]:
                if not reverse and p[0][0]<=lo<hi<=p[-1][0]:z['matched_intervals'][f'{lo}:{hi}']=compare(p,lo,hi)
            d[str(j)]=z
        result['hu'][sheet]=d
    w.close()
    w=openpyxl.load_workbook(args.directory/'memory_fig1.xlsx',data_only=True,read_only=True)
    s=w['fig_1_d']; h=list(itertools.islice(s.values,3));d={}
    for j,p in read(s,[0,2,4,6],3).items():
        z=basic(p);z['labels']=[r[j] for r in h];peak=max(range(len(p)),key=lambda i:p[i][0]);z['peak_x_index']=peak
        up=p[:peak+1]; down=p[peak:][::-1]
        # Require individually monotone branches; do not sort changing paths.
        if z['strictly_decreasing_steps']:
            assert all(x[0]<=y[0] for x,y in zip(up,up[1:]))
            assert all(x[0]<=y[0] for x,y in zip(down,down[1:]))
            z['matched_strain_intervals']={}
            for lo,hi in [(.005,.05),(.005,.1),(.005,.15),(.005,.2),(.005,.25)]:
                if max(up[0][0],down[0][0])<=lo<hi<=min(up[-1][0],down[-1][0]):
                    u=within(up,lo,hi);v=within(down,lo,hi)
                    z['matched_strain_intervals'][str(hi)]={'loading_integral':line_integral(u),'unloading_integral':line_integral(v),
                         'branch_area':line_integral(u)-line_integral(v),'loading_ordinate_at_end':u[-1][1],'unloading_ordinate_at_end':v[-1][1]}
        d[str(j)]=z
    result['chen']['fig_1_d']=d;w.close()
    w=openpyxl.load_workbook(args.directory/'memory_fig3.xlsx',data_only=True,read_only=True)
    # Only inventory of programming data. No electrical input energy without voltage/current co-measurement.
    result['chen']['programming_sheets']={s.title:{'rows':s.max_row,'columns':s.max_column,'header':list(itertools.islice(s.values,2))} for s in w};w.close()
    result['openpyxl']=openpyxl.__version__
    j=json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)+'\n'
    if args.out:args.out.write_text(j)
    else:print(j,end='')
if __name__=='__main__':main()
