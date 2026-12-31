"""Post-traitement campagne 003, aucune modification des trajectoires."""
import numpy as np
import pandas as pd
from pathlib import Path
import argparse, hashlib, json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=['open','balanced','mechanical_first','thermal_first','electrical_first','balanced_gain']
# mu, E0, tau, Aref; conventions fixes AVANT comparaison
# thermal E0=1 K (mu=C, not C twice); EM inductive both motors mu=2L
PARAM={'m':(12,.5,1,1), 'th':(180,1,120,180), 'Q':(10,.5,5,10), 'i':(.1,.5,.05/1.2,1)}
def crm(a,c,n):
    # direct centering, exact constant check; Hilbert block Pearson, no epsilon
    from numpy.lib.stride_tricks import sliding_window_view as sw
    x=sw(a,n,axis=0)[n:]; y=sw(c,n,axis=0)[:-n]
    out=np.full(len(a),np.nan)
    step=max(1,250000//(n*a.shape[1]))
    for j in range(0,len(x),step):
        v=x[j:j+step]; z=y[j:j+step]
        v=v-v[:,:,:1]; z=z-z[:,:,:1]
        v=v-v.mean(axis=2,keepdims=True); z=z-z.mean(axis=2,keepdims=True)
        den=np.sqrt(np.einsum('ijk,ijk->i',v,v))*np.sqrt(np.einsum('ijk,ijk->i',z,z))
        num=np.einsum('ijk,ijk->i',v,z)
        out[2*n-1+j:2*n-1+j+len(v)]=np.clip(np.divide(num,den,out=np.zeros_like(num),where=den>0),-1,1)
    return out
def calc(u,dt,key,w=2.5):
    mu,E0,tau,ref=PARAM[key]; pc=mu*E0/tau
    u=np.asarray(u).reshape(len(u),-1)/ref
    h=dt/tau; d=np.diff(u,axis=0)
    X=np.empty_like(u); A=np.empty_like(u)
    X[1:-1]=(d[1:]+d[:-1])/(2*h)
    X[0]=(3*d[0]-d[1])/(2*h); X[-1]=(3*d[-1]-d[-2])/(2*h)
    A[1:-1]=np.diff(d,axis=0)/h**2
    A[0]=2*A[1]-A[2]; A[-1]=2*A[-2]-A[-3]
    n=round(w/dt); assert n>=2
    M=crm(u,u,n); O=crm(u,X,n)
    D=np.sqrt(np.sum(X*X,axis=1)+np.sum(A*X,axis=1)**2)
    S=np.hypot(M,O); J=np.log((np.e+D)/(np.e+S))
    z=np.full(len(u),np.nan+1j*np.nan); valid=np.isfinite(S)
    z[valid]=0; m=valid&(S>0); z[m]=pc*J[m]*(M[m]+1j*O[m])/S[m]
    return z
def compute(d,dt,w):
    z={k:calc(d[cols].to_numpy(),dt,k,w) for k,cols in {
      'm':['q_x_m','q_y_m','q_z_m'],'th':['thermal_U_relative_J'],
      'Q':['cap_Q_C'],'i':['motor_I_A']}.items()}
    z['em']=z['Q']+z['i']; z['total']=z['m']+z['th']+z['em']
    return z
def mean(a): return float(np.nanmean(a)) if np.isfinite(a).any() else None
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--src',type=Path,default=Path('../resultats'));ap.add_argument('--out',type=Path,default=Path('resultats')); a=ap.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    source=json.loads((a.src/'manifest.json').read_text()); ds={}; zs={}; stats=[]; sensitivity=[]; comparisons=[]; phases=[(0,30),(30,90),(90,150),(150,210),(210,270),(270,330),(330,420.1)]
    dt=source['obs_s']
    for p in P:
        f=a.src/(p+'.csv.gz'); assert hashlib.sha256(f.read_bytes()).hexdigest()==source['programs'][p]['csv_sha256']
        d=pd.read_csv(f,float_precision="round_trip"); ds[p]=d; t=d.t_s.to_numpy(); z=compute(d,dt,2.5); zs[p]=z
        output={'t_s':t,'history_complete':np.isfinite(z['m']),'derivative_centered':(t>t[0])&(t<t[-1])}
        for k,b in z.items():
            output.update({k+'_re':b.real,k+'_im':b.imag,k+'_abs':abs(b),k+'_arg_rad':np.where(abs(b)>0,np.angle(b),np.nan)})
            for lo,hi in [(0,420.1)]+phases:
                mask=(t>=lo)&(t<hi)&np.isfinite(b); 
                stats.append(dict(program=p,substrat=k,debut=lo,fin=hi,n=int(mask.sum()),mean_abs=mean(abs(b[mask])),max_abs=float(max(abs(b[mask]))) if mask.any() else None,mean_re=mean(b[mask].real),mean_im=mean(b[mask].imag)))
        pd.DataFrame(output).to_csv(a.out/(p+'.csv.gz'),index=False,compression={'method':'gzip','mtime':0})
        for w in (1,6,120):
            # 120 s only thermal, matching passive reference (history 240 s)
            zz={'th':calc(d[['thermal_U_relative_J']],dt,'th',w)} if w==120 else compute(d,dt,w)
            for k,v in zz.items():
                valid=np.isfinite(v)&np.isfinite(z[k]); sensitivity.append(dict(program=p,substrat=k,w=w,n=int(valid.sum()),mean_abs=mean(abs(v[valid])),mean_difference=mean(abs(v[valid]-z[k][valid]))))
    # C1: observed one-second displacement relative to the actual same-program state one second before
    # comparison not a maximum capacity: test pointwise and finite observed maximum
    for p in P:
        d=ds[p]; z=zs[p]; t=d.t_s.to_numpy()
        for k,col,den,tau in [('m','p_kg_m_s',12,1),('th','thermal_U_relative_J',180*303.15,120),('Q','cap_Q_C',10,5)]:
            n=round(tau/dt); x=d[col].to_numpy(); v=(x[n:]-x[:-n])**2/(2*den*tau); b=abs(z[k][n:]); valid=np.isfinite(b)
            comparisons.append(dict(candidate='C1',program=p,substrat=k,horizon=tau,n=int(valid.sum()),max_rhs=float(v[valid].max()),max_b=float(b[valid].max()),mae=mean(abs(v[valid]-b[valid])),correlation=float(np.corrcoef(v[valid],b[valid])[0,1]) if np.std(v[valid])*np.std(b[valid]) else None))
        # C3 finite accessible pair from truly common state at 30 s, endpoint at 330 s.
        for col in ['p_kg_m_s','thermal_U_relative_J','cap_Q_C','motor_I_A','q_x_m']:
            assert d.loc[d.t_s==30,col].iloc[0]==ds['open'].loc[ds['open'].t_s==30,col].iloc[0]
        end=d.t_s==330; r=ds['open']
        terms=[float(((d.loc[end,col]-r.loc[end,col])**2/(2*den)).iloc[0]) for col,den in [('p_kg_m_s',12),('thermal_U_relative_J',180*303.15),('cap_Q_C',10)]]
        comparisons.append(dict(candidate='C3_common_start_pair',program=p,substrat='total',horizon=300,rhs_pair_W=sum(terms)/300,b_at_start=float(abs(z['total'][t==30][0])),mechanical_J=terms[0],thermal_J=terms[1],capacitive_J=terms[2]))
        # C3: same instant reference open, 1s common horizon, no supremum claim
        r=ds['open']; q=(d.p_kg_m_s-r.p_kg_m_s)**2/(2*12)+(d.thermal_U_relative_J-r.thermal_U_relative_J)**2/(2*180*303.15)+(d.cap_Q_C-r.cap_Q_C)**2/(2*10)
        # Actual simultaneously observed differences relative to open; horizon 1 s as nominal scaling, not actual duration of intervention.
        v=q.to_numpy()/1; b=abs(z['total']); valid=(t>=270)&(t<=330)&np.isfinite(b)
        comparisons.append(dict(candidate='C3_observed_only',program=p,substrat='total',horizon=1,n=int(valid.sum()),max_rhs=float(v[valid].max()),max_b=float(b[valid].max()),mae=mean(abs(v[valid]-b[valid]))))
    # C2 exact thermal relaxation around equilibrium, no saturation, no motion, no cap load.
    # Open tau=120, balanced gain 10 => 180/(1.5+10), gain 11 => 180/12.5
    for p,K in [('balanced',10),('balanced_gain',11)]:
        tr=180/(1.5+K); pc=1.5
        comparisons.append(dict(candidate='C2_analytic_equilibrium',program=p,substrat='th',tau_open=120,tau_reg=tr,rhs_rate=180*abs(1/120-1/tr),rhs_gain=pc*abs(1-1.5/(1.5+K)),b_stationary_max=float(np.nanmax(abs(zs[p]['th'][(ds[p].t_s>=5)&(ds[p].t_s<=29)])))))
    pd.DataFrame(stats).to_csv(a.out/'synthese.csv',index=False);pd.DataFrame(sensitivity).to_csv(a.out/'sensibilite.csv',index=False);pd.DataFrame(comparisons).to_csv(a.out/'candidats.csv',index=False)
    fig,axs=plt.subplots(3,1,figsize=(12,8),sharex=True)
    for ax,k in zip(axs,['m','th','em']):
        for p in P: ax.plot(ds[p].t_s,abs(zs[p][k]),label=p,lw=.85)
        ax.set_ylabel('|b_'+k+'| (W nat)'); ax.grid(alpha=.2)
        for x in [30,90,150,210,270,330]:ax.axvline(x,color='gray',alpha=.35,lw=.6)
    axs[0].legend(ncol=3,fontsize=8);axs[-1].set_xlabel('t (s)');fig.tight_layout();fig.savefig(a.out/'b_substrats.png',dpi=145);plt.close(fig)
    # controls: exact zero baseline and 1D/3D embedding, invariance of constant variables
    for p in P:
        d=ds[p]; z=zs[p]
        assert d.thermal_volume_m3.nunique()==1 and d.thermal_amount_mol.nunique()==1
        for k in z: assert np.nanmax(abs(z[k][(d.t_s>=5)&(d.t_s<29)]))==0
        np.testing.assert_allclose(z['m'],calc(d[['q_x_m']],dt,'m'),rtol=1e-10,atol=1e-10,equal_nan=True)
    (a.out/'manifest.json').write_text(json.dumps(dict(parameters=PARAM,source_manifest_sha256=hashlib.sha256((a.src/'manifest.json').read_bytes()).hexdigest(),w_seconds=2.5,dt_observation=dt,python=__import__('sys').version,numpy=np.__version__,pandas=pd.__version__,tests=['stationary zero all six','scalar/vector immersion','constant V,n','input hashes'],output_sha256={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in a.out.glob('*.csv*')}),indent=2))
if __name__=='__main__':main()
