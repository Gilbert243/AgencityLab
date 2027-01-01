"""Audit prior candidate structure and test electromechanical parameter symmetry without fitting."""
from pathlib import Path
import argparse,hashlib,importlib.util,re,json
import numpy as np,pandas as pd
HERE=Path(__file__).resolve().parent
PC=6.;TAU=1.;G=1.5;T0=293.15;K_MOTOR=.18;R_WHEEL=.1;TRACK=.4
def classification(prior,out):
 a=pd.read_csv(prior/'resultats'/'faible_variance.csv',dtype={'train':str});b=pd.read_csv(prior/'resultats'/'symbolique.csv',dtype={'train':str});p=pd.read_csv(prior/'resultats'/'sparse_pca.csv',dtype={'train':str})
 ag={'b_re','b_im','b_abs','cosTheta','sinTheta'}
 def tags(f):
  c=set(re.findall(r'z\(([^)]+)\)',f))
  o=[]
  if 'K' in c or 'Kr' in c:o.append('kinetique')
  if 'V_moteur' in c and c&{'I','F','couple'}:o.append('residu_electromecanique')
  if c&{'P_elec','P_mec','P_Joule','E_prelevee','E_recup','W_mec'}:o.append('bilan_moteur_ou_moyenne')
  if c&{'T','Temperature','Qdot','Q','S_irr'}:o.append('thermique_entropie')
  if c&{'P_roul','W_roul','W_arret'}:o.append('trainee_frottement_arret')
  if c&{'dEp','Ep_rel'}:o.append('potentiel')
  if not o:o.append('autre')
  return ';'.join(o)
 for x in [a,b,p]: x['familles_referents']=x.formula.map(tags)
 def verdict(row):
  if row.target in ag:return 'approximation_agencitique_depuis_classiques'
  if row.target=='P_elec' and row.test_mae<1e-10 and not row.uses_agency:return 'identite_moteur_classique'
  if row.target=='Temperature':return 'equation_thermique_du_simulateur' + ('_correction_agencitique' if row.uses_agency else '')
  return 'approximation_de_bilan_simulateur' + ('_correction_agencitique' if row.uses_agency else '')
 b['verdict']=b.apply(verdict,axis=1)
 a['verdict']='quasi_relation_approximative_non_demontree';p['verdict']='composante_statistique_non_loi'
 a.to_csv(out/'audit_faible_variance.csv',index=False);b.to_csv(out/'audit_symbolique.csv',index=False);p.to_csv(out/'audit_sparse_pca.csv',index=False)
 pairs=b[b.target.isin(['Temperature','P_mec','P_elec'])].pivot(index=['scale','rep','train','target'],columns='scheme',values=['test_mae','test_r2','uses_agency']).reset_index()
 pairs.columns=['_'.join(x).strip('_') for x in pairs.columns]
 pairs['gain_pct']=100*(pairs.test_mae_classique.astype(float)-pairs.test_mae_mixte.astype(float))/pairs.test_mae_classique.astype(float).clip(lower=1e-16)
 pairs.to_csv(out/'comparaison_symbolique.csv',index=False)
 return a,b,p,pairs

def physical(d,out):
 # dimensionless exact residuals, denominators predeclared physical scales—not training variances
 V=d.voltage_motor_V;I=d.current_motor_A;R=d.resistance_ohm;emf=d.back_emf_V;Pj=d.power_joule_W;Pe=d.power_electric_W;Pm=d.power_mechanical_W
 j=I*np.sqrt(R/PC);u=V/np.sqrt(R*PC);q=emf/np.sqrt(R*PC)
 z=pd.DataFrame(dict(campagne=d.campagne,experience=d.experience,robot=d.robot,t_s=d.t_s,
 eq_ohm=u-j-q,eq_joule=Pj/PC-2*j*j,eq_electric=Pe/PC-2*u*j,eq_mechanical=Pm/PC-2*q*j,
 eq_balance=(Pe-Pj-Pm)/PC,eq_force_torque=(d.motor_force_N/(2*K_MOTOR/R_WHEEL)+d.turn_torque_N_m/(2*K_MOTOR*TRACK/(2*R_WHEEL))-I)*np.sqrt(R/PC),
 thermal_endpoint=(d.heat_flux_W-G*(d.temperature_K-T0))/PC))
 columns=[c for c in z if c.startswith('eq_') or c=='thermal_endpoint']
 summary=[];samples=[]
 for c,x in z.groupby('campagne'):
  for k in columns:
   w=x[k].abs()
   summary.append(dict(campagne=c,identity=k,n=len(x),max=float(w.max()),rms=float(np.sqrt(np.mean(w*w))),p99=float(w.quantile(.99)),n_gt_1e_9=int((w>1e-9).sum())))
  samples.append(x.nlargest(5,'thermal_endpoint'))
 s=pd.DataFrame(summary);s.to_csv(out/'residus_classiques.csv',index=False);pd.concat(samples).to_csv(out/'temoins_thermiques_endpoint.csv',index=False)
 # Whole-record coefficient-free invariant test under motor scale transformation.
 # Exact shared-port quantities retain values; data are transformed algebraically, not claimed measured.
 records=[]
 for lam in [.25,.5,2.,4.]:
  Rp=R*lam**2;Ip=I/lam;Vp=V*lam;ep=emf*lam;kp=K_MOTOR*lam
  vals={'motor_current_A':Ip,'terminal_voltage_V':Vp,'back_emf_V':ep,'drag_and_force_model':2*(kp/R_WHEEL)*Ip,'joule_W':2*Rp*Ip*Ip,'electric_W':2*Vp*Ip,'mechanical_W':2*ep*Ip,'dless_current':Ip*np.sqrt(Rp/PC),'dless_voltage':Vp/np.sqrt(Rp*PC),'dless_fcem':ep/np.sqrt(Rp*PC)}
  original={'motor_current_A':I,'terminal_voltage_V':V,'back_emf_V':emf,'drag_and_force_model':2*(K_MOTOR/R_WHEEL)*I,'joule_W':Pj,'electric_W':Pe,'mechanical_W':Pm,'dless_current':j,'dless_voltage':u,'dless_fcem':q}
  for c,idx in d.groupby('campagne').groups.items():
   for k,v in vals.items():
    diff=(v-original[k]).loc[idx].abs();records.append(dict(lambda_factor=lam,campagne=c,observable=k,n=len(diff),mean_abs_difference=float(diff.mean()),max_abs_difference=float(diff.max())))
 pd.DataFrame(records).to_csv(out/'covariance_electrique.csv',index=False)
 return s

def stress_formulas(prior,source,a,b,out):
 # prepare original rows/windows using exact prior program but no training, then apply frozen historic coefficients.
 spec=importlib.util.spec_from_file_location('prior_analyse',prior/'analyse.py');old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
 _,p,w,groups,dups=old.prepare(source)
 norm=pd.read_csv(prior/'resultats'/'normalisation.csv',dtype={'train':str})
 scores=[];raw=[]
 for nrow,r in a.iterrows():
  fnorm=norm[(norm.scale==r.scale)&(norm.rep==r.rep)&(norm.train==r.train)].set_index('variable')
  terms=[(float(v),k) for v,k in re.findall(r'([+-]\d+\.\d+) z\(([^)]+)\)',r.formula)]
  if not terms or not any(k in {'V_moteur','I'} for _,k in terms):continue
  frame=p if r.scale=='instant' else w[w.window_s==int(r.scale[:-1])]
  frame=frame[frame.campagne!=r.train].dropna(subset=list(fnorm.index)) # exact historical complete-case support, not formula-only
  frame=old.balanced(frame)
  for lam in [1.,.25,.5,2.,4.]:
   zz=np.zeros(len(frame))
   for c,k in terms:
    f=lam if k=='V_moteur' else 1/lam if k=='I' else 1.
    zz+=c*(f*frame[k].to_numpy()-fnorm.loc[k,'mean'])/fnorm.loc[k,'sd']
   scores.append(dict(candidate_index=nrow,scale=r.scale,representation=r.rep,train=r.train,rank=r['rank'],lambda_factor=lam,n=len(zz),RMS=float(np.sqrt(np.mean(zz**2))),median_abs=float(np.median(abs(zz))),historical_RMS=r.rms_test,formula=r.formula))
   # raw only top candidate in each scale/representation/training involving scaled variables
   if r['rank']==1 and lam in [1.,.5,2.]:
    raw.extend(dict(candidate_index=nrow,lambda_factor=lam,group=g,t_s=t,residual=float(vv)) for g,t,vv in zip(frame.group,frame.t_s,zz))
 pd.DataFrame(scores).to_csv(out/'stress_candidats_figes.csv',index=False);pd.DataFrame(raw).to_csv(out/'stress_residus_top.csv',index=False)
 return pd.DataFrame(scores)

def main():
 q=argparse.ArgumentParser();q.add_argument('--source',type=Path,required=True);q.add_argument('--prior',type=Path,required=True);q.add_argument('--out',type=Path,default=HERE/'resultats');args=q.parse_args();args.out.mkdir(parents=True,exist_ok=True)
 d=pd.read_parquet(args.source);a,b,p,pairs=classification(args.prior,args.out);s=physical(d,args.out);scores=stress_formulas(args.prior,args.source,a,b,args.out)
 base=scores[scores.lambda_factor==1.];replay_max=float(np.max(abs(base.RMS-base.historical_RMS)));assert replay_max<1e-7,replay_max
 summary={'baseline_rms_replay_max':replay_max,'source_sha256':hashlib.sha256(args.source.read_bytes()).hexdigest(),'observations':len(d),'sparse_components':len(p),'low_variance':len(a),'symbolic':len(b),'symbolic_verdicts':b.verdict.value_counts().to_dict(),'symbolic_physical_pairs':len(pairs),'symbolic_pairs_using_agency':int(pairs.uses_agency_mixte.sum()),'symbolic_physical_pairs_improved_if_mixed':int((pairs.gain_pct>1e-8).sum()),'classical_exact_residual_max':float(s[s.identity.str.startswith('eq_')]['max'].max()),'stress_frozen_candidates':int(scores.candidate_index.nunique()),'stress_rows':len(scores)}
 (args.out/'manifest.json').write_text(json.dumps(summary,indent=2)+'\n')
 import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
 fig,ax=plt.subplots(figsize=(8,5))
 g=scores[scores.candidate_index.isin(scores[scores.lambda_factor==1.].nsmallest(10,'RMS').candidate_index)]
 for k,x in g.groupby('candidate_index'):ax.plot(x.lambda_factor,x.RMS,'o-',label=f'{k}: {x.iloc[0].scale}/{x.iloc[0].train}')
 ax.set_xscale('log',base=2);ax.set_yscale('log');ax.set(xlabel='Facteur de similitude du bobinage λ',ylabel='RMS des expressions figées normalisées',title='Contre-épreuve des quasi-relations moteur (b inchangé)');ax.legend(fontsize=7,ncol=2);ax.grid(alpha=.25);fig.tight_layout();fig.savefig(args.out/'stress_motor.png',dpi=140);plt.close(fig)
 print(json.dumps(summary,indent=2));print(s.to_string(index=False));print(scores[scores.lambda_factor==1].nsmallest(5,'RMS').to_string(index=False))
if __name__=='__main__':main()
