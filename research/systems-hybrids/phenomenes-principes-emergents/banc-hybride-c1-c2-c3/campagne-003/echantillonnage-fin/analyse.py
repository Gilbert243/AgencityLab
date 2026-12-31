"""Fixed contract, exact integer CRM imported unchanged. All results deterministic."""
from pathlib import Path
import sys, json, hashlib, argparse, subprocess, platform
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'recalcul-etat-minimal'))
from recalcul import P,PAR,integers,prep,pipe,dcorr
PAR.update({'Q':(5,10,40),'i':(.05/1.2,1,40),'V':(120, .2/2700,1.5),'n':(120,.2/.0269815385,1.5)})
COLS={'q':['q_x_m'],'v':['dq_x_m_s'],'T':['thermal_T_K'],'U':['thermal_U_relative_J'],'Sth':['thermal_entropy_relative_J_K'],'Q':['cap_Q_C'],'i':['motor_I_A'],'V':['thermal_volume_m3'],'n':['thermal_amount_mol']}
# q and v are vectors (x,0,0) and (vx,0,0); zero coordinates contribute exactly zero to norms/CRM.
W=2.5
GROUP={'m':['q','v'],'th_UVn':['U','V','n'],'th_UST':['U','Sth','T'],'em':['Q','i']}
GRID=[.1,.02,.01,.005,.0025]
BASE=.0025
def read(f): return pd.read_csv(f,dtype=str,keep_default_na=False)
def values(d,dt):
    n=round(W/dt); z={}; maxerr=0.; nt=0; rng=np.random.default_rng(31)
    for k,cols in COLS.items():
        I,sc=integers(d[cols].to_numpy()); pre=prep(I,sc,dt,k); b,theta,M,O=pipe(pre,n);z[k]=b
        if dt==BASE:
            # translation on exact integers: no perturbation of the observations
            bs=pipe(prep(I+10**9*sc,sc,dt,k),n)[0]
            assert np.array_equal(b,bs,equal_nan=True)
            a,x,_,_=pre
            for j in rng.integers(2*n-1,len(a),size=3):
                maxerr=max(maxerr,float(abs(M[j]-dcorr(a[j-n+1:j+1],a[j-2*n+1:j-n+1]))),float(abs(O[j]-dcorr(a[j-n+1:j+1],x[j-2*n+1:j-n+1]))));nt+=2
        assert np.all(b[2*n-1:round(29/dt)]==0)
    for k,keys in GROUP.items():z[k]=sum(z[x] for x in keys)
    z['total_UVn']=z['m']+z['th_UVn']+z['em']
    z['total_UST']=z['m']+z['th_UST']+z['em']
    assert np.array_equal(z['U'],z['th_UVn'],equal_nan=True)
    assert maxerr<1e-15
    return z, maxerr,nt
def diff(a,b,mask):
    # Complex discrepancy, not just amplitude.
    a=a[mask];b=b[mask];e=abs(a-b)
    return dict(mean_abs_error=float(e.mean()),p95_abs_error=float(np.quantile(e,.95)),max_abs_error=float(e.max()),relative_L1=float(e.sum()/max(abs(b).sum(),1e-30)))
def compute(args):
    j,p,src,out=args
    stats=[]; conv=[]; c1=[]; physical=[]; checks=[]; files={}; zs={}; ds={}
    print('start',p,flush=True)
    fn=src/f'fine_{j}.csv';cn=src/f'coarse_{j}.csv'; d=read(fn); c=read(cn);t=d.t_s.to_numpy(float)
    df=d.astype(float); cf=c.astype(float)
    assert len(d)==168001
    for label,f in [('fine',fn),('coarse',cn)]:files[f.name]=hashlib.sha256(f.read_bytes()).hexdigest()
    physical.append(dict(program=p,max_energy_residual_J=float(abs(df.energy_balance_residual_J).max()),max_power_residual_W=float(abs(df.power_balance_residual_W).max()),max_draw_W=float(df.power_source_draw_W.max()),**{k+'_integration_max_error':float(abs(df[k]-cf[k]).max()) for k in ['q_x_m','dq_x_m_s','motor_I_A','thermal_T_K','cap_V_V']}))
    assert physical[-1]['max_energy_residual_J']<.05 and physical[-1]['max_power_residual_W']<1e-8 and physical[-1]['max_draw_W']<=40+1e-8
    z,e,nt=values(d,BASE); checks.append(dict(program=p,translation_tests=len(COLS),decimal_comparisons=nt,max_decimal_error=e))
    # Same observed instants, only integration step changes.
    zc,_,_=values(c.iloc[::2],.005)
    zg={}
    for dt in GRID:
        s=round(dt/BASE)
        z2=z if s==1 else values(d.iloc[::s],dt)[0]
        for k in (*GROUP,'total_UVn','total_UST','Q','i'):
            mask=(t[::s]>=5)&(t[::s]<420)&np.isfinite(z2[k])
            for lo,hi in [(5,420),(270,330)]:
                m=mask&(t[::s]>=lo)&(t[::s]<hi)
                stats.append(dict(program=p,dt_s=dt,component=k,start_s=lo,end_s=hi,n=int(m.sum()),mean_abs=float(abs(z2[k][m]).mean()),max_abs=float(abs(z2[k][m]).max())))
            if s!=1:conv.append(dict(program=p,component=k,comparison='observation',dt_s=dt,**diff(z2[k],z[k][::s],mask)))
            if dt==.005:conv.append(dict(program=p,component=k,comparison='integration',dt_s=dt,**diff(zc[k],z2[k],mask)))
        if dt==.005:zg=z2
    # Candidate C1: original comparators, same preceding fixed physical horizon;
    # plus inductive branch as supplementary diagnostic, not a newly asserted law.
    for k,col,den,tau in [('m','p_kg_m_s',12,1),('th_UVn','thermal_U_relative_J',180*303.15,120),('th_UST','thermal_U_relative_J',180*303.15,120),('Q','cap_Q_C',10,5),('em','cap_Q_C',10,5),('i','motor_I_A',1/(2*.05),.05/1.2)]:
        # Inductive horizon not an integer multiple of BASE: interpolate preceding current at exact tau.
        xx=df[col].to_numpy(); mask=(t>=max(5,tau))&(t<420)
        xprev=np.interp(t[mask]-tau,t,xx);rhs=(xx[mask]-xprev)**2/(2*den*tau);bb=abs(z[k][mask])
        c1.append(dict(program=p,component=k,tau_s=tau,n=len(bb),max_rhs=float(rhs.max()),max_b=float(bb.max()),mean_abs_error=float(abs(bb-rhs).mean()),frac_b_less_rhs=float(np.mean(bb<rhs-1e-12))))
    # Store full precision output (regenerable, only summaries persisted).
    result={'t_s':t}
    for k,b in z.items():result[k+'_re']=b.real.astype(float);result[k+'_im']=b.imag.astype(float)
    path=out/(p+'.csv.gz');pd.DataFrame(result).to_csv(path,index=False,compression={'method':'gzip','mtime':0})
    ds[p]=df.iloc[::40].copy(); zs[p]={k:z[k][::40].astype(complex) for k in (*GROUP,'total_UVn','total_UST','Q','i')}
    print('done',p,flush=True)
    return stats,conv,c1,physical,checks,files,zs,ds
def main(src,out):
    from concurrent.futures import ProcessPoolExecutor
    out.mkdir(parents=True,exist_ok=True)
    stats=[]; conv=[]; c1=[]; c2=[]; c3=[]; physical=[]; redist=[]; checks=[]; files={}; zs={}; ds={}
    with ProcessPoolExecutor(max_workers=6) as pool:
        for a,b,c,d,e,f,g,h in pool.map(compute,[(j,p,src,out) for j,p in enumerate(P)]):
            stats+=a; conv+=b; c1+=c; physical+=d; checks+=e; files.update(f);zs.update(g);ds.update(h)
    # C2: analytic steady unsaturated thermal responses, verified same initial b.
    for p,K in [('balanced',10),('balanced_gain',11)]:
        tau=180/(1.5+K);gain=1.5/(1.5+K)
        c2.append(dict(program=p,passive_tau_s=120,closed_tau_s=tau,static_gain=gain,Eref_J=180,
            rhs_rate_W=180*abs(1/tau-1/120),rhs_gain_W=1.5*abs(1-gain),b_thermal_at_30_W=abs(zs[p]['th_UVn'][300])))
    # C3: actual paired reachable endpoints, identical initial state at 30 s; positive lower
    # bound on supremum over at least those policies. Same historical horizon 300 s.
    r=ds['open']; k0,k1=300,3300
    for p,d in ds.items():
        terms=[(float(d[col].iloc[k1])-float(r[col].iloc[k1]))**2/(2*den) for col,den in [('p_kg_m_s',12),('thermal_U_relative_J',180*303.15),('cap_Q_C',10)]]
        c3.append(dict(program=p,horizon_s=300,mechanical_J=terms[0],thermal_J=terms[1],capacitive_J=terms[2],rhs_pair_W=sum(terms)/300,b_start_UVn_W=abs(zs[p]['total_UVn'][k0]),b_start_UST_W=abs(zs[p]['total_UST'][k0])))
        if p in ('open','balanced'):continue
        r=ds['balanced']
        cols=['power_motor_electric_W','power_heater_W','power_cap_source_W']
        a=d[cols].to_numpy();b=r[cols].to_numpy()
        mask=(a[:,0]>=0)&(b[:,0]>=0)&(abs(a.sum(axis=1)-40)<1e-8)&(abs(b.sum(axis=1)-40)<1e-8)
        rr=.5*abs(a[mask]-b[mask]).sum(axis=1);bb=abs(zs[p]['total_UVn'][mask])
        if len(rr):redist.append(dict(program=p,n=len(rr),max_redistribution_W=float(rr.max()),mean_abs_error_W=float(abs(rr-bb).mean())))
        r=ds['open']
    for name,rows in [('synthese',stats),('convergence',conv),('C1',c1),('C2',c2),('C3',c3),('C3_redistribution',redist),('physique',physical)]:pd.DataFrame(rows).to_csv(out/(name+'.csv'),index=False)
    fig,axs=plt.subplots(3,1,figsize=(12,9),sharex=True)
    for ax,k in zip(axs,['m','th_UVn','em']):
        for p in P:ax.plot(ds[p].t_s,abs(zs[p][k]),lw=.65,label=p)
        ax.set_ylabel('|b| (W) '+k);ax.grid(alpha=.2)
    axs[0].legend(ncol=3,fontsize=8);axs[-1].set_xlabel('Temps (s), affichage décimé à 0,1 s');fig.tight_layout();fig.savefig(out/'agencite.png',dpi=120);plt.close(fig)
    (out/'manifest.json').write_text(json.dumps(dict(w_s=W,period_control_s=.1,integration_s=[.0025,.00125],observations_s=GRID,parameters=PAR,checks=checks,source_hashes=files,output_hashes={x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in sorted(out.glob('*.csv*'))},python=platform.python_version(),numpy=np.__version__,pandas=pd.__version__),indent=2)+'\n')
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--src',type=Path,required=True);a.add_argument('--out',type=Path,default=Path('resultats'));x=a.parse_args();main(x.src,x.out)
