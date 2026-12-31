"""Post-traitement reproductible des campagnes 001-002, Volume 2 discret.
Aucun changement aux CSV de simulation. Python 3.10+, numpy, pandas, matplotlib.
"""
from pathlib import Path
from zipfile import ZipFile
import argparse, hashlib, json
import numpy as np
import pandas as pd
from numpy.lib.stride_tricks import sliding_window_view as sw

ROBOTS = ("Short","Long","Safe","Erratique","Explorer","JERPAT-9")
AXES = ("x","y","z")
AREF, L0, TAU, MU, E0, PC = 1., 1., 1., 12., .5, 6.
CANDIDATES = [1., 1.5, 2.5, 4., 6., 10., 16., 25., 30.]

def deriv(u, delta, tau=TAU):
    h=delta/tau
    # Difference of differences is algebraically identical, reduces cancellation.
    d=np.diff(u)
    x=np.empty_like(u); a=np.empty_like(u)
    x[1:-1]=(d[1:]+d[:-1])/(2*h)
    x[0]=(3*d[0]-d[1])/(2*h); x[-1]=(3*d[-1]-d[-2])/(2*h)
    a[1:-1]=np.diff(d)/h**2
    a[0]=2*a[1]-a[2] if len(u)>3 else a[1]
    a[-1]=2*a[-2]-a[-3] if len(u)>3 else a[-2]
    return x,a

def crm(x,y,n):
    """Recent x vs previous y, adjacent non-overlapping blocks, centred Pearson.
    Direct batched centring; exact constant blocks yield zero, no epsilon."""
    if n<1 or len(x)<2*n: raise ValueError("CRM width incompatible")
    out=np.zeros(len(x)); vx=sw(x,n)[n:]; vy=sw(y,n)[:-n]
    for i in range(0,len(vx),max(1,250000//n)):
        j=i+max(1,250000//n)
        p,q=vx[i:j],vy[i:j]
        p=p-p[:, :1]; q=q-q[:, :1] # exact constant blocks
        p=p-p.mean(axis=1,keepdims=True); q=q-q.mean(axis=1,keepdims=True)
        den=np.sqrt(np.einsum('ij,ij->i',p,p))*np.sqrt(np.einsum('ij,ij->i',q,q))
        cov=np.einsum('ij,ij->i',p,q)
        out[2*n-1+i:2*n-1+i+len(p)]=np.clip(np.divide(cov,den,out=np.zeros_like(cov),where=den>0),-1,1)
    return out

def component(u,delta,w,tau=TAU,pc=PC/3):
    n=round(w/delta)
    if not np.isclose(n*delta,w,rtol=0,atol=1e-8): raise ValueError("w non multiple du pas")
    u=u/AREF
    X,A=deriv(u,delta,tau)
    M,O=crm(u,u,n),crm(u,X,n)
    D,S=np.hypot(X,A*X),np.hypot(M,O)
    J=np.log((np.e+D)/(np.e+S))
    U=np.divide(M+1j*O,S,out=np.zeros_like(S,dtype=complex),where=S>0)
    beta=J*U; b=pc*beta
    return dict(u_star=u,X_star=X,A_star=A,M=M,O=O,D=D,S=S,J=J,Theta=np.angle(U),U=U,beta=beta,b=b)

def phi2(theta,S,n):
    """Definition as library _phi2: only complete intervals S>0; unwrap."""
    valid=sw(S>0,n).all(axis=1)
    if not valid.any(): return np.nan,0
    v=sw(theta,n)[valid]
    # batch unwrapping (each interval independent)
    return float(np.var(np.unwrap(v,axis=1),axis=1).mean()),int(valid.sum())

def sha(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for buf in iter(lambda:f.read(1024*1024),b''): h.update(buf)
    return h.hexdigest()

def records(archives):
    out=[]
    for label,path in archives.items():
        with ZipFile(path) as z:
            for key in sorted(z.namelist()):
                p=Path(key)
                if p.stem not in ROBOTS or p.suffix!='.csv' or 'resultats' not in p.parts: continue
                d=pd.read_csv(z.open(key),usecols=['t_s','x_m','y_m','z_m','mass_kg'])
                t=d.t_s.to_numpy(); dt=round(float(np.median(np.diff(t))),10)
                u=d[[f'{a}_m' for a in AXES]].to_numpy()
                if len(t)<4 or not np.isfinite(u).all() or not np.isfinite(t).all() or dt<=0 or not np.allclose(np.diff(t),dt,rtol=1e-8,atol=1e-10): raise ValueError(key)
                if not (d.mass_kg==MU).all(): raise ValueError('masse inattendue '+key)
                out.append(dict(campagne=label,experience=p.parent.name,robot=p.stem,t=t,u=u,dt=dt,source=key))
    if not out: raise ValueError('Aucun CSV robot trouvé')
    return out

def choose_window(rs,out):
    rows=[]
    # Each record-axis is a sampling unit, not each time point. Constant axes excluded.
    for r in rs:
        for i,axis in enumerate(AXES):
            u=r['u'][:,i]
            if np.all(u==u[0]): continue
            for w in CANDIDATES:
                d=component(u,r['dt'],w)
                n=round(w/r['dt'])
                value,count=phi2(d['Theta'],d['S'],n)
                rows.append(dict(campagne=r['campagne'],experience=r['experience'],robot=r['robot'],axis=axis,w_s=w,phi2=value,defined_intervals=count,eligible_fraction=count/(len(u)-n+1)))
    raw=pd.DataFrame(rows)
    raw.to_csv(out/'selection_detail.csv',index=False)
    ids=['campagne','experience','robot','axis']
    pivot=raw.pivot(index=ids,columns='w_s',values='phi2')
    common=pivot.dropna()
    if common.empty: raise RuntimeError('aucun axe non constant commun aux candidats')
    score=pd.DataFrame(dict(w_s=common.columns,phi2_mean=common.mean(axis=0).values,common_axes=len(common),
                            eligible_axes=raw.groupby('w_s').phi2.count().reindex(common.columns).values,
                            mean_coverage=raw.groupby('w_s').eligible_fraction.mean().reindex(common.columns).values))
    # At least 5 observations per block at the coarsest sampling interval.
    # Two-point Pearson degenerates to +/-1; this is a declared metrological guard.
    score['resolution_eligible']=score.w_s >= 5*max(r['dt'] for r in rs)
    score.to_csv(out/'selection_fenetre.csv',index=False)
    eligible=score[score.resolution_eligible]
    return float(eligible.loc[eligible.phi2_mean.idxmin(),'w_s']),score

def table(r,w,tau=TAU):
    t=r['t']; n=round(w/r['dt'])
    h=np.arange(len(t))>=2*n-1
    cols={'t_s':t,'t_star':t/tau,'crm_history_complete':h,'derivative_centered':(np.arange(len(t))>0)&(np.arange(len(t))<len(t)-1)}
    bs=[]; betas=[]
    for i,axis in enumerate(AXES):
        p=component(r['u'][:,i],r['dt'],w,tau)
        cols[f'position_{axis}_m']=r['u'][:,i]
        cols[f'orientation_defined_{axis}']=p['S']>0
        for k,v in p.items():
            if np.iscomplexobj(v):
                cols[f'{k}_{axis}_re']=v.real; cols[f'{k}_{axis}_im']=v.imag
                cols[f'{k}_{axis}_abs']=np.abs(v)
                if k=='b': cols[f'b_{axis}_abs_W_bit']=np.abs(v)/np.log(2)
            else: cols[f'{k}_{axis}']=v
        bs.append(p['b']); betas.append(p['beta'])
    b=np.sum(bs,axis=0); beta=np.mean(betas,axis=0)
    assert np.allclose(b,PC*beta,rtol=1e-13,atol=1e-13)
    cols.update(beta_multi_re=beta.real,beta_multi_im=beta.imag,beta_multi_abs=np.abs(beta),
                b_re_W_nat=b.real,b_im_W_nat=b.imag,b_abs_W_nat=np.abs(b),
                b_re_W_bit=b.real/np.log(2),b_im_W_bit=b.imag/np.log(2),b_abs_W_bit=np.abs(b)/np.log(2))
    df=pd.DataFrame(cols)
    assert np.isfinite(df.select_dtypes('number')).all().all()
    return df

def run(archives,out):
    out=Path(out); out.mkdir(parents=True,exist_ok=True)
    rs=records(archives)
    w,score=choose_window(rs,out)
    summary=[]; cache={}; sensitivity=[]
    for r in rs:
        d=table(r,w)
        key=(r['campagne'],r['experience'],r['robot'])
        dest=out/'csv'/key[0]/key[1]; dest.mkdir(parents=True,exist_ok=True)
        d.to_csv(dest/(key[2]+'.csv.gz'),index=False,compression={'method':'gzip','mtime':0})
        v=d.loc[d.crm_history_complete,'b_abs_W_nat']
        # Separate diagnostics only; no rounding is applied to the primary output.
        rounded=dict(r,u=np.round(r['u'],10))
        for label,rr,ww,tt in [('arrondi_1e-10_m',rounded,w,TAU),
                                ('fenetre_1s',r,1.,TAU),('fenetre_6s',r,6.,TAU),('tau_0.333s_Pc_fixe',r,w,1/3)]:
            alt=table(rr,ww,tt)
            mask=d.crm_history_complete & alt.crm_history_complete
            diff=np.abs((d.b_re_W_nat-alt.b_re_W_nat)+1j*(d.b_im_W_nat-alt.b_im_W_nat))
            sensitivity.append(dict(campagne=key[0],experience=key[1],robot=key[2],variant=label,rows=int(mask.sum()),mean_complex_abs_diff=float(diff[mask].mean()),max_complex_abs_diff=float(diff[mask].max())))

        summary.append(dict(campagne=key[0],experience=key[1],robot=key[2],rows=len(d),dt_s=r['dt'],w_s=w,
                            complete_rows=len(v),mean_abs_b=float(v.mean()),max_abs_b=float(v.max()),zero_fraction=float((v==0).mean())))
        cache[key]=d[['t_s','b_re_W_nat','b_im_W_nat','b_abs_W_nat','crm_history_complete']].copy()
    checks=[]
    for c,e,_ in cache:
        if (c,e) in [(x['campagne'],x['experience']) for x in checks]: continue
        a,b=cache.get((c,e,'Short')),cache.get((c,e,'Long'))
        if a is not None and b is not None:
            checks.append(dict(campagne=c,experience=e,exact=bool(a.equals(b))))
    s=pd.DataFrame(summary); s.to_csv(out/'synthese.csv',index=False)
    pd.DataFrame(sensitivity).to_csv(out/'sensibilite.csv',index=False)
    manifest=dict(parameters=dict(A_ref_m=AREF,L0_m=L0,tau_s=TAU,mu_kg=MU,E0_J_kg=E0,Pc_W=PC,Pc_axes_W=[PC/3]*3,w_s=w),
                  input_sha256={c:sha(p) for c,p in archives.items()},runs=len(rs),rows=int(s.rows.sum()),
                  full_history_rows=int(s.complete_rows.sum()),short_long_checks=checks,
                  numpy=np.__version__,pandas=pd.__version__,
                  method='Volume 2 discret; Phi2 agrégé sur axes communs, 5 observations/bloc minimum; poids égaux; coordonnées fixes')
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
    if not all(x['exact'] for x in checks): raise AssertionError('témoin Short/Long diverge')
    plots(cache,score,out)
    return manifest

def plots(cache,score,out):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(8,4)); ax.plot(score.w_s,score.phi2_mean,'o-');ax.set(xscale='log',xlabel='w (s)',ylabel='Phi2 moyen (rad²)');ax.grid(alpha=.2);fig.tight_layout();fig.savefig(out/'fenetre.png',dpi=130);plt.close(fig)
    for c in sorted({k[0] for k in cache}):
        e=sorted(k[1] for k in cache if k[0]==c)[0]
        fig,axs=plt.subplots(3,1,figsize=(12,8),sharex=True)
        for robot in ROBOTS:
            d=cache[c,e,robot]; q=d.crm_history_complete
            for ax,col in zip(axs,['b_re_W_nat','b_im_W_nat','b_abs_W_nat']):
                ax.plot(d.t_s[q],d[col][q],label=robot,linewidth=.8,alpha=.85)
                ax.set_ylabel(col.replace('_W_nat',' (W·nat)'));ax.grid(alpha=.18)
        axs[0].legend(ncol=3);axs[-1].set_xlabel('Temps physique (s)');fig.suptitle(f'Campagne {c} — {e} ; historique CRM complet');fig.tight_layout();fig.savefig(out/f'campagne_{c}.png',dpi=120);plt.close(fig)

def self_test():
    t=np.arange(100)*.1
    x,a=deriv(t*t,.1)
    np.testing.assert_allclose(x,2*t,atol=1e-10);np.testing.assert_allclose(a,2,atol=1e-10)
    d=component(np.ones(100),.1,1.)
    assert all(np.all(d[k]==0) for k in ('X_star','A_star','M','O','D','S','J','U','beta','b'))
    v=np.sin(t); q=component(v,.1,1.5)
    assert np.all(q['b'][:29]==0) and np.max(np.abs(q['M']))<=1
    np.testing.assert_allclose(q['b'],2*q['beta'])
    # independent explicit Pearson reference
    for k in range(29,100):
        a,b=v[k-14:k+1],v[k-29:k-14]
        np.testing.assert_allclose(q['M'][k],np.corrcoef(a,b)[0,1],atol=1e-12)
    return True

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--c001',default='campagne001_complete.zip');p.add_argument('--c002',default='campagne002_complete.zip');p.add_argument('--out',default='resultats_agencite');a=p.parse_args()
    self_test(); print(json.dumps(run({'001':Path(a.c001),'002':Path(a.c002)},a.out),indent=2))
