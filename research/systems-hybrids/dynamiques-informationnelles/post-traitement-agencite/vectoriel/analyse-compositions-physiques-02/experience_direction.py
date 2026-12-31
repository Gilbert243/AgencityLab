"""Discriminating experiment: energy histories identical, orientation history changed.
Uses the archived stable calculation unchanged and exact rational sampled positions.
"""
from pathlib import Path
import importlib.util, itertools, json, argparse, hashlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from fractions import Fraction

HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location('stable',HERE.parent/'stabilisation'/'calcul_stable.py')
STABLE=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(STABLE)
TAU=1.; W=2.5; AREF=1.; E0=.5; T0=293.15
# All amplitudes and directions pre-specified. Same pulse is rotated or reflected only at rest.
DIRECTIONS={'parallel':[(1,0,0)]*6,'alternate':[(1,0,0),(-1,0,0)]*3,
 'blocks':[(1,0,0)]*3+[(-1,0,0)]*3,'orthogonal':[(1,0,0),(0,1,0)]*3,
 'three_axes':[(1,0,0),(0,1,0),(0,0,1)]*2}

def positions(dt,period,amplitudes,directions):
    h=Fraction(str(dt)); T=Fraction(str(period)); n=int(T/h)
    assert n*h==T and Fraction(6,1)/h==int(Fraction(6,1)/h)
    pre=int(Fraction(6,1)/h); total=2*pre+6*n; scale=10*n**6
    I=np.zeros((total+1,3),dtype=object); I[:]=0
    # p(u)=64 u^3(1-u)^3; p(0)=p(1)=p'(0)=p'(1)=p''(0)=p''(1)=0.
    # Amplitudes are tenths of metres (exact). All translations and rotations only
    # affect the vector; physical derivatives of the scalar pulse are identical.
    v=np.zeros(total+1); a=np.zeros(total+1); V=np.zeros((total+1,3)); A=np.zeros((total+1,3))
    u=np.arange(n+1,dtype=float)/n
    dp=192*u**2*(1-u)**2*(1-2*u)
    ddp=384*u*(1-u)*(1-5*u+5*u*u)
    for j,(amp,direction) in enumerate(zip(amplitudes,directions)):
        s=pre+j*n; q=np.array([int(64*amp*k**3*(n-k)**3) for k in range(n+1)],dtype=object)
        I[s:s+n+1]=q[:,None]*np.array(direction,dtype=object)[None,:]
        v[s:s+n+1]=amp/10*dp/float(T); a[s:s+n+1]=amp/10*ddp/float(T)**2
        V[s:s+n+1]=v[s:s+n+1,None]*direction; A[s:s+n+1]=a[s:s+n+1,None]*direction
    t=np.arange(total+1)*float(h)
    mask=(np.arange(total+1)>=pre)&(np.arange(total+1)<=total-int(Fraction(1,1)/h))
    assert np.array_equal(np.sum(V*V,axis=1),v*v)
    assert np.array_equal(np.sum(V*A,axis=1),v*a)
    return I,scale,t,v,a,mask

def integrate(y,t,mask): return float(np.trapezoid(np.asarray(y,dtype=float)[mask],t[mask]))

def series(dt,period,amplitudes,directions,mass=12.,gamma=0.):
    I,sc,t,v,a,mask=positions(dt,period,amplitudes,directions)
    p=STABLE.pipeline(I,sc,dt) # same tau,w,Aref as original campaigns, no change
    pc=mass*E0/TAU
    b=np.asarray(p['beta'],dtype=np.complex128)*pc
    K=mass*v*v/2; Pnet=mass*v*a; Pdrag=gamma*v*v
    Pact=Pnet+Pdrag; heat=Pdrag; entropy=Pdrag/T0
    # Net energy balance analytically: dK/dt = Pnet. Isothermal frictional reservoir.
    # For finite samples the quadrature residue is reported, never forced to zero.
    arrays=dict(K=K,Pnet=Pnet,Pact=Pact,Pdrag=Pdrag,heat=heat,entropy=entropy)
    work=integrate(Pact,t,mask); q=integrate(heat,t,mask)
    values=dict(B_re=integrate(b.real,t,mask),B_im=integrate(b.imag,t,mask),B_abs=integrate(abs(b),t,mask),
        mean_K=integrate(K,t,mask)/(t[mask][-1]-t[mask][0]),work=work,work_in=integrate(np.maximum(Pact,0),t,mask),
        work_out=integrate(np.maximum(-Pact,0),t,mask),heat=q,entropy=integrate(entropy,t,mask),
        residual_J=work-q-(K[mask][-1]-K[mask][0]),Pc_W=pc,T_observation_s=t[mask][-1]-t[mask][0])
    assert np.all(p['history'][mask]); assert np.hypot(values['B_re'],values['B_im'])<=values['B_abs']+1e-10
    return values,arrays,p,b,t,I,sc,mask

def run(out):
    out.mkdir(parents=True,exist_ok=True); rows=[]; checks=[]; examples={}; raw=[]
    # Fixed w,tau; sampling, active sequence duration & scale, material damping, and mass vary independently.
    settings=[(.1,2.5,[10]*6,12.,0.),(.05,2.5,[10]*6,12.,0.),(.025,2.5,[10]*6,12.,0.),(.0125,2.5,[10]*6,12.,0.),
      (.05,2.5,[5,15,10,20,5,15],12.,0.),(.05,1.,[10]*6,12.,0.),(.05,5.,[10]*6,12.,0.),
      (.05,2.5,[5]*6,12.,0.),(.05,2.5,[20]*6,12.,0.),(.05,2.5,[10]*6,12.,2.),(.05,2.5,[10]*6,12.,5.),
      (.05,2.5,[10]*6,6.,2.),(.05,2.5,[10]*6,24.,2.)]
    for j,(dt,period,amps,mass,gamma) in enumerate(settings):
        ref=None; refb=None; results={}
        for name,dirs in DIRECTIONS.items():
            vals,arr,p,b,t,I,sc,m=series(dt,period,amps,dirs,mass,gamma)
            if ref is None: ref=arr; refb=b
            # Exact pointwise equality in the six energy/power/entropy time functions.
            for k,v in arr.items(): assert np.array_equal(v,ref[k]),(name,k)
            if name=='parallel' and j==1:
                assert np.array_equal(p['b'],STABLE.pipeline(I+10**9*sc,sc,dt)['b'])
                assert np.array_equal(p['b'],STABLE.pipeline(-I,sc,dt)['b'])
            vals.update(setting=j,dt_s=dt,period_s=period,amplitudes=';'.join(map(str,amps)),mass_kg=mass,gamma_kg_s=gamma,orientation=name,
                        max_energy_trace_diff=0.,b_L1_diff=integrate(abs(b-refb),t,m),b_sup_diff=float(np.max(abs(b-refb)[m])))
            rows.append(vals);results[name]=vals
            # Preserve each exact grid: integer coordinates / fixed denominator, plus the physical scalar histories and b.
            z=pd.DataFrame(dict(setting=j,orientation=name,t_s=t,x_numerateur=I[:,0].astype(np.int64),y_numerateur=I[:,1].astype(np.int64),z_numerateur=I[:,2].astype(np.int64),position_denominateur=np.int64(sc),b_re=b.real,b_im=b.imag,b_abs=abs(b),included=m))
            for k,value in arr.items():z[k]=value
            raw.append(z)
            if j==2 and name in ['parallel','alternate','orthogonal']:
                examples[name]=(t,np.asarray(I,dtype=float)/float(sc),b,arr,m)
        # Bounds for any deterministic estimator on exactly equal scalar histories: half pairwise target distance.
        for x,y in itertools.combinations(results,2):
            a,q=results[x],results[y]; dist=float(np.hypot(a['B_re']-q['B_re'],a['B_im']-q['B_im']))
            checks.append(dict(setting=j,first=x,second=y,complex_integral_distance=dist,worst_case_complex_error_lower=dist/2,
                         module_integral_distance=abs(a['B_abs']-q['B_abs']),worst_case_module_error_lower=abs(a['B_abs']-q['B_abs'])/2))
    df=pd.DataFrame(rows); pairs=pd.DataFrame(checks)
    # Inverse: same prescribed mechanical position and Pc, different dissipation gamma.
    inv=df[(df.setting.isin([1,9,10]))&(df.orientation=='alternate')].copy()
    for c in ['B_re','B_im','B_abs']: assert np.all(inv[c].to_numpy()==inv[c].iloc[0])
    pd.concat(raw,ignore_index=True).to_parquet(out/'trajectoires_synthetiques.parquet',index=False,compression='zstd')
    df.to_csv(out/'experience_direction.csv',index=False);pairs.to_csv(out/'bornes_identifiabilite.csv',index=False);inv.to_csv(out/'inverse_dissipation.csv',index=False)
    # Independent grid stress retains exact physical equality, tests persistence of observed distinction.
    fig,axs=plt.subplots(3,1,figsize=(10,8),sharex=True)
    for name,(t,x,b,arr,m) in examples.items():
        axs[0].plot(t,x[:,0],label=name);axs[1].plot(t,b.real,label=name);axs[2].plot(t,abs(b),label=name)
    axs[0].set_ylabel('x (m)');axs[1].set_ylabel('Re b (W nat)');axs[2].set_ylabel('|b| (W nat)');axs[2].set_xlabel('t (s)');axs[0].legend(ncol=3);fig.tight_layout();fig.savefig(out/'01_directions_b.png',dpi=150);plt.close(fig)
    fig,axs=plt.subplots(2,1,figsize=(10,6),sharex=True)
    t,_,_,arr,m=examples['parallel'];axs[0].plot(t,arr['K'],color='#244d63');axs[0].set_ylabel('K (J), toutes directions');axs[1].plot(t,arr['Pnet'],color='#b34d4d');axs[1].set_ylabel('dK/dt (W), identique');axs[1].set_xlabel('t (s)');fig.tight_layout();fig.savefig(out/'02_bilans_identiques.png',dpi=150);plt.close(fig)
    tr=[]
    for name,(t,x,b,arr,m) in examples.items():
        z=pd.DataFrame(dict(orientation=name,t_s=t,x_m=x[:,0],y_m=x[:,1],z_m=x[:,2],K_J=arr['K'],Pnet_W=arr['Pnet'],b_re=b.real,b_im=b.imag,b_abs=abs(b),included=m));tr.append(z)
    pd.concat(tr,ignore_index=True).to_csv(out/'trajectoires_exemple.csv.gz',index=False,compression={'method':'gzip','mtime':0})
    result={'settings':len(settings),'trajectories':len(rows),'raw_sample_rows':sum(len(z) for z in raw),'equal_energy_history_pairs':len(checks),'max_pointwise_diff':0.,'max_quadrature_balance_abs_J':float(df.residual_J.abs().max()),
      'reference_pipeline_sha256':hashlib.sha256(Path(SPEC.origin).read_bytes()).hexdigest(),'params':{'tau_s':TAU,'w_s':W,'Aref_m':AREF,'E0_J_kg':E0,'T0_K':T0},'inverse_same_b_exact':True,
      'scope':'ideal prescribed point mass; full scalar mechanical energy/power plus isothermal viscous heat/entropy histories, not all vector forces or microscopic states'}
    (out/'manifest_experience.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2));print(df[df.setting.isin([0,1,2,3,9,10])][['setting','orientation','B_re','B_im','B_abs','mean_K','work','heat']].to_string(index=False));print(inv[['gamma_kg_s','B_abs','work','heat','entropy']].to_string(index=False))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,default=HERE/'resultats');run(ap.parse_args().out)
