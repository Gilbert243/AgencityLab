"""Campagne 003 : état minimal + stabilisation entière exacte; formule historique intacte."""
from pathlib import Path
from decimal import Decimal, localcontext
import argparse, hashlib, json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
LD=np.longdouble
P=['open','balanced','mechanical_first','thermal_first','electrical_first','balanced_gain']
COLS={'q':['q_x_m','q_y_m','q_z_m'],'v':['dq_x_m_s','dq_y_m_s','dq_z_m_s'],
      'T':['thermal_T_K'],'U':['thermal_U_relative_J'],'Sth':['thermal_entropy_relative_J_K'],
      'Q':['cap_Q_C'],'i':['motor_I_A']}
# (tau, Aref, Pc) as historic; vref 1 m/s = L0/tau; entropy reference C/Tref for 1 K
PAR={'q':(1,1,6),'v':(1,1,6),'T':(120,1,1.5),'U':(120,180,1.5),'Sth':(120,180/293.15,1.5),'Q':(5,10,1),'i':(.05/1.2,1,1.2)}
GROUP={'m':['q','v'],'th':['U'],'em':['Q','i']}
GRID=[.5,.6,.8,1,1.2,1.5,2,2.5,3,4,5,6,8,10,15,20,30]
def integers(raw):
    ds=[Decimal(str(x)) for x in np.asarray(raw).flat]; k=max(0,max(-x.as_tuple().exponent for x in ds))
    def asint(x):
        s,d,e=x.as_tuple(); z=0
        for a in d:z=z*10+a
        return (-1 if s else 1)*z*10**(k+e)
    return np.array([asint(x) for x in ds],dtype=object).reshape(np.shape(raw)),10**k
def prep(I,scale,dt,key):
    I=I-I[0]; d=np.diff(I,axis=0); xn=np.empty_like(I); an=np.empty_like(I)
    xn[1:-1]=d[1:]+d[:-1];xn[0]=3*d[0]-d[1];xn[-1]=3*d[-1]-d[-2]
    an[1:-1]=np.diff(d,axis=0);an[0]=2*an[1]-an[2];an[-1]=2*an[-2]-an[-3]
    tau,ref,pc=PAR[key];h=LD(str(dt))/LD(str(tau)); sc=LD(str(scale))*LD(str(ref))
    X=xn.astype(LD)/(2*h*sc);A=an.astype(LD)/(h*h*sc)
    D=np.hypot(np.sqrt(np.sum(X*X,axis=1)),np.sum(A*X,axis=1))
    return I,xn,D,pc
def prefix(a):
    return np.concatenate([np.zeros((1,)+a.shape[1:],dtype=object),np.cumsum(a,axis=0,dtype=object)])
def rolling(a,n):
    p=prefix(a);return p[n:]-p[:-n]
def crm(a,b,n):
    # Exact integer covariance/variance sums, algebraic rearrangement of previous centered block.
    sa=rolling(a,n)[n:];sb=rolling(b,n)[:-n]
    aa=n*rolling(np.sum(a*a,axis=1),n)[n:]-np.sum(sa*sa,axis=1)
    bb=n*rolling(np.sum(b*b,axis=1),n)[:-n]-np.sum(sb*sb,axis=1)
    ab=n*rolling(np.sum(a[n:]*b[:-n],axis=1),n)-np.sum(sa*sb,axis=1)
    assert all(x>=0 for x in aa) and all(x>=0 for x in bb)
    den=np.sqrt(aa.astype(LD))*np.sqrt(bb.astype(LD))
    r=np.full(len(a),np.nan,dtype=LD)
    r[2*n-1:]=np.clip(np.divide(ab.astype(LD),den,out=np.zeros_like(den),where=den>0),-1,1)
    return r
def pipe(pre,n):
    a,x,D,pc=pre; M=crm(a,a,n); O=crm(a,x,n); S=np.hypot(M,O)
    J=np.log1p((D-S)/(np.exp(LD(1))+S))
    b=np.full(len(a),np.nan+1j*np.nan,dtype=np.clongdouble); valid=np.isfinite(S)
    b[valid]=0; h=valid&(S>0);b[h]=pc*J[h]*(M[h]+1j*O[h])/S[h]
    theta=np.full(len(a),np.nan);theta[h]=np.arctan2(O[h],M[h]).astype(float)
    return b,theta,M,O
def angular_variance(theta,n):
    # Eq 13.2: variance of unwrapped angle within contiguous defined windows, no crossing gaps.
    from numpy.lib.stride_tricks import sliding_window_view
    v=np.full(len(theta),np.nan); good=np.isfinite(theta)
    starts=np.where(good & ~np.r_[False,good[:-1]])[0]; stops=np.where(good & ~np.r_[good[1:],False])[0]+1
    for lo,hi in zip(starts,stops):
        if hi-lo>=n:
            x=np.unwrap(theta[lo:hi]);v[lo+n-1:hi]=np.var(sliding_window_view(x,n),axis=1)
    return v
def dcorr(a,b):
    n=len(a);x=n*a-a.sum(axis=0);y=n*b-b.sum(axis=0)
    xx=int(np.sum(x*x));yy=int(np.sum(y*y));xy=int(np.sum(x*y))
    if not xx or not yy:return LD(0)
    with localcontext() as ctx:
        ctx.prec=65;return LD(str(Decimal(xy)/(Decimal(xx)*Decimal(yy)).sqrt()))
def quant(I,scale):
    K=10**10
    def f(a):
        q,r=divmod(a*K,scale);return q+int(2*r>scale or (2*r==scale and q%2==1))
    return np.array([f(x) for x in I.flat],object).reshape(I.shape),K
def mean(x):return float(np.mean(x)) if len(x) else None
def main(src,out):
    out.mkdir(parents=True,exist_ok=True); man=json.loads((src/'manifest.json').read_text());dt=man['obs_s'];D={};pre={};raw={};cache={};rng=np.random.default_rng(31)
    for p in P:
        f=src/(p+'.csv.gz');assert hashlib.sha256(f.read_bytes()).hexdigest()==man['programs'][p]['csv_sha256']
        d=pd.read_csv(f,dtype=str,keep_default_na=False);D[p]=d
        for k,cols in COLS.items():
            I,sc=integers(d[cols].to_numpy());raw[p,k]=(I,sc);pre[p,k]=prep(I,sc,dt,k)
        assert d.thermal_volume_m3.nunique()==d.thermal_amount_mol.nunique()==1
    # Same window for all six systems, separately per substrate. Common support per signal.
    sel={}; windowrows=[]; allvar={}
    for g,keys in GROUP.items():
        for p in P:
            for k in keys:
                for w in GRID:
                    n=round(w/dt);b,th,M,O=pipe(pre[p,k],n);vv=angular_variance(th,n)
                    allvar[p,k,w]=vv
        # compare only same time points and signal/program pairs across all candidates
        masks={(p,k):np.all([np.isfinite(allvar[p,k,w]) for w in GRID],axis=0) for p in P for k in keys}
        eligible=[(p,k) for p in P for k in keys if masks[p,k].any()]
        assert eligible, g
        scores=[]
        for w in GRID:
            val=np.mean([np.mean(allvar[p,k,w][masks[p,k]]) for p,k in eligible])
            coverage=np.mean([np.isfinite(allvar[p,k,w]).mean() for p in P for k in keys])
            scores.append((float(val),w));windowrows.append(dict(group=g,w_s=w,phi2=float(val),coverage=float(coverage),eligible=len(eligible),common_samples=sum(int(masks[p,k].sum()) for p,k in eligible)))
        sel[g]=min(scores)[1];print(g,sel[g],len(eligible),flush=True)
    pd.DataFrame(windowrows).to_csv(out/'fenetres.csv',index=False)
    stats=[]; diag=[]; tests=[]; candidates=[]; series={}
    for p in P:
        d=D[p];t=d.t_s.to_numpy(float); Z={}
        for g,keys in GROUP.items():
            for k in keys:
                n=round(sel[g]/dt);b,theta,M,O=pipe(pre[p,k],n);Z[k]=b
                I,sc=raw[p,k]
                for shift in (100,10**9):
                    bs=pipe(prep(I+shift*sc,sc,dt,k),n)[0]
                    assert np.array_equal(b,bs,equal_nan=True)
                for j in rng.integers(2*n-1,len(t),size=15):
                    a,x,_,_=pre[p,k];tests.extend([float(abs(M[j]-dcorr(a[j-n+1:j+1],a[j-2*n+1:j-n+1]))),float(abs(O[j]-dcorr(a[j-n+1:j+1],x[j-2*n+1:j-n+1])))])
                ri,rs=quant(I,sc);br=pipe(prep(ri,rs,dt,k),n)[0]
                mask=np.isfinite(b);delta=abs(b[mask]-br[mask]);diag.append(dict(program=p,observable=k,w=sel[g],mean_round_delta=mean(delta),max_round_delta=float(max(delta)),exact_translation_max=0))
            Z[g]=sum(Z[k] for k in keys)
        # T and S alternatives at SAME w, not added (same state degree of freedom).
        for k in ['T','Sth']:
            Z[k]=pipe(pre[p,k],round(sel['th']/dt))[0]
        Z['total']=Z['m']+Z['th']+Z['em']
        Z['m_fixed_budget']=Z['m']/2 # diagnostic only, not adopted canonical sum
        # historical q-only & 2.5 s stable comparison; old code uses float64
        Z['q_legacy_stable']=pipe(pre[p,'q'],25)[0]
        Z['U_legacy_stable']=pipe(pre[p,'U'],25)[0]
        Z['em_legacy_stable']=pipe(pre[p,'Q'],25)[0]+pipe(pre[p,'i'],25)[0]
        outrows={'t_s':t}
        for k,z in Z.items():
            outrows.update({k+'_re':z.real.astype(float),k+'_im':z.imag.astype(float),k+'_abs':abs(z).astype(float)})
            for lo,hi in [(0,420.1),(270,330)]:
                mask=(t>=lo)&(t<hi)&np.isfinite(z)
                stats.append(dict(program=p,observable=k,start=lo,end=hi,n=int(mask.sum()),mean_abs=mean(abs(z[mask])),max_abs=float(max(abs(z[mask])))))
        pd.DataFrame(outrows).to_csv(out/(p+'.csv.gz'),index=False,compression={'method':'gzip','mtime':0})
        series[p]=Z; assert all(np.nanmax(abs(Z[k][(t>=5)&(t<29)]))==0 for k in ('q','v','U','Q','i') if np.isfinite(Z[k][(t>=5)&(t<29)]).any())
        # identical physical quantities, C1 observed variations; exact maximum capacity not inferred
        for k,col,den,tau in [('m','p_kg_m_s',12,1),('th','thermal_U_relative_J',180*303.15,120),('Q','cap_Q_C',10,5)]:
            l=round(tau/dt);x=d[col].to_numpy(float);rhs=(x[l:]-x[:-l])**2/(2*den*tau);bb=abs(Z[k][l:]);ok=np.isfinite(bb)
            candidates.append(dict(candidate='C1_observed',program=p,component=k,max_rhs=float(max(rhs[ok])),max_b=float(max(bb[ok])),mae=mean(abs(rhs[ok]-bb[ok]))))
        print(p,flush=True)
    assert max(tests)<1e-15
    for p in P:
        d=D[p];z=series[p];t=d.t_s.to_numpy(float);r=D['open'];idx=np.where(np.isclose(t,330))[0][0]
        terms=[(float(d[col][idx])-float(r[col][idx]))**2/(2*den) for col,den in [('p_kg_m_s',12),('thermal_U_relative_J',180*303.15),('cap_Q_C',10)]]
        x=z['total'][300]; candidates.append(dict(candidate='C3_pair',program=p,component='total',rhs_pair=sum(terms)/300,b_start=float(abs(x)) if np.isfinite(x) else None))
    for p,K in [('balanced',10),('balanced_gain',11)]:
        z=series[p]['th'];t=D[p].t_s.to_numpy(float);mask=(t<30)&np.isfinite(z)
        candidates.append(dict(candidate='C2_equilibrium',program=p,component='th',rhs_rate=K,rhs_gain=1.5*(1-1.5/(1.5+K)),b_start=float(max(abs(z[mask]))) if mask.any() else None))
    for fname,rows in [('synthese.csv',stats),('stabilite.csv',diag),('candidats.csv',candidates)]:pd.DataFrame(rows).to_csv(out/fname,index=False)
    fig,axs=plt.subplots(3,1,figsize=(12,8),sharex=True)
    for ax,k in zip(axs,GROUP):
        for p in P:ax.plot(D[p].t_s.to_numpy(float),abs(series[p][k]).astype(float),label=p,lw=.8)
        ax.set_ylabel('|b_'+k+'| W nat');ax.grid(alpha=.2)
    axs[0].legend(ncol=3,fontsize=8);axs[-1].set_xlabel('t (s)');fig.tight_layout();fig.savefig(out/'b_substrats.png',dpi=120);plt.close(fig)
    (out/'manifest.json').write_text(json.dumps(dict(parameters=PAR,windows=sel,grid=GRID,dt=dt,source_hashes={p:man['programs'][p]['csv_sha256'] for p in P},decimal_checks=len(tests),decimal_max_error=max(tests),exact_translation_tests=60,longdouble_eps=str(np.finfo(LD).eps),output_hashes={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in out.glob('*.csv*')}),indent=2))
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--src',type=Path,default=Path('../resultats'));a.add_argument('--out',type=Path,default=Path('resultats'));x=a.parse_args();main(x.src,x.out)
