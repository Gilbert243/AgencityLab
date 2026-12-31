"""Fusion et investigation descriptive/prédictive des campagnes 001–002.
Aucune modification des formules ni des séries physiques/agencité.
"""
import os
os.environ.setdefault('OMP_NUM_THREADS','2')
os.environ.setdefault('OPENBLAS_NUM_THREADS','2')
from pathlib import Path
from zipfile import ZipFile
import argparse, hashlib, json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, r2_score

KEY=['campagne','experience','robot','t_s']
ROBOTS=['Short','Long','Safe','Erratique','Explorer','JERPAT-9']
AG=['M','O','D','S','J','b_abs_W_nat','b_re_W_nat','b_im_W_nat','theta_cos','theta_sin']
CORE=['velocity_m_s','acceleration_m_s2','omega_rad_s','alpha_rad_s2','road_slope_sine','motor_force_N','turn_torque_N_m','kinetic_translation_J','kinetic_rotation_J','potential_J','power_electric_W','power_mechanical_W','power_joule_W','power_drag_W','heat_flux_W','temperature_K','current_motor_A','voltage_motor_V','battery_J','gross_draw_J_rate','entropy_production_J_K_rate','signal_red','gate_closed','traffic_brake','nearest_traffic_m']
CUM=['distance_m','joule_loss_J','drag_loss_J','stop_loss_J','heat_to_environment_J','gross_draw_J','regenerated_J','motor_work_J','entropy_production_J_K','battery_J','contacts','traffic_wait_s','red_wait_s','closure_wait_s','contact_dissipation_J','obstacle_work_J','completed_destinations']
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for x in iter(lambda:f.read(1024*1024),b''):h.update(x)
 return h.hexdigest()
def merge_archives(archives,agent_archive,out):
 blocks=[]; schemas={}; manifest=[]; physical=[]
 with ZipFile(agent_archive) as az:
  for c,path in archives.items():
   with ZipFile(path) as z:
    for key in sorted(z.namelist()):
     p=Path(key)
     if p.stem not in ROBOTS or p.suffix!='.csv' or 'resultats' not in p.parts:continue
     e,r=p.parent.name,p.stem
     akey=f'resultats/csv/{c}/{e}/{r}.csv.gz'
     f=pd.read_csv(z.open(key),float_precision='round_trip')
     a=pd.read_csv(az.open(akey),compression='gzip',float_precision='round_trip',dtype={k:str for k in ['position_x_m','position_y_m','position_z_m','u_star_x','u_star_y','u_star_z']})
     assert len(f)==len(a) and f.t_s.is_unique and a.t_s.is_unique
     np.testing.assert_allclose(f.t_s.to_numpy(),a.t_s.to_numpy(),rtol=0,atol=1e-9)
     # Preserve the two serialized times; align ordered samples only after tolerance check.
     a['agencite_t_s_original']=a.t_s.copy();a['t_s']=f.t_s.to_numpy()
     for axis in 'xyz':
      np.testing.assert_allclose(f[axis+'_m'],a['position_'+axis+'_m'].astype(float),rtol=1e-15,atol=1e-15)
     physical.extend(f.columns)
     schemas[c]=sorted(f.columns)
     for d in (f,a):d.insert(0,'robot',r);d.insert(0,'experience',e);d.insert(0,'campagne',c)
     d=f.merge(a,on=KEY,how='outer',validate='one_to_one',indicator=True)
     assert len(d)==len(f) and (d._merge=='both').all()
     d=d.drop(columns='_merge')
     dt=float(np.median(np.diff(d.t_s)))
     manifest.append(dict(campagne=c,experience=e,robot=r,rows=len(d),dt_s=dt,physical_columns=len(f.columns)-3,agency_columns=len(a.columns)-3))
     blocks.append(d)
 d=pd.concat(blocks,ignore_index=True).sort_values(KEY).reset_index(drop=True)
 assert not d.duplicated(KEY).any()
 d.to_parquet(out/'observations_fusionnees.parquet',index=False,compression='zstd')
 # Parquet roundtrip: preserve every column and numeric value, including nulls.
 pd.testing.assert_frame_equal(d,pd.read_parquet(out/'observations_fusionnees.parquet'))
 m=pd.DataFrame(manifest);m.to_csv(out/'fusion_controle.csv',index=False)
 meta=dict(rows=len(d),columns=len(d.columns),trajectories=len(m),complete=int(d.crm_history_complete.sum()),physical_schemas=schemas,columns_list=list(d.columns),input_sha256={c:sha(p) for c,p in archives.items()},agency_sha256=sha(agent_archive))
 (out/'fusion_manifest.json').write_text(json.dumps(meta,indent=2))
 return d, sorted(set(physical)),meta

def enrich(d):
 d=d.copy()
 g=d.groupby(KEY[:3],sort=False)
 dt=g.t_s.diff()
 for col in CUM:
  if col in d: d[col+'_rate']=g[col].diff()/dt
 # Angle is directional; do not treat -pi/+pi as distant. Undefined excluded.
 valid=d.orientation_defined.astype(bool)
 d['theta_cos']=np.cos(d.Theta).where(valid);d['theta_sin']=np.sin(d.Theta).where(valid)
 d['sensitive']=(d.difference_float64_translation_100m_W_nat>1e-6)|(d['difference_rounded_1e-10m_W_nat']>1e-6)
 d['moving']=d.velocity_m_s>1e-6
 d['rotating']=d.omega_rad_s.abs()>1e-6
 # Pure orientation has undefined phase if S=0; b is nevertheless defined by original convention.
 d['phase_defined']=valid
 return d

def analysis_subset(d):
 # Long is deterministic twin; F01 is repeated scenario. Retain them in merged archive.
 return d[d.crm_history_complete & d.derivative_centered & (d.robot!='Long') & (d.experience!='F01_repetition')].copy()

def circular_linear(x,cos,sin):
 a=pd.DataFrame({'x':x,'c':cos,'s':sin}).dropna()
 if len(a)<20:return np.nan
 R=a.corr().to_numpy();q=R[1,2]
 if not np.isfinite(R).all() or 1-q*q<1e-12:return np.nan
 return float(np.sqrt(np.clip((R[0,1]**2+R[0,2]**2-2*R[0,1]*R[0,2]*q)/(1-q*q),0,1)))

def correlations(d,physical,out):
 phys=[x for x in physical if x!='t_s' and pd.api.types.is_numeric_dtype(d[x])]
 phys+= [c+'_rate' for c in CUM if c+'_rate' in d]
 r=[];circ=[]
 for (c,e,robot),g in d.groupby(KEY[:3],sort=False):
  for sub,h in [('all',g),('drive',g[g['mode']=='drive']),('robust_input',g[~g.sensitive]),('drive_robust',g[(g['mode']=='drive')&~g.sensitive])]:
   if len(h)<20:continue
   arr=h[AG+phys].replace([np.inf,-np.inf],np.nan)
   for method in ['pearson','spearman']:
    mat=arr.corr(method=method,min_periods=20).loc[AG,phys]
    for a in AG:
     for p,v in mat.loc[a].items():
      if np.isfinite(v):r.append((c,e,robot,sub,method,a,p,v,len(h)))
   for p in phys:
    v=circular_linear(h[p],h.theta_cos,h.theta_sin)
    if np.isfinite(v):circ.append((c,e,robot,sub,p,v))
 r=pd.DataFrame(r,columns=['campagne','experience','robot','subset','method','agency','physical','r','rows_subset'])
 r.to_csv(out/'correlations_par_trajectoire.csv.gz',index=False,compression='gzip')
 z=r.groupby(['campagne','subset','method','agency','physical']).r.agg(median='median',q25=lambda x:x.quantile(.25),q75=lambda x:x.quantile(.75),n='size',positive=lambda x:(x>0).mean()).reset_index()
 z.to_csv(out/'correlations_synthese.csv',index=False)
 circ=pd.DataFrame(circ,columns=['campagne','experience','robot','subset','physical','circular_r'])
 circ.to_csv(out/'theta_circulaire.csv',index=False)
 return z

def regimes(d,out):
 cols=['M','O','D','S','J','b_abs_W_nat','b_re_W_nat','b_im_W_nat','power_electric_W','power_joule_W','velocity_m_s','omega_rad_s','temperature_K','sensitive','phase_defined']
 rows=[]
 for (c,e,r,mode),g in d.groupby(KEY[:3]+['mode']):
  if len(g)<5:continue
  row=dict(campagne=c,experience=e,robot=r,mode=mode,n=len(g))
  for x in cols:row[x]=g[x].mean()
  row['b_zero_fraction']=(g.b_abs_W_nat==0).mean()
  row['b_q90']=g.b_abs_W_nat.quantile(.9)
  rows.append(row)
 rg=pd.DataFrame(rows);rg.to_csv(out/'regimes_par_trajectoire.csv',index=False)
 s=rg.groupby(['campagne','mode']).agg(trajectories=('n','size'),samples=('n','sum'),**{x:(x,'median') for x in cols+['b_zero_fraction','b_q90']}).reset_index()
 s.to_csv(out/'regimes_synthese.csv',index=False)
 # Stationary translation and rotating vs resting, excluding first/last incomplete observations.
 d=d.assign(motion=np.select([d.moving,d.rotating],['translation','rotation_only'],default='rest'))
 motion=d.groupby(['campagne','motion']).agg(n=('t_s','size'),b_median=('b_abs_W_nat','median'),b_mean=('b_abs_W_nat','mean'),power_median=('power_electric_W','median'),power_mean=('power_electric_W','mean'),sensitive_fraction=('sensitive','mean'),orientation_defined=('phase_defined','mean')).reset_index()
 motion.to_csv(out/'mouvement_physique.csv',index=False)
 # Variability at comparable speed & acceleration. Diagnostic, not causal matching.
 h=d[(d['mode']=='drive')&~d.sensitive].copy()
 h['speed_bin']=pd.cut(h.velocity_m_s,[0,.25,.5,.75,1,1.25,1.5,2,3,10],include_lowest=True)
 h['acc_bin']=pd.cut(h.acceleration_m_s2,[-100,-.25,-.05,.05,.25,100])
 v=h.groupby(['campagne','speed_bin','acc_bin'],observed=True).agg(n=('t_s','size'),robots=('robot','nunique'),b10=('b_abs_W_nat',lambda x:x.quantile(.1)),b50=('b_abs_W_nat','median'),b90=('b_abs_W_nat',lambda x:x.quantile(.9)),D50=('D','median'),S50=('S','median'),power50=('power_electric_W','median')).reset_index()
 v=v[(v.n>=100)&(v.robots>=3)];v.to_csv(out/'conditions_mecaniques_comparees.csv',index=False)
 return s,motion,v

def prediction(d,out):
 # Predict after t, agencity from t-dt so central derivative uses at most t.
 # Cumulative variables excluded from baseline except as derived future increments.
 features=['velocity_m_s','acceleration_m_s2','omega_rad_s','alpha_rad_s2','road_slope_sine','motor_force_N','turn_torque_N_m','power_electric_W','power_mechanical_W','power_joule_W','temperature_K','current_motor_A','voltage_motor_V','reference_speed','signal_red','gate_closed','traffic_brake','nearest_traffic_m','traffic_in_sensor']
 blocks=[]
 for (c,e,r),g in d.groupby(KEY[:3],sort=False):
  if r=='Long' or e=='F01_repetition':continue
  g=g.sort_values('t_s');dt=round(float(np.median(np.diff(g.t_s))),10);k=round(5/dt)
  x=g[KEY+features].copy()
  for m in ['drive','turn','wait','arrived','choose']:x['mode_'+m]=(g['mode']==m).astype(int)
  # Current physical observations and 5 s history, including relative 3D positions.
  for sec in (1,2.5,5):
   n=round(sec/dt)
   for f in features[:13]:x[f+f'_lag{sec}']=g[f].shift(n)
   for a in 'xyz':x[f'd{a}_{sec}']=g[a+'_m']-g[a+'_m'].shift(n)
  for a in AG:x['ag_'+a]=g[a].shift(1)
  # Robustness observed one sample behind; not used as predictor.
  x['robust']=~g.sensitive.shift(1,fill_value=True)
  x['speed_future']=g.velocity_m_s.shift(-k)
  x['power_future']=(g.gross_draw_J.shift(-k)-g.gross_draw_J)/5
  x['distance_future']=(g.distance_m.shift(-k)-g.distance_m)/5
  x=x[g.crm_history_complete.shift(1,fill_value=False)&(g.t_s>=5)&(g.t_s<=g.t_s.max()-5)]
  # Uniform 1 s sampling: avoid overweighting 0.1 s campaign.
  x=x[np.isclose(x.t_s%1,0,atol=1e-7)|np.isclose(x.t_s%1,1,atol=1e-7)]
  blocks.append(x)
 a=pd.concat(blocks,ignore_index=True).replace([np.inf,-np.inf],np.nan)
 classic=[x for x in a.columns if x not in KEY+['robust','speed_future','power_future','distance_future'] and not x.startswith('ag_')]
 ag=['ag_'+x for x in AG]
 variants={'physique_historique':classic,'physique_plus_b':classic+['ag_b_abs_W_nat','ag_b_re_W_nat','ag_b_im_W_nat'],'physique_plus_agencite':classic+ag}
 specs=[('001','geometrie_echelle_depart',['F03_geometrie','F04_echelle','F05_depart']),('002','graine_901',['graine_901']),('002','graine_1901',['graine_1901'])]
 rows=[]
 for c,label,held in specs:
  p=a[a.campagne==c];train=p[~p.experience.isin(held)];test=p[p.experience.isin(held)]
  for target in ['speed_future','power_future','distance_future']:
   tr=train.dropna(subset=[target]);te=test.dropna(subset=[target])
   for name,cols in variants.items():
    cols=[x for x in cols if tr[x].notna().any()]
    model=HistGradientBoostingRegressor(max_iter=70,max_leaf_nodes=15,learning_rate=.08,l2_regularization=1,random_state=42)
    model.fit(tr[cols],tr[target]);pred=model.predict(te[cols])
    for subset,mask in [('all',np.ones(len(te),bool)),('robust',te.robust.to_numpy(bool))]:
     if mask.sum()<20:continue
     rows.append(dict(campagne=c,split=label,target=target,model=name,subset=subset,train_n=len(tr),test_n=int(mask.sum()),mae=mean_absolute_error(te[target].to_numpy()[mask],pred[mask]),r2=r2_score(te[target].to_numpy()[mask],pred[mask])))
   print('prediction',c,label,target,flush=True)
 p=pd.DataFrame(rows);p.to_csv(out/'prediction_horizon_5s.csv',index=False)
 return p

def figures(d,z,reg,motion,v,p,out):
 sns.set_theme(style='whitegrid',font_scale=.85)
 # 2 x 1 heatmaps, comparable robust scales; missing cells visible.
 fig,axs=plt.subplots(2,1,figsize=(17,9))
 for c,ax in zip(['001','002'],axs):
  h=z[(z.campagne==c)&(z.subset=='all')&(z.method=='spearman')&(z.n>=3)]
  m=h.pivot(index='agency',columns='physical',values='median').reindex(index=AG,columns=CORE)
  sns.heatmap(m,ax=ax,cmap='vlag',vmin=-1,vmax=1,center=0,annot=True,fmt='.2f',cbar=c=='002',annot_kws={'size':7});ax.set_title('Campagne '+c+' — médiane des corrélations de rang par trajectoire');ax.set_xlabel('');ax.set_ylabel('')
 fig.tight_layout();fig.savefig(out/'01_correlations.png',dpi=155);plt.close(fig)
 fig,axs=plt.subplots(2,2,figsize=(12,8))
 for c,ax in zip(['001','002'],axs[:,0]):
  h=reg[reg.campagne==c];ax.bar(h['mode'],h.b_abs_W_nat,color='#336c91');ax.set_title(c+' |b| par mode (médiane des moyennes)');ax.set_ylabel('W·nat')
 for c,ax in zip(['001','002'],axs[:,1]):
  h=reg[reg.campagne==c];ax.bar(h['mode'],h.power_electric_W,color='#c17c3b');ax.set_title(c+' puissance électrique par mode');ax.set_ylabel('W')
 fig.tight_layout();fig.savefig(out/'02_modes.png',dpi=155);plt.close(fig)
 fig,axs=plt.subplots(2,3,figsize=(13,8))
 for i,c in enumerate(['001','002']):
  h=d[d.campagne==c];h=h.sample(min(12000,len(h)),random_state=42)
  for ax,x in zip(axs[i],['velocity_m_s','power_electric_W','S']):
   a=h[~h.sensitive];b=h[h.sensitive];ax.scatter(a[x],a.b_abs_W_nat,s=3,alpha=.15,label='Stable au test');ax.scatter(b[x],b.b_abs_W_nat,s=3,alpha=.15,label='Sensible');ax.set(xlabel=x,ylabel='|b| (W·nat)',title=c)
 axs[0,0].legend(markerscale=3);fig.tight_layout();fig.savefig(out/'03_dispersion.png',dpi=155);plt.close(fig)
 fig,axs=plt.subplots(2,1,figsize=(13,7),sharex=False)
 for c,ax in zip(['001','002'],axs):
  e='D01' if c=='001' else 'graine_901'
  h=d[(d.campagne==c)&(d.experience==e)&(d.robot=='Safe')];h=h[h.t_s<=min(h.t_s.max(),180)]
  ax.plot(h.t_s,h.b_abs_W_nat,label='|b|',color='#355e9b');ax.scatter(h.t_s[h.sensitive],h.b_abs_W_nat[h.sensitive],s=5,c='#d55e00',label='sensible');ay=ax.twinx();ay.plot(h.t_s,h.power_electric_W,color='#198777',alpha=.6,label='puissance électrique');ax.set(ylabel='W·nat',title=c+' Safe — extrait 180 s');ay.set_ylabel('W');ax.legend(loc='upper left');ay.legend(loc='upper right');ax.set_xlabel('Temps (s)')
 fig.tight_layout();fig.savefig(out/'04_chronologie.png',dpi=155);plt.close(fig)
 q=p[p.subset=='all'].copy();base=q[q.model=='physique_historique'][['split','target','mae']].rename(columns={'mae':'base'});q=q.merge(base,on=['split','target']);q['gain_pct']=100*(1-q.mae/q.base);q=q[q.model!='physique_historique']
 fig,ax=plt.subplots(figsize=(11,5));q['test']=q.split+' / '+q.target;sns.barplot(data=q,x='gain_pct',y='test',hue='model',ax=ax);ax.axvline(0,color='k',lw=.8);ax.set(xlabel='Réduction MAE (%) ; négatif = dégradation',ylabel='',title='Prédiction hors expérience — horizon 5 s');fig.tight_layout();fig.savefig(out/'05_prediction.png',dpi=155);plt.close(fig)

def run(archives,agency,out):
 out=Path(out);out.mkdir(parents=True,exist_ok=True)
 d,phys,meta=merge_archives(archives,agency,out);print('fusion',meta['rows'],meta['columns'],flush=True)
 h=analysis_subset(enrich(d));print('analysis',len(h),flush=True)
 # Exact formula identities; quantify limitations and masks.
 e=np.e
 identities={'J_residual_max':float(np.max(abs(d.J-np.log((e+d.D)/(e+d.S))))),'S_residual_max':float(np.max(abs(d.S-np.hypot(d.M,d.O)))),'b_modulus_residual_max':float(np.max(abs(d.b_abs_W_nat-np.hypot(d.b_re_W_nat,d.b_im_W_nat)))),'b_abs_vs_6absJ_on_S_positive':float(np.max(abs(d.loc[d.orientation_defined,'b_abs_W_nat']-6*abs(d.loc[d.orientation_defined,'J'])))),'analysis_rows':len(h),'sensitive_rows':int(h.sensitive.sum()),'analysis_trajectories':int(h.groupby(KEY[:3]).ngroups)}
 (out/'identites.json').write_text(json.dumps(identities,indent=2))
 z=correlations(h,phys,out);print('correlations done',len(z),flush=True)
 reg,motion,v=regimes(h,out);print('regimes done',flush=True)
 p=prediction(enrich(d),out)
 figures(h,z,reg,motion,v,p,out)
 print('DONE',json.dumps(identities),flush=True)
 return meta,identities
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--c001',default='campagne001_complete.zip');ap.add_argument('--c002',default='campagne002_complete.zip');ap.add_argument('--agency',default='agencite_vectorielle_stabilisee.zip');ap.add_argument('--out',default='analyse_resultats');a=ap.parse_args();run({'001':a.c001,'002':a.c002},a.agency,a.out)
