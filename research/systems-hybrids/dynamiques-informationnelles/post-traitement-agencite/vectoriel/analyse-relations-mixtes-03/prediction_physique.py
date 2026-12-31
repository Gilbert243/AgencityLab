"""Does mixing b/theta with classical physical state offer finite-model compression utility?
Common 0.5 s sampling, exact causal support, fixed models, held-out whole trajectories.
"""
from pathlib import Path
import argparse, hashlib, json, time, importlib.util
import numpy as np,pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge,LogisticRegression
from sklearn.ensemble import HistGradientBoostingRegressor,HistGradientBoostingClassifier
from sklearn.metrics import average_precision_score
from threadpoolctl import threadpool_limits
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('stable',HERE.parent/'stabilisation'/'calcul_stable.py');st=importlib.util.module_from_spec(sp);sp.loader.exec_module(st)
KEY=['campagne','experience','robot']; DT=.5; SUPPORT=12
CURRENT=['velocity_m_s','omega_rad_s','momentum_kg_m_s','angular_momentum_kg_m2_s','kinetic_translation_J','kinetic_rotation_J','kinetic_wheels_J','battery_J','temperature_K','internal_delta_J','road_slope_sine','voltage_motor_V','current_motor_A','resistance_ohm','back_emf_V','motor_force_N','turn_torque_N_m','power_electric_W','power_mechanical_W','power_joule_W','power_drag_W','heat_flux_W']
CUM=['gross_draw_J','regenerated_J','motor_work_J','joule_loss_J','drag_loss_J','stop_loss_J','heat_to_environment_J','entropy_production_J_K','internal_delta_J','kinetic_translation_J','kinetic_rotation_J','kinetic_wheels_J']
BASE=['now_'+x for x in CURRENT]+['past_'+x for x in CUM]
AG=['agency_re','agency_im','agency_cos','agency_sin'];CO=['classic_path','classic_net','classic_rms_acc','classic_cos_turn'];TEN=CO+['eig_pos_'+str(j) for j in range(3)]+['eig_step_'+str(j) for j in range(3)]+['classic_rms_speed','classic_cos_halves']
RAW=['r_'+str(i) for i in range(SUPPORT*3)];GRAM=['gram_'+str(i) for i in range(SUPPORT*(SUPPORT+1)//2)];PCAS=['pca_'+str(i) for i in range(4)]
MODELS={'physics':[], 'physics_agency':AG, 'physics_compact4':CO, 'physics_pca4_gram':PCAS,'physics_tensor12':TEN,'physics_raw_history':RAW,'physics_gram_history':GRAM,'physics_gram_agency':GRAM+AG}
TARGETS={'net_energy_J':'regression','thermal_delta_J':'regression','regen_event':'classification','contact_event':'classification'}

def make_history(z):
 z=z-z[-1];v=np.diff(z,axis=0)/DT;a=np.diff(v,axis=0)/DT;length=np.linalg.norm(v,axis=1)*DT
 dot=np.sum(v[1:]*v[:-1],axis=1);den=np.linalg.norm(v[1:],axis=1)*np.linalg.norm(v[:-1],axis=1);good=den>0
 turn=float(np.mean(dot[good]/den[good])) if good.any() else 0.
 u=z[5]-z[0];w=z[-1]-z[5];n=np.linalg.norm(u)*np.linalg.norm(w);cos=float(u@w/n) if n>0 else 0.
 ev1=np.maximum(0,np.linalg.eigvalsh((z-z.mean(0)).T@(z-z.mean(0))/len(z)));vv=v-v.mean(0);ev2=np.maximum(0,np.linalg.eigvalsh(vv.T@vv/len(vv)))
 f=dict(zip(CO,[float(length.sum()),float(np.linalg.norm(z[-1]-z[0])),float(np.sqrt(np.sum(a*a,axis=1).mean())),turn]));f.update(dict(zip(TEN[4:],np.r_[ev1,ev2,np.sqrt(np.sum(v*v,axis=1).mean()),cos])))
 f.update(zip(RAW,z.ravel()));G=z@z.T;f.update(zip(GRAM,G[np.triu_indices(SUPPORT)]));return f

def prepare(source,dedup,out):
 data=pd.read_parquet(source);data.campagne=data.campagne.astype(str).str.zfill(3)
 groups=pd.read_csv(dedup,dtype={'campagne':str});groups.campagne=groups.campagne.str.zfill(3);keep=groups[groups.retain][KEY];assert len(keep)==38
 d=data.merge(keep,on=KEY,validate='many_to_one');rows=[];checks=[]
 for key,g0 in d.groupby(KEY,sort=True):
  g0=g0.sort_values('t_s').reset_index(drop=True);tt=g0.t_s.to_numpy();ii=np.rint(tt/DT).astype(int);use=abs(tt-ii*DT)<1e-8;g=g0[use].reset_index(drop=True);t=ii[use]*DT;assert np.array_equal(np.diff(ii[use]),np.ones(len(t)-1,int));assert len(t)>=30
  I,scale=st.integer_positions(g[['position_x_m','position_y_m','position_z_m']].to_numpy());I=I-I[0];positions=I.astype(float)/float(scale);p=st.pipeline(I,scale,DT)
  # Decision every 5 seconds; physical future targets do not overlap at horizon=5 s.
  decisions=np.arange(20,len(g)-20,10);tested=0;maxerr=0.;max_gauge=0.;rng=np.random.default_rng(19)
  for j,k in enumerate(decisions):
   q=k-1; hist=I[k-11:k+1];z=positions[k-11:k+1];assert len(hist)==SUPPORT
   # Exact same causal position support. The centered derivative at index q uses current position at k, not k+1.
   if j in {0,len(decisions)//2,len(decisions)-1}:
    h=st.pipeline(hist,scale,DT);err=float(abs(h['beta'][-2]-p['beta'][q]));maxerr=max(maxerr,err);assert err<1e-12,(key,err)
    # Translation invariance and rotation/reflection invariance using exact integer permutation/reflection.
    trans=st.pipeline(hist+10**9*scale,scale,DT);rot=st.pipeline(hist[:,[1,0,2]]*np.array([1,-1,1],object),scale,DT);max_gauge=max(max_gauge,float(abs(trans['beta'][-2]-h['beta'][-2])),float(abs(rot['beta'][-2]-h['beta'][-2])));tested+=1
   rr=dict(zip(KEY,key));rr['trajectory']='|'.join(key);rr['decision_s']=float(t[k]);rr.update({'now_'+c:float(g[c].iloc[k]) for c in CURRENT});rr.update({'past_'+c:float(g[c].iloc[k]-g[c].iloc[k-10]) for c in CUM})
   # Final agency, no intermediate D/M/O/S/X/A used as model features. Undefined orientation encoded (0,0).
   beta=p['beta'][q];U=p['U'][q];rr.update(zip(AG,[float(beta.real),float(beta.imag),float(U.real),float(U.imag)]));rr.update(make_history(z));rr['agency_defined']=bool(p['S'][q]>0)
   # Optional external physical sensing only in the contact task; no projection fabricated for C001.
   for c in ['nearest_traffic_m','traffic_in_sensor']:rr['now_'+c]=float(g[c].iloc[k]) if pd.notna(g[c].iloc[k]) else np.nan
   for hor in [5,10]:
    kk=k+int(hor/DT);assert kk<len(g);v=rr.copy();v['horizon']=hor;v['net_energy_J']=float((g.gross_draw_J.iloc[kk]-g.gross_draw_J.iloc[k])-(g.regenerated_J.iloc[kk]-g.regenerated_J.iloc[k]));v['thermal_delta_J']=float(g.internal_delta_J.iloc[kk]-g.internal_delta_J.iloc[k]);v['regen_J']=float(g.regenerated_J.iloc[kk]-g.regenerated_J.iloc[k]);assert v['regen_J']>=-1e-8;v['regen_event']=int(v['regen_J']>1.0);v['contact_event']=int(g.contacts.iloc[kk]>g.contacts.iloc[k]) if pd.notna(g.contacts.iloc[k]) and pd.notna(g.contacts.iloc[kk]) else np.nan
    v['persist_net']=float((g.gross_draw_J.iloc[k]-g.gross_draw_J.iloc[k-int(hor/DT)])-(g.regenerated_J.iloc[k]-g.regenerated_J.iloc[k-int(hor/DT)]));v['persist_thermal']=float(g.internal_delta_J.iloc[k]-g.internal_delta_J.iloc[k-int(hor/DT)])
    v['persist_regen']=int(g.regenerated_J.iloc[k]-g.regenerated_J.iloc[k-int(hor/DT)]>1.0);v['persist_contact']=int(g.contacts.iloc[k]>g.contacts.iloc[k-int(hor/DT)]) if pd.notna(g.contacts.iloc[k]) and pd.notna(g.contacts.iloc[k-int(hor/DT)]) else np.nan
    rows.append(v)
  checks.append(dict(zip(KEY,key),decisions=len(decisions),support_checks=tested,max_local_beta_error=maxerr,max_translation_rotation_error=max_gauge))
  print('FEATURES',*key,len(decisions),flush=True)
 df=pd.DataFrame(rows);assert not df.duplicated(KEY+['decision_s','horizon']).any();assert np.isfinite(df[BASE+AG+CO+TEN+RAW+GRAM].to_numpy()).all();c=pd.DataFrame(checks);c.to_csv(out/'verification_support.csv',index=False)
 for campaign,h in df.groupby('campagne'):
  # Store all model inputs/targets. Split by trajectory blocks to make data reproducible without large single files.
  ids=h[KEY].drop_duplicates().reset_index(drop=True)
  for i in range(0,len(ids),5):h.merge(ids.iloc[i:i+5],on=KEY,validate='many_to_one').to_parquet(out/f'features_{campaign}_{i//5:02d}.parquet',index=False,compression='zstd')
 meta={'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'dedup_source_sha256':hashlib.sha256(dedup.read_bytes()).hexdigest(),'trajectories':len(c),'decisions':int(c.decisions.sum()),'rows_two_horizons':len(df),'common_dt':DT,'support_points':SUPPORT,'max_local_beta_error':float(c.max_local_beta_error.max()),'max_translation_rotation_error':float(c.max_translation_rotation_error.max()),'support_checks':int(c.support_checks.sum()),'history_duration_s':(SUPPORT-1)*DT,'decision_stride_s':5,'b_time_before_decision_s':DT,'parameters':dict(tau=1,w=2.5,Aref=1,Pc=6),'base_features':BASE,'agency_features':AG,'classic_compact_features':CO,'gram_dimension':len(GRAM),'raw_dimension':len(RAW),'criteria_predeclared':'Strong compression utility: at least 10% median held-out improvement over both compact classical and PCA at equal feature count; gain in >=3/4 principal partitions with no degradation >5%; no >5% loss to full Gram. Otherwise conditional/no strong utility. Brier for transition classification, MAE for regression.'};(out/'manifest_features.json').write_text(json.dumps(meta,indent=2));print(json.dumps(meta,indent=2));return df

def make_model(kind,task):
 if kind=='linear':return make_pipeline(SimpleImputer(strategy='median',add_indicator=True),StandardScaler(), Ridge(alpha=10) if task=='regression' else LogisticRegression(C=.3,max_iter=500,solver='lbfgs'))
 opt=dict(max_iter=60,max_leaf_nodes=15,learning_rate=.08,min_samples_leaf=20,l2_regularization=1.,random_state=19)
 return HistGradientBoostingRegressor(**opt) if task=='regression' else HistGradientBoostingClassifier(**opt)

def score(y,p,task):return np.abs(y-p) if task=='regression' else (y-p)**2

def bootstrap(diff,base,seed=21):
 # Group-level paired bootstrap on the exact test trajectories. Descriptive, not simultaneous CI.
 rng=np.random.default_rng(seed);n=len(diff);j=rng.integers(0,n,(1000,n));num=np.mean(diff[j],axis=1);den=np.mean(base[j],axis=1);gain=np.divide(num,den,out=np.zeros_like(num),where=den>0)*100
 return float(np.quantile(gain,.025)),float(np.quantile(gain,.975))

def evaluate(df,out):
 rows=[];raw_dir=out/'predictions';raw_dir.mkdir(exist_ok=True);selected=[];held={'F03_geometrie','F04_echelle','F05_depart'}
 for hor in [5,10]:
  d=df[df.horizon==hor];a=d[d.campagne=='001'];b=d[d.campagne=='002'];tasks=[('001_geometry_scale_initial',a[~a.experience.isin(held)],a[a.experience.isin(held)]),('001_to_002',a,b),('002_to_001',b,a),('002_901',b[b.experience!='graine_901'],b[b.experience=='graine_901']),('002_1901',b[b.experience!='graine_1901'],b[b.experience=='graine_1901'])]
  if hor==5:
   for robot in sorted(b.robot.unique()):tasks.append(('cross_campaign_robot_'+robot,a[a.robot!=robot],b[b.robot==robot]))
  else:tasks=[x for x in tasks if x[0] in ['001_to_002','002_to_001','002_901','002_1901']]
  for label,tr0,te0 in tasks:
   assert not set(tr0.trajectory)&set(te0.trajectory); assert len(tr0)>20 and len(te0)>10
   tr0=tr0.copy();te0=te0.copy()
   # Unsupervised PCA4 of the identical full classical Gram, training only.
   ss=StandardScaler();X=ss.fit_transform(tr0[GRAM]);pca=PCA(n_components=4,svd_solver='full');tr0[PCAS]=pca.fit_transform(X);te0[PCAS]=pca.transform(ss.transform(te0[GRAM]));selected.append(dict(horizon=hor,task=label,pca_variance=float(pca.explained_variance_ratio_.sum()),train_trajectories=tr0.trajectory.nunique(),test_trajectories=te0.trajectory.nunique()))
   for kind in ['linear','nonlinear'] if hor==5 else ['nonlinear']:
    part=[]
    for target,task in TARGETS.items():
     tr=tr0[tr0[target].notna()];te=te0[te0[target].notna()];
     if len(tr)<25 or len(te)<15:continue
     if target=='contact_event' and (len(tr)!=len(tr0) or len(te)!=len(te0)):continue
     y=te[target].to_numpy();yt=tr[target].to_numpy();pred={};tim={};nfeat={}
     pred['train_prior']=np.full(len(te),np.mean(yt));persist={'net_energy_J':'persist_net','thermal_delta_J':'persist_thermal','regen_event':'persist_regen','contact_event':'persist_contact'}[target];pred['persistence']=te[persist].to_numpy(float)
     tim['train_prior']=(0.,0.);tim['persistence']=(0.,0.);nfeat['train_prior']=1;nfeat['persistence']=1
     for name,extra in MODELS.items():
      cols=BASE+extra+(['now_nearest_traffic_m','now_traffic_in_sensor'] if target=='contact_event' else []);cols=[c for c in cols if tr[c].notna().any() and tr[c].nunique()>1];nfeat[name]=len(cols)
      if task=='classification' and len(np.unique(yt))==1:pred[name]=np.full(len(te),np.mean(yt));tim[name]=(0.,0.);continue
      model=make_model(kind,task);start=time.perf_counter();model.fit(tr[cols],yt);elapsed=time.perf_counter()-start;start=time.perf_counter();f=model.predict(te[cols]) if task=='regression' else model.predict_proba(te[cols])[:,1];pred[name]=f;tim[name]=(elapsed,time.perf_counter()-start)
     err={name:score(y,p,task) for name,p in pred.items()};group=te.trajectory.to_numpy();base_frame=pd.DataFrame(dict(g=group,**err));gerr=base_frame.groupby('g').mean();base=gerr.physics.to_numpy();
     for name,predicted in pred.items():
      q=gerr[name].to_numpy();metric=float(q.mean());rel=100*(1-metric/float(base.mean())) if base.mean()>0 else np.nan;low,high=bootstrap(base-q,base)
      row=dict(horizon=hor,task=label,target=target,kind=kind,metric_type='MAE_J' if task=='regression' else 'Brier',candidate=name,test_n=len(te),test_trajectories=len(q),train_n=len(tr),metric=metric,base_metric=float(base.mean()),gain_vs_physics_pct=rel,group_boot_lo=low,group_boot_hi=high,fit_seconds=tim[name][0],predict_seconds=tim[name][1],n_features=nfeat[name],prevalence=float(np.mean(y)) if task=='classification' else np.nan,average_precision=float(average_precision_score(y,predicted)) if task=='classification' and np.unique(y).size>1 else np.nan)
      rows.append(row);v=te[KEY+['decision_s','horizon']].copy();v['task']=label;v['kind']=kind;v['target']=target;v['candidate']=name;v['true']=y;v['pred']=predicted;part.append(v)
    pd.concat(part,ignore_index=True).to_parquet(raw_dir/f'pred_{hor}_{label}_{kind}.parquet',index=False,compression='zstd');print('PRED',hor,label,kind,len(tr0),len(te0),flush=True)
 r=pd.DataFrame(rows);r.to_csv(out/'metriques.csv',index=False);pd.DataFrame(selected).to_csv(out/'pca_train_only.csv',index=False)
 # Pairwise differences to each compact comparator AND the full Gram; aggregate by task, not iid rows.
 keys=['horizon','task','target','kind'];wide=r.pivot(index=keys,columns='candidate',values='metric').reset_index()
 for comp in ['physics_compact4','physics_pca4_gram','physics_tensor12','physics_raw_history','physics_gram_history']:
  wide['gain_vs_'+comp]=100*(1-wide.physics_agency/wide[comp])
 wide['gain_add_agency_to_gram']=100*(1-wide.physics_gram_agency/wide.physics_gram_history);wide.to_csv(out/'comparaison_embeddings.csv',index=False)
 summary=[]
 for (hor,target,kind),g in wide.groupby(['horizon','target','kind']):
  for scope,h in [('main',g[~g.task.str.startswith('cross_campaign_robot_')]),('unseen_robot',g[g.task.str.startswith('cross_campaign_robot_')])]:
   if len(h)==0:continue
   q=dict(horizon=hor,target=target,kind=kind,scope=scope,n=len(h));
   for c in [k for k in wide if k.startswith('gain_')]:q[c+'_median']=float(h[c].median());q[c+'_min']=float(h[c].min());q[c+'_positive']=int((h[c]>0).sum())
   summary.append(q)
 ss=pd.DataFrame(summary);ss.to_csv(out/'synthese_embeddings.csv',index=False);print(ss.to_string(index=False))

if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--source',type=Path,required=True);a.add_argument('--dedup',type=Path,default=HERE.parent/'analyse-compositions-physiques-02'/'resultats'/'trajectoires_dedup.csv');a.add_argument('--out',type=Path,default=HERE/'resultats');a.add_argument('--reuse',action='store_true');args=a.parse_args();args.out.mkdir(parents=True,exist_ok=True)
 with threadpool_limits(limits=1):
  df=pd.concat([pd.read_parquet(x) for x in sorted(args.out.glob('features_*.parquet'))],ignore_index=True) if args.reuse else prepare(args.source,args.dedup,args.out)
  evaluate(df,args.out)
