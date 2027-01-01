"""Audit PCA 04 candidate under exact physical-coefficient symmetries of an ideal motor model.
Transform archival coordinates algebraically only: no claim of re-running the robot simulator.
"""
from pathlib import Path
import argparse,json,hashlib,gzip
import numpy as np,pandas as pd
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
KEY=['campagne','experience','robot']
def main(a):
 out=a.out;out.mkdir(exist_ok=True,parents=True)
 cols=KEY+['t_s','crm_history_complete','derivative_centered','orientation_defined','Theta','b_re_W_nat','b_im_W_nat','b_abs_W_nat','kinetic_translation_J','mass_kg','resistance_ohm','voltage_motor_V','current_motor_A','power_electric_W','power_mechanical_W','power_joule_W','heat_flux_W','temperature_K']
 d=pd.read_parquet(a.source,columns=cols)
 prior=json.loads((a.prior/'resultats/manifest.json').read_text());groups={tuple(g) for g in prior['groups']}
 # Check actual archive electrical conventions before applying any algebraic test.
 errors={key:float(np.max(abs(v))) for key,v in {
    'electric_power_two_motors_W':d.power_electric_W-2*d.voltage_motor_V*d.current_motor_A,
    'Joule_two_motors_W':d.power_joule_W-2*d.resistance_ohm*d.current_motor_A**2,
    'power_balance_W':d.power_electric_W-d.power_mechanical_W-d.power_joule_W}.items()}
 assert max(errors.values())<1e-10
 wrows=[]
 for key,g0 in d.groupby(KEY,sort=True):
  if key not in groups:continue
  g=g0.sort_values('t_s').reset_index(drop=True);t=g.t_s.to_numpy();h=np.median(np.diff(t));good=g.crm_history_complete&g.derivative_centered
  for T in (10,30):
   for ta in np.arange(10,t[-1]-T+1e-7,T):
    lo=int(round(ta/h));hi=int(round((ta+T)/h))
    if hi>=len(g) or not good.iloc[lo:hi+1].all():continue
    g1=g.iloc[lo:hi+1];q= t[lo:hi+1];dur=q[-1]-q[0]
    f=lambda name:float(np.trapezoid(g1[name],q)/dur)
    direct=g1.orientation_defined
    wrows.append(dict(campagne=key[0],group='|'.join(key),window_s=T,t_s=ta,
             K=f('kinetic_translation_J'),b_re=f('b_re_W_nat'),b_im=f('b_im_W_nat'),b_abs=f('b_abs_W_nat'),
             cosTheta=float(np.cos(g1.loc[direct,'Theta']).mean()),
             V_moteur=f('voltage_motor_V'),I=f('current_motor_A'),P_elec=f('power_electric_W'),P_Joule=f('power_joule_W'),Qdot=f('heat_flux_W'),Temperature=f('temperature_K')))
 w=pd.DataFrame(wrows);assert len(w)==prior['windows'],len(w)
 raw_csv=w.to_csv(index=False).encode('utf-8')
 compressed=out/'fenetres_audit.csv.gz'
 if compressed.exists(): assert gzip.decompress(compressed.read_bytes())==raw_csv
 compressed.write_bytes(gzip.compress(raw_csv,mtime=0))
 assert gzip.decompress(compressed.read_bytes())==raw_csv
 raw_csv_sha=hashlib.sha256(raw_csv).hexdigest()
 norm=pd.read_csv(a.prior/'resultats/normalisation.csv',dtype={'train':str})
 n=norm[(norm.scale=='10s')&(norm.train=='002')].set_index('variable')
 x={'K':.75045219,'b_re':-.58980693,'b_im':-.29824370}
 c={q:v/n.loc[q,'sd'] for q,v in x.items()};const=-sum(c[q]*n.loc[q,'mean'] for q in c)
 slope={q:-c[q]/c['K'] for q in ['b_re','b_im']};intercept=-const/c['K']
 # Same fixed PCA linear relation, no fit. Exact archival window predictions.
 w['Kpred']=intercept+sum(w[q]*v for q,v in slope.items())
 f=[]
 for T in (10,30):
  for ca in ('001','002'):
   z=w[(w.window_s==T)&(w.campagne==ca)]
   for mu in (.5,1.,2.):
    # Mass/energy scaling preserving mechanical observation; agencitic quantities unchanged.
    er=mu*z.K-z.Kpred
    tmp=z.assign(abs_error=abs(er),signed=er)
    f.append(dict(campagne=ca,window_s=T,mu=mu,n=len(z),MAE_J=float(abs(er).mean()),bias_J=float(er.mean()),
        median_group_MAE_J=float(tmp.groupby('group').abs_error.mean().median())))
 tab=pd.DataFrame(f);tab.to_csv(out/'stress_K.csv',index=False)
 # Electrical 10s and 30s candidates: norm and rounded coefficients exactly from prior report.
 # No arbitrary refitting. Physical independent current scale a multiplies current; voltage scales μ/a.
 candidates=[
    (10,{'V_moteur':-.659114,'I':.708770,'b_im':.185019,'cosTheta':.170241}),
    (30,{'V_moteur':.684054,'I':-.679139,'b_re':-.266159})]
 es=[]
 for T,expr in candidates:
  n=norm[(norm.scale==str(T)+'s')&(norm.train=='002')].set_index('variable')
  for ca in ('001','002'):
   z=w[(w.window_s==T)&(w.campagne==ca)].dropna(subset=list(expr))
   for mu,alpha in ((1,1),(.5,1),(2,1),(1,.5),(1,2),(.5,.5),(2,2)):
    xf=z.copy();xf.V_moteur*=mu/alpha;xf.I*=alpha
    res=sum(coef*(xf[k]-n.loc[k,'mean'])/n.loc[k,'sd'] for k,coef in expr.items())
    es.append(dict(campagne=ca,window_s=T,mu=mu,alpha=alpha,n=len(z),rms=float(np.sqrt(np.mean(res**2))),bias=float(np.mean(res))))
 pd.DataFrame(es).to_csv(out/'stress_electrique.csv',index=False)
 # Exact invariance of dimensionless quotients at same window under scaling; not claim fixed relation to β.
 zz=w[(abs(w.P_elec)>1e-6)&(w.V_moteur.abs()>1e-6)&(w.I.abs()>1e-6)].copy()
 ratio=lambda x:np.column_stack([x.K/(x.window_s*x.P_elec),x.P_Joule/x.P_elec,x.Qdot/x.P_elec])
 r0=ratio(zz)
 tt=[]
 for mu,alpha in ((.5,2),(2,.5),(1,2)):
  q=zz.copy();q.K*=mu;q.P_elec*=mu;q.P_Joule*=mu;q.Qdot*=mu;q.V_moteur*=mu/alpha;q.I*=alpha
  er=float(np.max(abs(ratio(q)-r0)))
  tt.append(dict(mu=mu,alpha=alpha,rows=len(q),max_invariant_difference=er))
 pd.DataFrame(tt).to_csv(out/'invariants_dimensionnels.csv',index=False)
 m=dict(source_sha256=hashlib.sha256(a.source.read_bytes()).hexdigest(),rows=len(d),mass_values=sorted(d.mass_kg.unique().tolist()),resistance_values=sorted(d.resistance_ohm.unique().tolist()),retained_groups=len(groups),windows=len(w),classical_errors=errors,
    K_slopes=slope,intercept=intercept,window_csv_uncompressed_sha256=raw_csv_sha,window_csv_uncompressed_bytes=len(raw_csv),window_csv_gzip_bytes=compressed.stat().st_size,window_csv_exact_roundtrip=True,warning='Algebraic sensitivity of archived coordinates under ideal physical similarity; not a rerun of the actual robot model. Dimensionless quotients invariant by construction, not new laws.')
 (out/'archive_manifest.json').write_text(json.dumps(m,indent=2));print(json.dumps(m,indent=2));print(tab.to_string(index=False));print(pd.DataFrame(es).to_string(index=False))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--source',type=Path,default=ROOT/'agencity-macro/derived/observations_fusionnees.parquet');p.add_argument('--prior',type=Path,default=ROOT/'science-05/prior');p.add_argument('--out',type=Path,default=HERE/'resultats');main(p.parse_args())
