"""Compare with previous float64 computation at unchanged 2.5 s; thermal coordinate alternatives."""
from pathlib import Path
import sys, argparse, hashlib, json
import pandas as pd
import numpy as np
from recalcul import P
def main(src,out,legacy):
    sys.path.insert(0,str(legacy));import calcul_b as old
    rows=[]
    for p in P:
        d=pd.read_csv(src/(p+'.csv.gz'),float_precision='round_trip'); z=pd.read_csv(out/(p+'.csv.gz'))
        zz=old.compute(d,.1,2.5)
        for k,h in [('m','q_legacy_stable'),('th','U_legacy_stable'),('em','em_legacy_stable')]:
            b=z[h+'_re'].to_numpy()+1j*z[h+'_im'].to_numpy();v=zz[k];m=np.isfinite(b)&np.isfinite(v);e=abs(b[m]-v[m]);rows.append(dict(program=p,comparison=k+'_old_to_stable_same_w',n=int(m.sum()),mean=float(e.mean()),max=float(e.max())))
        for k in ['T','Sth']:
            b=z[k+'_re']+1j*z[k+'_im'];v=z.U_re+1j*z.U_im;m=np.isfinite(b)&np.isfinite(v);e=abs(b[m]-v[m]);rows.append(dict(program=p,comparison=k+'_versus_U_same_w',n=int(m.sum()),mean=float(e.mean()),max=float(e.max())))
    pd.DataFrame(rows).to_csv(out/'comparaison.csv',index=False)
    f=out/'manifest.json';m=json.loads(f.read_text());m['output_hashes']['comparaison.csv']=hashlib.sha256((out/'comparaison.csv').read_bytes()).hexdigest();f.write_text(json.dumps(m,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--src',type=Path,default=Path('../resultats'));p.add_argument('--out',type=Path,default=Path('resultats'));p.add_argument('--legacy',type=Path,default=Path('../calcul-agencite'));a=p.parse_args();main(a.src,a.out,a.legacy)
