"""Deduplicate repeated source columns and archive all derived rows, verifying exact replay."""
from pathlib import Path
import pandas as pd,numpy as np,hashlib,json,argparse
from matched_history import STATE,KEY
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def split(df,base,maxrows=10000):
    out=[];step=maxrows
    while True:
      test=base.parent/(base.stem+'_trial.parquet')
      df.iloc[:step].to_parquet(test,index=False,compression='zstd')
      n=test.stat().st_size;test.unlink()
      if n<700000 or step<=100:break
      step//=2
    for i,j in enumerate(range(0,len(df),step)):
       p=base.parent/(base.stem+f'_{i:03d}.parquet');df.iloc[j:j+step].to_parquet(p,index=False,compression='zstd');out.append(p)
    re=pd.concat([pd.read_parquet(x) for x in out],ignore_index=True)
    pd.testing.assert_frame_equal(df.reset_index(drop=True),re,check_exact=True)
    if max(x.stat().st_size for x in out)>900000: raise ValueError('part too large')
    return [{'file':p.name,'sha256':sha(p),'rows':len(pd.read_parquet(p)),'bytes':p.stat().st_size} for p in out]
def run(source,root):
 d=pd.read_parquet(source,columns=KEY+['t_s']+STATE);d.campagne=d.campagne.astype(str).str.zfill(3)
 d=d.loc[abs(d.t_s-.5*np.rint(2*d.t_s))<1e-6].copy();d.t_s=np.rint(2*d.t_s)/2
 assert not d.duplicated(KEY+['t_s']).any()
 idx=d.set_index(KEY+['t_s'])
 manifest=[]
 for folder in ['resultats','stress_1s']:
  f=root/folder/'matched_history_pairs.csv.gz'
  p=pd.read_csv(f,dtype={'campagne':str},float_precision='round_trip')
  cols=[c+'_'+s for s in ['first','second'] for c in STATE]
  for s in ['first','second']:
   lookup=pd.MultiIndex.from_frame(p[KEY+['t_'+s]])
   re=idx.loc[lookup,STATE].to_numpy()
   got=p[[c+'_'+s for c in STATE]].to_numpy()
   np.testing.assert_array_equal(got,re)
  compact=p.drop(columns=cols)
  parts=split(compact,f.parent/'matched_derived')
  manifest.append(dict(folder=folder,source_csv_sha256=sha(f),derived_rows=len(compact),omitted_columns=cols,exact_reconstruct_from_source=True,parts=parts))
 for name in ['cycles.csv','cycle_shift_controls.csv.gz']:
  f=root/'resultats'/name;p=pd.read_csv(f,dtype={'campagne':str},float_precision='round_trip');parts=split(p,f.parent/(name.split('.')[0]+'_derived'))
  manifest.append(dict(folder='resultats',original=name,source_csv_sha256=sha(f),derived_rows=len(p),omitted_columns=[],parts=parts))
 (root/'PACKAGING.json').write_text(json.dumps(manifest,indent=2));print(json.dumps([{'folder':x['folder'],'rows':x['derived_rows'],'parts':len(x['parts']),'bytes':sum(z['bytes'] for z in x['parts'])} for x in manifest],indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--root',type=Path,default=Path(__file__).parent);a=p.parse_args();run(a.source,a.root)
