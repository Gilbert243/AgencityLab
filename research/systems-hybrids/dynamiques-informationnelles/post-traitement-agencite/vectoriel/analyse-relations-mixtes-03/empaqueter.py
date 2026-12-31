"""Lossless splitting of large newly derived Parquet files for repository transport.
Original temporary outputs moved to a separate scratch directory only after exact readback.
"""
from pathlib import Path
import argparse,hashlib,json,math
import pandas as pd
HERE=Path(__file__).resolve().parent

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(out,backup,limit=1200000):
 backup.mkdir(parents=True,exist_ok=True);manifest=[]
 for p in sorted(out.rglob('*.parquet')):
  if p.stat().st_size<=limit or '_part' in p.stem:continue
  df=pd.read_parquet(p);n=max(2,math.ceil(p.stat().st_size/(limit*.72)));step=math.ceil(len(df)/n)
  chunks=[]
  for j,i in enumerate(range(0,len(df),step)):
   dest=p.with_name(p.stem+f'_part{j:02d}.parquet');assert not dest.exists();df.iloc[i:i+step].to_parquet(dest,index=False,compression='zstd');chunks.append(dest)
  rebuilt=pd.concat([pd.read_parquet(x) for x in chunks],ignore_index=True);assert df.reset_index(drop=True).equals(rebuilt)
  rel=p.relative_to(out);target=backup/rel;target.parent.mkdir(parents=True,exist_ok=True);assert not target.exists();record={'original':rel.as_posix(),'original_sha256':sha(p),'rows':len(df),'parts':[{'file':x.relative_to(out).as_posix(),'rows':len(pd.read_parquet(x)),'sha256':sha(x),'bytes':x.stat().st_size} for x in chunks]};p.rename(target);manifest.append(record)
 (out/'packaging_parts.json').write_text(json.dumps(manifest,indent=2));print('Split original files:',len(manifest),'parts',sum(len(x['parts']) for x in manifest),'max remaining bytes',max(p.stat().st_size for p in out.rglob('*.parquet')))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=HERE/'resultats');p.add_argument('--backup',type=Path,required=True);a=p.parse_args();run(a.out,a.backup)
