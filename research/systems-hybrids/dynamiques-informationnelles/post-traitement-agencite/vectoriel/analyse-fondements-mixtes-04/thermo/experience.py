"""Mixed mechanical-agencitic / thermodynamic identifiability study.
Ideal linear electromechanical actuator; multiple isothermal reservoirs.
The agencity calculation is the exact archived, unchanged vector CRM.
"""
from pathlib import Path
import argparse, importlib.util, hashlib, json
import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp, trapezoid
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=Path(__file__).resolve().parent
REL=Path('research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel')
KEY=['campagne','experience','robot']
T_AMB=293.15; C_THERM=180.; G_THERM=1.5
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def archived_stationary(source,dedup,out):
    d=pd.read_parquet(source)
    d.campagne=d.campagne.astype(str).str.zfill(3)
    d=d.sort_values(KEY+['t_s']).reset_index(drop=True)
    g=d.groupby(KEY,sort=False)
    for col,short in [('temperature_K','T'),('entropy_production_J_K','S'),('heat_to_environment_J','Q'),('internal_delta_J','U')]:
        d['d'+short]=g[col].diff()
    d['Tprev']=g.temperature_K.shift()
    d['Vprev']=g.velocity_m_s.shift()
    d['Wprev']=g.omega_rad_s.shift()
    d['bprev']=g.b_abs_W_nat.shift()
    d['dt']=g.t_s.diff()
    d['stationary_length']=0
    for key,k in g:
        pos=k[['position_x_m','position_y_m','position_z_m']].to_numpy()
        reset=np.r_[True,np.any(pos[1:]!=pos[:-1],axis=1)]
        z=np.arange(len(k)); run=z-np.maximum.accumulate(np.where(reset,z,0))+1
        d.loc[k.index,'stationary_length']=run
    # At least 2 n+2 identical recorded positions through t; ensures both endpoint
    # CRM blocks, centered velocity support and acceleration stencil stationary.
    n=np.rint(2.5/d.dt.fillna(0.5)).astype(int)
    mask=d.crm_history_complete&(d.stationary_length>=2*n+2)&(d.b_abs_W_nat==0)&(d.bprev==0)
    mask&=(d.power_electric_W==0)&(d.power_mechanical_W==0)&(d.power_joule_W==0)&(d.power_drag_W==0)&(d.temperature_K>T_AMB+1)&(d.dT<0)&(d.velocity_m_s==0)&(d.omega_rad_s==0)&(d.Vprev==0)&(d.Wprev==0)&(d.dS>1e-8)&(d.dQ>0)&(d['mode'].isin(['wait','arrived']))
    q=d[mask].copy();q['Sdot_total_model_J_K_s']=q.dS/q.dt;q['T0_Sdot_W']=T_AMB*q.dS/q.dt
    q['heat_balance_error_J']=q.dQ+q.dU
    q['dS_int_exact_J_K']=C_THERM*np.log(q.temperature_K/q.Tprev)
    q['dS_tot_exact_J_K']=q.dS_int_exact_J_K+q.dQ/T_AMB
    q['entropy_midpoint_error_J_K']=q.dS-q.dS_tot_exact_J_K
    dd=pd.read_csv(dedup,dtype={'campagne':str});dd.campagne=dd.campagne.str.zfill(3)
    keep=dd.loc[dd.retain,KEY].assign(unique=True)
    q=q.merge(keep,how='left',on=KEY,validate='many_to_one');q['unique']=q.unique.eq(True)
    assert len(q)>0 and (q.T0_Sdot_W>0).all()
    assert q.heat_balance_error_J.abs().max()<1e-7
    assert q.entropy_midpoint_error_J_K.abs().max()<1e-7
    cols=KEY+['t_s','dt','mode','unique','stationary_length','temperature_K','Tprev','dT','dS','dQ','dU','dS_int_exact_J_K','dS_tot_exact_J_K','T0_Sdot_W','heat_balance_error_J','entropy_midpoint_error_J_K','b_abs_W_nat','bprev','power_electric_W','power_joule_W','power_drag_W']
    for start in range(0,len(q),8000):
        q[cols].iloc[start:start+8000].to_csv(out/f'refroidissements_stationnaires_{start//8000:02d}.csv.gz',index=False,compression={'method':'gzip','mtime':0})
    rows=[]
    for scope,a in [('all',q),('deduplicated',q[q.unique])]:
        for campaign,v in [('all',a),*list(a.groupby('campagne'))]:
            rows.append(dict(scope=scope,campagne=campaign,intervals=len(v),trajectories=v[KEY].drop_duplicates().shape[0],duration_s=v.dt.sum(),entropy_J_K=v.dS.sum(),P_equiv_max_W=v.T0_Sdot_W.max(),P_equiv_median_W=v.T0_Sdot_W.median(),max_heat_balance_J=v.heat_balance_error_J.abs().max(),max_entropy_midpoint_error=v.entropy_midpoint_error_J_K.abs().max()))
    table=pd.DataFrame(rows);table.to_csv(out/'stationary_summary.csv',index=False)
    witness=q.loc[q.T0_Sdot_W.idxmax(),cols]
    witness.to_frame().T.to_csv(out/'stationary_witness.csv',index=False)
    return table, q

# Parameters: slider mass m, damping gamma, stiffness kspring; ideal motor k_motor,
# armature L, thermal bath temperatures static. V chosen analytically; independent
# forward integration uses only V(t), no replay of commanded positions/current.
def scenario(name,m,gamma,kspring,k_motor,L,A,period,second):
    omega=2*np.pi/period
    def motion(t):
        q=A*(np.sin(omega*t)+second*np.sin(2*omega*t))
        v=A*omega*(np.cos(omega*t)+2*second*np.cos(2*omega*t))
        a=-A*omega**2*(np.sin(omega*t)+4*second*np.sin(2*omega*t))
        jerk=-A*omega**3*(np.cos(omega*t)+8*second*np.cos(2*omega*t))
        i=(m*a+gamma*v+kspring*q)/k_motor
        idot=(m*jerk+gamma*a+kspring*v)/k_motor
        return q,v,a,i,idot
    return dict(name=name,m=m,gamma=gamma,kspring=kspring,k_motor=k_motor,L=L,A=A,period=period,second=second,motion=motion)
def simulated(st,out):
    scenarios=[scenario('quasi-resonant',2,1.2,2*(2*np.pi/10)**2,2,.1,.6,10,0),
               scenario('nonresonant',2,1.2,3,2,.1,.6,10,0),
               scenario('two-harmonics',2,1.2,3,2,.1,.6,5,.13),
               scenario('viscous-heavy',5,2.0,1.4,2.8,.07,.4,5.0,.08)]
    # All trajectories run on a multiple of the common period; windows unchanged.
    bath_cases=[('one',300.,300.),('two-mild',293.15,313.15),('two-wide',280.,350.)]
    dts=[.1,.05,.025];resistors=[.25,1.,4.,16.,64.]
    rows=[];samples=[];fwd=[]
    for c in scenarios:
      mot=c['motion']; m,gamma,kspring,k_motor,L=[c[x] for x in ('m','gamma','kspring','k_motor','L')]
      for dt in dts:
        duration=4*c['period']; n=round(duration/dt); t=np.arange(n+3)*dt
        q,v,a,i,idot=mot(t);loc=np.c_[q,np.zeros_like(q),np.zeros_like(q)]
        exact,scale=st.integer_positions(np.round(loc,12))
        # Full observable carries no bath allocation parameter.
        p=st.pipeline(exact,scale,dt)
        z=np.asarray(p['b'],complex); beta=np.asarray(p['beta'],complex);theta=np.asarray(p['Theta'],float)
        valid=p['history'].copy();valid[-1]=False
        h=round(c['period']/dt)*3
        # Final complete period has a valid history for all period lengths.
        w=slice(h,n);ss=slice(h,n+1);assert valid[ss].all()
        B=trapezoid(z[ss],t[ss]); Bmod=trapezoid(abs(z[ss]),t[ss])
        K=.5*m*v*v; U=.5*kspring*q*q; E_mag=.5*L*i*i
        drag=gamma*v*v; em=k_motor*i*v
        fb=k_motor*v+L*idot
        for R in resistors:
          V=fb+R*i; P_el=V*i; P_j=R*i*i
          power_bal=P_el-(P_j+em+L*i*idot)
          mec_bal=em-(m*v*a+kspring*q*v+drag)
          balance=P_el-(P_j+drag+m*v*a+kspring*q*v+L*i*idot)
          assert max(abs(power_bal))<1e-10 and max(abs(mec_bal))<1e-10 and max(abs(balance))<1e-10
          joule=trapezoid(P_j[ss],t[ss]);diss=trapezoid(drag[ss],t[ss]);input_work=trapezoid(P_el[ss],t[ss])
          change_energy=(K+U+E_mag)[n]-(K+U+E_mag)[h]
          cycle_error=input_work-joule-diss-change_energy
          assert abs(cycle_error)<1e-9
          vmax=max(abs(V));imax=max(abs(i));admissible=vmax<=24 and imax<=5
          # Forward solve for a finite-voltage admissible pair + high-R numerical test.
          if dt==.05 and R in (1.,4.,16.,64.):
            init=mot(0.0)
            def voltage_at(s): 
                _,vv,_,ii,ii_dot=mot(s)
                return k_motor*vv+L*ii_dot+R*ii
            def ode(s,y):
                x,vel,curr=y
                return [vel,(k_motor*curr-gamma*vel-kspring*x)/m,(voltage_at(s)-R*curr-k_motor*vel)/L]
            sol=solve_ivp(ode,(0,t[-1]),[init[0],init[1],init[3]],method='Radau',rtol=1e-9,atol=1e-11,t_eval=t)
            assert sol.success
            err=np.max(np.abs(sol.y-np.stack([q,v,i])),axis=1)
            assert max(err)<1e-7
            fwd.append(dict(scenario=c['name'],dt=dt,R=R,max_q_error_m=err[0],max_v_error_m_s=err[1],max_i_error_A=err[2],qualified_bound_24V_5A=admissible,nfev=sol.nfev))
          for bath,Tc,Th in bath_cases:
            for alpha in (0.,.25,.5,.75,1.):
              # Constant total R, partitionable physical Joule power. Same V,i,q.
              # alpha is fraction of R on cold bath; gamma drag dumps to 300 K.
              sc=alpha*P_j/Tc; sh=(1-alpha)*P_j/Th; sm=drag/300.; sigma=sc+sh+sm
              Spr=trapezoid(sigma[ss],t[ss]); lo=diss/300.+joule/max(Tc,Th); hi=diss/300.+joule/min(Tc,Th)
              assert lo-1e-12<=Spr<=hi+1e-12
              if Tc!=Th and joule>0:
                  alpha_hat=((Spr-diss/300.)/joule-1/Th)/(1/Tc-1/Th)
                  assert abs(alpha_hat-alpha)<1e-12
              else: alpha_hat=np.nan
              rows.append(dict(scenario=c['name'],dt_s=dt,R_ohm=R,bath=bath,Tcold_K=Tc,Thot_K=Th,alpha=alpha,max_voltage_V=vmax,max_current_A=imax,admissible_24V_5A=admissible,period_s=c['period'],m_kg=m,integrated_b_re_J_nat=B.real,integrated_b_im_J_nat=B.imag,integrated_b_mod_J_nat=Bmod,mean_b_mod_W_nat=Bmod/c['period'],joule_J=joule,damping_J=diss,electric_input_J=input_work,entropy_J_K=Spr,entropy_min_J_K=lo,entropy_max_J_K=hi,alpha_inverse=alpha_hat,cycle_balance_error_J=cycle_error,max_balance_W=max(abs(balance)),fraction_exceeding_b=float(np.mean((300*sigma[w])>abs(z[w]))),max_P_equiv_W=max(300*sigma[w])))
              if c['name']=='two-harmonics' and dt==.05 and ((R==1 and bath=='two-wide' and alpha in (0.,1.)) or (R==4 and bath=='two-wide' and alpha==1.)):
                samples.append(pd.DataFrame(dict(t_s=t,scenario=c['name'],R=R,bath=bath,alpha=alpha,q_m=q,v_m_s=v,i_A=i,V_V=V,energy_mech_J=K+U,energy_magnetic_J=E_mag,P_elec_W=P_el,P_joule_W=P_j,P_drag_W=drag,b_re=z.real,b_im=z.imag,b_abs=abs(z),beta_re=beta.real,beta_im=beta.imag,theta=theta,valid=valid,sigma_J_K_s=sigma,cold_heat_W=alpha*P_j,hot_heat_W=(1-alpha)*P_j)))
    a=pd.DataFrame(rows);a.to_csv(out/'actuator_energy_entropy.csv',index=False);pd.DataFrame(fwd).to_csv(out/'forward_checks.csv',index=False)
    raw=pd.concat(samples,ignore_index=True);raw.to_csv(out/'actuator_witnesses.csv.gz',index=False,compression={'method':'gzip','mtime':0})
    # Verify identity of *every* archived macro observable between two partition endpoints.
    v=raw[(raw.R==1)&(raw.alpha==0)].reset_index(drop=True);w=raw[(raw.R==1)&(raw.alpha==1)].reset_index(drop=True)
    invariant=[x for x in v.columns if x not in ('alpha','sigma_J_K_s','cold_heat_W','hot_heat_W')]
    assert v[invariant].equals(w[invariant])
    assert np.any(v.sigma_J_K_s!=w.sigma_J_K_s)
    v2=raw[(raw.R==4)&(raw.alpha==1)].reset_index(drop=True)
    invariants_motion=['q_m','v_m_s','i_A','energy_mech_J','energy_magnetic_J','b_re','b_im','b_abs','beta_re','beta_im','theta']
    assert w[invariants_motion].equals(v2[invariants_motion])
    ranges=a[a.bath=='one'].groupby(['scenario','dt_s','R_ohm']).entropy_J_K.agg(['min','max']); assert (ranges['max']-ranges['min']).max()<1e-12
    return a,pd.DataFrame(fwd),raw
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True);ap.add_argument('--source',type=Path,required=True);ap.add_argument('--out',type=Path,default=P/'resultats');args=ap.parse_args();out=args.out;out.mkdir(exist_ok=True,parents=True)
    stpath=args.repo/REL/'stabilisation/calcul_stable.py'
    sp=importlib.util.spec_from_file_location('stable',stpath);st=importlib.util.module_from_spec(sp);sp.loader.exec_module(st)
    dedup=args.repo/REL/'analyse-compositions-physiques-02/resultats/trajectoires_dedup.csv'
    ss,q=archived_stationary(args.source,dedup,out)
    a,f,raw=simulated(st,out)
    print(ss.to_string(index=False));print('forward checks max:',f.select_dtypes('number').max())
    # Three matched regimes in the final figure; same total R=1, different allocation;
    # same trajectory R=4 retains same b, changes even aggregate Joule power.
    witness=a[(a.scenario=='two-harmonics')&(a.dt_s==.05)&(a.bath=='two-wide')&(a.alpha.isin([0.,1.]))&(a.R_ohm.isin([1.,4.]))]
    print(witness[['R_ohm','alpha','max_voltage_V','max_current_A','integrated_b_mod_J_nat','electric_input_J','joule_J','entropy_J_K','entropy_min_J_K','entropy_max_J_K','fraction_exceeding_b','max_P_equiv_W']].to_string(index=False))
    meta={'source_sha256':sha(args.source),'stable_sha256':sha(stpath),'dedup_sha256':sha(dedup),'archived_stationary_intervals':len(q),'dedup_stationary_intervals':int(q.unique.sum()),'archived_stationary_max_T0sigma_W':float(q.T0_Sdot_W.max()),'model_scenarios':a.scenario.nunique(),'model_rows':len(a),'forward_checks':len(f),'admissible_voltage_current_rows':int(a.admissible_24V_5A.sum()),'fixed_totalR_macro_equality':True,'differentR_motion_equal':True,'single_temperature_control':True,'max_cycle_balance_error_J':float(a.cycle_balance_error_J.abs().max()),'max_power_balance_error_W':float(a.max_balance_W.abs().max()),'maximum_R_stress_ohm':float(a.R_ohm.max()),'model_only':'Ideal linear electromechanics, fixed bath temperatures, no material measurement'}
    (out/'manifest.json').write_text(json.dumps(meta,indent=2)+'\n')
    fig,axs=plt.subplots(2,1,figsize=(10,8),layout='constrained')
    for (R,alpha),xx in raw.groupby(['R','alpha']):
        use=xx[(xx.t_s>=15)&(xx.t_s<20)]
        axs[0].plot(use.t_s,300*use.sigma_J_K_s,label=f'R={R:g} Ω, fraction froide={alpha:g}')
    axs[0].plot(use.t_s,use.b_abs,'k--',label='|b| mécanique (identique pour les trois)')
    axs[0].plot(use.t_s,use.P_joule_W,color='gray',alpha=.5,label='P Joule pour R=4 Ω')
    axs[0].set(xlabel='t (s)',ylabel='W ou W·nat selon grandeur',title='Même mouvement ; redistribution du coût entre bains et résistance');axs[0].legend(fontsize=8)
    r=q[(q.campagne=='002')&(q.experience=='graine_901')&(q.robot=='Safe')]
    axs[1].scatter(r.t_s,r.T0_Sdot_W,s=7,label='T ambiante × production entropy')
    axs[1].axhline(0,color='k',ls='--',label='|b| mécanique = 0')
    axs[1].set(xlabel='t (s)',ylabel='W ou W·nat selon grandeur',title='Campagne 002 : refroidissements strictement stationnaires');axs[1].legend(fontsize=8)
    fig.savefig(out/'thermo_indiscernabilite.png',dpi=130)
    print(json.dumps(meta,indent=2))
if __name__=='__main__':main()
