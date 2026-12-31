"""Analyse macroscopique du flux b sur les deux campagnes; aucune formule modifiée."""
from pathlib import Path
import argparse,json,hashlib,itertools
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

KEY=['campagne','experience','robot']
CUM={'prelevement_brut_J':'gross_draw_J','recuperation_J':'regenerated_J','travail_moteur_J':'motor_work_J','pertes_joule_J':'joule_loss_J','pertes_roulement_J':'drag_loss_J','pertes_arret_J':'stop_loss_J','chaleur_env_J':'heat_to_environment_J','entropie_produite_J_K':'entropy_production_J_K','dissipation_contact_J':'contact_dissipation_J','travail_obstacle_J':'obstacle_work_J'}
STATE={'energie_cinetique_J':['kinetic_translation_J','kinetic_rotation_J','kinetic_wheels_J'],'energie_potentielle_J':['potential_J'],'energie_batterie_J':['battery_J'],'energie_interne_delta_J':['internal_delta_J'],'temperature_K':['temperature_K']}
B=['B_abs_J_nat','B_re_J_nat','B_im_J_nat','B_net_abs_J_nat']
MEAS=['energie_nette_J','prelevement_brut_J','recuperation_J','travail_moteur_J','pertes_joule_J','pertes_roulement_J','pertes_arret_J','chaleur_env_J','entropie_produite_J_K','dissipation_contact_J','travail_obstacle_J']
P_INST=['power_electric_W','power_mechanical_W','power_joule_W','power_drag_W','heat_flux_W']
def integ(y,t):return float(np.trapezoid(y,t))
def window(g,lo,hi):
 h=g.iloc[lo:hi+1];t=h.t_s.to_numpy();T=t[-1]-t[0]
 row=dict(start_s=t[0],end_s=t[-1],duration_s=T,n=len(h))
 for col,name in [('b_abs_W_nat',B[0]),('b_re_W_nat',B[1]),('b_im_W_nat',B[2])]:row[name]=integ(h[col],t)
 row[B[3]]=np.hypot(row[B[1]],row[B[2]])
 row['mean_b_abs_W_nat']=row[B[0]]/T
 row['coherence']=row[B[3]]/row[B[0]] if row[B[0]]>0 else np.nan
 for col,tag in [('difference_float64_translation_100m_W_nat','translation'),('difference_rounded_1e-10m_W_nat','arrondi')]:
  row['bound_'+tag+'_J_nat']=integ(h[col],t)
 row['stable_bound_10pct']=bool(max(row['bound_translation_J_nat'],row['bound_arrondi_J_nat'])<=.10*row[B[0]])
 for name,col in CUM.items():row[name]=h[col].iloc[-1]-h[col].iloc[0]
 row['energie_nette_J']=h.battery_J.iloc[0]-h.battery_J.iloc[-1]
 row['prelevement_moins_recup_J']=row['prelevement_brut_J']-row['recuperation_J']
 for k,cols in STATE.items():
  y=h[cols].sum(axis=1,min_count=len(cols));row['moy_'+k]=integ(y,t)/T;row['delta_'+k]=y.iloc[-1]-y.iloc[0]
 row['bilan_source_residu_J']=row['energie_nette_J']-row['prelevement_moins_recup_J']
 row['bilan_travail_residu_J']=row['energie_nette_J']-row['pertes_joule_J']-row['travail_moteur_J']
 for c in P_INST:row['moy_'+c]=integ(h[c],t)/T
 for k in MEAS:row['taux_'+k+'_par_s']=row[k]/T
 return row
def build(d):
 rows=[];whole=[]
 for (c,e,r),g in d.groupby(KEY,sort=False):
  if r=='Long' or e=='F01_repetition':continue
  g=g.sort_values('t_s').reset_index(drop=True);dt=round(float(np.median(np.diff(g.t_s))),10)
  valid=g.crm_history_complete & g.derivative_centered
  first=int(np.flatnonzero(valid)[0]);last=int(np.flatnonzero(valid)[-1])
  start=int(np.searchsorted(g.t_s.to_numpy(),10-1e-8))
  assert start>=first and valid.iloc[start:last+1].all()
  a=dict(zip(KEY,(c,e,r)))
  whole.append(a|window(g,first,last))
  for T in [10,30,60]:
   n=round(T/dt)
   for idx in range(start,last-n+1,n):rows.append(a|{'window_s':T}|window(g,idx,idx+n))
 return pd.DataFrame(rows),pd.DataFrame(whole)
def corr(w,out):
 rows=[]
 phys=MEAS+['moy_'+k for k in STATE]+['delta_'+k for k in STATE]+['moy_'+k for k in P_INST]
 for (c,T,e,r),g in w.groupby(['campagne','window_s','experience','robot']):
  for subset,h in [('all',g),('active',g[g.prelevement_brut_J>1]),('active_robust',g[(g.prelevement_brut_J>1)&g.stable_bound_10pct])]:
   if len(h)<5:continue
   q=h[B+phys].corr(method='spearman',min_periods=5).loc[B,phys]
   for a in B:
    for x,v in q.loc[a].items():
     if np.isfinite(v):rows.append((c,T,e,r,subset,a,x,float(v),len(h)))
 z=pd.DataFrame(rows,columns=['campagne','window_s','experience','robot','subset','b_variable','physical','rho','n'])
 z.to_csv(out/'correlations_fenetres_par_trajectoire.csv',index=False)
 s=z.groupby(['campagne','window_s','subset','b_variable','physical']).rho.agg(median='median',q25=lambda q:q.quantile(.25),q75=lambda q:q.quantile(.75),trajectories='size',positive=lambda q:(q>0).mean()).reset_index()
 s.to_csv(out/'correlations_fenetres_synthese.csv',index=False)
 return s
def match(w,out):
 rows=[]
 # Same duration, same scenario, same start; compare only different robot organizations.
 for (c,T,e,t),g in w.groupby(['campagne','window_s','experience','start_s']):
  g=g[g.prelevement_brut_J>1]
  for a,q in itertools.combinations(g.to_dict('records'),2):
   def relative(k):
    x,y=a[k],q[k];return abs(x-y)/max(abs(x),abs(y)) if max(abs(x),abs(y))>0 else 0.
   gross=relative('prelevement_brut_J')
   if gross>.05:continue
   net=relative('energie_nette_J');work=relative('travail_moteur_J');joule=relative('pertes_joule_J')
   z=relative(B[0]);stable=a['stable_bound_10pct'] and q['stable_bound_10pct']
   # A conservative lower bound on difference under each tested input perturbation.
   delta=abs(a[B[0]]-q[B[0]])
   lb=max(0,delta-max(a['bound_translation_J_nat']+q['bound_translation_J_nat'],a['bound_arrondi_J_nat']+q['bound_arrondi_J_nat']))
   # Relative bound accounts for possible increases in denominator.
   ub=max(a[B[0]]+max(a['bound_translation_J_nat'],a['bound_arrondi_J_nat']),q[B[0]]+max(q['bound_translation_J_nat'],q['bound_arrondi_J_nat']))
   rows.append(dict(campagne=c,window_s=T,experience=e,start_s=t,robot_a=a['robot'],robot_b=q['robot'],draw_a=a['prelevement_brut_J'],draw_b=q['prelevement_brut_J'],B_a=a[B[0]],B_b=q[B[0]],relative_draw=gross,relative_net=net,relative_work=work,relative_joule=joule,relative_B=z,robust_pair=stable,relative_B_lower_bound=lb/ub if ub>0 else np.nan,matched_all_5pct=max(gross,net,work,joule)<=.05))
 p=pd.DataFrame(rows);p.to_csv(out/'paires_energie_comparee.csv',index=False)
 return p
def extended_match(w,p,out):
 q=p[p.matched_all_5pct&p.robust_pair].copy()
 k=['campagne','window_s','experience','start_s']
 cols=['chaleur_env_J','entropie_produite_J_K','moy_energie_cinetique_J','moy_energie_potentielle_J','moy_energie_interne_delta_J']
 for side in ['a','b']:
  h=w[k+['robot']+cols].rename(columns={'robot':'robot_'+side,**{x:x+'_'+side for x in cols}})
  q=q.merge(h,on=k+['robot_'+side],validate='many_to_one')
 for x in cols:
  a,b=q[x+'_a'],q[x+'_b'];q['rel_'+x]=abs(a-b)/np.maximum(abs(a),abs(b)).replace(0,np.nan);q.loc[(a==0)&(b==0),'rel_'+x]=0
 q['matched_thermal_5pct']=q[['rel_'+x for x in cols[:2]]].le(.05).all(axis=1)
 q['matched_extended_5pct']=q[['rel_'+x for x in cols]].le(.05).all(axis=1)
 q.to_csv(out/'paires_bilans_etendus.csv',index=False)
 return q

def instantaneous(d,out):
 rows=[]
 for (c,e,r),g in d.groupby(KEY):
  if r=='Long' or e=='F01_repetition':continue
  h=g[g.crm_history_complete & g.derivative_centered].copy()
  h['sensitive']=(h.difference_float64_translation_100m_W_nat>1e-6)|(h['difference_rounded_1e-10m_W_nat']>1e-6)
  for sub,q in [('all',h),('stable',h[~h.sensitive])]:
   for a in ['b_abs_W_nat','b_re_W_nat','b_im_W_nat']:
    for p in P_INST+['battery_J','potential_J','internal_delta_J','temperature_K']:
     v=q[[a,p]].corr(method='spearman',min_periods=10).iloc[0,1]
     if np.isfinite(v):rows.append((c,e,r,sub,a,p,v,len(q)))
 z=pd.DataFrame(rows,columns=KEY+['subset','b_variable','physical','rho','n'])
 z.to_csv(out/'instantanees_par_trajectoire.csv',index=False)
 s=z.groupby(['campagne','subset','b_variable','physical']).rho.agg(median='median',q25=lambda q:q.quantile(.25),q75=lambda q:q.quantile(.75),trajectories='size').reset_index()
 s.to_csv(out/'instantanees_synthese.csv',index=False)
 return s
def plots(w,whole,s,p,out):
 sns.set_theme(style='whitegrid')
 fig,axs=plt.subplots(2,3,figsize=(14,8))
 for i,c in enumerate(['001','002']):
  h=w[(w.campagne==c)&(w.window_s==30)]
  for ax,x in zip(axs[i],['prelevement_brut_J','travail_moteur_J','pertes_joule_J']):
   a=h[~h.stable_bound_10pct];b=h[h.stable_bound_10pct]
   ax.scatter(a[x]/30,a.mean_b_abs_W_nat,s=9,alpha=.25,label='sensible');ax.scatter(b[x]/30,b.mean_b_abs_W_nat,s=9,alpha=.45,label='stable au test')
   ax.set(title=c,xlabel=x.replace('_J','')+' / durée (W)',ylabel='Moyenne |b| (W·nat)')
 axs[0,0].legend();fig.tight_layout();fig.savefig(out/'01_b_et_bilans.png',dpi=150);plt.close(fig)
 fig,axs=plt.subplots(2,1,figsize=(13,8))
 for c,ax in zip(['001','002'],axs):
  h=s[(s.campagne==c)&(s.b_variable==B[0])&(s.subset=='active_robust')]
  a=h.pivot(index='window_s',columns='physical',values='median').reindex(index=[10,30,60],columns=MEAS[:9])
  sns.heatmap(a,annot=True,fmt='.2f',vmin=-1,vmax=1,cmap='vlag',ax=ax);ax.set_title(c+' — corrélations médianes intra-trajectoire, fenêtres stables actives')
 fig.tight_layout();fig.savefig(out/'02_correlations_echelles.png',dpi=150);plt.close(fig)
 fig,axs=plt.subplots(1,2,figsize=(12,5))
 for c,ax in zip(['001','002'],axs):
  h=whole[whole.campagne==c]
  for r,g in h.groupby('robot'):ax.scatter(g.prelevement_brut_J/g.duration_s,g.mean_b_abs_W_nat,label=r,s=35)
  ax.set(title=c,xlabel='Puissance moyenne prélevée (W)',ylabel='Moyenne |b| (W·nat)');ax.legend(fontsize=8)
 fig.tight_layout();fig.savefig(out/'03_trajets_entiers.png',dpi=150);plt.close(fig)
 fig,axs=plt.subplots(1,2,figsize=(12,5))
 for c,ax in zip(['001','002'],axs):
  h=w[(w.campagne==c)&(w.window_s==30)&(w.prelevement_brut_J>1)]
  for r,g in h.groupby('robot'):ax.scatter(g[B[1]]/30,g[B[2]]/30,s=7,alpha=.35,label=r)
  ax.set(title=c,xlabel='Moyenne Re(b) (W·nat)',ylabel='Moyenne Im(b) (W·nat)');ax.legend(fontsize=8)
 fig.tight_layout();fig.savefig(out/'04_flux_complexe.png',dpi=150);plt.close(fig)
def run(source,out):
 out=Path(out);out.mkdir(parents=True,exist_ok=True);d=pd.read_parquet(source)
 w,whole=build(d);w.to_csv(out/'bilans_fenetres.csv',index=False);whole.to_csv(out/'bilans_trajectoires.csv',index=False)
 s=corr(w,out);p=match(w,out);extended_match(w,p,out);q=instantaneous(d,out);plots(w,whole,s,p,out)
 a={'source_sha256':hashlib.sha256(Path(source).read_bytes()).hexdigest(),'rows_source':len(d),'trajectories':len(whole),'windows':len(w),'matched_pairs':len(p),'balance_source_max_abs_J':float(w.bilan_source_residu_J.abs().max()),'balance_work_max_abs_J':float(w.bilan_travail_residu_J.abs().max()),'triangle_violation_max':float((w[B[3]]-w[B[0]]).max())}
 (out/'manifest.json').write_text(json.dumps(a,indent=2));print(a)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--source',default='observations_fusionnees.parquet');p.add_argument('--out',default='macro_resultats');a=p.parse_args();run(a.source,a.out)
