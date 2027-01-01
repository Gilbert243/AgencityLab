"""Reanalyse the observable convention under Galilean boosts without changing beta.
All transformed rows are deterministic transformations of archived positions, not new experiments.
"""
from pathlib import Path
import importlib.util, argparse, json, hashlib, fractions
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
LD=np.longdouble
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent
DEFAULT=ROOT/'agencity-mixed/repo/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/stabilisation/calcul_stable.py'
SOURCE=ROOT/'agencity-macro/derived/observations_fusionnees.parquet'
KEY=['campagne','experience','robot']
BOOSTS=[(1,0,0),(0,-3,0),(4,3,0),(0,0,10)]
E=np.exp(LD(1))

def load_pipeline(path):
    spec=importlib.util.spec_from_file_location('stable',path)
    s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)
    return s

def apply_exact_boost(I,scale,dt,c):
    fq=fractions.Fraction(str(dt))
    t=np.arange(len(I),dtype=object)
    return I*fq.denominator - t[:,None]*scale*fq.numerator*np.asarray(c,dtype=object)[None,:],scale*fq.denominator

def moments(st,I,scale,dt,p):
    n=round(st.W/dt);q=st.centered(p['I'],n)/(LD(n)*LD(str(scale)))
    v=st.centered(p['xn'],n)/(LD(n)*LD(str(scale))*2*LD(str(dt)))
    zp=(np.arange(n,dtype=LD)-(n-1)/2)*LD(str(dt))
    a,b,d=q[n:],q[:-n],v[:-n]
    # Norms are averaged rather than integrated; common normalisation cancels.
    dot=lambda a,b:np.mean(np.sum(a*b,axis=1),axis=1)
    trend=lambda a:np.mean(a*zp,axis=2)
    return dict(n=n,Qp=dot(a,a),Qm=dot(b,b),V=dot(d,d),C=dot(a,b),U=dot(a,d),Hp=trend(a),Hm=trend(b),Hv=trend(d),L=np.mean(zp*zp))

def mixed_prediction(st,p,m,c):
    c=np.asarray(c,dtype=LD);c2=c@c
    Hpm=(m['Hp']+m['Hm'])@c
    qplus=m['Qp']-2*(m['Hp']@c)+c2*m['L'];qminus=m['Qm']-2*(m['Hm']@c)+c2*m['L']
    cross=m['C']-Hpm+c2*m['L'];u=m['U']-m['Hv']@c
    # Numerical cancellation possible if boosted motion has zero variance. Explicit diagnostic exclusion.
    scale=np.maximum.reduce([m['Qp'],m['Qm'],np.full_like(qplus,c2*m['L']),np.full_like(qplus,LD('1e-35'))])
    regular=(qplus>LD('1e-12')*scale)&(qminus>LD('1e-12')*scale)
    M=np.divide(cross,np.sqrt(np.maximum(0,qplus)*np.maximum(0,qminus)),out=np.zeros_like(cross),where=regular).clip(-1,1)
    O=np.divide(u,np.sqrt(np.maximum(0,qplus)*m['V']),out=np.zeros_like(u),where=regular&(m['V']>0)).clip(-1,1)
    v=p['X']-st.TAU*c/st.AREF;a=p['A'];D=np.hypot(np.sqrt(np.sum(v*v,axis=1)),np.sum(a*v,axis=1))[2*m['n']-1:]
    S=np.hypot(M,O);j=np.log1p((D-S)/(E+S));U=np.divide(M+1j*O,S,out=np.zeros_like(M,dtype=np.clongdouble),where=S>0)
    beta=j*U
    return M,O,beta,D,S,regular

def check(st,data,out):
    rows=[];source=0
    for key,g in data.groupby(KEY,sort=True):
        g=g.sort_values('t_s');dt=round(float(np.median(np.diff(g.t_s))),10)
        I,scale=st.integer_positions(g[['position_x_m','position_y_m','position_z_m']].to_numpy())
        p=st.pipeline(I,scale,dt);m=moments(st,I,scale,dt,p)
        ix=slice(2*m['n']-1,None)
        # Last derivative at t>last uses archival endpoint extrapolation, not a causal interior. Exclude last row.
        source+=len(g)
        for c in BOOSTS:
            I2,s2=apply_exact_boost(I,scale,dt,c);q=st.pipeline(I2,s2,dt)
            M,O,beta,D,S,reg=mixed_prediction(st,p,m,c)
            # Where structural intensity approaches numerical non-identifiability, phase is ill-conditioned.
            exact_q=q['S'][ix];reg &= (S>LD('1e-8'))&(exact_q>LD('1e-8'))
            reg[-1]=False
            if not reg.any():continue
            k=LD(str(g.mass_kg.iloc[0]));cv=np.asarray(c,dtype=LD)
            v=p['X']*st.AREF/st.TAU;vv=q['X']*st.AREF/st.TAU;a=p['A']*st.AREF/st.TAU**2;aa=q['A']*st.AREF/st.TAU**2
            K=k*np.sum(v*v,axis=1)/2;Kq=k*np.sum(vv*vv,axis=1)/2
            P=k*np.sum(v*a,axis=1);Pq=k*np.sum(vv*aa,axis=1)
            # Galilean work-energy covariances, independently checked from transformed pipeline.
            kerr=float(np.max(np.abs(Kq-(K-k*(v@cv)+k*(cv@cv)/2))))
            perr=float(np.max(np.abs(Pq-(P-k*(a@cv)))))
            err=float(np.max(np.abs(beta[reg]-q['beta'][ix][reg])))
            merr=float(np.max(np.abs(M[reg]-q['M'][ix][reg])))
            oerr=float(np.max(np.abs(O[reg]-q['O'][ix][reg])))
            delta=abs(q['b'][ix][reg]-p['b'][ix][reg]);angle=abs(np.angle(q['U'][ix][reg]*np.conj(p['U'][ix][reg])))
            row=dict(zip(KEY,key));row.update(boost=str(c),rows=int(reg.sum()),excluded=int(len(reg)-reg.sum()),max_beta_error=err,max_M_error=merr,max_O_error=oerr,acceleration_error=float(np.max(abs(aa-a))),kinetic_covariance_error_J=kerr,resultant_power_covariance_error_W=perr,mean_abs_change_b_W_nat=float(delta.mean()),median_abs_change_b_W_nat=float(np.median(delta)),max_abs_change_b_W_nat=float(delta.max()),frac_change_b_gt_0_1=float(np.mean(delta>LD('.1'))),median_structural_phase_change_rad=float(np.median(angle)))
            rows.append(row)
        print(*key,flush=True)
    df=pd.DataFrame(rows);df.to_csv(out/'boost_archive_checks.csv',index=False)
    assert df.max_beta_error.max()<1e-5,(df.max_beta_error.max())
    assert df.max_M_error.max()<1e-6 and df.max_O_error.max()<1e-6
    summary=df.groupby('boost').apply(lambda z:pd.Series({'rows':int(z.rows.sum()),'excluded':int(z.excluded.sum()),'mean_change_b_W_nat':np.average(z.mean_abs_change_b_W_nat,weights=z.rows),'fraction_change_gt_0_1_W_nat':np.average(z.frac_change_b_gt_0_1,weights=z.rows),'max_change_W_nat':z.max_abs_change_b_W_nat.max(),'max_beta_prediction_error':z.max_beta_error.max(),'max_acceleration_error':z.acceleration_error.max(),'max_kinetic_covariance_error_J':z.kinetic_covariance_error_J.max(),'max_resultant_power_covariance_error_W':z.resultant_power_covariance_error_W.max()}),include_groups=False).reset_index()
    summary.to_csv(out/'boost_summary.csv',index=False)
    return source,summary.to_dict(orient='records')

def synthetic(st,out):
    k=np.arange(-12,3,dtype=object);I0=np.column_stack([k*(k*k-1),0*k,0*k]);i=int(np.where(k==0)[0][0]);assert i>=9
    rows=[]
    for lam in [1,2,4,10,100]:
        I=lam*I0;scale=100
        p=st.pipeline(I,scale,.5)
        for c in [(0,0,0),(0,1,0),(0,3,0),(0,10,0),(0,100,0),(0,1000,0)]:
            J,s=apply_exact_boost(I,scale,.5,c);q=st.pipeline(J,s,.5)
            assert np.all(p['X'][i]==0) and np.all(p['A'][i]==0)
            rows.append({'lambda':lam,'boost_m_s':c[1],'sample_t_s':0,'M':float(q['M'][i]),'O':float(q['O'][i]),'theta':float(q['Theta'][i]),'beta_re':float(q['beta'][i].real),'beta_im':float(q['beta'][i].imag),'b_abs_W_nat':float(abs(q['b'][i])),'resultant_force_N':float(np.linalg.norm(q['A'][i])*12),'same_endpoint_speed_m_s':float(np.linalg.norm(q['X'][i]))})
    d=pd.DataFrame(rows);d.to_csv(out/'synthetic_nonclosure.csv',index=False)
    z=d[d.boost_m_s==0];assert np.max(abs(z.beta_re-z.beta_re.iloc[0]))<1e-14 and np.max(abs(z.beta_im-z.beta_im.iloc[0]))<1e-14
    z=d[d.boost_m_s==3];assert abs(z.iloc[0].beta_im-z.iloc[1].beta_im)>1e-4
    # Free flight: this family yields all admissible real signed contrasts from v->0+ to infinity,
    # while force/power are identically zero; at exact rest S=0 and beta=0 by definition.
    fre=[]
    for s in [0,.01,.1,.5,1,2,3,10,100,1000]:
        J=np.column_stack([np.arange(15,dtype=object)*int(round(s*100)),np.zeros(15,dtype=object),np.zeros(15,dtype=object)])
        p=st.pipeline(J,200,.5)
        beta=float(p['beta'][i].real);expected=0. if s==0 else np.log((np.e+s)/(np.e+1))
        assert abs(beta-expected)<1e-13
        fre.append({'frame_speed_m_s':s,'beta':beta,'b_W_nat':6*beta,'force_N':0,'resultant_power_W':0,'K_frame_J_mass12':6*s*s})
    pd.DataFrame(fre).to_csv(out/'free_flight.csv',index=False)
    fig,axs=plt.subplots(1,2,figsize=(11,4.8))
    for lam,z in d.groupby('lambda'):
        axs[0].plot(z.boost_m_s,z.theta,'o-',label=f'λ={lam}')
    axs[0].set_xscale('symlog',linthresh=1);axs[0].set(xlabel='Vitesse relative du repère (m/s)',ylabel='Θ (rad)',title='Même agencité initiale, covariance différente');axs[0].legend(fontsize=8);axs[0].grid(alpha=.2)
    df=pd.DataFrame(fre);axs[1].plot(df.frame_speed_m_s,df.b_W_nat,'s-',color='#006777');axs[1].axhline(0,color='gray',lw=.8);axs[1].set(xscale='symlog',xlabel='Vitesse dans le repère (m/s)',ylabel='b réel (W·nat)',title='Mouvement libre : force et puissance nulles');axs[1].grid(alpha=.2)
    fig.tight_layout();fig.savefig(out/'boost_nonclosure.png',dpi=140);plt.close(fig)
    return rows,fre

def main(args):
    st=load_pipeline(args.pipeline);out=args.out;out.mkdir(parents=True,exist_ok=True)
    s,f=synthetic(st,out)
    source,summary=check(st,pd.read_parquet(args.source, columns=KEY+['t_s','mass_kg','position_x_m','position_y_m','position_z_m']),out)
    manifest=dict(source_sha256=hashlib.sha256(args.source.read_bytes()).hexdigest(),pipeline_sha256=hashlib.sha256(args.pipeline.read_bytes()).hexdigest(),source_observations=source,boosts=BOOSTS,summary=summary,synthetic_examples=len(s),free_flight_examples=len(f),qualification='algebraic proof plus deterministic transformations; not independent physical experiment')
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2));print(json.dumps(manifest,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--pipeline',type=Path,default=DEFAULT);p.add_argument('--source',type=Path,default=SOURCE);p.add_argument('--out',type=Path,default=HERE/'resultats');main(p.parse_args())
