"""Verified macro inputs, discrete mechanical energy/power identity, bounds and blocked regression.
No modifications to agencity definitions; all normalized quantities refer to fixed mechanical parameters.
"""
from pathlib import Path
import argparse, hashlib, json, importlib.util, platform
import numpy as np,pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import GroupKFold
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from threadpoolctl import threadpool_limits
HERE=Path(__file__).resolve().parent

def mod(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
stable=mod('stable',HERE.parent/'stabilisation'/'calcul_stable.py')
macros=mod('macros',HERE.parent/'analyse-macroscopique'/'macros.py')
PC=6.;TAU=1.;AREF=1.;T0=293.15;E=np.e; e_ref=PC*TAU
KEY=['campagne','experience','robot']; WKEY=KEY+['window_s','start_s']

def digest(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def avg(x,t):return float(np.trapezoid(x,t)/(t[-1]-t[0]))
def envelope(D):return PC*np.maximum(np.log1p(D/E),np.abs(np.log((E+D)/(E+np.sqrt(2)))))
def loose_macro(meanD2):return PC*(np.log1p(np.sqrt(max(0.,meanD2))/E)+np.log1p(np.sqrt(2)/E))
def rms_macro(meanD2):return PC*np.hypot(np.log1p(np.sqrt(max(0.,meanD2))/E),np.log1p(np.sqrt(2)/E))

def prepare(parquet,windows,out):
 d=pd.read_parquet(parquet);d['campagne']=d.campagne.astype(str).str.zfill(3); w0=pd.read_csv(windows,dtype={'campagne':str});w0['campagne']=w0.campagne.str.zfill(3)
 assert len(d)==194472 and len(w0)==6395 and not w0.duplicated(WKEY).any()
 # Rebuild using exact published macro method; no alteration of existing sources.
 w1,whole=macros.build(d);w1['campagne']=w1.campagne.astype(str).str.zfill(3)
 a=w0.sort_values(WKEY).reset_index(drop=True);q=w1.sort_values(WKEY).reset_index(drop=True)
 assert a[WKEY[:-1]].equals(q[WKEY[:-1]]); time_key_error=float(abs(a.start_s-q.start_s).max());assert time_key_error<1e-9
 numeric=a.select_dtypes('number').columns.intersection(q.select_dtypes('number').columns)
 err={k:float(np.nanmax(np.abs(a[k]-q[k]))) for k in numeric if a[k].notna().any()};assert np.allclose(a[numeric],q[numeric],rtol=1e-11,atol=1e-10,equal_nan=True)
 assert np.array_equal(a.stable_bound_10pct,q.stable_bound_10pct)
 # Normalize only the join key after independently checking the original timestamps.
 w0['start_s']=w0.start_s.round(9);assert not w0.duplicated(WKEY).any()
 rec=[];warnings=[]; checks=[]; signals={}; groups={}; allpos_count=0
 chosen={('001','A01','Short'),('001','F04_echelle','Safe'),('001','E01','Erratique'),('002','graine_901','Short'),('002','graine_1901','JERPAT-9'),('002','graine_901','Explorer')}
 for key,g in d.groupby(KEY,sort=False):
  g=g.sort_values('t_s').reset_index(drop=True);t=g.t_s.to_numpy();dt=round(float(np.median(np.diff(t))),10)
  raw=g[['position_x_m','position_y_m','position_z_m']].to_numpy();I,scale=stable.integer_positions(raw);I=I-I[0];delta=np.diff(I,axis=0)
  # Discrete kinetic mean from centered interval velocity, and exact difference of interval kinetic energies.
  plus=delta[1:].astype(np.longdouble)/(np.longdouble(str(dt))*np.longdouble(str(scale)));minus=delta[:-1].astype(np.longdouble)/(np.longdouble(str(dt))*np.longdouble(str(scale)))
  m=np.longdouble(str(g.mass_kg.iloc[0]));vc=(plus+minus)/2
  Kc=m*np.sum(vc*vc,axis=1)/2;Pk=m*(np.sum(plus*plus,axis=1)-np.sum(minus*minus,axis=1))/(2*np.longdouble(str(dt)))
  D=np.sqrt(2*TAU**2*Kc/(m*AREF**2)+(TAU**3*Pk/(m*AREF**2))**2).astype(float)
  Darchive=g.D.to_numpy()[1:-1];b=g.b_abs_W_nat.to_numpy()[1:-1];ori=g.orientation_defined.to_numpy(bool)[1:-1];history=g.crm_history_complete.to_numpy(bool)[1:-1]
  up=envelope(D);lob=PC*np.maximum(0.,np.log((E+D)/(E+np.sqrt(2))))
  assert np.allclose(D,Darchive,rtol=1e-11,atol=1e-10),(key,np.max(abs(D-Darchive)))
  # Alternative direct measured translational kinetic energy, not exact centered sampled position-derived energy.
  Kphys=g.kinetic_translation_J.to_numpy();Pphys=np.gradient(Kphys,t,edge_order=2)[1:-1]
  dphys=np.sqrt(2*TAU**2*Kphys[1:-1]/(float(m)*AREF**2)+(TAU**3*Pphys/(float(m)*AREF**2))**2)
  good=history; upper_violation=np.maximum(b-up,0);low_violation=np.maximum(lob-b,0)
  assert upper_violation[good].max()<1e-9
  assert low_violation[good&ori].max(initial=0)<1e-9
  check=dict(zip(KEY,key));check.update(n_interior=len(D),n_history=int(good.sum()),max_D_error=float(abs(D-Darchive).max()),max_upper_violation=float(upper_violation[good].max()), max_conditional_lower_violation=float(low_violation[good&ori].max(initial=0)), conditional_rows=int((good&ori).sum()),physical_D_mae=float(np.mean(abs(dphys[good]-Darchive[good]))), physical_upper_miss=int(((b>envelope(dphys)+1e-8)&good).sum()),physical_lb_miss=int(((b<PC*np.maximum(0.,np.log((E+dphys)/(E+np.sqrt(2))))-1e-8)&good&ori).sum()))
  if key in chosen:
   p=stable.pipeline(I,scale,dt);calc=np.asarray(p['b'],complex);arch=g.b_re_W_nat.to_numpy()+1j*g.b_im_W_nat.to_numpy();check['replay_b_max']=float(abs(calc-arch).max());assert check['replay_b_max']<1e-11
  checks.append(check)
  if key[2]=='Long' or key[1]=='F01_repetition':continue
  # Detect exact duplicate whole physical trajectory (not target and not algorithm label).
  physcols=['t_s','x_m','y_m','z_m','kinetic_translation_J','kinetic_rotation_J','kinetic_wheels_J','potential_J','battery_J','internal_delta_J','gross_draw_J','regenerated_J','motor_work_J','joule_loss_J','entropy_production_J_K','mass_kg']
  signature=hashlib.sha256(pd.util.hash_pandas_object(g[physcols],index=False).to_numpy().tobytes()).hexdigest();groups[key]=signature
  # Add pointwise energy-derived fields to window summary; only interior windows used.
  arr=pd.DataFrame(dict(t_s=t[1:-1],Kc=np.asarray(Kc,float),Pk=np.asarray(Pk,float),D=D,upper=up,Kphys=Kphys[1:-1],Pphys=Pphys, babs=b,conditional_lower=np.where(ori,lob,0.)))
  h=w0[(w0.campagne==key[0])&(w0.experience==key[1])&(w0.robot==key[2])]
  for o in h.itertuples(index=False):
   i=int(np.searchsorted(t,o.start_s-1e-8));j=int(np.searchsorted(t,o.end_s-1e-8));f=arr.iloc[i-1:j]  # interior index n->n-1
   assert abs(f.t_s.iloc[0]-o.start_s)<1e-8 and abs(f.t_s.iloc[-1]-o.end_s)<1e-8
   tt=f.t_s.to_numpy(); T=o.duration_s
   row=dict(zip(KEY,key));row.update(window_s=o.window_s,start_s=o.start_s,signature=signature,
      Kc_mean=avg(f.Kc,tt),Pk_rms=np.sqrt(avg(f.Pk**2,tt)),Pk_abs_mean=avg(abs(f.Pk),tt),Kphys_mean=avg(f.Kphys,tt),Pphys_rms=np.sqrt(avg(f.Pphys**2,tt)),D_mean=avg(f.D,tt),D2_mean=avg(f.D**2,tt),bound_point_mean=avg(f.upper,tt), bound_macro=loose_macro(avg(f.D**2,tt)),bound_macro_rms=rms_macro(avg(f.D**2,tt)),bound_conditional_mean=avg(f.conditional_lower,tt),
      dyn_log=avg(np.log1p(f.D/E),tt),dyn_lo=avg(np.log((E+f.D)/(E+np.sqrt(2))),tt))
   # Persistence baseline at previous-window endpoint: last available b has centered derivative using t<=decision time.
   if o.start_s>10+1e-8:
    prev_i=int(np.searchsorted(t,o.start_s-T-1e-8)); prev_j=i-1
    if prev_i>=1 and prev_j>prev_i:
     hprev=g.iloc[prev_i:prev_j+1];tprev=hprev.t_s.to_numpy()
     for c,name in [('b_re_W_nat','prev_re'),('b_im_W_nat','prev_im'),('b_abs_W_nat','prev_abs')]:row[name]=avg(hprev[c],tprev)
     fp=arr.iloc[prev_i-1:prev_j]; assert abs(fp.t_s.iloc[-1]-t[prev_j])<1e-8
     tp=fp.t_s.to_numpy();row['prev_Kc_causal']=avg(fp.Kc,tp);row['prev_Pk_rms_causal']=np.sqrt(avg(fp.Pk**2,tp));row['prev_Pk_abs_causal']=avg(abs(fp.Pk),tp)
   rec.append(row)
 z=pd.DataFrame(rec);assert len(z)==len(w0);w=w0.merge(z,on=WKEY,validate='one_to_one');checks=pd.DataFrame(checks);checks.to_csv(out/'verifications_energie_discrete.csv',index=False)
 # Dedup identical trajectory across independent labels; record all aliases and retain deterministic first (no target selection).
 gs=pd.DataFrame([dict(zip(KEY,k),signature=v) for k,v in groups.items()]);gs=gs.sort_values(KEY);gs['retain']=~gs.duplicated('signature');gs.to_csv(out/'trajectoires_dedup.csv',index=False)
 distinct=gs[gs.retain][KEY];w=w.merge(distinct,on=KEY,how='inner',validate='many_to_one')
 meta={'source_parquet_sha256':digest(parquet),'source_windows_sha256':digest(windows),'rows_source':len(d),'windows_rebuilt':len(w0),'max_rebuild_numeric_abs':max(err.values()),'max_time_key_serialization_abs_s':time_key_error,'replayed_b_trajectories':int(checks.replay_b_max.notna().sum()),'replayed_b_max':float(checks.replay_b_max.max()),'discrete_interior_rows':int(checks.n_interior.sum()),'discrete_history_rows':int(checks.n_history.sum()),'max_D_energy_identity_error':float(checks.max_D_error.max()),'max_b_upper_violation':float(checks.max_upper_violation.max()),'conditional_lower_max_violation':float(checks.max_conditional_lower_violation.max()),'physical_proxy_upper_miss':int(checks.physical_upper_miss.sum()),'physical_proxy_lower_miss':int(checks.physical_lb_miss.sum()),'physical_D_mae_weighted':float(np.average(checks.physical_D_mae,weights=checks.n_history)),'trajectories_before':len(gs),'trajectories_distinct':len(distinct),'windows_distinct':len(w),'parameters':dict(Pc=PC,tau=TAU,Aref=AREF,w=2.5),'python':platform.python_version(),'numpy':np.__version__}
 (out/'manifest_data.json').write_text(json.dumps(meta,indent=2));w.to_csv(out/'fenetres_energie_qualifiees.csv.gz',index=False,compression={'method':'gzip','mtime':0});
 # Publish only new derived fields plus canonical target/key in compact Parquet; raw legacy windows remain the hash-pinned input.
 cols=WKEY+['duration_s','B_re_J_nat','B_im_J_nat','B_abs_J_nat','stable_bound_10pct']+[c for c in z.columns if c not in WKEY]
 for campaign,g in w[cols].groupby('campagne'):g.to_parquet(out/f'derivees_{campaign}.parquet',index=False,compression='zstd');print('DATA',json.dumps(meta,indent=2),flush=True)
 return w

FEATURES={
 'K_phys':['K'],
 'triplet':['K','Pm','TS'],
 'stock_flux_invariant':['K','Uint','Pnet','Pm','dK','dUg','dUint'],
 'stock_flux_origine':['K','Ug','Uint','Pnet','Pm','dK','dUg','dUint'],
 'ratios_conversions':['rK','rwork','rentropy','active'],
 'energie_puissance':['Kc','Pk_rms','Pk_abs'],
 'energie_puissance_log':['Kc','Pk_rms','dyn_log','dyn_lo'],
 'dissipation':['Pg','Pr','Pm','Pj','Pd','Ps','Q','TS'],
}
SCALARS=['K','Uint','Pnet','Pm','dK','dUg','dUint','Pg','Pr','Pj','Pd','Ps','Q','TS','Kc','Pk_rms','Pk_abs','dyn_log']
TARGET=['re','im','abs']

def mk_features(w):
 w=w.copy();T=w.duration_s
 for target,col in zip(TARGET,['B_re_J_nat','B_im_J_nat','B_abs_J_nat']):w[target]=w[col]/(T*PC)
 for k,c in [('K','moy_energie_cinetique_J'),('Ug','moy_energie_potentielle_J'),('Uint','moy_energie_interne_delta_J'),('Kc','Kc_mean')]:w[k]=w[c]/e_ref
 for k,c in [('Pnet','energie_nette_J'),('Pm','travail_moteur_J'),('dK','delta_energie_cinetique_J'),('dUg','delta_energie_potentielle_J'),('dUint','delta_energie_interne_delta_J'),('Pg','prelevement_brut_J'),('Pr','recuperation_J'),('Pj','pertes_joule_J'),('Pd','pertes_roulement_J'),('Ps','pertes_arret_J'),('Q','chaleur_env_J')]:w[k]=w[c]/(T*PC)
 w['TS']=T0*w.entropie_produite_J_K/(T*PC);w['Pk_rms']=w.Pk_rms/PC;w['Pk_abs']=w.Pk_abs_mean/PC
 Eexchange=w.prelevement_brut_J+w.recuperation_J;w['active']=(w.prelevement_brut_J>1).astype(int)
 for k,num in [('rK',w.moy_energie_cinetique_J),('rwork',w.travail_moteur_J),('rentropy',T0*w.entropie_produite_J_K)]:w[k]=num/Eexchange.where(Eexchange>0)
 for k in TARGET:w['prev_'+k]=w['prev_'+k]/PC
 w['prev_Kc_causal']=w.prev_Kc_causal/e_ref;w['prev_Pk_rms_causal']=w.prev_Pk_rms_causal/PC;w['prev_Pk_abs_causal']=w.prev_Pk_abs_causal/PC
 w['trajectory']=w.campagne+'|'+w.experience+'|'+w.robot
 return w.replace([np.inf,-np.inf],np.nan)

def estimator(kind):
 if kind=='ridge':return make_pipeline(SimpleImputer(strategy='median',add_indicator=True),StandardScaler(),Ridge(alpha=2.0))
 return HistGradientBoostingRegressor(max_iter=70,max_leaf_nodes=7,min_samples_leaf=12,l2_regularization=1,learning_rate=.08,random_state=123)

def fit(train,test,cols,kind,target):
 cols=[c for c in cols if train[c].notna().any() and train[c].nunique()>1]
 if not cols:return np.full(len(test),train[target].mean())
 m=estimator(kind);m.fit(train[cols],train[target]);return m.predict(test[cols])

def best_single(train,kind,target):
 scores=[];G=train.trajectory; cv=GroupKFold(n_splits=min(3,G.nunique()))
 for c in SCALARS:
  if train[c].nunique()<2:continue
  err=[]
  for i,j in cv.split(train,groups=G):
   a,b=train.iloc[i],train.iloc[j];pred=fit(a,b,[c],kind,target);err.extend(abs(b[target].to_numpy()-pred))
  scores.append((float(np.mean(err)),c))
 return min(scores)[1]

def complex_error(y,p):return np.hypot(y[:,0]-p[:,0],y[:,1]-p[:,1])
def enforce(p):
 # projection in complex disk with predicted nonnegative module mean; evaluated separately, not hidden.
 q=p.copy();q[:,2]=np.maximum(q[:,2],0);norm=np.hypot(q[:,0],q[:,1]);scale=np.divide(q[:,2],norm,out=np.ones(len(q)),where=norm>q[:,2]);q[:,:2]*=scale[:,None];return q

def stress(w,out):
 w=mk_features(w);tasks=[];held={'F03_geometrie','F04_echelle','F05_depart'}
 for T in [10,30,60]:
  h=w[w.window_s==T];a=h[h.campagne=='001'];b=h[h.campagne=='002'];
  tasks.extend([(T,'001_geometry_scale_initial',a[~a.experience.isin(held)],a[a.experience.isin(held)]), (T,'002_901',b[b.experience!='graine_901'],b[b.experience=='graine_901']), (T,'002_1901',b[b.experience!='graine_1901'],b[b.experience=='graine_1901']), (T,'001_to_002',a,b),(T,'002_to_001',b,a)])
  if T==10:
   for robot in sorted(h.robot.unique()):
    tasks.append((T,'cross_campaign_and_robot_'+robot,a[a.robot!=robot],b[b.robot==robot]))
 rows=[];preds=[];gauges=[]; selected={}
 raw_dir=out/'predictions';raw_dir.mkdir(exist_ok=True)
 # Avoid repeating a model-selection exercise across all tasks. A fixed K baseline and
 # strongest univariate selected by blocked train-only CV for five main 10s tests.
 for T,label,train,test in tasks:
  if len(train)<25 or len(test)<10:continue
  assert not set(train.trajectory)&set(test.trajectory)
  for kind in ['ridge','nonlinear']:
   targets={} 
   if T==10 and not label.startswith('cross_campaign_and_robot_'):
    targets={y:best_single(train,kind,y) for y in TARGET};selected[f'{T}:{label}:{kind}']=targets
   else:targets={y:'K' for y in TARGET}
   models={'single':{y:[targets[y]] for y in TARGET},**{name:{y:cols for y in TARGET} for name,cols in FEATURES.items()}}
   y=test[TARGET].to_numpy();null=np.tile(train[TARGET].mean().to_numpy(),(len(test),1))
   task_preds=[]
   for name,cols in models.items():
    p=np.stack([fit(train,test,cols[k],kind,k) for k in TARGET],axis=1)
    projected=enforce(p)
    for subset,mask in [('all',np.ones(len(test),bool)),('active',test.active.to_numpy(bool)),('stable_active',(test.active.astype(bool)&test.stable_bound_10pct).to_numpy())]:
     if mask.sum()<5:continue
     ee=complex_error(y,p); pe=complex_error(y,projected);ae=abs(y[:,2]-p[:,2]); ce=complex_error(y,null);ne=abs(y[:,2]-null[:,2]);
     errdf=pd.DataFrame(dict(g=test.trajectory.to_numpy()[mask],e=ee[mask],p=pe[mask],a=ae[mask],ne=ne[mask],ce=ce[mask]))
     macro=errdf.groupby('g').mean().mean()
     rows.append(dict(window=T,task=label,model=kind,candidate=name,subset=subset,n=int(mask.sum()),trajectories=errdf.g.nunique(),complex_mae=float(macro['e'])*PC,module_mae=float(macro['a'])*PC,complex_projected_mae=float(macro['p'])*PC,null_complex=float(macro['ce'])*PC,null_module=float(macro['ne'])*PC,triangle_violation=float((np.hypot(p[mask,0],p[mask,1])>p[mask,2]+1e-10).mean()),negative_abs=float((p[mask,2]<0).mean())))
    if T==10 and name in ('stock_flux_origine','stock_flux_invariant'):
     # Energy gauge stress: add arbitrary constant potential zero offset; keep fit unchanged and all other quantities fixed.
     shifted=test.copy();shifted['Ug']+=12*9.81*100/e_ref
     f=np.stack([fit(train,shifted,cols[k],kind,k) for k in TARGET],axis=1)
     gauges.append(dict(task=label,model=kind,candidate=name,mean_prediction_change_complex_W_nat=float(np.mean(complex_error(p,f)))*PC,max_prediction_change_complex_W_nat=float(np.max(complex_error(p,f)))*PC,mean_module_change_W_nat=float(np.mean(abs(p[:,2]-f[:,2])))*PC))
    v=test[KEY+['window_s','start_s','stable_bound_10pct']].copy();v['task']=label;v['model']=kind;v['candidate']=name
    for i,k in enumerate(TARGET):v['true_'+k]=y[:,i]*PC;v['pred_'+k]=p[:,i]*PC
    task_preds.append(v)
   pd.concat(task_preds,ignore_index=True).to_parquet(raw_dir/f'reconstruction_{T}_{label}_{kind}.parquet',index=False,compression='zstd')
  print('RECONSTRUCTION',T,label,len(train),len(test),flush=True)
 r=pd.DataFrame(rows); keys=['window','task','model','subset'];b=r[r.candidate=='single'][keys+['complex_mae','module_mae']].rename(columns={'complex_mae':'single_complex','module_mae':'single_module'});r=r.merge(b,on=keys,validate='many_to_one');r['gain_complex_pct']=100*(1-r.complex_mae/r.single_complex);r['gain_module_pct']=100*(1-r.module_mae/r.single_module);r.to_csv(out/'reconstruction.csv',index=False);pd.DataFrame(gauges).to_csv(out/'gauge_stress.csv',index=False);(out/'selection_single.json').write_text(json.dumps(selected,indent=2))
 # Strict prospectively previous-window compositions; all features used by decision time, compare persistence.
 causal=[]; causal_preds=[]
 for T in [10,30]:
  h=w[w.window_s==T].copy().sort_values(KEY+['start_s']);cols=sorted(set(sum(FEATURES.values(),[])));lag=h[KEY+['start_s']+cols].copy();lag['start_s']+=T;lag=lag.rename(columns={c:'lag_'+c for c in cols});h=h.merge(lag,on=KEY+['start_s'],how='inner',validate='one_to_one');h=h[h[['prev_re','prev_im','prev_abs','prev_Kc_causal','prev_Pk_rms_causal','prev_Pk_abs_causal']].notna().all(axis=1)].copy()
  # The previous-window centered position-derived energies exclude their last sample:
  # its derivative would use a position after the decision time.
  for cc in ['Kc','Pk_rms','Pk_abs']:h['lag_'+cc]=h['prev_'+cc+'_causal']
  a=h[h.campagne=='001'];b=h[h.campagne=='002'];tests=[('001_to_002',a,b),('002_to_001',b,a),('002_901',b[b.experience!='graine_901'],b[b.experience=='graine_901']),('002_1901',b[b.experience!='graine_1901'],b[b.experience=='graine_1901'])]
  for label,tr,te in tests:
   if len(tr)<20 or len(te)<10:continue
   assert not set(tr.trajectory)&set(te.trajectory)
   y=te[TARGET].to_numpy();base=te[['prev_'+x for x in TARGET]].to_numpy();null=np.tile(tr[TARGET].mean().to_numpy(),(len(te),1))
   for name,cols in [('persistance',[]),('mean',[]),('K_phys',FEATURES['K_phys']),('triplet',FEATURES['triplet']),('stock_flux_invariant',FEATURES['stock_flux_invariant']),('energie_puissance',FEATURES['energie_puissance']),('ratios_conversions',FEATURES['ratios_conversions'])]:
    if name=='persistance':p=base
    elif name=='mean':p=null
    else:p=np.stack([fit(tr,te,['lag_'+c for c in cols],'nonlinear',k) for k in TARGET],axis=1)
    z=pd.DataFrame({'g':te.trajectory,'ec':complex_error(y,p),'ea':abs(y[:,2]-p[:,2]),'ec_persist':complex_error(y,base),'ea_persist':abs(y[:,2]-base[:,2])});q=z.groupby('g').mean().mean()
    pp=te[KEY+['window_s','start_s']].copy();pp['task']=label;pp['candidate']=name
    for jj,kk in enumerate(TARGET):pp['true_'+kk]=PC*y[:,jj];pp['pred_'+kk]=PC*p[:,jj]
    causal_preds.append(pp)
    causal.append(dict(window=T,task=label,candidate=name,n=len(te),trajectories=te.trajectory.nunique(),complex_mae=PC*q.ec,module_mae=PC*q.ea,persistence_complex=PC*q.ec_persist,persistence_module=PC*q.ea_persist,gain_complex_persistence_pct=100*(1-q.ec/q.ec_persist),gain_module_persistence_pct=100*(1-q.ea/q.ea_persist)))
 c=pd.DataFrame(causal);c.to_csv(out/'prospective.csv',index=False)
 pd.concat(causal_preds,ignore_index=True).to_parquet(raw_dir/'prospective.parquet',index=False,compression='zstd')
 # Comparison on all held-out 10s tasks; each task equal weight, not iid observation.
 s=r[(r.window==10)&(r.model=='nonlinear')&(r.subset=='all')];ss=s.groupby('candidate')[['gain_complex_pct','gain_module_pct','triangle_violation']].median().reset_index();ss.to_csv(out/'synthese_10s.csv',index=False)
 print('SYNTHESIS',ss.to_string(index=False),flush=True);print('PROSPECTIVE',c.groupby('candidate')[['gain_complex_persistence_pct','gain_module_persistence_pct']].median().to_string(),flush=True)
 fig,axs=plt.subplots(1,2,figsize=(12,5),sharey=True);s=ss.set_index('candidate');
 for ax,k in zip(axs,['gain_complex_pct','gain_module_pct']):s[k].sort_values().plot.barh(ax=ax,color='#396e89');ax.axvline(0,color='black',lw=.8);ax.set_xlabel('Gain MAE médian (%) vs univariée');ax.set_title(k)
 fig.tight_layout();fig.savefig(out/'03_reconstruction.png',dpi=150);plt.close(fig)
 fig,axs=plt.subplots(1,2,figsize=(11,4));g=c.groupby('candidate')[['gain_complex_persistence_pct','gain_module_persistence_pct']].median();
 for ax,k in zip(axs,g.columns):g[k].sort_values().plot.barh(ax=ax,color='#ba6b45');ax.axvline(0,color='black',lw=.8);ax.set_xlabel('gain médian (%) vs persistance');ax.set_title(k)
 fig.tight_layout();fig.savefig(out/'04_prospectif.png',dpi=150);plt.close(fig)

def bound_results(w,out):
 b=w.mean_b_abs_W_nat;upper=w.bound_point_mean;coarse=w.bound_macro;sharp=w.bound_macro_rms;L=w.bound_conditional_mean
 assert (b-upper).max()<1e-9 and (b-coarse).max()<1e-9 and (b-sharp).max()<1e-9 and (L-b).max()<1e-9
 rows=[]
 for (c,T),g in w.groupby(['campagne','window_s']):
  for name,h in [('all',g),('stable',g[g.stable_bound_10pct])]:
   b=h.mean_b_abs_W_nat; TS=T0*h.entropie_produite_J_K/h.duration_s; e=h.bound_point_mean; k=h.bound_macro
   rows.append(dict(campagne=c,window_s=T,subset=name,n=len(h),mean_b_W_nat=float(b.mean()),mean_point_upper=float(e.mean()),mean_macro_upper=float(k.mean()),mean_macro_rms_upper=float(h.bound_macro_rms.mean()),median_b_over_macro_rms=float((b/h.bound_macro_rms).median()),median_b_over_point=float((b/e.where(e>0)).median()),median_b_over_macro=float((b/k.where(k>0)).median()),thermal_proxy_exceeds_b=int((TS>b+1e-9).sum()),thermal_proxy_median=float(TS.median()),triangle_violation_max=float((h.B_net_abs_J_nat-h.B_abs_J_nat).max())))
 rr=pd.DataFrame(rows);rr.to_csv(out/'bornes_fenetres.csv',index=False);print('BOUNDS',rr.to_string(index=False),flush=True)
 fig,ax=plt.subplots(figsize=(7,5));q=w[w.window_s==10];ax.scatter(q.bound_point_mean,q.mean_b_abs_W_nat,s=9,alpha=.35,c=q.campagne.map({'001':'#597d9b','002':'#c27b52'}));lim=max(q.bound_point_mean.max(),q.mean_b_abs_W_nat.max());ax.plot([0,lim],[0,lim],color='black',ls='--',label='borne');ax.set(xlabel='borne de |b| moyenne (W nat)',ylabel='|b| moyenne (W nat)');ax.legend();fig.tight_layout();fig.savefig(out/'05_borne.png',dpi=150);plt.close(fig)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--parquet',type=Path,required=True);p.add_argument('--windows',type=Path,required=True);p.add_argument('--out',type=Path,default=HERE/'resultats');p.add_argument('--reuse-prepared',action='store_true');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
 with threadpool_limits(limits=1):
  w=pd.read_csv(a.out/'fenetres_energie_qualifiees.csv.gz',dtype={'campagne':str}) if a.reuse_prepared else prepare(a.parquet,a.windows,a.out)
  bound_results(w,a.out);stress(w,a.out)
