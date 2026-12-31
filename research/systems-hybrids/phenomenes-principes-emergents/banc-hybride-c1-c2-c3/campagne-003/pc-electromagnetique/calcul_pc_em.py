"""Reweight the frozen stabilized complex fluxes; no changes to CRM or observations."""
import argparse, hashlib, json, math
from pathlib import Path
import numpy as np
import pandas as pd

PC = 40.0
PARENT = "50b7a1e64f87fb8face8c7bd7caff311e7d925ad"

def equilibrium():
    # Model parameters frozen in campagne-003/resultats/manifest.json.
    T = 293.15+PC/1.5
    R = 1.2*(1+.0039*(T-293.15))
    i = math.sqrt(PC/(2*R))
    u = R*i
    F = -2*.18*i/.1
    assert abs(2*u*i-PC)<1e-12 and 0<i<6 and 0<u<12
    assert abs(2*R*i*i-1.5*(T-293.15))<1e-12
    return dict(T_K=T,R_ohm=R,i_A=i,u_V=u,F_external_N=F,
                v_m_s=0,cap_V=6,cap_i_A=0,heater_W=0,source_W=PC)

def run(src,out):
    out.mkdir(parents=True,exist_ok=True)
    m=json.loads((src/'manifest.json').read_text())
    assert m['parameters']['Q'][2]==1 and m['parameters']['i'][2]==1.2
    assert m['w_seconds']==2.5 and m['dt']==.1
    rows=[]; hashes={}; checks=[]
    for p in m['source_hashes']:
        f=src/(p+'.csv.gz')
        assert hashlib.sha256(f.read_bytes()).hexdigest()==m['output_hashes'][f.name]
        d=pd.read_csv(f,float_precision='round_trip')
        def z(k): return d[k+'_re'].to_numpy()+1j*d[k+'_im'].to_numpy()
        q,i,old=z('Q'),z('i'),z('em')
        good=d.history_complete.to_numpy()
        assert good.sum()==4152 and len(d)==4201
        assert np.allclose(old,q+i,equal_nan=True,rtol=1e-12,atol=1e-14)
        Q=PC*q; I=PC*(i/1.2); b=Q+I
        vals=dict(Q=Q,i=I,em=b,total_UVn=z('m')+z('th_UVn')+b,
                  total_UST=z('m')+z('th_UST')+b)
        assert np.all(b[(d.t_s>=5)&(d.t_s<29)]==0)
        output=d[['t_s','history_complete']].copy()
        for k,new in vals.items():
            output[k+'_re']=new.real;output[k+'_im']=new.imag
            prev=z(k)
            for lo,hi in [(0,420.1),(270,330)]:
                mask=good & (d.t_s>=lo) & (d.t_s<hi)
                a=abs(prev[mask]);c=abs(new[mask])
                rows.append(dict(program=p,observable=k,start=lo,end=hi,n=int(mask.sum()),
                  old_mean_abs=float(a.mean()),new_mean_abs=float(c.mean()),
                  old_max_abs=float(a.max()),new_max_abs=float(c.max())))
        fnew=out/(p+'.csv.gz')
        output.to_csv(fnew,index=False,compression={'method':'gzip','mtime':0})
        hashes[fnew.name]=hashlib.sha256(fnew.read_bytes()).hexdigest()
        checks.append(dict(program=p,rows=len(d),valid=int(good.sum()),source_sha256=m['output_hashes'][f.name]))
    pd.DataFrame(rows).to_csv(out/'synthese.csv',index=False)
    manifest=dict(parent=PARENT,pc_em_W=PC,scope='positive source-port envelope, simulation only',
        w_seconds=m['w_seconds'],dt=m['dt'],tau_Q_s=m['parameters']['Q'][0],
        tau_i_s=m['parameters']['i'][0],checks=checks,generated_hashes=hashes,equilibrium=equilibrium(),
        numpy=np.__version__,pandas=pd.__version__)
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--src',type=Path,default=Path(__file__).resolve().parent.parent/'contrat-fixe/resultats')
    a.add_argument('--out',type=Path,default=Path(__file__).resolve().parent/'resultats')
    x=a.parse_args();run(x.src,x.out)
