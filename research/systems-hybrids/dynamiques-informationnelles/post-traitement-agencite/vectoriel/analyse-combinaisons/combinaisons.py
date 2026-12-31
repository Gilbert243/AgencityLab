"""Comparaison de combinaisons physiques macroscopiques, sans modifier b."""
from pathlib import Path
import argparse,json,hashlib
import numpy as np,pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import GroupKFold
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

TARGETS=['re','im','abs']
GROUPS={
 'stock_transfert':['K','Ug','Uint','Pnet','Pm','dK','dUg','dUint'],
 'conversion_dissipation':['Pg','Pr','Pm','Pj','Pd','Ps','Q','TS','Pc_obs','Wobs'],
 'rendements_structure':['Pg','Pr','share_K','share_Ug','share_work','share_joule','share_drag_stop','share_heat','share_entropy','share_dK','share_dUg','share_dUint'],
}
GROUPS.update({'stock_travail_entropie':['K','Pm','TS'],'source_travail_chaleur':['Pg','Pm','Q'],'stock_source_chaleur':['K','Pg','Q']})
GROUPS['bilan_joint']=list(dict.fromkeys(GROUPS['stock_transfert']+GROUPS['conversion_dissipation']+GROUPS['rendements_structure']))
SINGLES=list(dict.fromkeys(sum([GROUPS[k] for k in ['stock_transfert','conversion_dissipation']],[])))
def data(path):
 d=pd.read_csv(path,dtype={'campagne':str})
 d=d[d.prelevement_brut_J>1].copy()
 T=d.duration_s
 for k,col in [('re','B_re_J_nat'),('im','B_im_J_nat'),('abs','B_abs_J_nat')]:d[k]=d[col]/T
 for k,col in [('K','moy_energie_cinetique_J'),('Ug','moy_energie_potentielle_J'),('Uint','moy_energie_interne_delta_J')]:d[k]=d[col]
 for k,col in [('Pg','prelevement_brut_J'),('Pr','recuperation_J'),('Pnet','energie_nette_J'),('Pm','travail_moteur_J'),('Pj','pertes_joule_J'),('Pd','pertes_roulement_J'),('Ps','pertes_arret_J'),('Q','chaleur_env_J'),('dK','delta_energie_cinetique_J'),('dUg','delta_energie_potentielle_J'),('dUint','delta_energie_interne_delta_J'),('Pc_obs','dissipation_contact_J'),('Wobs','travail_obstacle_J')]:d[k]=d[col]/T
 # T0 = initial ambient temperature used in both simulated motors.
 d['TS']=293.15*d.entropie_produite_J_K/T
 P=d.Pg+d.Pr
 d['share_K']=d.K/(d.K+P*T)
 d['share_Ug']=d.Ug/(abs(d.Ug)+P*T)
 for k,x in [('share_work','Pm'),('share_joule','Pj'),('share_heat','Q'),('share_entropy','TS'),('share_dK','dK'),('share_dUg','dUg'),('share_dUint','dUint')]:d[k]=d[x]/P
 d['share_drag_stop']=(d.Pd+d.Ps)/P
 return d.replace([np.inf,-np.inf],np.nan)
def usable(train,cols):return [c for c in cols if train[c].notna().any() and train[c].nunique()>1]
def model(kind):
 if kind=='ridge':return make_pipeline(SimpleImputer(strategy='median'),StandardScaler(),Ridge(alpha=10))
 return HistGradientBoostingRegressor(max_iter=70,max_leaf_nodes=7,min_samples_leaf=12,l2_regularization=1,learning_rate=.08,random_state=42)
def fitpred(train,test,cols,target,kind,selection=False):
 cols=usable(train,cols)
 if not cols:return np.full(len(test),train[target].mean())
 m=model(kind);
 if selection and kind=='nonlinear':m.set_params(max_iter=20)
 m.fit(train[cols],train[target]);return m.predict(test[cols])
def select_one(train,target,kind):
 # Baseline: choose the best single *raw* physical macrovariable by validation on training robots only.
 groups=train.robot;cv=GroupKFold(n_splits=min(3,groups.nunique()))
 scores=[]
 for c in usable(train,SINGLES):
  ee=[]
  for a,b in cv.split(train,groups=groups):
   tr,te=train.iloc[a],train.iloc[b];pred=fitpred(tr,te,[c],target,kind,selection=True)
   ee.extend(abs(te[target].to_numpy()-pred))
  scores.append((np.mean(ee),c))
 return min(scores)[1]
def run(path,out):
 out=Path(out);out.mkdir(parents=True,exist_ok=True);d=data(path)
 splits=[]
 for T in (10,30,60):
  x=d[d.window_s==T];a=x[x.campagne=='001'];b=x[x.campagne=='002'];held=['F03_geometrie','F04_echelle','F05_depart']
  splits.append((T,'001_held',a[~a.experience.isin(held)],a[a.experience.isin(held)]))
  for seed in ['graine_901','graine_1901']:splits.append((T,'002_'+seed,b[b.experience!=seed],b[b.experience==seed]))
  if T in (10,30):
   splits.extend([(T,'001_vers_002',a,b),(T,'002_vers_001',b,a)])
 rows=[];predictions=[];coeff=[]
 for T,label,train,test in splits:
  if len(train)<30 or len(test)<15:continue
  for kind in ['ridge','nonlinear']:
   singles={y:select_one(train,y,kind) for y in TARGETS}
   models={'meilleure_variable':{y:[singles[y]] for y in TARGETS},**{k:{y:v for y in TARGETS} for k,v in GROUPS.items()}}
   for name,cols in models.items():
    pred={y:fitpred(train,test,cols[y],y,kind) for y in TARGETS}
    p=test[['campagne','experience','robot','start_s','stable_bound_10pct']+TARGETS].copy();p['window_s']=T;p['split']=label;p['kind']=kind;p['candidate']=name
    for y in TARGETS:p['pred_'+y]=pred[y]
    predictions.append(p)
    for subset,mask in [('actif',np.ones(len(test),bool)),('stable',test.stable_bound_10pct.to_numpy(bool))]:
     if mask.sum()<10:continue
     for y in TARGETS+['complexe']:
      if y=='complexe':
       e=np.hypot(test.re.to_numpy()-pred['re'],test.im.to_numpy()-pred['im']);ref=np.hypot(test.re.to_numpy()-train.re.mean(),test.im.to_numpy()-train.im.mean())
      else:e=abs(test[y].to_numpy()-pred[y]);ref=abs(test[y].to_numpy()-train[y].mean())
      rows.append(dict(window_s=T,split=label,kind=kind,candidate=name,subset=subset,target=y,train_n=len(train),test_n=int(mask.sum()),mae=e[mask].mean(),null_mae=ref[mask].mean(),single_feature=singles.get(y,'|'.join([singles['re'],singles['im']]))))
   print(T,label,kind,len(train),len(test),flush=True)
 s=pd.DataFrame(rows);keys=['window_s','split','kind','subset','target']
 b=s[s.candidate=='meilleure_variable'][keys+['mae']].rename(columns={'mae':'single_mae'})
 s=s.merge(b,on=keys,validate='many_to_one');s['gain_vs_single_pct']=100*(1-s.mae/s.single_mae);s['gain_vs_null_pct']=100*(1-s.mae/s.null_mae)
 s.to_csv(out/'comparaison.csv',index=False);pd.concat(predictions,ignore_index=True).to_csv(out/'predictions.csv.gz',index=False,compression='gzip')
 # Aggregate each held-out task equally; not independent across resolutions.
 h=s[(s.subset=='stable')&~s.split.str.contains('vers')&(s.kind=='nonlinear')&(s.target.isin(['complexe','abs']))]
 tab=h.groupby(['candidate','target']).gain_vs_single_pct.agg(median='median',minimum='min',maximum='max',n='size',positive=lambda x:(x>0).sum()).reset_index();tab.to_csv(out/'synthese.csv',index=False)
 fig,axs=plt.subplots(1,2,figsize=(12,5))
 for ax,y in zip(axs,['complexe','abs']):
  q=tab[tab.target==y];ax.barh(q.candidate,q['median'],color='#357ca5');ax.axvline(0,color='black',lw=.7);ax.set(title=y,xlabel='Gain médian MAE vs meilleure variable (%)')
 fig.tight_layout();fig.savefig(out/'comparaison.png',dpi=150);plt.close(fig)
 (out/'manifest.json').write_text(json.dumps({'source_sha256':hashlib.sha256(Path(path).read_bytes()).hexdigest(),'active_windows':len(d),'tasks':len(splits),'models':GROUPS,'single_candidates':SINGLES,'target_units':'W nat','train_selection':'GroupKFold by robot, no test selection','test_stable':'diagnostic based on b, not predictor'},indent=2))
 print(tab.to_string(index=False),flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--source',default='bilans_fenetres.csv');p.add_argument('--out',default='combinaisons_resultats');a=p.parse_args();run(a.source,a.out)
