"""Recalcul de l'observable position dans R³ — comparaison à la méthode par axes."""
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
import argparse, json, hashlib
import numpy as np
import pandas as pd
from numpy.lib.stride_tricks import sliding_window_view as sw
ROBOTS=("Short","Long","Safe","Erratique","Explorer","JERPAT-9")
AXES=("x","y","z")
AREF,L0,TAU,MU,E0,PC,W=1.,1.,1.,12.,.5,6.,2.5

def derivatives(u,dt,tau=TAU):
    h=dt/tau; d=np.diff(u,axis=0)
    X=np.empty_like(u); A=np.empty_like(u)
    X[1:-1]=(d[1:]+d[:-1])/(2*h)
    X[0]=(3*d[0]-d[1])/(2*h);X[-1]=(3*d[-1]-d[-2])/(2*h)
    A[1:-1]=np.diff(d,axis=0)/h**2
    A[0]=2*A[1]-A[2]; A[-1]=2*A[-2]-A[-3]
    return X,A

def crm_vector(p,q,n):
    """Recent p versus preceding q. Centre EACH vector component across time.
    Inner product and norms on the full block, not averaging axis correlations."""
    if p.shape!=q.shape or p.ndim!=2 or n<2 or len(p)<2*n:
        raise ValueError("CRM shape/history")
    a=sw(p,n,axis=0)[n:]; b=sw(q,n,axis=0)[:-n]
    out=np.zeros(len(p))
    step=max(1,250000//(n*p.shape[1]))
    for i in range(0,len(a),step):
        x,y=a[i:i+step],b[i:i+step]
        x=x-x[:,:,:1];y=y-y[:,:,:1]
        x=x-x.mean(axis=2,keepdims=True);y=y-y.mean(axis=2,keepdims=True)
        xx=np.einsum('ijk,ijk->i',x,x);yy=np.einsum('ijk,ijk->i',y,y)
        xy=np.einsum('ijk,ijk->i',x,y);den=np.sqrt(xx)*np.sqrt(yy)
        out[2*n-1+i:2*n-1+i+len(x)]=np.clip(np.divide(xy,den,out=np.zeros_like(xy),where=den>0),-1,1)
    return out

def vector_pipeline(r,dt,w=W,tau=TAU,pc=PC):
    r=np.asarray(r,dtype=float)
    if r.ndim!=2 or len(r)<4 or not np.isfinite(r).all(): raise ValueError("position")
    n=round(w/dt)
    if not np.isclose(n*dt,w,rtol=0,atol=1e-8): raise ValueError("w not multiple of dt")
    u=r/AREF; X,A=derivatives(u,dt,tau)
    speed=np.linalg.norm(X,axis=1); projection=np.einsum('ij,ij->i',A,X)
    D=np.hypot(speed,projection)
    M=crm_vector(u,u,n); O=crm_vector(u,X,n)
    S=np.hypot(M,O); J=np.log((np.e+D)/(np.e+S))
    U=np.divide(M+1j*O,S,out=np.zeros(len(u),complex),where=S>0)
    beta=J*U; b=pc*beta
    return dict(u=u,X=X,A=A,M=M,O=O,D=D,S=S,J=J,Theta=np.angle(U),U=U,beta=beta,b=b,
                history=np.arange(len(r))>=2*n-1)

def vector_table(t,r,dt,w=W,tau=TAU):
    p=vector_pipeline(r,dt,w,tau)
    d=dict(t_s=t,t_star=t/tau,crm_history_complete=p['history'],derivative_centered=(np.arange(len(t))>0)&(np.arange(len(t))<len(t)-1),orientation_defined=p['S']>0)
    for name,arr in [('position',r),('u_star',p['u']),('X_star',p['X']),('A_star',p['A'])]:
        for i,a in enumerate(AXES): d[f'{name}_{a}'+('_m' if name=='position' else '')]=arr[:,i]
    for name in ('M','O','D','S','J','Theta'): d[name]=p[name]
    for name in ('U','beta','b'):
        z=p[name]
        for part,a in [('re',z.real),('im',z.imag),('abs',np.abs(z))]:
            d[f'{name}_{part}'+('_W_nat' if name=='b' else '')]=a
            if name=='b': d[f'b_{part}_W_bit']=a/np.log(2)
    return pd.DataFrame(d),p

def records(archives):
    for c,path in archives.items():
        with ZipFile(path) as z:
            for key in sorted(z.namelist()):
                p=Path(key)
                if p.stem not in ROBOTS or p.suffix!='.csv' or 'resultats' not in p.parts: continue
                d=pd.read_csv(z.open(key),usecols=['t_s','x_m','y_m','z_m','mass_kg'])
                t=d.t_s.to_numpy();dt=round(float(np.median(np.diff(t))),10);r=d[[f'{a}_m' for a in AXES]].to_numpy()
                if not np.isfinite(t).all() or not np.isfinite(r).all() or not np.allclose(np.diff(t),dt,rtol=1e-8,atol=1e-10) or not (d.mass_kg==MU).all(): raise ValueError(key)
                yield c,p.parent.name,p.stem,t,r,dt

def directly(a,b):
    x=a.astype(np.longdouble);y=b.astype(np.longdouble)
    x-=x[0].copy();y-=y[0].copy();x-=x.mean(axis=0);y-=y.mean(axis=0)
    den=np.sqrt(np.sum(x*x))*np.sqrt(np.sum(y*y))
    return float(np.sum(x*y)/den) if den else 0.

def tests():
    dt=.1;t=np.arange(200)*dt
    stationary=vector_pipeline(np.ones((len(t),3)),dt)
    assert np.all(stationary['b']==0)
    pos=np.c_[t,t*t,0*t];X,A=derivatives(pos,dt)
    np.testing.assert_allclose(X,np.c_[np.ones(len(t)),2*t,0*t],atol=1e-10)
    np.testing.assert_allclose(A,np.c_[0*t,np.full(len(t),2.),0*t],atol=1e-10)
    circle=np.c_[np.cos(t),np.sin(t),0*t]
    p=vector_pipeline(circle,dt);assert np.all(p['D'][1:-1]>.99)
    # Orthogonal rotation, translation and coordinate permutation for well-resolved circle.
    Q=np.linalg.qr(np.random.default_rng(1729).normal(size=(3,3)))[0]
    q=vector_pipeline(circle@Q+np.array([4.,-5.,2.]),dt)
    np.testing.assert_allclose(p['b'],q['b'],atol=1e-11,rtol=1e-11)
    s=np.sin(t)+.2*np.sin(2*t);v=vector_pipeline(s[:,None],dt)
    n=round(W/dt)
    for i in range(2*n-1,len(t)):
        for k,src in [('M',v['u']),('O',v['X'])]:
            np.testing.assert_allclose(v[k][i],directly(v['u'][i-n+1:i+1],src[i-2*n+1:i-n+1]),atol=1e-12)
    # A scalar in one dimension and the same signal embedded in 3D have same b.
    np.testing.assert_allclose(v['b'],vector_pipeline(np.c_[s,0*s,0*s],dt)['b'],atol=1e-12)
    return {'stationary':True,'polynomial_derivatives':True,'circle_nonzero_D':True,'rigid_frame_circle':True,'scalar_embedding':True,'direct_CRM':True}

def digest(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def run(archives,old_archive,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    checks=tests();rows=[];sensitivity=[];cache={};rng=np.random.default_rng(31);errors=[];nref=0
    with ZipFile(old_archive) as old:
        for c,e,robot,t,r,dt in records(archives):
            d,p=vector_table(t,r,dt)
            o=pd.read_csv(old.open(f'csv/{c}/{e}/{robot}.csv.gz'),compression='gzip')
            np.testing.assert_allclose(d.t_s,o.t_s,atol=1e-10,rtol=0)
            np.testing.assert_array_equal(d.crm_history_complete,o.crm_history_complete)
            for a in AXES: np.testing.assert_allclose(d[f'position_{a}_m'],o[f'position_{a}_m'],atol=1e-12,rtol=1e-14)
            b=p['b'];before=o.b_re_W_nat.to_numpy()+1j*o.b_im_W_nat.to_numpy();mask=p['history']
            diff=np.abs(b-before);d['b_axes_re_W_nat']=before.real;d['b_axes_im_W_nat']=before.imag;d['b_axes_abs_W_nat']=np.abs(before);d['difference_complex_abs_W_nat']=diff
            assert np.isfinite(d.select_dtypes('number')).all().all()
            dest=out/'csv'/c/e;dest.mkdir(parents=True,exist_ok=True);d.to_csv(dest/(robot+'.csv.gz'),index=False,compression={'method':'gzip','mtime':0})
            a=np.abs(b[mask]);oabs=np.abs(before[mask])
            rows.append(dict(campagne=c,experience=e,robot=robot,rows=len(d),complete_rows=int(mask.sum()),dt_s=dt,mean_abs_vector=float(a.mean()),mean_abs_axes=float(oabs.mean()),mean_complex_difference=float(diff[mask].mean()),max_complex_difference=float(diff[mask].max()),equal_within_1e_12_fraction=float((diff[mask]<=1e-12).mean()),zero_vector_fraction=float((a==0).mean()),zero_axes_fraction=float((oabs==0).mean())))
            cache[c,e,robot]=(t,b,before,mask)
            n=round(W/dt)
            for i in rng.integers(2*n-1,len(t),size=20):
                for k,src in [('M',p['u']),('O',p['X'])]:
                    errors.append(abs(p[k][i]-directly(p['u'][i-n+1:i+1],src[i-2*n+1:i-n+1])));nref+=1
            # Round-off and window diagnostics, raw positions never changed in primary.
            Q=np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,1.]])
            for label,p2 in [('arrondi_1e-10_m',vector_pipeline(np.round(r,10),dt)),('fenetre_1s',vector_pipeline(r,dt,1.)),('fenetre_6s',vector_pipeline(r,dt,6.)),('rotation_permutation',vector_pipeline(r@Q,dt)),('translation_100m',vector_pipeline(r+100.,dt))]:
                m=mask&p2['history']; dd=np.abs(b-p2['b'])[m]
                sensitivity.append(dict(campagne=c,experience=e,robot=robot,variant=label,rows=int(m.sum()),mean_complex_difference=float(dd.mean()),max_complex_difference=float(dd.max())))
    s=pd.DataFrame(rows);s.to_csv(out/'comparaison.csv',index=False);pd.DataFrame(sensitivity).to_csv(out/'sensibilite.csv',index=False)
    twins=[]
    for c,e in sorted({(c,e) for c,e,_ in cache}):
        a=cache[c,e,'Short'];b=cache[c,e,'Long']
        twins.append(dict(campagne=c,experience=e,exact=bool(np.array_equal(a[0],b[0]) and np.array_equal(a[1],b[1]))))
    assert all(x['exact'] for x in twins)
    assert max(errors)<1e-12
    manifest=dict(parameters=dict(A_ref_m=AREF,L0_m=L0,tau_s=TAU,mu_kg=MU,E0_J_kg=E0,Pc_W=PC,w_s=W),runs=len(s),rows=int(s.rows.sum()),history_complete_rows=int(s.complete_rows.sum()),tests=checks,short_long=twins,direct_CRM_checks=nref,direct_CRM_max_error=max(errors),input_sha256={c:digest(p) for c,p in archives.items()},reference_axes_sha256=digest(old_archive),method='single Euclidean position vector; intrinsic D Vol2 Def12.4; vector-centered CRM operational convention; fixed common w',numpy=np.__version__,pandas=pd.__version__)
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    plots(cache,s,out)
    return manifest

def plots(cache,s,out):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    for c in sorted(s.campagne.unique()):
        e='graine_901' if c=='002' else 'D01'
        fig,axs=plt.subplots(3,2,figsize=(14,8),sharex=True)
        for robot,ax in zip(ROBOTS,axs.flat):
            t,b,a,m=cache[c,e,robot];ax.plot(t[m],np.abs(b[m]),label='Position vectorielle',lw=.8);ax.plot(t[m],np.abs(a[m]),label='Par axes',lw=.75,alpha=.75);ax.set_title(robot);ax.set_ylabel('|b| (W·nat)');ax.grid(alpha=.15)
        axs[0,0].legend();axs[-1,0].set_xlabel('Temps (s)');axs[-1,1].set_xlabel('Temps (s)');fig.suptitle(f'Campagne {c} — {e} ; même fenêtre 2,5 s');fig.tight_layout();fig.savefig(out/f'comparaison_{c}.png',dpi=135);plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,5))
    for c,g in s.groupby('campagne'):ax.scatter(g.mean_abs_axes,g.mean_abs_vector,label=c,alpha=.7)
    mx=max(s.mean_abs_axes.max(),s.mean_abs_vector.max());ax.plot([0,mx],[0,mx],'k--',lw=1);ax.set(xlabel='Moyenne |b| axes (W·nat)',ylabel='Moyenne |b| vectoriel (W·nat)');ax.legend(title='Campagne');ax.grid(alpha=.2);fig.tight_layout();fig.savefig(out/'comparaison_moyennes.png',dpi=140);plt.close(fig)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--c001',default='campagne001_complete.zip');p.add_argument('--c002',default='campagne002_complete.zip');p.add_argument('--axes',default='agencite_campagnes_001_002_resultats.zip');p.add_argument('--out',default='resultats_vectoriels');a=p.parse_args()
    print(json.dumps(run({'001':Path(a.c001),'002':Path(a.c002)},Path(a.axes),a.out),indent=2))
