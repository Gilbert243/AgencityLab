"""Observational non-closure of the informational loop, independent analytic solution.
No re-fitting or changes to archived mechanical beta/b. q serves only as forward model input.
"""
from pathlib import Path
import argparse,importlib.util,hashlib,json,itertools
import numpy as np,pandas as pd
from scipy.integrate import quad
HERE=Path(__file__).resolve().parent
def load(path):
 s=importlib.util.spec_from_file_location('stable',path);o=importlib.util.module_from_spec(s);s.loader.exec_module(o);return o
def displacement(t,m,k,c,J):
 t=np.maximum(t,0.0);a=c/(2*m);w2=k/m-a*a;v0=J/m;z=np.exp(-a*t)
 if w2>1e-14:
  w=np.sqrt(w2);h=np.sin(w*t)/w;dh=np.cos(w*t)
 elif w2< -1e-14:
  w=np.sqrt(-w2);h=np.sinh(w*t)/w;dh=np.cosh(w*t)
 else:h=t;dh=np.ones_like(t)
 return v0*z*h,v0*z*(dh-a*h)
def run(st,stable,out,stress=False):
 out.mkdir(parents=True,exist_ok=True);records=[];samples=[];pre=[];balances=[]
 grid=([.025,.0125],[12.],[.1,1.5],[.2,2.5],[.2,5.]) if stress else ([.05,.025],[6.,12.,24.],[.5,1.],[.6,1.2],[1.,3.])
 for dt,m,amp,om,J in itertools.product(*grid):
  t=np.arange(-10,10+dt/2,dt);q=amp*np.sin(om*t);v=amp*om*np.cos(om*t);a=-amp*om*om*np.sin(om*t)
  ir,scale=st.integer_positions(q.reshape(-1,1));ref=st.pipeline(ir,scale,dt);idx=(t<-dt*1.5)&ref['history'];after=(t>=dt)&(t<=8);post=(t>=-1e-10); mphase=(t>=-1e-10)&(t<=8+1e-10)
  for krel,crel in itertools.product(*(([.05,.5,64],[0.,.1,2.,8.,32.]) if stress else ([.25,1,4,16],[0.,.25,1.,4.]))):
   k=m*krel;c=m*crel;er,ed=displacement(t,m,k,c,J);er[~post]=0;ed[~post]=0
   # The model uses identical prescribed feedforward before intervention. Gain differences are internal programme.
   ea=(-k*er-c*ed)/m;qa=q+er;va=v+ed;force=m*(a+ea);baseforce=m*a
   I,scale=st.integer_positions(np.stack([q,qa],axis=1));p=st.pipeline(I[:,1:2],scale,dt);ref=st.pipeline(I[:,0:1],scale,dt)
   assert np.array_equal(I[t<-dt*1.5,0],I[t<-dt*1.5,1])
   assert np.max(abs(p['b'][idx]-ref['b'][idx]))<1e-14,(dt,m,amp,om,J,krel,crel)
   E=.5*m*ed**2+.5*k*er**2
   wrel=np.asarray(c*ed**2);mask=mphase;ts=t[mask];den=J*J/(2*m)
   energy_end=float(E[mask][-1]);w_trap=float(np.trapezoid(wrel[mask],ts));w_exact,werr=quad(lambda t:float(c*displacement(np.asarray(t),m,k,c,J)[1]**2),0.,8.,epsabs=1e-12,epsrel=1e-12,limit=200)
   eq=float(abs(energy_end+w_exact-den))
   work=np.trapezoid((force*va-baseforce*v)[mask],ts)
   kinetic=.5*m*va**2;kin_ref=.5*m*v**2
   b=np.asarray(p['b'],complex);br=np.asarray(ref['b'],complex)
   int_delta=np.trapezoid(abs(b-br)[after],t[after]);int_module=np.trapezoid(abs(b)[after],t[after]);refmodule=np.trapezoid(abs(br)[after],t[after])
   rec=dict(dt=dt,m=m,reference_amp=amp,reference_omega=om,impulse_N_s=J,k_over_m=krel,c_over_m=crel,pre_points=int(idx.sum()),pre_beta_max_error=float(np.max(abs(b[idx]-br[idx]))),pre_kinetic_mean_J=float(kin_ref[idx].mean()),pre_force_mean_N=float(np.mean(abs(baseforce[idx]))),pre_b_module_mean=float(np.mean(abs(br[idx]))),post_max_abs_kinetic_change_J=float(max(abs(kinetic[after]-kin_ref[after]))),post_mean_kinetic_J=float(kinetic[after].mean()),post_actuator_work_change_J=float(work),relative_energy_initial_J=den,relative_energy_final_J=energy_end,relative_feedback_extraction_J=w_exact,relative_feedback_trapezoid_J=w_trap,relative_quadrature_error_estimate_J=werr,relative_balance_abs_error_J=eq,integral_b_deviation=float(int_delta),integral_b_abs=float(int_module),reference_integral_b_abs=float(refmodule))
   records.append(rec)
   if ((not stress and dt==.025 and m==12 and amp==1 and om==1.2 and J==3 and krel in [1,16] and crel in [0,4]) or (stress and dt==.025 and m==12 and amp==.1 and om==2.5 and J==5 and krel in [.05,64] and crel in [0,32])):
    for i in np.flatnonzero((t>=-3)&(t<=8)):samples.append(dict(t_s=t[i],k_over_m=krel,c_over_m=crel,K_J=kinetic[i],K_ref_J=kin_ref[i],b_re=b[i].real,b_im=b[i].imag,b_abs=abs(b[i]),b_ref_abs=abs(br[i]),actuator_power_W=force[i]*va[i],relative_feedback_extraction_power_W=wrel[i]))
 d=pd.DataFrame(records);d.to_csv(out/'scenarios.csv',index=False);pd.DataFrame(samples).to_csv(out/'temoins.csv',index=False)
 # No fitted coefficients: compare order between classical extraction budget and magnitude of mixed b deviation.
 pairs=[]
 keys=['dt','m','reference_amp','reference_omega','impulse_N_s']
 for key,g in d.groupby(keys):
  order_g=0;disagree=0
  for a,z in itertools.combinations(g.to_dict('records'),2):
   p=a['relative_feedback_extraction_J']-z['relative_feedback_extraction_J'];q=a['integral_b_deviation']-z['integral_b_deviation']
   if abs(p)>1e-8 and abs(q)>1e-8:
    order_g+=1; disagree+=int(p*q<0)
    if p*q<0:pairs.append({**dict(zip(keys,key)),**{f'a_{i}':a[i] for i in ['k_over_m','c_over_m','relative_feedback_extraction_J','integral_b_deviation']},**{f'b_{i}':z[i] for i in ['k_over_m','c_over_m','relative_feedback_extraction_J','integral_b_deviation']}})
  pre.append(dict(zip(keys,key),n=len(g),pairs_ordered=order_g,discordant=disagree,max_delta_K=float(g.post_mean_kinetic_J.max()-g.post_mean_kinetic_J.min()),max_delta_integral_b=float(g.integral_b_abs.max()-g.integral_b_abs.min())))
 s=pd.DataFrame(pre);s.to_csv(out/'indiscernabilite.csv',index=False);pd.DataFrame(pairs).to_csv(out/'contre_ordre.csv',index=False)
 result=dict(scenarios=len(d),families=len(s),pre_b_exact_max=float(d.pre_beta_max_error.max()),max_trapezoid_bias_J=float(abs(d.relative_feedback_extraction_J-d.relative_feedback_trapezoid_J).max()),pre_points=int(d.pre_points.sum()),max_kinetic_mean_spread_J=float(s.max_delta_K.max()),max_integral_b_spread=float(s.max_delta_integral_b.max()),ordered_pairs=int(s.pairs_ordered.sum()),discordant_pairs=int(s.discordant.sum()),max_relative_energy_balance_error_J=float(d.relative_balance_abs_error_J.max()),max_integrated_extraction_budget_excess_J=float((d.relative_feedback_extraction_J-d.relative_energy_initial_J).max()),stable_sha256=hashlib.sha256(stable.read_bytes()).hexdigest(),interpretation='Analytic linear tracking dynamics with virtual damping; feedback extraction relative-coordinate budget, not measured heat. No physical experiment. No future leakage; compare pre-event only through t < -1.5 delta.')
 (out/'manifest.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
 import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
 fig,axs=plt.subplots(1,2,figsize=(10,4))
 g=d[(d.dt==.025)&(d.m==12)&(d.reference_amp==(.1 if stress else 1))&(d.reference_omega==(2.5 if stress else 1.2))&(d.impulse_N_s==(5 if stress else 3))]
 for k,v in g.groupby('k_over_m'):axs[0].plot(v.relative_feedback_extraction_J,v.integral_b_deviation,'o-',label=f'k/m={k:g}');axs[0].set(xlabel='Extraction relative de feedback (J)',ylabel='∫|b−b_ref| (J·nat)',title='Pas de dominance universelle');axs[0].legend(fontsize=8)
 for (k,c),g in pd.DataFrame(samples).groupby(['k_over_m','c_over_m']):axs[1].plot(g.t_s,g.b_abs,label=f'{k:g};{c:g}')
 axs[1].axvline(0,ls='--',color='gray');axs[1].set(xlabel='Temps (s)',ylabel='|b| (W·nat)',title='Même passé, réponses distinctes');axs[1].legend(title='k/m ; c/m',fontsize=8);fig.tight_layout();fig.savefig(out/'intervention.png',dpi=140)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--stable',type=Path,required=True);p.add_argument('--out',type=Path,default=HERE/'resultats');p.add_argument('--stress',action='store_true');a=p.parse_args();run(load(a.stable),a.stable,a.out,a.stress)
