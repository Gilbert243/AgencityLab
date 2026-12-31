"""Recompute metrics from persisted predictions including lossless split parts, verify geometry files."""
from pathlib import Path
import argparse,hashlib,json
import numpy as np,pandas as pd
HERE=Path(__file__).resolve().parent
KEY=['campagne','experience','robot']

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(out):
 sizes=json.loads((out/'packaging_parts.json').read_text());split_rows=0
 for x in sizes:
  rows=0
  for p in x['parts']:
   file=out/p['file'];assert sha(file)==p['sha256'];n=len(pd.read_parquet(file));assert n==p['rows'];rows+=n
  assert rows==x['rows'];split_rows+=rows
 g=[];cnt=0
 for p in sorted((out/'predictions').glob('pred_*.parquet')):
  a=pd.read_parquet(p);cnt+=len(a);a['trajectory']=a.campagne+'|'+a.experience+'|'+a.robot;a['error']=np.where(a.target.isin(['regen_event','contact_event']),(a.true-a.pred)**2,abs(a.true-a.pred));k=['horizon','task','kind','target','candidate','trajectory'];q=a.groupby(k).error.agg(['sum','count']).reset_index();g.append(q)
 full=pd.concat(g,ignore_index=True);k=['horizon','task','kind','target','candidate','trajectory'];z=full.groupby(k)[['sum','count']].sum().reset_index();z['metric']=z['sum']/z['count'];kk=k[:-1];a=z.groupby(kk).agg(metric=('metric','mean'),test_n=('count','sum'),test_trajectories=('trajectory','size')).reset_index();r=pd.read_csv(out/'metriques.csv');merged=r.merge(a,on=kk,validate='one_to_one',suffixes=('_exp','_raw'));assert len(merged)==len(a)==len(r)==780
 err={c:float(abs(merged[c+'_exp']-merged[c+'_raw']).max()) for c in ['metric','test_n','test_trajectories']};assert err['metric']<1e-10 and err['test_n']==0 and err['test_trajectories']==0
 cons=pd.concat([pd.read_parquet(p) for p in sorted(out.glob('contraintes_*.parquet'))],ignore_index=True);assert len(cons)==146182 and not cons.duplicated(KEY+['t_s']).any();Dmiss=np.maximum(np.maximum(cons.D_lower-cons.D_physics,cons.D_physics-cons.D_upper),0);Rmiss=np.maximum(np.maximum(cons.rho_lower-cons.rho_classic,cons.rho_classic-cons.rho_upper),0);assert Dmiss.max()<1e-9 and Rmiss.max()<1e-9
 features=pd.concat([pd.read_parquet(p) for p in sorted(out.glob('features_*.parquet'))],ignore_index=True);assert len(features)==16188 and not features.duplicated(KEY+['decision_s','horizon']).any();manifest=json.loads((out/'manifest_features.json').read_text());assert features[KEY].drop_duplicates().shape[0]==manifest['trajectories']==38
 # Certificate closure criteria applied to principal partitions without changing the predeclared thresholds.
 w=pd.read_csv(out/'comparaison_embeddings.csv');rows=[]
 for (h,target,kind),v in w[~w.task.str.startswith('cross_campaign_robot_')].groupby(['horizon','target','kind']):
  c='gain_vs_physics_compact4';p='gain_vs_physics_pca4_gram';f='gain_vs_physics_gram_history';n=len(v);enough=n>=4;positive_both=int(((v[c]>0)&(v[p]>0)).sum());ok=bool(enough and v[c].median()>=10 and v[p].median()>=10 and positive_both>=np.ceil(.75*n) and v[c].min()>=-5 and v[p].min()>=-5 and v[f].min()>=-5)
  rows.append(dict(horizon=h,target=target,kind=kind,n=n,median_gain_compact=float(v[c].median()),median_gain_pca=float(v[p].median()),min_compact=float(v[c].min()),min_pca=float(v[p].min()),min_full_gram=float(v[f].min()),positive_both=positive_both,enough_partitions=enough,strong_utility=ok))
 criteria=pd.DataFrame(rows);criteria.to_csv(out/'critere_utilite.csv',index=False);assert not criteria.strong_utility.any()
 outj={'prediction_rows':cnt,'metric_rows_checked':len(r),'metric_errors_max':err,'mixed_rows':len(cons),'max_D_violation_serialized':float(Dmiss.max()),'max_classical_rho_violation_serialized':float(Rmiss.max()),'features_rows':len(features),'unique_trajectories':38,'lossless_split_original_files':len(sizes),'split_rows_integrity_checked':split_rows,'utility_assessments':len(criteria),'strong_utility_pass':int(criteria.strong_utility.sum())};(out/'verification_finale.json').write_text(json.dumps(outj,indent=2));print(json.dumps(outj,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=HERE/'resultats');a=p.parse_args();run(a.out)
