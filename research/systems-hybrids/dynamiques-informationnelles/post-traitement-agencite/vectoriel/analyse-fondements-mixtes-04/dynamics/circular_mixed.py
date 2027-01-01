"""Discriminating experiment: force lattice at fixed kinetic state and fixed mechanical agencity.
No theory parameter is changed; synthetic circular/perturbed circular motions.
Pass archived vector stable code path as argument; no physical hardware experiment.
"""
from pathlib import Path
import argparse, importlib.util, json, hashlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
p=argparse.ArgumentParser()
p.add_argument('--stable', required=True, type=Path)
p.add_argument('--out', default=Path(__file__).parent, type=Path)
args=p.parse_args(); out=args.out;out.mkdir(exist_ok=True, parents=True)
sp=importlib.util.spec_from_file_location("stable",args.stable);st=importlib.util.module_from_spec(sp);sp.loader.exec_module(st)
W,TAU,AREF,PC=st.W,st.TAU,st.AREF,st.PC
assert (W,TAU,AREF,PC)==(2.5,1,1,6)
m=12.;v=2.2; base_omega=0.8
def run(w,h,R,sign=1,ellipse=0.,zspeed=0.,noise=0.,seed=2027):
    t=np.arange(0,15+h/2,h)
    x=np.stack([R*(1+ellipse)*np.cos(w*t),sign*R*(1-ellipse)*np.sin(w*t),zspeed*t],axis=-1)
    if noise:
        x=x+np.random.default_rng(seed).normal(0,noise,x.shape)
    I,sc=st.integer_positions(x)
    f=st.pipeline(I,sc,h)
    keep=f['history']&(t>=2*W+h)&(t<t[-1]-h)&(f['S']>0)
    beta=np.asarray(f['beta'][keep],complex);theta=np.asarray(f['Theta'][keep],float)
    speed=np.linalg.norm(np.asarray(f['X'][keep],float),axis=1)*AREF/TAU
    A= np.linalg.norm(np.asarray(f['A'][keep],float),axis=1)*AREF/TAU**2
    physical_p=m*np.sum(np.asarray(f['A'][keep],float)*np.asarray(f['X'][keep],float),axis=1)*AREF**2/TAU**3
    return beta,theta,speed,m*A,physical_p,keep,t
def circular_result(h,k,mode,sign):
    w=base_omega+2*np.pi*k/W
    if w*h>=np.pi: return None
    # continuum holds actual physical speed fixed; sampled holds centered difference speed fixed
    R=v/w if mode=='physical' else v*h/np.sin(w*h)
    beta,theta,speed,F,P,_,_=run(w,h,R,sign)
    centered_speed=R*np.sin(w*h)/h
    analytic_beta=np.log((np.e+TAU*centered_speed/AREF)/(np.e+1.))*np.exp(1j*w*W)
    continuum_beta=np.log((np.e+TAU*v/AREF)/(np.e+1.))*np.exp(1j*w*W)
    formula_Fd=2*m*centered_speed/h*np.tan(w*h/2)
    phase_err=np.max(abs(np.exp(1j*theta)-np.exp(1j*(2*W/h)*np.arctan(h*F/(2*m*speed)))))
    classical_phase_err=np.max(abs(np.exp(1j*theta)-np.exp(1j*w*W)))
    return dict(mode=mode,h=h,k=k,omega=w,sign=sign,R=R,actual_v=R*w,K_true=.5*m*(R*w)**2,
        Kc_expected=.5*m*centered_speed**2,Kc_mean=float(np.mean(.5*m*speed**2)),F_true=m*R*w*w,
        Fd_expected=formula_Fd,Fd_mean=float(np.mean(F)),P_max=float(np.max(abs(P))),beta_re=float(beta.mean().real),
        beta_im=float(beta.mean().imag),beta_abs=float(abs(beta.mean())),err_analytic_beta=float(np.max(abs(beta-analytic_beta))),
        err_continuum_beta=float(np.max(abs(beta-continuum_beta))),err_phase=float(phase_err),err_classical_phase=float(classical_phase_err),
        err_Fd=float(np.max(abs(F-formula_Fd))),n=len(beta))
rows=[]
for mode in ('physical','sampled'):
    for h in (.5,.25,.1,.05,.025,.0125,.005):
        for k in (0,1,2,3,5,10,20,40):
            for sign in (-1,1):
                r=circular_result(h,k,mode,sign)
                if r:rows.append(r)
tab=pd.DataFrame(rows)
tab.to_csv(out/'force_lattice.csv',index=False)
# Test uniqueness of phase inversion in a declared low-frequency band:
# theta is taken in (-pi,pi]; physical positive frequency in (0,2pi/W) has one branch.
# Stress model departure by ellipticity, axial speed and position noise (the model is not exact in these regimes).
stress=[]
for mode, vals in [('ellipse',(0.,.001,.01,.1,.3)),('axial',(0.,.01,.1,.5,1.0)),('noise',(0.,1e-8,1e-6,1e-4,1e-3))]:
    for val in vals:
        for h in (.1,.025):
            w=base_omega; R=v/w
            kw={dict(ellipse='ellipse',axial='zspeed',noise='noise')[mode]:val}
            beta,theta,speed,F,P,keep,t=run(w,h,R,**kw)
            # Compare agency-derived force, under circular model and correct branch, to finite difference acceleration.
            w_est=np.mod(theta,2*np.pi)/W
            f_est=2*m*speed/h*np.tan(w_est*h/2)
            # Classical speed already present; compare all errors to direct centered acceleration derived from positions.
            rel=np.abs(f_est-F)/np.maximum(F,1e-20)
            stress.append(dict(mode=mode,value=val,dt=h,n=len(rel),median_rel=float(np.median(rel)),p95_rel=float(np.quantile(rel,.95)),max_rel=float(rel.max()),
                mean_omega=float(w_est.mean()),mean_Beta_abs=float(abs(beta).mean()),max_power=float(abs(P).max())))
            # raw single-observation estimates
            pd.DataFrame(dict(t=t[keep],theta=theta,beta_real=beta.real,beta_imag=beta.imag,speed=speed,F_central=F,F_from_phase=f_est,
                              power=P)).to_csv(out/f"stress_{mode}_{val:g}_{h:g}.csv",index=False)
stres=pd.DataFrame(stress);stres.to_csv(out/'stress_summary.csv',index=False)
# Validate exact sampled formula up to decimal quantization/trigonometric generation error.
# Do not conflate numerical proof check with measurement.
assert tab.err_analytic_beta.max()<1e-10,tab.sort_values('err_analytic_beta').tail()
assert tab.err_phase.max()<1e-9
assert tab.err_Fd.max()<1e-7
# alias collisions at fixed h, Kc exact to numerical calculation
coll=[]
for h,g in tab[(tab['mode']=='sampled')&(tab.sign==1)].groupby('h'):
    g=g.sort_values('k');a=g.iloc[0]
    for _,r in g.iterrows():
        coll.append(dict(dt=h,k=int(r['k']),force_ratio=r.Fd_mean/a.Fd_mean,delta_beta=abs(complex(r.beta_re,r.beta_im)-complex(a.beta_re,a.beta_im)),
                         delta_Kc_J=abs(r.Kc_mean-a.Kc_mean),true_speed_ratio=r.actual_v/a.actual_v))
ct=pd.DataFrame(coll);ct.to_csv(out/'collision_summary.csv',index=False)
assert ct.delta_beta.max()<1e-10 and ct.delta_Kc_J.max()<1e-9
# Different frequency branches are distinct even though phase output coincides.
g=tab[(tab['mode']=='sampled')&(tab.sign==1)&(tab.h==.0125)].sort_values('k')
fig,ax=plt.subplots(figsize=(8,4.8))
ax.scatter(g.k,g.Fd_mean,label='force discrète',marker='o');ax.scatter(g.k,g.F_true,label='force continue (même vitesse centrée)',marker='x');ax.set(xlabel='Branche entière k',ylabel='Force (N)',title='Même β, Θ et Kc ; forces différentes')
ax.grid(alpha=.25);ax.legend();fig.tight_layout();fig.savefig(out/'force_lattice.png',dpi=150);plt.close(fig)
fig,axs=plt.subplots(1,3,figsize=(12,3.8))
for ax,(mode,sub) in zip(axs,stres.groupby('mode',sort=False)):
    for h,q in sub.groupby('dt'):
        ax.plot(q.value,q.p95_rel*100,'o-',label=f'h={h}s')
    ax.set(xlabel=mode,ylabel='Erreur relative P95 (%)',title='Écart au cercle');ax.legend();ax.grid(alpha=.2)
fig.tight_layout();fig.savefig(out/'stress.png',dpi=150);plt.close(fig)
summary=dict(stable_sha256=hashlib.sha256(args.stable.read_bytes()).hexdigest(),rows=len(tab),points_total=int(tab.n.sum()),stress_rows=len(stres),stress_points=int(stres.n.sum()),
 parameters={'m_kg':m,'v_ref_m_s':v,'W_s':W,'tau_s':TAU,'Aref_m':AREF,'Pc_W':PC},
 max_beta_analytic_err=float(tab.err_analytic_beta.max()),max_phase_err=float(tab.err_phase.max()),max_Fd_error_N=float(tab.err_Fd.max()),
 max_collision_beta=float(ct.delta_beta.max()),max_collision_Kc_J=float(ct.delta_Kc_J.max()),max_collision_force_ratio=float(ct.force_ratio.max()),
 example_00125=ct[ct.dt==.0125].to_dict(orient='records'), warning='Numerical exact-circle and perturbation models only; no measured field or hardware.')
(out/'summary.json').write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))
