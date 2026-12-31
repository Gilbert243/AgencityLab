"""Fixed protocol; historical formula and stabilized CRM imported from frozen prior script."""
from pathlib import Path
import argparse,sys,json,hashlib
import numpy as np
import pandas as pd
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'recalcul-etat-minimal'))
from recalcul import P,COLS,PAR,integers,prep,pipe,dcorr,LD
W=2.5 # pre-existing campaign reference, fixed; not selected using current observations
def main(src,out):
    out.mkdir(parents=True,exist_ok=True)
    man=json.loads((src/'manifest.json').read_text());dt=man['obs_s']; n=round(W/dt)
    assert abs(n*dt-W)<1e-12
    cols={**COLS,'V':['thermal_volume_m3'],'n':['thermal_amount_mol']}
    # Fixed coordinates: their flux is identically zero for any positive Aref and finite Pc.
    # Use exact recorded constant as reference amplitude for dimensionless coordinate;
    # no Pc allocation inferred from the data.
    PAR.update({'V':(120,7.407407407407407e-5,1.5),'n':(120,.2/.0269815385,1.5)})
    rows=[]; checks=[]; candidates=[]; rng=np.random.default_rng(31);dall={};zall={}
    for p in P:
        f=src/(p+'.csv.gz');assert hashlib.sha256(f.read_bytes()).hexdigest()==man['programs'][p]['csv_sha256']
        d=pd.read_csv(f,dtype=str,keep_default_na=False);t=d.t_s.to_numpy(float);dall[p]=d; z={}
        for k,c in cols.items():
            I,sc=integers(d[c].to_numpy());pre=prep(I,sc,dt,k);b,theta,M,O=pipe(pre,n);z[k]=b
            for shift in [100,10**9]:
                bs=pipe(prep(I+shift*sc,sc,dt,k),n)[0];assert np.array_equal(b,bs,equal_nan=True)
            for j in rng.integers(2*n-1,len(t),size=10):
                a,x,_,_=pre
                checks.extend([float(abs(M[j]-dcorr(a[j-n+1:j+1],a[j-2*n+1:j-n+1]))),float(abs(O[j]-dcorr(a[j-n+1:j+1],x[j-2*n+1:j-n+1])))])
        for k in ['V','n']:
            assert d[cols[k][0]].nunique()==1 and np.all(z[k][np.isfinite(z[k])]==0)
        z['m']=z['q']+z['v']; z['th_UVn']=z['U']+z['V']+z['n'];z['th_UST']=z['U']+z['Sth']+z['T']
        z['em']=z['Q']+z['i'];z['total_UVn']=z['m']+z['th_UVn']+z['em'];z['total_UST']=z['m']+z['th_UST']+z['em']
        assert np.array_equal(z['th_UVn'],z['U'],equal_nan=True)
        assert all(np.all(v[(t>=5)&(t<29)]==0) for v in z.values())
        zall[p]=z
        outrows={'t_s':t,'history_complete':np.isfinite(z['m'])}
        for k,b in z.items():
            outrows[k+'_re']=b.real.astype(float);outrows[k+'_im']=b.imag.astype(float)
            for lo,hi in [(0,420.1),(270,330)]:
                mask=(t>=lo)&(t<hi)&np.isfinite(b)
                rows.append(dict(program=p,observable=k,start=lo,end=hi,n=int(mask.sum()),mean_abs=float(abs(b[mask]).mean()),max_abs=float(abs(b[mask]).max())))
        pd.DataFrame(outrows).to_csv(out/(p+'.csv.gz'),index=False,compression={'method':'gzip','mtime':0})
        for k,col,den,tau in [('m','p_kg_m_s',12,1),('th_UVn','thermal_U_relative_J',180*303.15,120),('th_UST','thermal_U_relative_J',180*303.15,120),('Q','cap_Q_C',10,5)]:
            l=round(tau/dt);x=d[col].to_numpy(float);rhs=(x[l:]-x[:-l])**2/(2*den*tau);bb=abs(z[k][l:]);ok=np.isfinite(bb)
            candidates.append(dict(candidate='C1_observed',program=p,component=k,max_rhs=float(max(rhs[ok])),max_b=float(max(bb[ok])),mae=float(abs(rhs[ok]-bb[ok]).mean())))
    for p in P:
        d=dall[p];r=dall['open'];z=zall[p];t=d.t_s.to_numpy(float);end=np.where(np.isclose(t,330))[0][0];start=np.where(np.isclose(t,30))[0][0]
        terms=[(float(d[col][end])-float(r[col][end]))**2/(2*den) for col,den in [('p_kg_m_s',12),('thermal_U_relative_J',180*303.15),('cap_Q_C',10)]]
        for k in ['total_UVn','total_UST']:
            candidates.append(dict(candidate='C3_pair',program=p,component=k,rhs_pair=sum(terms)/300,b_start=float(abs(z[k][start]))))
    for p,K in [('balanced',10),('balanced_gain',11)]:
        for k in ['th_UVn','th_UST']:
            candidates.append(dict(candidate='C2_equilibrium',program=p,component=k,rhs_rate=K,rhs_gain=1.5*(1-1.5/(1.5+K)),b_start=0))
    assert max(checks)<1e-15
    pd.DataFrame(rows).to_csv(out/'synthese.csv',index=False);pd.DataFrame(candidates).to_csv(out/'candidats.csv',index=False)
    (out/'manifest.json').write_text(json.dumps(dict(w_seconds=W,w_selection='fixed historical protocol, independent of current observations; no optimization',dt=dt,parameters=PAR,source_hashes={p:man['programs'][p]['csv_sha256'] for p in P},exact_translation_tests=2*len(cols)*len(P),decimal_checks=len(checks),max_decimal_error=max(checks),output_hashes={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in out.glob('*.csv*')}),indent=2))
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--src',type=Path,default=Path('../resultats'));a.add_argument('--out',type=Path,default=Path('resultats'));x=a.parse_args();main(x.src,x.out)
