"""Reanalysis of four source-data workbooks, not raw experimental trajectories."""
import argparse,hashlib,json,math,statistics
from pathlib import Path
import openpyxl

DIGESTS={
1:'28c14b4516c0bb6c1451d01e6f462f93480bbeff94b1950f35900f5cf1c435a9',
2:'f5f01ba19b762d8c3a3bf30f826f44cdabea45a6ec574f3213e3dfc7d3b63e6c',
3:'e3b3a732476f12988dd10437ae68853bbb36b9ef48a23979f361498c2a1b51ee',
4:'e3d8b965443b3a964f53a155803a62bcda09b3512863b3fa8a8a7f8205f11388'}
def numeric(x): return isinstance(x,(int,float)) and math.isfinite(x)
def series(rows,*cols):
    out=[tuple(r[i] for i in (0,*cols)) for r in rows if all(numeric(r[i]) for i in (0,*cols))]
    assert all(p[0]<q[0] for p,q in zip(out,out[1:])), 'Non-increasing time'
    return out
def integral(a,h,absolute=False):
    z=0.
    for (t,x),(u,y) in zip(a,a[1:]):
        if t>=h: break
        v=min(u,h); yy=x+(y-x)*(v-t)/(u-t)
        if absolute and x*yy<0:
            zero=t+(v-t)*abs(x)/(abs(x)+abs(yy))
            z+=((zero-t)*abs(x)+(v-zero)*abs(yy))/2
        else: z+=(v-t)*((abs(x)+abs(yy)) if absolute else (x+yy))/2
    return z
def differences(rows,i,j): return [(t,x-y) for t,x,y in series(rows,i,j)]
def stats(a):
    return {'n':len(a),'time_range':[a[0][0],a[-1][0]],'max':max(a,key=lambda x:x[1]), 'min':min(a,key=lambda x:x[1]),
            'integrals':{str(h):{'signed':integral(a,h),'absolute':integral(a,h,True)} for h in (.1,.5,1,2,5,10,30,100,300) if h<=a[-1][0]}}
def main():
    p=argparse.ArgumentParser();p.add_argument('directory',type=Path); p.add_argument('--out',type=Path); args=p.parse_args()
    sheets={}; details={}
    for k,dig in DIGESTS.items():
        file=args.directory/f'muruga_fig{k}.xlsx'; assert hashlib.sha256(file.read_bytes()).hexdigest()==dig,f'Source mismatch: {file}'
        w=openpyxl.load_workbook(file,read_only=True,data_only=True)
        details[str(k)]={'sha256':dig,'bytes':file.stat().st_size,'sheets':{}}
        for s in w:
            rr=list(s.values); sheets[s.title]=rr[1:]
            details[str(k)]['sheets'][s.title]={'headers':rr[0],'rows':len(rr)-1,'numeric_first_column':sum(numeric(r[0]) for r in rr[1:])}
        w.close()
    result={'sources':details}
    result['fig1_column_sums']=[sum(r[i] for r in sheets['Equilibrium_dist'] if numeric(r[i])) for i in range(1,8)]
    result['energy_pair_contrasts']={s:{'00_minus_10':stats(differences(sheets[s],1,3)),'01_minus_11':stats(differences(sheets[s],2,4))} for s in ('Figure_2a','Figure_2b')}
    result['information_contrasts']={name:stats(differences(sheets[s],i,j)) for name,s,i,j in [('01','Figure_3a',1,2),('11','Figure_3a',3,4),('00','Figure_3b',1,2),('10','Figure_3b',3,4),('weighted','Figure_3c',1,2)]}
    weights=dict(zip(('00','01','10','11'),result['fig1_column_sums'][-4:]))
    p1={name:dict(differences(sheets[s],i,j)) for name,s,i,j in [('01','Figure_3a',1,2),('11','Figure_3a',3,4),('00','Figure_3b',1,2),('10','Figure_3b',3,4)]}
    pw=dict(differences(sheets['Figure_3c'],1,2))
    residual=[pw[t]-sum(weights[n]*p1[n][t] for n in weights) for t in sorted(pw.keys()&p1['00'].keys()&p1['01'].keys()&p1['10'].keys()&p1['11'].keys())]
    result['fig1_weight_candidate_vs_fig3c']={'weights':weights, 'n':len(residual),'max_abs_residual':max(map(abs,residual)), 'rms_residual':math.sqrt(statistics.mean(x*x for x in residual))}
    result['order_parameter']=[{'delta':t,'total':a,'parts':(c,d,e,f),'sum_error':a-c-d-e-f,'abs_sum':sum(map(abs,(c,d,e,f)))} for t,a,c,d,e,f in series(sheets['Figure_3d'],1,2,3,4,5)]
    result['work_curves']={}
    for s in ('Figure_4a','Figure_4b','Inset_4b','Inset_4a'):
        result['work_curves'][s]={}
        for j in ((1,3,5,7) if s!='Inset_4a' else (1,)):
            vals=series(sheets[s],j)
            result['work_curves'][s][str(j)]={'n':len(vals),'max':max(vals,key=lambda x:x[1]),'min':min(vals,key=lambda x:x[1])}
    labels=('00','01','10','11')
    result['normalized_absolute_ratios']={}
    for label,j in zip(labels,(1,3,5,7)):
        a=dict(series(sheets['Figure_4b'],j)); c=dict(series(sheets['Inset_4b'],j))
        ratios=[a[t]/c[t] for t in a.keys()&c.keys() if abs(c[t])>1e-10]
        result['normalized_absolute_ratios'][label]={'n':len(ratios),'median':statistics.median(ratios),'stdev':statistics.stdev(ratios)}
    ref=dict(series(sheets['Figure_4a'],5))
    result['fig4a_delta1_comparison']={}
    for s in ('Figure_4b','Inset_4b'):
        result['fig4a_delta1_comparison'][s]={}
        for label,j in zip(labels,(1,3,5,7)):
            a=dict(series(sheets[s],j)); diff=[abs(ref[t]-a[t]) for t in ref.keys()&a.keys()]
            result['fig4a_delta1_comparison'][s][label]={'matching_times':len(diff),'max_abs_difference':max(diff)}
    result['versions']={'openpyxl':openpyxl.__version__}
    output=json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)+'\n'
    if args.out: args.out.write_text(output)
    else: print(output,end='')
if __name__=='__main__':main()
