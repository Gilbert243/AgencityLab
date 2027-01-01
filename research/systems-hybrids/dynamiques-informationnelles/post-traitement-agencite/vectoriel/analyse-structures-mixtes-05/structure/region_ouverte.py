"""Constructive open-set test for final β and independently selected physical coordinates.
All systems are ideal linear electromechanical actuators with positive parameters; no theory re-tuning.
Numerical ODE solutions are separate from the analytic design and do not use the archived robot simulator.
"""
from __future__ import annotations
import argparse, importlib.util, json, itertools, hashlib, csv
from pathlib import Path
import numpy as np, pandas as pd
from scipy.integrate import solve_ivp, quad
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
STABLE=ROOT/'agencity-mixed/repo/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/stabilisation/calcul_stable.py'

def load(p):
    spec=importlib.util.spec_from_file_location('stable',p)
    st=importlib.util.module_from_spec(spec);spec.loader.exec_module(st);return st

def model(st,lam,c,h):
    # The position is used ONLY to compute the archived functional and prove/openly construct the motion.
    t0=-2*st.W-h; tf=h
    t=np.arange(round((tf-t0)/h)+1)*h+t0
    i=int(np.argmin(abs(t)));t[i]=0.
    q=lambda t:lam*(t+c)**2
    qd=lambda t:2*lam*(t+c)
    qdd=2*lam
    p=np.column_stack([q(t),np.zeros_like(t),np.zeros_like(t)])
    I,scale=st.integer_positions(p);z=st.pipeline(I,scale,h)
    assert len(t)>=2*round(st.W/h)+2 and z['history'][i]
    return t,i,q,qd,qdd,z

def design(st,lam,c,h,target,Cth=100.,G=.8):
    K,I0,volt,J,T0,Pq=target
    t,i,q,qd,qdd,z=model(st,lam,c,h);t0,t1=t[0],t[-1]
    # Explicit inverse design from coordinates at terminal time t=0.
    mass=2*K/qd(0.)**2
    gamma=(volt*I0-J-mass*qd(0.)*qdd)/qd(0.)**2
    k=(mass*qdd+gamma*qd(0.))/I0
    R=J/(I0**2)
    T_bath=T0-Pq/G
    allp=[mass,gamma,k,R,Cth,G,T_bath]
    assert all(v>0 for v in allp),(target,allp)
    Icmd=lambda tm:(mass*qdd+gamma*qd(tm))/k
    VV=lambda tm:k*qd(tm)+R*Icmd(tm)
    p_j=lambda tm:R*Icmd(tm)**2
    a=G/Cth
    initialT=T_bath+np.exp(-a*t0)*(T0-T_bath-quad(lambda tm:np.exp(a*tm)*p_j(tm)/Cth,t0,0,epsabs=1e-11)[0])
    assert initialT>0
    # Solve actual voltage-driven response; desired motion is not substituted inside RHS.
    def rhs(tm,Y):
        xx,vel,temp=Y
        II=(VV(tm)-k*vel)/R
        return [vel,(k*II-gamma*vel)/mass,(R*II**2-G*(temp-T_bath))/Cth]
    z_num=solve_ivp(rhs,(t0,t1),[q(t0),qd(t0),initialT],t_eval=t,rtol=2e-12,atol=2e-12,method='DOP853',max_step=h)
    assert z_num.success
    xx,vel,temp=z_num.y
    assert np.all(temp>0)
    actI=(VV(t)-k*vel)/R
    actV=VV(t)
    actJ=R*actI**2
    actF=(k*actI-gamma*vel)/mass
    actPq=G*(temp-T_bath)
    # Balance identity derives independently from voltage response and mechanical dynamics.
    balance=actV*actI-(mass*vel*actF+gamma*vel**2+actJ)
    num=np.column_stack([xx,np.zeros_like(xx),np.zeros_like(xx)])
    N,scale=st.integer_positions(num);zz=st.pipeline(N,scale,h)
    measured=np.array([mass*vel[i]**2/2,actI[i],actV[i],actJ[i],temp[i],actPq[i]])
    beta0=complex(z['beta'][i]);beta_num=complex(zz['beta'][i])
    return dict(lam=lam,c_s=c,h_s=h,mass_kg=mass,damping=gamma,k_actuator=k,resistance_ohm=R,
        thermal_capacity_J_K=Cth,thermal_conductance_W_K=G,bath_K=T_bath,initial_K=initialT,
        K_J=K,current_A=I0,voltage_V=volt,Pj_W=J,temperature_K=T0,Qdot_W=Pq,
        K_reached_J=float(measured[0]),current_reached_A=float(measured[1]),voltage_reached_V=float(measured[2]),
        Pj_reached_W=float(measured[3]),temperature_reached_K=float(measured[4]),Qdot_reached_W=float(measured[5]),
        beta_re=beta0.real,beta_im=beta0.imag,Theta_rad=float(z['Theta'][i]),b_abs_W_nat=float(abs(z['b'][i])),
        beta_re_reached=beta_num.real,beta_im_reached=beta_num.imag,b_error_W_nat=abs(beta_num-beta0)*st.PC,
        max_target_error=float(np.max(abs(measured-target))),max_motion_error_m=float(np.max(abs(xx-q(t)))),
        max_balance_error_W=float(np.max(abs(balance))),max_rel_beta_error=abs(beta_num-beta0)/abs(beta0),nfev=z_num.nfev)

def main(a):
    st=load(a.stable)
    assert(st.TAU,st.W,st.AREF,st.PC)==(1,2.5,1,6)
    out=a.out;out.mkdir(parents=True,exist_ok=True)
    # For every designed motion, six independent physical coordinates range over the same box.
    target_box=[(4.,12.),(1.2,2.5),(8.,14.),(1.,3.),(295.,315.),(-2.,4.)]
    rows=[]
    for lam,c,h in itertools.product((.24,.36),(5.4,6.1),(.1,.025)):
        for target in itertools.product(*target_box):
            rows.append(design(st,lam,c,h,np.array(target)))
        print(lam,c,h,'verified',len(rows),flush=True)
    tab=pd.DataFrame(rows)
    tab.to_csv(out/'systemes_construits.csv',index=False)
    summary={
        'cases':len(tab),'motion_families':int(tab[['lam','c_s','h_s']].drop_duplicates().shape[0]),
        'physical_cases_per_motion':64,
        'max_target_error_mixed_SI':float(tab.max_target_error.max()),
        'max_motion_error_m':float(tab.max_motion_error_m.max()),
        'max_b_error_W_nat':float(tab.b_error_W_nat.max()),
        'max_balance_error_W':float(tab.max_balance_error_W.max()),
        'min_temperature_K':float(tab[['temperature_K','bath_K','initial_K']].min().min()),
        'min_mass_kg':float(tab.mass_kg.min()),'min_resistance_ohm':float(tab.resistance_ohm.min()),
        'min_gamma':float(tab.damping.min()),'max_beta_spread_fixed_motion':float(max(max(g.beta_re.max()-g.beta_re.min(),g.beta_im.max()-g.beta_im.min()) for _,g in tab.groupby(['lam','c_s','h_s']))),
        'design':'same β by same observation; independent physical degrees of freedom, not statistical independence',
        'pipeline_sha256':hashlib.sha256(a.stable.read_bytes()).hexdigest()}
    assert summary['max_target_error_mixed_SI']<1e-7 and summary['max_motion_error_m']<1e-7 and summary['max_b_error_W_nat']<1e-7 and summary['max_balance_error_W']<1e-9
    # A physical three-parameter similarity orbit, holding complete agencity fixed.
    base_target=np.array([8.,1.8,11.,2.,305.,1.])
    ref=design(st,.30,5.55,.1,base_target)
    trans=[]
    for mu,alpha,xi in itertools.product((.5,1.,2.),(.5,1.,2.),(.9,1.,1.1)):
        target=base_target*np.array([mu,alpha,mu/alpha,mu,xi,mu])
        run=design(st,.30,5.55,.1,target,Cth=100.*mu/xi,G=.8*mu/xi)
        expected=np.array([mu*ref['mass_kg'],mu*ref['damping'],mu/alpha*ref['k_actuator'],mu/alpha**2*ref['resistance_ohm'],xi*ref['bath_K'],xi*ref['initial_K']])
        properties=np.array([run['mass_kg'],run['damping'],run['k_actuator'],run['resistance_ohm'],run['bath_K'],run['initial_K']])
        de=float(np.max(abs(properties-expected)))
        assert de<1e-9
        trans.append(dict(mu=mu,alpha=alpha,xi=xi,max_parameter_error=de,**run))
    tr=pd.DataFrame(trans);tr.to_csv(out/'similarite.csv',index=False)
    summary['similarity_cases']=len(tr);summary['similarity_max_parameter_error']=float(tr.max_parameter_error.max());summary['similarity_max_b_error_W_nat']=float(tr.b_error_W_nat.max())
    # Local Jacobian of the two independent components of β vs motion parameters.
    def agency(lam,c,h):
        z=model(st,lam,c,h);v=z[5]['beta'][z[1]];return np.array([v.real,v.imag],float)
    jrows=[]
    for h in [.1,.025,.01]:
        for eps in [1e-4,1e-5,1e-6]:
            l=.30;c=5.55
            jac=np.column_stack([(agency(l+eps,c,h)-agency(l-eps,c,h))/(2*eps),
                (agency(l,c+eps,h)-agency(l,c-eps,h))/(2*eps)])
            jrows.append(dict(h_s=h,eps=eps,det=float(np.linalg.det(jac)),singular_min=float(np.linalg.svd(jac,compute_uv=False)[-1]),singular_max=float(np.linalg.svd(jac,compute_uv=False)[0])))
    jj=pd.DataFrame(jrows);jj.to_csv(out/'jacobien_beta.csv',index=False)
    assert (jj.det.abs()>1e-4).all()
    summary['local_beta_jacobian_min_abs_det']=float(jj.det.abs().min())
    (out/'manifest.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
    fig,axs=plt.subplots(1,2,figsize=(11,4.6))
    g=tab[(tab.lam==.24)&(tab.c_s==5.4)&(tab.h_s==.1)]
    axs[0].scatter(g.K_J,g.Pj_W,c=g.voltage_V,cmap='viridis',s=55)
    axs[0].set(xlabel='Énergie cinétique (J)',ylabel='Puissance Joule (W)',title='Même β et Θ : six coordonnées libres')
    axs[0].grid(alpha=.2)
    for c in (5.4,5.55,5.7,5.85,6.1):
        q=np.array([agency(l,c,.025) for l in np.linspace(.24,.36,20)])
        axs[1].plot(q[:,0],q[:,1],label=f'c={c} s')
    axs[1].set(xlabel='Re β',ylabel='Im β',title='Image locale bidimensionnelle de β')
    axs[1].legend(fontsize=8);axs[1].grid(alpha=.2)
    fig.tight_layout();fig.savefig(out/'region.png',dpi=150)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--stable',type=Path,default=STABLE);p.add_argument('--out',type=Path,default=HERE/'resultats');main(p.parse_args())
