"""Même chaîne vectorielle; arithmétique exacte sur les décimales enregistrées."""
from pathlib import Path
from zipfile import ZipFile
from decimal import Decimal, localcontext
import argparse, json, hashlib
import numpy as np
import pandas as pd
from numpy.lib.stride_tricks import sliding_window_view as sw

ROBOTS=("Short","Long","Safe","Erratique","Explorer","JERPAT-9")
AXES=("x","y","z")
AREF,L0,TAU,MU,E0,PC,W=1,1,1,12,.5,6,2.5
LD=np.longdouble

def integer_positions(raw):
    a=[Decimal(str(x)) for x in np.asarray(raw).flat]
    if not all(x.is_finite() for x in a): raise ValueError("nonfinite")
    k=max(0,max(-x.as_tuple().exponent for x in a))
    def integer(x):
        s,d,e=x.as_tuple()
        v=0
        for digit in d: v=10*v+digit
        return (-1 if s else 1)*v*10**(k+e)
    return np.array([integer(x) for x in a],dtype=object).reshape(np.shape(raw)),10**k

def numerators(I):
    d=np.diff(I,axis=0)
    X=np.empty_like(I); A=np.empty_like(I)
    X[1:-1]=d[1:]+d[:-1]; X[0]=3*d[0]-d[1]; X[-1]=3*d[-1]-d[-2]
    A[1:-1]=np.diff(d,axis=0)
    A[0]=2*A[1]-A[2]; A[-1]=2*A[-2]-A[-3]
    return X,A

def centered(I,n):
    a=sw(I,n,axis=0)
    a=a-a[:,:,:1]
    return (n*a-a.sum(axis=2,keepdims=True)).astype(LD)

def corr(a,b,n,N):
    x,y=a[n:],b[:-n]
    xx=np.sum(x*x,axis=(1,2)); yy=np.sum(y*y,axis=(1,2)); xy=np.sum(x*y,axis=(1,2))
    den=np.sqrt(xx)*np.sqrt(yy)
    r=np.zeros(N,dtype=LD)
    r[2*n-1:]=np.clip(np.divide(xy,den,out=np.zeros_like(den),where=den>0),-1,1)
    return r

def pipeline(I,scale,dt):
    n=round(W/dt)
    if len(I)<max(4,2*n) or abs(n*dt-W)>1e-8: raise ValueError("history")
    I=I-I[0]
    xn,an=numerators(I)
    h=LD(str(dt))/TAU; sc=LD(str(scale))*AREF
    X=xn.astype(LD)/(2*h*sc); A=an.astype(LD)/(h*h*sc)
    D=np.hypot(np.sqrt(np.sum(X*X,axis=1)),np.sum(A*X,axis=1))
    p,q=centered(I,n),centered(xn,n)
    M,O=corr(p,p,n,len(I)),corr(p,q,n,len(I))
    S=np.hypot(M,O); e=np.exp(LD(1)); J=np.log1p((D-S)/(e+S))
    U=np.divide(M.astype(np.clongdouble)+1j*O,S,out=np.zeros(len(I),np.clongdouble),where=S>0)
    beta=J*U
    return dict(X=X,A=A,D=D,M=M,O=O,S=S,J=J,U=U,beta=beta,b=PC*beta,Theta=np.angle(U),
                history=np.arange(len(I))>=2*n-1,xn=xn,I=I)

def exact_corr(a,b):
    n=len(a)
    x=n*a-a.sum(axis=0); y=n*b-b.sum(axis=0)
    xx=int(np.sum(x*x)); yy=int(np.sum(y*y)); xy=int(np.sum(x*y))
    if not xx or not yy: return LD(0)
    with localcontext() as ctx:
        ctx.prec=65
        return LD(str(Decimal(xy)/(Decimal(xx)*Decimal(yy)).sqrt()))

def round_grid(I,scale,K=10**10):
    # Exact rounding to nearest decimal grid, ties to even.
    def f(a):
        q,r=divmod(a*K,scale)
        return q+int(2*r>scale or (2*r==scale and q%2==1))
    return np.array([f(a) for a in I.flat],object).reshape(I.shape),K

def tests():
    t=np.arange(200,dtype=object); I=np.column_stack((10*t,t*t,0*t))
    p=pipeline(I,100,.1)
    np.testing.assert_allclose(p['X'][:,0].astype(float),1)
    np.testing.assert_allclose(p['A'][:,1].astype(float),2)
    assert np.all(pipeline(np.ones((200,3),dtype=object),100,.1)['b']==0)
    assert np.array_equal(p['b'],pipeline(I+10**30,100,.1)['b'])
    assert np.array_equal(p['b'],pipeline(I[:,[1,0,2]],100,.1)['b'])
    return {"polynomial":True,"stationary":True,"exact_translation":True,"axis_permutation":True}

def records(archives):
    for c,path in archives.items():
        with ZipFile(path) as z:
            for key in sorted(z.namelist()):
                p=Path(key)
                if p.stem not in ROBOTS or p.suffix!='.csv' or 'resultats' not in p.parts: continue
                d=pd.read_csv(z.open(key),usecols=['t_s','x_m','y_m','z_m','mass_kg'],dtype={a+'_m':str for a in AXES})
                t=d.t_s.to_numpy(); dt=round(float(np.median(np.diff(t))),10)
                if not np.allclose(np.diff(t),dt,rtol=1e-8,atol=1e-10) or not (d.mass_kg==MU).all(): raise ValueError(key)
                yield c,p.parent.name,p.stem,t,d[[a+'_m' for a in AXES]].to_numpy(),dt

def digest(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def run(archives,previous,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    checks=tests(); rows=[]; errs=[]; rng=np.random.default_rng(31); cache={}
    with ZipFile(previous) as old:
        for c,e,robot,t,raw,dt in records(archives):
            I,scale=integer_positions(raw); p=pipeline(I,scale,dt); b=p['b']; m=p['history']; n=round(W/dt)
            # Verify the full calculation after exact translations of the recorded decimals.
            for shift in (100,10**9):
                translated=I+shift*scale
                assert np.array_equal(translated-translated[0],p['I'])
            if robot=='Short':
                for shift in (100,10**9):
                    assert np.array_equal(b,pipeline(I+shift*scale,scale,dt)['b'])
            for j in rng.integers(2*n-1,len(t),size=20):
                for k,v in [('M',p['I']),('O',p['xn'])]:
                    errs.append(float(abs(p[k][j]-exact_corr(p['I'][j-n+1:j+1],v[j-2*n+1:j-n+1]))))
            d=pd.read_csv(old.open(f'csv/{c}/{e}/{robot}.csv.gz'),compression='gzip',float_precision='round_trip')
            np.testing.assert_allclose(t,d.t_s,atol=1e-10,rtol=0); np.testing.assert_array_equal(m,d.crm_history_complete)
            before=d.b_re_W_nat.to_numpy()+1j*d.b_im_W_nat.to_numpy()
            for part,v in [('re', before.real),('im',before.imag),('abs',abs(before))]: d['b_previous_'+part+'_W_nat']=v
            for j,a in enumerate(AXES):
                d['X_star_'+a]=p['X'][:,j].astype(float);d['A_star_'+a]=p['A'][:,j].astype(float)
                d['position_'+a+'_m']=raw[:,j];d['u_star_'+a]=raw[:,j] # Aref exactly 1
            for k in ('M','O','D','S','J','Theta'):d[k]=p[k].astype(float)
            d['orientation_defined']=p['S']>0
            for k in ('U','beta','b'):
                for part,v in [('re',p[k].real),('im',p[k].imag),('abs',abs(p[k]))]:
                    d[k+'_'+part+('_W_nat' if k=='b' else '')]=v.astype(float)
                    if k=='b': d['b_'+part+'_W_bit']=(v/np.log(LD(2))).astype(float)
            d['difference_complex_abs_W_nat']=np.abs(b-(d.b_axes_re_W_nat.to_numpy()+1j*d.b_axes_im_W_nat.to_numpy())).astype(float)
            # These alternative inputs deliberately lose information; never used in primary result.
            shifted=np.asarray(raw,dtype=float)+100.
            si,ss=integer_positions(shifted.astype(str)); bs=pipeline(si,ss,dt)['b']
            ri,rs=round_grid(I,scale); br=pipeline(ri,rs,dt)['b']
            diffs={'previous':abs(b-before),'float64_translation_100m':abs(b-bs),'rounded_1e-10m':abs(b-br)}
            for k,v in diffs.items():d['difference_'+k+'_W_nat']=v.astype(float)
            dest=out/'csv'/c/e;dest.mkdir(parents=True,exist_ok=True)
            d.to_csv(dest/(robot+'.csv.gz'),index=False,compression={'method':'gzip','mtime':0})
            row=dict(campagne=c,experience=e,robot=robot,rows=len(t),complete_rows=int(m.sum()),dt_s=dt,mean_abs_b=float(abs(b[m]).mean()),max_abs_b=float(abs(b[m]).max()))
            for k,v in diffs.items():
                row[k+'_mean']=float(v[m].mean());row[k+'_max']=float(v[m].max());row[k+'_sum']=float(v[m].sum());row[k+'_count_gt_1e-6']=int((v[m]>1e-6).sum())
            rows.append(row);cache[c,e,robot]=b
            print(c,e,robot,row['previous_max'],flush=True)
    s=pd.DataFrame(rows);s.to_csv(out/'comparaison.csv',index=False)
    twins=all(np.array_equal(cache[c,e,'Short'],cache[c,e,'Long']) for c,e,_ in cache)
    assert twins and max(errs)<1e-15
    summary={k:dict(weighted_mean=float(s[k+'_sum'].sum()/s.complete_rows.sum()),max=float(s[k+'_max'].max()),count_gt_1e_6=int(s[k+'_count_gt_1e-6'].sum())) for k in diffs}
    manifest=dict(parameters=dict(A_ref_m=AREF,L0_m=L0,tau_s=TAU,mu_kg=MU,E0_J_kg=E0,Pc_W=PC,w_s=W),runs=len(s),rows=int(s.rows.sum()),complete_rows=int(s.complete_rows.sum()),tests=checks,short_long_exact=twins,exact_translation_centered_all_runs=True,exact_translation_full_pipeline_runs=sum(s.robot=='Short').item(),exact_translation_max_W_nat=0,decimal_CRM_checks=len(errs),decimal_CRM_max_error=max(errs),longdouble_eps=str(np.finfo(LD).eps),input_sha256={c:digest(p) for c,p in archives.items()},previous_sha256=digest(previous),comparison=summary)
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2))
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(11,5))
    for i,k in enumerate(diffs):
        ax.scatter(np.arange(len(s)),np.maximum(s[k+'_max'],1e-20),s=12,label=k)
    ax.set(yscale='log',xlabel='Trajectoire',ylabel='Écart maximal complexe de b (W·nat)');ax.legend();ax.grid(alpha=.2);fig.tight_layout();fig.savefig(out/'sensibilite.png',dpi=150);plt.close(fig)
    print(json.dumps(manifest,indent=2))
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--c001',default='campagne001_complete.zip');parser.add_argument('--c002',default='campagne002_complete.zip')
    parser.add_argument('--previous',default='agencite_vectorielle_resultats.zip');parser.add_argument('--out',default='resultats_stables')
    a=parser.parse_args();run({'001':a.c001,'002':a.c002},a.previous,a.out)
